"""Restore aligned passages from the exact UTF-8 source editions listed in the index."""

import argparse
import hashlib
import json
import shutil
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
INDEX = ROOT / "index"
LANGUAGES = ("zh", "en", "ru")


def load_snapshots(root):
    documents = json.loads((DATA / "sources.json").read_text(encoding="utf-8"))
    snapshots = {}
    for document in documents:
        doc_id = document["doc_id"]
        for language in LANGUAGES:
            path = root / doc_id / (language + ".txt")
            raw = path.read_bytes()
            expected = document["editions"][language]["sha256"]
            if hashlib.sha256(raw).hexdigest() != expected:
                raise ValueError(f"Edition mismatch for {doc_id}/{language}.txt")
            text = raw.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")
            snapshots[doc_id, language] = text
    return snapshots


def extract(text, span):
    start, end = span
    if not 0 <= start < end <= len(text):
        raise ValueError(f"Invalid character span {span} in a {len(text)}-character file")
    return text[start:end]


def restore_context(record, snapshots):
    restored = {"context_id": record["context_id"], "doc_id": record["doc_id"]}
    for length in ("short", "long"):
        restored[length] = {
            lang: extract(snapshots[record["doc_id"], lang], record[length][lang])
            for lang in LANGUAGES
        }
    return restored


def restore_segment(record, snapshots):
    restored = {key: record[key] for key in ("segment_id", "doc_id", "score_set")}
    for lang, spans in record["spans"].items():
        text = snapshots[record["doc_id"], lang]
        pieces = [extract(text, span) for span in spans]
        separators = record.get("joiners", {}).get(lang, ["\n"] * (len(pieces) - 1))
        if not pieces or len(separators) != len(pieces) - 1:
            raise ValueError(f"Invalid span sequence for {record['segment_id']} ({lang})")
        restored[lang] = pieces[0] + "".join(s + p for s, p in zip(separators, pieces[1:]))
    return restored


def write_records(name, transform, snapshots, directory):
    with (INDEX / name).open(encoding="utf-8") as src, (directory / name).open(
        "w", encoding="utf-8", newline="\n"
    ) as dst:
        for line in src:
            record = transform(json.loads(line), snapshots)
            print(json.dumps(record, ensure_ascii=False, separators=(",", ":")), file=dst)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshots", type=Path, help="Root containing <doc_id>/<zh|en|ru>.txt")
    parser.add_argument("output", type=Path, help="A new directory for the restored corpus")
    args = parser.parse_args()
    if args.output.exists():
        parser.error("The output directory already exists. Choose a new path.")
    try:
        snapshots = load_snapshots(args.snapshots)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=args.output.parent) as tmp:
            data = Path(tmp) / "data"
            data.mkdir()
            write_records("contexts.jsonl", restore_context, snapshots, data)
            write_records("segments.jsonl", restore_segment, snapshots, data)
            for name in ("terms.tsv", "sources.json"):
                shutil.copyfile(DATA / name, data / name)
            data.rename(args.output)
    except (OSError, UnicodeError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    print(f"Restored terminology, aligned examples and test segments in {args.output}")


if __name__ == "__main__":
    main()
