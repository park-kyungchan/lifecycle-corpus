"""Compare word sequences of an official page and a corpus copy, ignoring leading YAML front matter.

  python3 -I -B tools/compare_words.py <official-file> <copy-file>

Prints `<official_words> <copy_words>` followed by each non-equal difflib opcode line.
Python 3, standard library only.
"""
import difflib
import pathlib
import re
import sys


def strip_front_matter(text):
    if text.startswith("---\n"):
        end = text.find("\n---\n", 3)
        if end >= 0:
            return text[end + 5:]
    return text


def words(text):
    text = strip_front_matter(text)
    text = re.sub(r"\]\([^)]*\)", "]", text)
    text = re.sub(r"<https?:[^>]*>", "", text)
    return re.findall(r"[A-Za-z0-9]+(?:['’.][A-Za-z0-9]+)*", text.replace("’", "'"))


def compare(official_path, copy_path):
    a = words(pathlib.Path(official_path).read_text(encoding="utf-8"))
    b = words(pathlib.Path(copy_path).read_text(encoding="utf-8"))
    lines = [f"{len(a)} {len(b)}"]
    for op in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op[0] != "equal":
            off = " ".join(a[op[1]:op[2]])[:500]
            cpy = " ".join(b[op[3]:op[4]])[:500]
            lines.append(f"{op[0]} | official: {off} | copy: {cpy}")
    return lines


def main(argv=None):
    args = sys.argv[1:] if argv is None else list(argv)
    if len(args) != 2:
        sys.stderr.write("usage: python3 -I -B tools/compare_words.py <official-file> <copy-file>\n")
        return 2
    print("\n".join(compare(args[0], args[1])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
