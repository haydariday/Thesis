"""Build final-conference.docx from final-conference.tex on the IEEE A4 template.

Usage (from any directory):
    python3 docs/conference/final-conference/build_docx_final.py            # live Zotero citations (Zotero + Better BibTeX running)
    python3 docs/conference/final-conference/build_docx_final.py --plain    # static IEEE citations, no Zotero needed

The LaTeX source stays the single source of truth; this script only converts it for
word-processor editing. The Word file is a one-column manuscript (the PDF keeps the
IEEE two-column layout): a single section, so a full-width figure never forces a
section break or leaves a half-empty column. Tables use the template's caption and
cell styles, which number them TABLE I-III; figures are inline and numbered Fig. 1-2
by the template's caption style. Inline math becomes Unicode text, because the docx
math objects of pandoc do not render in OnlyOffice.

With the live mode, every \\cite becomes a Zotero field. After building, open the file in
OnlyOffice > Plugins > Zotero, choose IEEE and Refresh. Then put the cursor in the empty
paragraph under "References" and insert the bibliography (the docx writer has no
bibliography field). With --plain the citations are already formatted as IEEE text, but
Zotero cannot refresh them.

Figures are PDFs in the LaTeX build, which docx cannot embed, so the PNG renders next to
them are used instead.
"""
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
CONF = HERE.parent
sys.path.insert(0, str(CONF))
# Reuse the template plumbing of the chapter-based docx build.
from build_docx_paper import (  # noqa: E402
    BODY_SECT, FOOTNOTE_STYLES, TEXT_EMU, para, roman, run,
)

# One continuous column: the title, abstract and body share one section, so there are no
# section breaks for a full-width figure to fall through.
SINGLE_SECT = BODY_SECT.replace('<w:cols w:num="2" w:space="18pt"/>', '<w:cols w:space="36pt"/>')

TEMPLATE = CONF / "template/conference-template-a4.docx"
LUA = CONF / "sub/chapter 1/zotero.lua"
BIB = CONF / "references.bib"
CSL = HERE / "ieee.csl"
TEX = HERE / "final-conference.tex"
OUT = HERE / "final-conference.docx"

# The LaTeX build includes PDFs; docx needs raster images.
FIGURE_PNGS = {
    "figures/fig-architecture.pdf": "figures/fig-architecture-tikz.png",
    "figures/fig-pipeline.pdf": "figures/fig-pipeline-tikz.png",
}

# IEEE table rules: top and bottom, and a thin rule under the header row.
TABLE_BORDERS = ('<w:jc w:val="center"/>'
                 '<w:tblBorders><w:top w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
                 '<w:bottom w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
                 '<w:insideH w:val="single" w:sz="2" w:space="0" w:color="000000"/></w:tblBorders>')
TABLE_MARGINS = '<w:tblCellMar><w:left w:w="57" w:type="dxa"/><w:right w:w="57" w:type="dxa"/></w:tblCellMar>'
# Width of one body column: (595.30 - 2 x 45.35 - 18) / 2 pt, in twips.
COLUMN_TWIPS = 4860


def read_tex():
    return TEX.read_text(encoding="utf-8")


def clean_latex(text):
    """Plain text for the front matter: the abstract and keywords hold little markup."""
    text = text.replace(r"$\rho$", "ρ").replace(r"\rho", "ρ")
    text = text.replace(r"\%", "%").replace(r"\&", "&").replace("~", " ")
    text = text.replace("---", "—").replace("--", "–")
    text = re.sub(r"\\[a-zA-Z]+\{([^{}]*)\}", r"\1", text)
    return " ".join(text.split())


def front_matter(tex):
    title = re.search(r"\\title\{(.*?)\}\s*\n\s*\n\\author", tex, re.S).group(1)
    title = " ".join(title.split())
    name = re.search(r"\\IEEEauthorblockN\{([^}]*)\}", tex).group(1).strip()
    aff = re.search(r"\\IEEEauthorblockA\{(.*?)\}", tex, re.S).group(1)
    lines = [name] + [ln.strip().rstrip(",") for ln in aff.replace("\\\\", "\n").splitlines() if ln.strip()]
    abstract = clean_latex(re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", tex, re.S).group(1))
    keywords = clean_latex(re.search(r"\\begin\{IEEEkeywords\}(.*?)\\end\{IEEEkeywords\}", tex, re.S).group(1))
    return title, lines, abstract, keywords


MATH_SYMBOLS = {r"\rho": "ρ", r"\kappa": "κ", r"\times": "×", r"\pm": "±", r"\le": "≤", r"\ge": "≥"}


def inline_math(m):
    """Inline math as Unicode text: the docx OMML objects do not render in OnlyOffice."""
    text = m.group(1)
    for command, symbol in MATH_SYMBOLS.items():
        text = text.replace(command, symbol)
    text = text.replace(r"\,", " ").replace(r"\;", " ").replace(r"\!", "")
    text = text.replace("-", "−")   # a math hyphen is a minus sign
    return " ".join(text.split())


def body_tex(tex):
    """The section body, with refs resolved, multicolumn headers flattened and images rasterised."""
    body = tex[tex.index(r"\section{Introduction}"): tex.index(r"\bibliographystyle")]
    body = re.sub(r"\$([^$]+)\$", inline_math, body)
    labels = {"fig": {}, "tab": {}}
    for m in re.finditer(r"\\label\{(fig|tab):([^}]+)\}", body):
        kind, key = m.groups()
        labels[kind].setdefault(key, len(labels[kind]) + 1)

    def ref(m):
        label = m.group(1)
        kind, _, key = label.partition(":")
        if kind in labels and key in labels[kind]:
            return str(labels[kind][key]) if kind == "fig" else roman(labels[kind][key])
        return m.group(0)

    body = re.sub(r"\\ref\{([^}]+)\}", ref, body)
    # pandoc's LaTeX reader drops the contents of a one-cell \multicolumn.
    body = re.sub(r"\\multicolumn\{1\}\{[^}]*\}\{([^{}]*)\}", r"\1", body)
    for pdf, png in FIGURE_PNGS.items():
        body = body.replace("{" + pdf + "}", "{" + png + "}")
    return re.sub(r"^\s*\\footnotesize\s*$", "", body, flags=re.M)


def style_tables(doc):
    """Template caption and cell styles, IEEE rules and left-aligned cells for every table."""
    def one(m):
        tbl = m.group(0).replace('<w:tblStyle w:val="Table" />', "")
        caption = re.search(r"<w:tblCaption [^>]*/>", tbl)
        tbl_pr = (f'<w:tblPr><w:tblW w:type="dxa" w:w="{COLUMN_TWIPS}"/>' + TABLE_BORDERS +
                  '<w:tblLayout w:type="autofit"/>' + TABLE_MARGINS +
                  '<w:tblLook w:val="0020"/>' + (caption.group(0) if caption else "") + "</w:tblPr>")
        tbl = re.sub(r"<w:tblPr>.*?</w:tblPr>", tbl_pr, tbl, count=1, flags=re.S)
        # A percentage width means the page in OnlyOffice, which pushes the table over
        # both columns; fixed grid widths keep it inside its column.
        widths = [int(w) for w in re.findall(r'<w:gridCol w:w="(\d+)"', tbl)]
        if widths:
            scaled = [max(400, round(w * COLUMN_TWIPS / sum(widths))) for w in widths]
            scaled[-1] += COLUMN_TWIPS - sum(scaled)
            grid = iter(scaled)
            tbl = re.sub(r'<w:gridCol w:w="\d+" ?/>',
                         lambda _: f'<w:gridCol w:w="{next(grid)}" />', tbl)
        for row in re.findall(r"<w:tr>.*?</w:tr>", tbl, flags=re.S):
            style = "tablecolhead" if "<w:tblHeader" in row else "tablecopy"
            new = re.sub(r'<w:pStyle w:val="Compact" ?/>',
                         f'<w:pStyle w:val="{style}"/><w:jc w:val="start"/>', row)
            tbl = tbl.replace(row, new, 1)
        return tbl
    doc = re.sub(r"<w:tbl>.*?</w:tbl>", one, doc, flags=re.S)
    doc = re.sub(r'<w:pStyle w:val="TableCaption" ?/>', '<w:pStyle w:val="tablehead"/><w:keepNext/>', doc)
    doc = re.sub(r'<w:pStyle w:val="ImageCaption" ?/>', '<w:pStyle w:val="figurecaption"/>', doc)
    # The template's Normal is centered, which suits the paragraph that holds a figure.
    return re.sub(r'<w:pStyle w:val="CaptionedFigure" ?/>', '<w:pStyle w:val="Normal"/>', doc)


def inline_figures(doc):
    """Scale every figure to the text width and keep it with its caption."""
    def scale(drawing):
        ext = re.search(r'<wp:extent cx="(\d+)" cy="(\d+)"', drawing)
        cx, cy = int(ext.group(1)), int(ext.group(2))
        new_cy = round(cy * TEXT_EMU / cx)
        return re.sub(rf'cx="{cx}"(\s*)cy="{cy}"', rf'cx="{TEXT_EMU}"\1cy="{new_cy}"', drawing)

    doc = re.sub(r"<w:drawing>.*?</w:drawing>", lambda d: scale(d.group(0)), doc, flags=re.S)

    def keep(m):
        paragraph = m.group(0)
        if "<w:drawing>" not in paragraph:
            return paragraph
        return re.sub(r'(<w:pStyle w:val="Normal"\s*/>)',
                      r"\1<w:keepNext/>", paragraph, count=1)

    return re.sub(r"<w:p>.*?</w:p>", keep, doc, flags=re.S)


def zotero_running():
    import urllib.request
    try:
        with urllib.request.urlopen("http://127.0.0.1:23119/better-bibtex/cayw?probe=true", timeout=3) as r:
            return r.read().decode().strip() == "ready"
    except OSError:
        return False


def bib_entries(path):
    """The raw text of each BibTeX entry, keyed by citation key."""
    text = path.read_text(encoding="utf-8")
    out = {}
    for m in re.finditer(r"@\w+\{([^,]+),", text):
        depth = 0
        for i in range(m.start(), len(text)):
            if text[i] == "{":
                depth += 1
            elif text[i] == "}":
                depth -= 1
                if depth == 0:
                    out[m.group(1).strip()] = text[m.start():i + 1]
                    break
    return out


def report_missing(output):
    """Zotero prints '@key: not found'; collect those entries for a quick import."""
    missing = sorted(set(re.findall(r"@(\w+): not found", output)))
    path = HERE / "missing-refs.bib"
    if not missing:
        path.unlink(missing_ok=True)
        return
    entries = bib_entries(BIB)
    path.write_text("\n\n".join(entries[k] for k in missing if k in entries) + "\n", encoding="utf-8")
    print(f"{len(missing)} citation(s) are not in Zotero: {', '.join(missing)}")
    print(f"wrote {path.name}: import it in Zotero (File > Import), then rebuild for live fields.")


def main():
    plain = "--plain" in sys.argv
    if not plain and not zotero_running():
        sys.exit("Zotero with Better BibTeX is not reachable on 127.0.0.1:23119. "
                 "Start Zotero (with all references imported), or use --plain for static IEEE citations.")

    tex = read_tex()
    title, author_lines, abstract, keywords = front_matter(tex)
    body = body_tex(tex)

    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        body_docx = tmp / "body.docx"
        cmd = ["pandoc", "-f", "latex", "-t", "docx", "-o", str(body_docx),
               f"--reference-doc={TEMPLATE}", f"--resource-path={HERE}"]
        if plain:
            # BibTeX rejects the leading % comment line of references.bib, so feed a copy.
            bib = tmp / "references.bib"
            bib.write_text("\n".join(ln for ln in BIB.read_text(encoding="utf-8").splitlines()
                                      if not ln.startswith("%")), encoding="utf-8")
            cmd += ["--citeproc", f"--csl={CSL}", f"--bibliography={bib}",
                    "-M", "reference-section-title=References"]
        else:
            cmd += [f"--lua-filter={LUA}", "-M", "zotero_csl-style=ieee"]
        proc = subprocess.run(cmd, input=body, text=True, check=True, capture_output=True)
        log = proc.stdout + proc.stderr
        if log.strip():
            print(log.strip())

        with zipfile.ZipFile(body_docx) as z:
            files = {n: z.read(n) for n in z.namelist()}
        doc = files["word/document.xml"].decode("utf-8")

        doc = inline_figures(style_tables(doc))
        # Pandoc's own paragraph styles -> template styles.
        # The template's Normal is centered, so styles it lacks must not fall back to Normal.
        doc = re.sub(r'<w:pStyle w:val="(FirstParagraph|Compact)" ?/>', '<w:pStyle w:val="BodyText"/>', doc)
        # Pandoc's bookmarks around headings are not needed in the paper.
        doc = re.sub(r'<w:bookmark(Start|End) [^>]*/>', "", doc)
        if plain:
            # citeproc's "References" heading must not be numbered, and its entries use the
            # template's references style rather than a style the template lacks.
            doc = re.sub(r'(<w:pStyle w:val=")Heading1(" ?/></w:pPr>(?:(?!</w:p>).)*?References)',
                         r"\1Heading5\2", doc, flags=re.S)
            doc = re.sub(r'<w:pStyle w:val="Bibliography" ?/>', '<w:pStyle w:val="references"/>', doc)
            # The template's references style numbers entries itself; citeproc already
            # writes "[n]", so cancel the style's numbering on those paragraphs.
            doc = re.sub(r'(<w:pStyle w:val="references" ?/>)',
                         r'\1<w:numPr><w:ilvl w:val="0"/><w:numId w:val="0"/></w:numPr>', doc)
            # citeproc links each entry back to a bookmark that the paper does not keep.
            doc = re.sub(r"</?w:hyperlink[^>]*>", "", doc)

        start = doc.index("<w:body>") + len("<w:body>")
        sect = re.compile(r"<w:sectPr.*?</w:sectPr>\s*</w:body>", re.S).search(doc, doc.rindex("<w:sectPr"))

        title_p = para("papertitle", run(title))
        author_runs = "<w:r><w:br/></w:r>".join(
            run(line, "" if i == 0 else "<w:i/>") for i, line in enumerate(author_lines))
        author_p = para("Author", author_runs)
        front = (title_p + author_p
                 + para("Abstract", run("Abstract", "<w:i/><w:iCs/>") + run("—" + abstract))
                 + para("Keywords", run("Keywords—" + keywords)))

        if plain:
            # citeproc put the bibliography at the end of the body; keep that, only the
            # front matter changes. The template section break still needs adding.
            references = ""
        else:
            references = para("Heading5", run("References")) + para("BodyText", "")

        doc = (doc[:start] + front + doc[start:sect.start()]
               + references + SINGLE_SECT + "</w:body>" + doc[sect.end():])
        files["word/document.xml"] = doc.encode("utf-8")

        # The template has no footnote styles, so pandoc's would fall back to the centered Normal style.
        styles = files["word/styles.xml"].decode("utf-8")
        if 'w:styleId="FootnoteText"' not in styles:
            styles = styles.replace("</w:styles>", FOOTNOTE_STYLES + "</w:styles>")
            files["word/styles.xml"] = styles.encode("utf-8")

        with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
            for name, data in files.items():
                z.writestr(name, data)

    if not plain:
        report_missing(log)
    fields = doc.count("ZOTERO_ITEM")
    print(f"wrote {OUT.relative_to(CONF.parent.parent)}"
          + ("" if plain else f" with {fields} Zotero citation field(s)"))


if __name__ == "__main__":
    main()
