#!/usr/bin/env python3
"""Runs every lesson and writes README.md with its real output.

    python3 build.py          write the README
    python3 build.py --check  fail if it is out of date (used by CI)

The files in lessons/ hold them. Each one is:

    ## Title
    A short explanation.
    ---
    the code
"""
import pathlib
import re
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent
COMMAND, LANGUAGE, ENDING = (ROOT / "language.txt").read_text().split()


def slug(title):
    return re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")


def run(title, code):
    with tempfile.TemporaryDirectory() as folder:
        path = pathlib.Path(folder) / f"lesson{ENDING}"
        path.write_text(code, encoding="utf-8")
        done = subprocess.run([COMMAND, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
    if done.returncode:
        sys.exit(f"'{title}' failed:\n{done.stdout}{done.stderr}")
    return done.stdout.rstrip()


def main():
    toc, body, count = [], [], 0
    for path in sorted((ROOT / "lessons").glob("*.txt")):
        chapter, *lessons = re.split(r"^## ", path.read_text(encoding="utf-8"), flags=re.M)
        chapter = chapter.strip().removeprefix("# ")
        toc += ["", f"**{chapter}**", ""]
        body += [f"## {chapter}", ""]
        for lesson in lessons:
            head, code = lesson.split("\n---\n", 1)
            title, text = head.split("\n", 1)
            count += 1
            toc.append(f"- [{title}](#{slug(title)})")
            body += [f"### {title}", "", text.strip(), "", f"```{LANGUAGE}", code.strip(), "```", "",
                     "```text", run(title, code), "```", ""]
    intro = (ROOT / "intro.md").read_text(encoding="utf-8").replace("{count}", str(count))
    text = "\n".join([intro, *toc, "", *body, (ROOT / "outro.md").read_text(encoding="utf-8")])
    target = ROOT / "README.md"
    if "--check" not in sys.argv:
        target.write_text(text, encoding="utf-8")
    elif target.read_text(encoding="utf-8") != text:
        sys.exit("README.md is out of date. Run python3 build.py")
    print(f"{count} lessons OK")


if __name__ == "__main__":
    main()
