"""Build or verify the standalone reading editions of the study guide."""
import argparse
import html
import json
from pathlib import Path

from linear_guide import SOURCE, render

ROOT = Path(__file__).resolve().parent.parent
REPOSITORY = "https://github.com/Chirag711/linear-data-structures-python"


def inline(text):
    return "".join(
        f"<code>{html.escape(piece)}</code>" if index % 2 else html.escape(piece)
        for index, piece in enumerate(text.split(chr(96)))
    )


def pre(source):
    return '<pre tabindex="0"><code>' + html.escape(source.strip()) + "</code></pre>"


def fence(source, language="text"):
    ticks = chr(96) * 3
    return f"{ticks}{language}\n{source.rstrip()}\n{ticks}\n"


def page(title, body):
    escaped_title = html.escape(title)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escaped_title}</title>
<meta name="description" content="Read detailed Python notes, run examples, and try a ring queue.">
<link rel="stylesheet" href="assets/course.css">
<link rel="stylesheet" href="assets/linear-guide.css">
</head>
<body class="python standalone">
<a class="skip" href="#content">Skip to content</a>
<header class="top"><div class="frame">
<a class="brand" href="index.html">Linear Data Structures</a>
<nav aria-label="Primary">
<a href="#complexity">Complexity</a>
<a href="#exercises">Practice</a>
<a href="{REPOSITORY}">GitHub</a>
</nav>
</div></header>
<div class="layout"><main id="content">{body}</main></div>
<footer><div class="frame">Course source and examples on <a href="{REPOSITORY}">GitHub</a>.</div></footer>
</body>
</html>
"""


def write(path, text, check):
    if check:
        if not path.is_file() or path.read_text(encoding="utf-8") != text:
            raise SystemExit(f"Generated file out of date: {path.relative_to(ROOT)}")
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def build(check):
    content = ROOT / "content/linear-structures"
    guide = json.loads((content / "guide.json").read_text(encoding="utf-8"))
    chapters = [
        chapter for file in sorted(content.glob("chapters-*.json"))
        for chapter in json.loads(file.read_text(encoding="utf-8"))
    ]
    source = (ROOT / SOURCE).read_text(encoding="utf-8")
    markdown, body = render(guide, chapters, source, REPOSITORY, inline, pre, fence)
    write(ROOT / "lessons/linear-data-structures.md", markdown, check)
    write(ROOT / "docs/index.html", page(guide["title"], body), check)
    write(ROOT / "docs/.nojekyll", "", check)
    print(f"Verified content for {len(chapters)} topics and {len(guide['practice'])} worked problems.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    build(parser.parse_args().check)
