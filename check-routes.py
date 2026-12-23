"""Check every `path:a-b` of ROUTES.md (and index/routes-registry.md when present) against the repository.

A path begins with `docs/`, `palantir/`, `anthropic/`, `github/` or `theory/`; `:a-b` alone refers to the path before it.
Prints one fault per line, exit 1 on any.
"""
import pathlib, re, sys

root = pathlib.Path(__file__).resolve().parent
ref = re.compile(r"(?:((?:docs/|(?<![\w/.-])(?:palantir|anthropic|github|theory)/)[^\s`:;]+)|(?<![\w/.-])):(\d+)(?:-(\d+))?")
targets = ["ROUTES.md"]
if (root / "index" / "routes-registry.md").is_file():
    targets.append("index/routes-registry.md")
faults, routes, lengths = [], 0, {}
for rel in targets:
    last = None
    for n, line in enumerate((root / rel).read_text(encoding="utf-8").splitlines(), 1):
        for m in ref.finditer(line):
            path = m.group(1) or last
            if path is None:
                faults.append(f"route_without_path@{rel}:{n}")
                continue
            last = path
            a, b = int(m.group(2)), int(m.group(3) or m.group(2))
            f = root / path
            if not f.is_file():
                faults.append(f"route_file_missing@{rel}:{n} {path}")
                continue
            size = lengths.setdefault(path, len(f.read_text(encoding="utf-8").splitlines()))
            routes += 1
            if not 1 <= a <= b <= size:
                faults.append(f"route_out_of_range@{rel}:{n} {path}:{a}-{b} (lines {size})")
print("\n".join(faults + [f"routes: {routes} ranges, {len(faults)} errors"]))
sys.exit(1 if faults else 0)
