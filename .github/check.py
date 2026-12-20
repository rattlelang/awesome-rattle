"""Check the list offline. On the default branch, optionally check GitHub links."""
import argparse
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
ENTRY = re.compile(r"- \[([^\]]+)\]\((https://[^\s)]+)\) - ([A-Z0-9].*\.)")
LINK = re.compile(r"\]\(([^)]+)\)")
# This section is a reading sequence, so it is not alphabetical.
LEARNING_ORDER = "Language and proofs"


def sort_key(name):
    return re.sub(r"[^a-z0-9]", "", name.casefold())


def check(text):
    errors = []
    contents, headings, seen = [], [], {}
    section, previous = "", None
    for number, line in enumerate(text.splitlines(), 1):
        if line.startswith("## "):
            section = line[3:]
            previous = None
            if section not in ("Contents", "Contributing"):
                slug = re.sub(r"[^a-z0-9 -]", "", section.lower()).replace(" ", "-")
                headings.append(f"- [{section}](#{slug})")
        elif line.startswith("- ") and section == "Contents":
            contents.append(line)
        elif line.startswith(("- ", "* ", "+ ")):
            entry = ENTRY.fullmatch(line)
            if not entry:
                errors.append(f"Line {number}: use the entry format in CONTRIBUTING.md")
                continue
            name, url, _ = entry.groups()
            if section != LEARNING_ORDER:
                if previous and sort_key(name) < sort_key(previous):
                    errors.append(f"Line {number}: put {name} before {previous}")
                previous = name
            parts = urlsplit(url)
            key = url.rstrip("/")
            if parts.netloc == "github.com":
                key = key.lower().removesuffix(".git").removesuffix("#readme")
            if key in seen:
                errors.append(f"Line {number}: duplicate of line {seen[key]}")
            seen[key] = number
    if not contents or contents != headings:
        errors.append("Contents must match section headings in order.")
    if not seen:
        errors.append("No entries found.")
    return errors


def github_path(url):
    """Return an API path for a GitHub repository or default-branch source link."""
    parts = urlsplit(url)
    if parts.netloc != "github.com":
        return None
    path = parts.path.strip("/").split("/")
    if len(path) < 2 or not all(re.fullmatch(r"[\w.-]+", p) and p not in (".", "..") for p in path):
        return None
    base = f"repos/{path[0]}/{path[1]}"
    if len(path) >= 5 and path[2] in ("blob", "tree"):
        return f"{base}/contents/{'/'.join(path[4:])}?ref={path[3]}"
    return base


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--links", action="store_true", help="also check GitHub via the gh CLI")
    args = parser.parse_args()
    readme = (ROOT / "README.md").read_text()
    errors = check(readme)
    paths = set()
    for name in ("README.md", "CONTRIBUTING.md", "CODE_OF_CONDUCT.md"):
        # Fenced examples may contain placeholder URLs.
        text = re.sub(r"```.*?```", "", (ROOT / name).read_text(), flags=re.S)
        for link in LINK.findall(text) + re.findall(r'<img [^>]*src="([^"]+)"', text):
            if link.startswith("#"):
                continue
            if not link.startswith("https://"):
                if not (ROOT / link.split("#")[0]).is_file():
                    errors.append(f"{name}: missing file {link}")
                continue
            if "?template=" in link:
                template = link.split("?template=")[1]
                if not (ROOT / ".github/ISSUE_TEMPLATE" / template).is_file():
                    errors.append(f"{name}: missing issue form {template}")
            if link.startswith("https://github.com/contact/"):
                continue
            path = github_path(link)
            if path:
                paths.add(path)
    if args.links:
        for path in sorted(paths):
            result = subprocess.run(["gh", "api", "--hostname", "github.com", "--silent", path])
            if result.returncode:
                errors.append(f"Could not check {path}")
        print(f"Checked {len(paths)} GitHub destinations.")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    count = sum(bool(ENTRY.fullmatch(line)) for line in readme.splitlines())
    print(f"Checked {count} list entries.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
