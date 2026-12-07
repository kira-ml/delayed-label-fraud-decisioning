"""Build the flagship paper as a typeset Typst PDF.

The Markdown paper remains the source of record. This script converts its
restricted Markdown subset to Typst, applies the IEEE two-column conference
template, writes ``paper/paper.typ``, and compiles ``paper/paper.pdf``.

Run: python scripts/build_paper_typst.py
"""

from __future__ import annotations

import re
from pathlib import Path

import typst

ROOT = Path(__file__).resolve().parents[1]
PAPER_DIR = ROOT / "paper"
MD = PAPER_DIR / "paper_imrad.md"
TYP = PAPER_DIR / "paper.typ"
PDF = PAPER_DIR / "paper.pdf"

# Tables that do not carry an explicit caption in the Markdown source.
TABLE_CAPTIONS = {
    ("Layer", "Question", "Typical failure"): "Three layers of decision reliability.",
    ("Split", "Months", "Rows", "Fraud rate", "Purpose"): (
        "Chronological splits for the one-month delay regime."
    ),
    ("Parameter", "Value"): "Frozen cost matrix.",
    ("Step", "Cost per application", "Reduction vs previous step"): (
        "Sequential cost decomposition of the fair-baseline correction."
    ),
    ("Parameter", "Values"): "G3 joint cost grid.",
    ("Strategy", "Cost per application"): "Unconstrained cost per application.",
    (
        "K",
        "K frac",
        "Policy",
        "A: capacity-aware",
        "A advantage",
        "A 95% CI",
        "B: frozen V2.1",
        "B advantage",
    ): "G1a capacity curve (1-month delay, frozen V1 test window).",
    (
        "K",
        "K frac",
        "Policy",
        "A: capacity-aware",
        "A advantage",
        "A 95% CI",
        "B: H2 fair",
        "B advantage",
    ): "G1b two-month delay curve (H2 split).",
    ("L (rows)", "95% block CI", "Width", "Design effect", "Permutation p"): (
        "G2 block-length sensitivity (G1a, 2% capacity)."
    ),
    ("Summary", "Part A (fixed)", "Part B (re-optimized)"): (
        "G3 cost-misspecification summary."
    ),
    (
        "Scenario",
        "Observed share",
        "Naive",
        "Naive bias",
        "IPW",
        "IPW bias",
        "AIPW",
        "AIPW bias",
    ): "G4 selective-label scoping against the 16.55% full-label truth.",
    ("Claim", "Result", "Status"): "What survives the audit.",
    ("Claim", "Label", "Evidence", "What would change it"): (
        "Claim ledger with evidence labels and reversal conditions."
    ),
    ("Gate", "Check", "G1a evidence", "G1b evidence"): (
        "R1–R7 checklist for the G1 evidence."
    ),
}

# Tables that are too wide for a 3.5-inch IEEE column. Wide tables and figures
# float across both columns, as IEEEtran does with ``table*`` and ``figure*``.
FULL_WIDTH_TABLE_HEADERS = {
    ("Layer", "Question", "Typical failure"),
    ("Split", "Months", "Rows", "Fraud rate", "Purpose"),
    ("Claim", "Result", "Status"),
    ("Claim", "Label", "Evidence", "What would change it"),
    ("Gate", "Check", "G1a evidence", "G1b evidence"),
    ("Defect", "Original claim", "Corrected statement"),
    ("Gate", "Check", "Verdict", "Evidence"),
}

# Both paper figures are wide multi-panel plots; at column width their labels
# fall below 6pt, so they span the full text width instead.
FULL_WIDTH_FIGURES = {
    "figures/fig_capacity_delay_advantages.png",
    "figures/fig_cost_frontier.png",
    "figures/fig_tail_decomposition.png",
}

_ROMAN = (
    (1000, "M"),
    (900, "CM"),
    (500, "D"),
    (400, "CD"),
    (100, "C"),
    (90, "XC"),
    (50, "L"),
    (40, "XL"),
    (10, "X"),
    (9, "IX"),
    (5, "V"),
    (4, "IV"),
    (1, "I"),
)


def to_roman(number: int) -> str:
    """Return an upper-case Roman numeral, as IEEE uses for tables and sections."""
    if number <= 0:
        return str(number)
    out = []
    for value, glyph in _ROMAN:
        while number >= value:
            out.append(glyph)
            number -= value
    return "".join(out)


def is_full_width_table(header: list[str]) -> bool:
    """A table spans both columns when it is wide or text-heavy."""
    return len(header) >= 5 or tuple(header) in FULL_WIDTH_TABLE_HEADERS


def escape_text(text: str) -> str:
    """Escape characters that Typst markup would otherwise interpret."""
    out = []
    for ch in text:
        if ch in "\\#$@<>~_*":
            out.append("\\" + ch)
        else:
            out.append(ch)
    return "".join(out)


def escape_string(text: str) -> str:
    return text.replace("\\", "\\\\").replace('"', '\\"')


def inline(text: str) -> str:
    """Convert the paper's inline Markdown to Typst markup."""
    out: list[str] = []
    i = 0
    while i < len(text):
        ch = text[i]
        if ch == "`":
            j = text.find("`", i + 1)
            if j != -1:
                out.append(f'#raw("{escape_string(text[i + 1 : j])}")')
                i = j + 1
                continue
        if text.startswith("**", i):
            j = text.find("**", i + 2)
            if j != -1:
                out.append("*" + inline(text[i + 2 : j]) + "*")
                i = j + 2
                continue
        if ch == "*":
            j = text.find("*", i + 1)
            if j != -1:
                out.append("_" + inline(text[i + 1 : j]) + "_")
                i = j + 1
                continue
        if ch == "[":
            match = re.match(r"\[([^\]]+)\]\(([^)]+)\)", text[i:])
            if match:
                label = inline(match.group(1))
                url = escape_string(match.group(2))
                out.append(f'#link("{url}")[{label}]')
                i += match.end()
                continue
        out.append(escape_text(ch))
        i += 1
    return "".join(out)


def join_paragraph(lines: list[str]) -> str:
    return " ".join(line.strip() for line in lines if line.strip())


def split_table_row(line: str) -> list[str]:
    line = line.strip()
    line = line.removeprefix("|")
    line = line.removesuffix("|")
    return [cell.strip() for cell in line.split("|")]


def table_alignment(separator: list[str]) -> tuple[str, ...]:
    alignments = []
    for cell in separator:
        cell = cell.strip()
        if cell.startswith(":") and cell.endswith(":"):
            alignments.append("center")
        elif cell.endswith(":"):
            alignments.append("right")
        else:
            alignments.append("left")
    return tuple(alignments)


def column_widths(header: list[str], rows: list[list[str]]) -> tuple[str, ...]:
    custom = {
        ("Parameter", "Value"): ("2.4fr", "1fr"),
        ("Parameter", "Values"): ("1fr", "1.7fr"),
        ("Strategy", "Cost per application"): ("2.8fr", "1fr"),
        ("Summary", "Part A (fixed)", "Part B (re-optimized)"): (
            "2.3fr",
            "1fr",
            "1.1fr",
        ),
        (
            "K",
            "K frac",
            "Policy",
            "A: capacity-aware",
            "A advantage",
            "A 95% CI",
            "B: frozen V2.1",
            "B advantage",
        ): (
            "0.55fr",
            "0.55fr",
            "0.8fr",
            "1.2fr",
            "1.0fr",
            "1.15fr",
            "1.15fr",
            "1.2fr",
        ),
        (
            "K",
            "K frac",
            "Policy",
            "A: capacity-aware",
            "A advantage",
            "A 95% CI",
            "B: H2 fair",
            "B advantage",
        ): (
            "0.55fr",
            "0.55fr",
            "0.8fr",
            "1.2fr",
            "1.0fr",
            "1.15fr",
            "1.15fr",
            "1.2fr",
        ),
        ("Defect", "Original claim", "Corrected statement"): (
            "0.13fr",
            "0.36fr",
            "0.51fr",
        ),
        ("Gate", "Check", "Verdict", "Evidence"): (
            "0.10fr",
            "0.28fr",
            "0.15fr",
            "0.47fr",
        ),
    }
    if tuple(header) in custom:
        return custom[tuple(header)]
    weights = []
    for index in range(len(header)):
        values = [header[index]] + [row[index] for row in rows if index < len(row)]
        lengths = [len(value) for value in values]
        average = sum(lengths) / max(1, len(lengths))
        longest = max(lengths)
        weights.append(max(7.0, min(46.0, 0.55 * average + 0.45 * longest)))
    total = sum(weights)
    return tuple(f"{weight / total:.3f}fr" for weight in weights)


def render_table(
    header: list[str],
    separator: list[str],
    rows: list[list[str]],
    caption: str | None,
    bottom: bool = False,
) -> str:
    alignments = table_alignment(separator)
    widths = column_widths(header, rows)
    caption_text = caption or TABLE_CAPTIONS.get(tuple(header), "")
    caption_text = re.sub(r"^Table\s+\d+\.\s*", "", caption_text)
    header_cells = ", ".join(f"[*{inline(cell)}*]" for cell in header)
    body_rows = []
    for row in rows:
        padded = row + [""] * (len(header) - len(row))
        body_rows.append(
            ", ".join(f"[{inline(cell)}]" for cell in padded[: len(header)])
        )
    body = ",\n      ".join(body_rows)
    align = ", ".join(alignments)
    columns = ", ".join(widths)
    full_width = is_full_width_table(header)
    if full_width:
        anchor = "bottom" if bottom else "top"
        placement = f'  placement: {anchor},\n  scope: "parent",\n'
    else:
        placement = "  placement: auto,\n"
    return f"""#figure(
  kind: table,
  supplement: [Table],
  caption: [{inline(caption_text)}],
{placement}  [
    #set text(size: 8pt, hyphenate: false)
    #set par(justify: false, leading: 0.5em, first-line-indent: 0pt)
    #table(
      columns: ({columns}),
      align: ({align}),
      stroke: none,
      inset: (x: 4pt, y: 2.4pt),
      table.hline(stroke: 0.8pt + luma(40)),
      table.header({header_cells}),
      table.hline(stroke: 0.4pt + luma(110)),
      {body},
      table.hline(stroke: 0.8pt + luma(40)),
    )
  ],
)"""


def render_figure(path: str, caption: str) -> str:
    caption = re.sub(r"^(Fig\.|Figure)\s+\d+\.\s*", "", caption)
    full_width = path in FULL_WIDTH_FIGURES
    placement = (
        '  placement: top,\n  scope: "parent",\n'
        if full_width
        else "  placement: auto,\n"
    )
    return f"""#figure(
  image("{escape_string(path)}", width: 100%),
  supplement: [Figure],
  caption: [{inline(caption)}],
{placement})"""


DECISION_EQUATION = r"""#block(breakable: false)[
  #set math.equation(numbering: n => [(#n)])
  $
    E[C(A) | p, m] &= p m lambda, \
    E[C(R) | p, m] &= c_R + p rho, \
    E[C(B) | p, m] &= (1 - p) c_F, \
    a^*(p, m) &= op("arg min")_(a in {A, R, B}) E[C(a) | p, m],
  $
]"""

THRESHOLD_EQUATION = r"""#block(breakable: false)[
  #set math.equation(numbering: n => [(#n)])
  $
    a^*(p) = cases(
      A & "if" p < t_"lo",
      R & "if" t_"lo" <= p < t_"hi",
      B & "if" p >= t_"hi",
    )
  $
]"""


def render_code(code: str) -> str:
    if code.startswith("E[cost(approve)]"):
        return DECISION_EQUATION
    if code.startswith("approve if"):
        return THRESHOLD_EQUATION
    # Shell listings must wrap inside a 3.5-inch column. Render each line as a
    # hanging-indent paragraph in monospace rather than an unbreakable raw block.
    listing = []
    for line in code.splitlines():
        if not line.strip():
            listing.append("#v(0.35em)")
        else:
            escaped = "".join("\\" + ch if ch in "\\#$@<>~_*`" else ch for ch in line)
            listing.append(f"#par[{escaped}]")
    body = "\n  ".join(listing)
    return f"""#block(
  width: 100%,
  stroke: (left: 1pt + luma(160)),
  inset: (left: 7pt, right: 3pt, top: 3pt, bottom: 3pt),
)[
  #set text(font: ("DejaVu Sans Mono", "Consolas"), size: 7.4pt)
  #set par(
    justify: false,
    leading: 0.5em,
    first-line-indent: 0pt,
    spacing: 0.1em,
    hanging-indent: 0.9em,
  )
  {body}
]"""


def parse_references(lines: list[str]) -> list[str]:
    references = []
    current: list[str] = []
    for line in lines:
        if re.match(r"^\[\d+\]\s", line.strip()):
            if current:
                references.append(join_paragraph(current))
            current = [line.strip()]
        elif line.strip() and line.strip() != "---":
            current.append(line.strip())
    if current:
        references.append(join_paragraph(current))
    return references


def convert_body(lines: list[str]) -> str:
    output: list[str] = []
    i = 0
    n = len(lines)
    pending_table_caption: str | None = None
    in_appendix = False

    while i < n:
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        if stripped == "---":
            i += 1
            continue

        heading = re.match(r"^(##|###)\s+(.*)$", line)
        if heading:
            level = 1 if heading.group(1) == "##" else 2
            text = heading.group(2).strip()
            if level == 1:
                if text.startswith("Appendix"):
                    in_appendix = True
                    # The reproducibility appendix follows a full-width table;
                    # start it on a fresh page so the table stays with its own
                    # appendix rather than floating past the next heading.
                    if text.startswith("Appendix B"):
                        output.append("#pagebreak(weak: true)")
                    if text.startswith("Appendix C"):
                        output.append("#colbreak()")
                numbered = re.match(r"^(\d+)\.\s+(.*)$", text)
                if numbered:
                    text = f"{to_roman(int(numbered.group(1)))}. {numbered.group(2)}"
                output.append(f"= {inline(text)}")
            else:
                output.append(f"== {inline(text)}")
            i += 1
            if text == "References":
                i += 1
                ref_lines = []
                while i < n and not lines[i].startswith("## "):
                    ref_lines.append(lines[i])
                    i += 1
                references = parse_references(ref_lines)
                reference_blocks = []
                for reference in references:
                    reference_blocks.append(
                        "#block(above: 2pt)[\n"
                        "  #set text(size: 8pt)\n"
                        "  #set par(justify: false, leading: 0.55em, "
                        "first-line-indent: 0pt, hanging-indent: 1.1em)\n"
                        f"  #par[{inline(reference)}]\n"
                        "]"
                    )
                output.append("\n".join(reference_blocks))
            continue

        caption = re.match(r"^\*\*Table\s+\d+\.\s*(.*?)\*\*$", stripped)
        if caption:
            pending_table_caption = caption.group(1).strip()
            i += 1
            continue

        if stripped.startswith("|"):
            table_lines = []
            while i < n and lines[i].strip().startswith("|"):
                table_lines.append(lines[i])
                i += 1
            if len(table_lines) >= 3:
                header = split_table_row(table_lines[0])
                separator = split_table_row(table_lines[1])
                rows = [split_table_row(row) for row in table_lines[2:]]
                output.append(
                    render_table(
                        header,
                        separator,
                        rows,
                        pending_table_caption,
                        bottom=in_appendix,
                    )
                )
                pending_table_caption = None
            continue

        image = re.match(r"^!\[(.*?)\]\((.*?)\)$", stripped)
        if image:
            alt_text = image.group(1)
            path = image.group(2)
            caption_text = alt_text
            j = i + 1
            while j < n and not lines[j].strip():
                j += 1
            if j < n:
                candidate = lines[j].strip()
                if re.match(r"^\*Fig\.\s*\d+\.", candidate):
                    caption_lines = []
                    while j < n and lines[j].strip():
                        caption_lines.append(lines[j].strip())
                        j += 1
                    caption_text = join_paragraph(caption_lines).strip("*")
                    i = j
                else:
                    i += 1
            else:
                i += 1
            output.append(render_figure(path, caption_text))
            continue

        if stripped.startswith("```"):
            i += 1
            code_lines = []
            while i < n and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            i += 1
            output.append(render_code("\n".join(code_lines)))
            continue

        ordered = re.match(r"^\d+\.\s+(.*)$", line)
        bullet = re.match(r"^[-*]\s+(.*)$", line)
        if ordered or bullet:
            is_ordered = bool(ordered)
            items: list[str] = []
            while i < n:
                current = re.match(r"^\d+\.\s+(.*)$", lines[i])
                current_bullet = re.match(r"^[-*]\s+(.*)$", lines[i])
                if is_ordered and not current:
                    break
                if not is_ordered and not current_bullet:
                    break
                item = (current or current_bullet).group(1).strip()
                i += 1
                while i < n and lines[i].startswith("   ") and lines[i].strip():
                    item += " " + lines[i].strip()
                    i += 1
                items.append(item)
            marker = "+" if is_ordered else "-"
            output.append("\n".join(f"{marker} {inline(item)}" for item in items))
            continue

        paragraph_lines = []
        while i < n:
            candidate = lines[i]
            if not candidate.strip():
                break
            if candidate.strip() == "---":
                break
            if re.match(r"^(##|###)\s+", candidate):
                break
            if candidate.strip().startswith("|"):
                break
            if candidate.strip().startswith("!["):
                break
            if candidate.strip().startswith("```"):
                break
            if re.match(r"^\*\*Table\s+\d+\.", candidate.strip()):
                break
            if re.match(r"^[-*]\s+", candidate) or re.match(r"^\d+\.\s+", candidate):
                break
            paragraph_lines.append(candidate)
            i += 1
        if paragraph_lines:
            output.append(inline(join_paragraph(paragraph_lines)))

    return "\n\n".join(output)


def build_typst() -> str:
    text = MD.read_text(encoding="utf-8")
    lines = text.splitlines()

    title = lines[0].lstrip("# ").strip()
    index = 1
    front: list[str] = []
    while index < len(lines) and lines[index].strip() != "---":
        if lines[index].strip():
            front.append(lines[index].strip())
        index += 1

    name = front[0].strip("* ")
    affiliation = [line for line in front[1:] if not line.startswith("**")]
    affiliation = [
        line
        for line in affiliation
        if not line.startswith("Version") and not line.startswith("**")
    ]
    version_line = next((line for line in front if line.startswith("Version")), "")

    abstract_index = lines.index("## Abstract") + 1
    abstract_lines: list[str] = []
    while abstract_index < len(lines) and not lines[abstract_index].startswith(
        "**Keywords**"
    ):
        abstract_lines.append(lines[abstract_index])
        abstract_index += 1
    index_terms_lines = []
    while abstract_index < len(lines):
        line = lines[abstract_index]
        if not line.strip() or line.strip() == "---":
            break
        index_terms_lines.append(line.strip())
        abstract_index += 1
    index_terms = join_paragraph(index_terms_lines)
    index_terms = index_terms.replace("**Keywords**", "").strip()
    index_terms = index_terms.lstrip("—- ").strip()

    body_start = next(
        i for i in range(abstract_index, len(lines)) if lines[i].startswith("## 1.")
    )
    body = convert_body(lines[body_start:])
    # IEEE numbers tables with Roman numerals; the prose and captions must agree.
    body = re.sub(
        r"\bTable\s+(\d+)\b",
        lambda match: f"Table {to_roman(int(match.group(1)))}",
        body,
    )

    abstract_paragraphs = []
    current: list[str] = []
    for line in abstract_lines:
        if line.strip():
            current.append(line)
        elif current:
            abstract_paragraphs.append(join_paragraph(current))
            current = []
    if current:
        abstract_paragraphs.append(join_paragraph(current))
    abstract_parts = []
    for index, paragraph in enumerate(abstract_paragraphs):
        lead = '#text(style: "italic")[Abstract—] ' if index == 0 else ""
        abstract_parts.append(f"#par[{lead}{inline(paragraph)}]")
    abstract = "\n".join(abstract_parts)

    affiliation_text = " · ".join(affiliation)
    version_text = version_line.replace("Version ", "").replace("—", "·")

    return rf"""// Generated by scripts/build_paper_typst.py. Do not edit by hand.
#set document(
  title: "{escape_string(title)}",
  author: ("{escape_string(name)}",),
  keywords: ("{escape_string(index_terms)}",),
)

#set page(
  paper: "us-letter",
  margin: (x: 0.625in, top: 0.75in, bottom: 1in),
  columns: 2,
  numbering: none,
  footer: context align(center)[#text(size: 9pt)[#counter(page).display("1")]],
)
#set columns(gutter: 0.25in)

#set text(
  font: ("Times New Roman", "Liberation Serif"),
  size: 10pt,
  lang: "en",
  region: "us",
  hyphenate: true,
)
#set par(
  justify: true,
  leading: 0.65em,
  spacing: 0.4em,
  first-line-indent: (amount: 0.15in, all: false),
)
#set heading(numbering: none)
#set math.equation(numbering: n => [(#n)])
#show math.equation: set text(font: ("Cambria Math", "New Computer Modern Math"))

// IEEE conference headings: centered small caps with Roman numerals, then
// italic lettered subsections.
#show heading.where(level: 1): it => block(
  width: 100%,
  above: 12pt,
  below: 4pt,
  align(center)[
    #set text(size: 10pt, weight: "regular")
    #smallcaps[#it.body]
  ],
)
#show heading.where(level: 2): it => block(
  above: 9pt,
  below: 2pt,
  [#text(size: 10pt, style: "italic")[#it.body]],
)

// IEEE captions: "Fig. 1." at 8pt below figures; "TABLE I" over a small-caps
// title above tables.
#show figure.caption: it => block(above: 2pt, below: 2pt)[
  #set text(size: 8pt)
  #set par(justify: false, leading: 0.5em, first-line-indent: 0pt, spacing: 0.1em)
  #if it.kind == table [
    #align(center)[#smallcaps[Table #it.counter.display("I")]]
    #v(1pt)
    #align(center)[#smallcaps[#it.body]]
  ] else [
    #set par(justify: true)
    Fig. #it.counter.display("1"). #it.body
  ]
]
#show figure.where(kind: table): set figure.caption(position: top)
#show figure.where(kind: table): set block(breakable: true)

// Inline code and paths stay monospace inside the two narrow columns.
#show raw: set text(font: ("DejaVu Sans Mono", "Consolas"), size: 0.86em)

// Full-width title block above the two columns, as in IEEEtran's \maketitle.
#place(top + center, scope: "parent", float: true, clearance: 0pt)[
  #block(width: 100%)[
    #set par(justify: false, leading: 0.95em, spacing: 0pt, first-line-indent: 0pt)
    #align(center)[
      #set text(size: 24pt, hyphenate: false)
      {inline(title)}
    ]
    #v(11pt)
    #align(center)[#text(size: 11pt)[{inline(name)}]]
    #v(3pt)
    #align(center)[#text(size: 10pt, style: "italic")[{inline(affiliation_text)}]]
    #v(3pt)
    #align(center)[#text(size: 9pt)[Preprint · {inline(version_text)}]]
    #v(24pt)
  ]
]

#block[
  #set text(size: 9pt, weight: "bold")
  #set par(justify: true, first-line-indent: 0pt, leading: 0.55em, spacing: 0.2em)
  {abstract}
  #v(3pt)
  #par[#text(style: "italic")[Index Terms—] {inline(index_terms)}]
]

#v(5pt)
{body}
"""


def main() -> None:
    source = build_typst()
    TYP.write_text(source, encoding="utf-8")
    print(f"[paper] wrote {TYP}")
    typst.compile(
        str(TYP),
        output=str(PDF),
        root=str(PAPER_DIR),
        font_paths=[str(Path("C:/Windows/Fonts"))],
        pdf_standards=["a-2b"],
    )
    if not PDF.exists() or PDF.stat().st_size < 20_000:
        raise SystemExit("[paper] Typst PDF generation failed")
    print(f"[paper] wrote {PDF} ({PDF.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
