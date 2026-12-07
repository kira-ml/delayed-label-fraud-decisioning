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
@page { size: A4; margin: 18mm 16mm 20mm; }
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
  background: #ffffff;
  color: var(--ink);
  font-family: "Times New Roman", Times, serif;
  font-size: 17px;
  line-height: 1.62;
}
main {
  max-width: 860px;
  margin: 0 auto;
  padding: 52px 30px 84px;
}
h1, h2, h3, h4 {
  font-family: "Times New Roman", Times, serif;
  line-height: 1.22;
  color: var(--ink);
  margin-top: 2.1em;
}
h1 { font-size: 2.05rem; margin-top: 0; }
h2 { font-size: 1.5rem; border-top: 1px solid var(--rule); padding-top: 1.1em; }
h3 { font-size: 1.16rem; font-style: italic; }
p { margin: 0.8em 0; text-align: justify; }
a { color: var(--accent); }
code {
  font-family: Consolas, "SFMono-Regular", monospace;
  font-size: 0.86em;
  background: #f2f2ef;
  padding: 0.12em 0.28em;
  border-radius: 3px;
}
pre {
  background: #f5f5f2;
  padding: 14px 16px;
  overflow-x: auto;
  border-left: 3px solid var(--accent);
}
pre code { background: none; padding: 0; }
table {
  border-collapse: collapse;
  width: 100%;
  margin: 1.1em 0;
  font-family: "Times New Roman", Times, serif;
  font-size: 0.92rem;
}
th, td {
  border: none;
  border-bottom: 1px solid #d9d9d4;
  padding: 6px 8px;
  text-align: left;
  vertical-align: top;
}
thead th {
  border-top: 2px solid #333;
  border-bottom: 1px solid #333;
  background: none;
  font-weight: bold;
}
tbody tr:last-child td { border-bottom: 2px solid #333; }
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
<title>Auditing Cost-Sensitive Account-Opening Fraud Decisions under Operational Stress</title>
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
