"""Render the flagship paper Markdown to a standalone HTML page.

Run: python scripts/build_paper.py
"""

from __future__ import annotations

from pathlib import Path

import mistune

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "paper" / "paper_imrad.md"
TARGET = ROOT / "paper" / "paper.html"

CSS = """
:root {
  --ink: #1b2430;
  --muted: #5b6570;
  --rule: #d6dbd0;
  --paper: #fbfbf8;
  --accent: #1f55d6;
}
* { box-sizing: border-box; }
body {
  margin: 0;
  background: var(--paper);
  color: var(--ink);
  font-family: Georgia, "Times New Roman", serif;
  font-size: 17px;
  line-height: 1.65;
}
main {
  max-width: 900px;
  margin: 0 auto;
  padding: 48px 28px 80px;
}
h1, h2, h3, h4 {
  font-family: "Segoe UI", Arial, sans-serif;
  line-height: 1.22;
  color: var(--ink);
  margin-top: 2.1em;
}
h1 { font-size: 2.1rem; margin-top: 0; }
h2 { font-size: 1.55rem; border-top: 1px solid var(--rule); padding-top: 1.2em; }
h3 { font-size: 1.18rem; }
p { margin: 0.8em 0; }
a { color: var(--accent); }
code {
  font-family: Consolas, "SFMono-Regular", monospace;
  font-size: 0.88em;
  background: #eef0ea;
  padding: 0.12em 0.28em;
  border-radius: 3px;
}
pre {
  background: #eef0ea;
  padding: 14px 16px;
  overflow-x: auto;
  border-left: 3px solid var(--accent);
}
pre code { background: none; padding: 0; }
table {
  border-collapse: collapse;
  width: 100%;
  margin: 1.1em 0;
  font-family: "Segoe UI", Arial, sans-serif;
  font-size: 0.9rem;
}
th, td {
  border-bottom: 1px solid var(--rule);
  padding: 7px 9px;
  text-align: left;
  vertical-align: top;
}
th { background: #eef0ea; font-weight: 600; }
img { max-width: 100%; height: auto; display: block; margin: 1.2em auto; }
blockquote {
  margin: 1.2em 0;
  padding: 0.7em 1em;
  border-left: 3px solid var(--accent);
  background: #eef0ea;
  color: var(--muted);
}
hr { border: 0; border-top: 1px solid var(--rule); margin: 2.4em 0; }
li { margin: 0.3em 0; }
@media print {
  body { background: white; font-size: 11pt; }
  main { max-width: none; padding: 0; }
  h2 { page-break-after: avoid; }
  table, img { page-break-inside: avoid; }
}
"""

HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Decision Reliability for Financial Machine Learning (Financial ML)</title>
<style>{css}</style>
</head>
<body>
<main>
{body}
</main>
</body>
</html>
"""


def main() -> None:
    text = SOURCE.read_text(encoding="utf-8")
    body = mistune.html(text)
    TARGET.write_text(HTML.format(css=CSS, body=body), encoding="utf-8")
    print(f"[paper] wrote {TARGET}")


if __name__ == "__main__":
    main()
