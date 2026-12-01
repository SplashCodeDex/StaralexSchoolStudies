# -*- coding: utf-8 -*-
"""Shared WAEC BECE Mock Examination .docx layout & typography helpers.

Centralises A4 page setup, **bold** inline run parsing, OOXML cell/section
primitives, Staralex letterhead covers, Paper 1 WAEC rubrics, two-column
objective layouts, and marking-scheme renderers used by the subject mock
builders under BECE_MOCK_PAPERS/data/sample_mock_paper/.
"""
from __future__ import annotations

import random
import re
from pathlib import Path
from typing import Iterable, Sequence

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.oxml import OxmlElement
from docx.oxml.ns import nsmap, qn
from docx.shared import Cm, Pt

M_NS = "http://schemas.openxmlformats.org/officeDocument/2006/math"
if "m" not in nsmap:
    nsmap["m"] = M_NS

BOLD_RE = re.compile(r"\*\*(.+?)\*\*")
MATH_TOKEN_RE = re.compile(r"\[\[(frac|sqrtfrac|pfrac|pow):([^\]]+)\]\]")
WML = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"

DEFAULT_CANDIDATE_LABELS = (
    "Full Name:",
    "Index Number:",
    "Signature:",
    "Date of Examination:",
)


def configure_a4_sections(doc: Document) -> None:
    """Apply standard WAEC A4 page dimensions and margins to all sections."""
    for section in doc.sections:
        section.page_width, section.page_height = Cm(21.0), Cm(29.7)
        section.top_margin, section.bottom_margin = Cm(1.8), Cm(1.8)
        section.left_margin, section.right_margin = Cm(2.0), Cm(2.0)


def new_waec_doc(font_name: str = "Times New Roman", font_size_pt: float = 11.5) -> Document:
    """Create a fresh A4 WAEC-formatted Document with base Normal style."""
    doc = Document()
    normal = doc.styles["Normal"]
    normal.font.name = font_name
    normal.font.size = Pt(font_size_pt)
    configure_a4_sections(doc)
    return doc


def _make_m_run(text: str, bold: bool = False, italic: bool = False) -> OxmlElement:
    """Create an Office Math <m:r> run with normal upright Times New Roman styling."""
    mr = OxmlElement("m:r")
    mrPr = OxmlElement("m:rPr")
    nor = OxmlElement("m:nor")
    mrPr.append(nor)
    mr.append(mrPr)

    wrPr = OxmlElement("w:rPr")
    rFonts = OxmlElement("w:rFonts")
    rFonts.set(qn("w:ascii"), "Times New Roman")
    rFonts.set(qn("w:hAnsi"), "Times New Roman")
    wrPr.append(rFonts)
    if bold:
        wrPr.append(OxmlElement("w:b"))
    if italic:
        wrPr.append(OxmlElement("w:i"))
    mr.append(wrPr)

    mt = OxmlElement("m:t")
    mt.set(qn("xml:space"), "preserve")
    mt.text = text
    mr.append(mt)
    return mr


def _make_m_frac(num_text: str, den_text: str, bold: bool = False, italic: bool = False) -> OxmlElement:
    """Create a vertical stacked Office Math fraction <m:f> element."""
    mf = OxmlElement("m:f")
    fPr = OxmlElement("m:fPr")
    ftype = OxmlElement("m:type")
    ftype.set(qn("m:val"), "bar")
    fPr.append(ftype)
    mf.append(fPr)

    mnum = OxmlElement("m:num")
    mnum.append(_make_m_run(num_text, bold=bold, italic=italic))
    mden = OxmlElement("m:den")
    mden.append(_make_m_run(den_text, bold=bold, italic=italic))
    mf.append(mnum)
    mf.append(mden)
    return mf


def _append_math_token(par, kind: str, payload: str, bold: bool = False, italic: bool = False) -> None:
    """Append an inline <m:oMath> vertical fraction / radical / powered fraction to paragraph."""
    parts = payload.split("|")
    omath = OxmlElement("m:oMath")
    if kind == "frac" and len(parts) == 2:
        omath.append(_make_m_frac(parts[0], parts[1], bold=bold, italic=italic))
    elif kind == "sqrtfrac" and len(parts) == 2:
        rad = OxmlElement("m:rad")
        radPr = OxmlElement("m:radPr")
        degHide = OxmlElement("m:degHide")
        degHide.set(qn("m:val"), "1")
        radPr.append(degHide)
        rad.append(radPr)
        rad.append(OxmlElement("m:deg"))
        me = OxmlElement("m:e")
        me.append(_make_m_frac(parts[0], parts[1], bold=bold, italic=italic))
        rad.append(me)
        omath.append(rad)
    elif kind == "pfrac" and len(parts) == 3:
        ssup = OxmlElement("m:sSup")
        me = OxmlElement("m:e")
        md = OxmlElement("m:d")
        d_e = OxmlElement("m:e")
        d_e.append(_make_m_frac(parts[0], parts[1], bold=bold, italic=italic))
        md.append(d_e)
        me.append(md)
        msup = OxmlElement("m:sup")
        exp_str = parts[2]
        if "/" in exp_str:
            sign = ""
            if exp_str.startswith(("−", "-")):
                sign = "−"
                exp_str = exp_str[1:]
            en, ed = exp_str.split("/", 1)
            if sign:
                msup.append(_make_m_run(sign, bold=bold, italic=italic))
            msup.append(_make_m_frac(en, ed, bold=bold, italic=italic))
        else:
            msup.append(_make_m_run(exp_str, bold=bold, italic=italic))
        ssup.append(me)
        ssup.append(msup)
        omath.append(ssup)
    elif kind == "pow" and len(parts) == 2:
        ssup = OxmlElement("m:sSup")
        me = OxmlElement("m:e")
        me.append(_make_m_run(parts[0], bold=bold, italic=italic))
        msup = OxmlElement("m:sup")
        exp_str = parts[1]
        if "/" in exp_str:
            sign = ""
            if exp_str.startswith(("−", "-")):
                sign = "−"
                exp_str = exp_str[1:]
            en, ed = exp_str.split("/", 1)
            if sign:
                msup.append(_make_m_run(sign, bold=bold, italic=italic))
            msup.append(_make_m_frac(en, ed, bold=bold, italic=italic))
        else:
            msup.append(_make_m_run(exp_str, bold=bold, italic=italic))
        ssup.append(me)
        ssup.append(msup)
        omath.append(ssup)
    par._p.append(omath)


def _add_segment_with_math(par, segment: str, bold: bool = False, italic: bool = False) -> None:
    """Render a text segment, converting any [[frac:num|den]] markers into vertical Office Math."""
    pos = 0
    for m in MATH_TOKEN_RE.finditer(segment):
        if m.start() > pos:
            r = par.add_run(segment[pos : m.start()])
            if bold:
                r.bold = True
            if italic:
                r.italic = True
        _append_math_token(par, m.group(1), m.group(2), bold=bold, italic=italic)
        pos = m.end()
    if pos < len(segment):
        r = par.add_run(segment[pos:])
        if bold:
            r.bold = True
        if italic:
            r.italic = True


def add_runs(par, text: str, italic: bool = False) -> None:
    """Render text with **bold** markers and vertical Office Math fraction tokens."""
    pos = 0
    for m in BOLD_RE.finditer(text):
        if m.start() > pos:
            _add_segment_with_math(par, text[pos : m.start()], bold=False, italic=italic)
        _add_segment_with_math(par, m.group(1), bold=True, italic=italic)
        pos = m.end()
    if pos < len(text):
        _add_segment_with_math(par, text[pos:], bold=False, italic=italic)


def line(
    doc: Document,
    text: str = "",
    bold: bool = False,
    italic: bool = False,
    align=None,
    indent: float | None = None,
    space_before: float = 0,
    space_after: float = 2,
    size: float | None = None,
):
    p = doc.add_paragraph()
    if align:
        p.alignment = align
    pf = p.paragraph_format
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(space_after)
    if indent is not None:
        pf.left_indent = Cm(indent)
    if text:
        if bold:
            _add_segment_with_math(p, text, bold=True, italic=italic)
        else:
            add_runs(p, text, italic=italic)
    if size:
        for run in p.runs:
            run.font.size = Pt(size)
    return p


def centered(
    doc: Document,
    text: str,
    bold: bool = True,
    italic: bool = False,
    space_before: float = 6,
    space_after: float = 6,
    size: float | None = None,
    shaded: bool = False,
):
    p = line(
        doc,
        text,
        bold=bold,
        italic=italic,
        align=WD_ALIGN_PARAGRAPH.CENTER,
        space_before=space_before,
        space_after=space_after,
        size=size,
    )
    if shaded:
        pPr = p._p.get_or_add_pPr()
        shd = OxmlElement("w:shd")
        shd.set(qn("w:val"), "clear")
        shd.set(qn("w:fill"), "D9D9D9")
        pPr.append(shd)
    return p


def shaded_heading(doc: Document, text: str, space_before: float = 6, space_after: float = 6):
    return centered(doc, text, size=13, shaded=True, space_before=space_before, space_after=space_after)


def dotted_line(doc: Document, indent: float = 1.4):
    """A printed dotted answer line, as on real WAEC essay pages."""
    return line(doc, "." * 124, space_before=4, space_after=0, indent=indent, size=10.5)


def dotted_rows(doc: Document, n: int, indent: float = 1.5) -> None:
    for _ in range(n):
        dotted_line(doc, indent=indent)


def right_marks(doc: Document, text: str):
    """Right-aligned bold '[n marks]' tag, like real WAEC essay pages."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(text)
    r.bold = True
    return p


def set_cols(section, num: int, space: str = "480") -> None:
    sectPr = section._sectPr
    cols = sectPr.find(qn("w:cols"))
    if cols is None:
        cols = OxmlElement("w:cols")
        sectPr.append(cols)
    cols.set(qn("w:num"), str(num))
    cols.set(qn("w:space"), space)


def nil_borders(cell) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    borders = OxmlElement("w:tcBorders")
    for edge in ("top", "left", "bottom", "right"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "nil")
        borders.append(el)
    tcPr.append(borders)


def box_borders(cell, size: str = "6") -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    borders = OxmlElement("w:tcBorders")
    for edge in ("top", "left", "bottom", "right"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), size)
        borders.append(el)
    tcPr.append(borders)


def shade_cell(cell, gray: str = "3F3F3F") -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:fill"), gray)
    tcPr.append(shd)


def page_number_header(section) -> None:
    """Centered real PAGE field in the page header (later sections inherit)."""
    p = section.header.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    b = OxmlElement("w:fldChar")
    b.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = " PAGE "
    e = OxmlElement("w:fldChar")
    e.set(qn("w:fldCharType"), "end")
    run._r.append(b)
    run._r.append(instr)
    run._r.append(e)


def footer_code(section, code: str = "26/1001026/2&1/stx/oct/bece") -> None:
    p = section.footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run(code)
    r.font.size = Pt(9)


def page_break(doc: Document) -> None:
    p = doc.add_paragraph()
    p.add_run().add_break(WD_BREAK.PAGE)


def picture(doc: Document, path: Path | str, width_cm: float, space_before: float = 4, space_after: float = 6):
    """Centered image in its own paragraph, sized for the current column."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf = p.paragraph_format
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(space_after)
    p.add_run().add_picture(str(path), width=Cm(width_cm))
    return p


def drawing_box(doc: Document, label: str, width_cm: float = 8.0, height_cm: float = 6.0) -> None:
    """Bordered empty drawing box with a label row, like real CAD papers."""
    t = doc.add_table(rows=1, cols=1)
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = t.rows[0].cells[0]
    cell.width = Cm(width_cm)
    trPr = t.rows[0]._tr.get_or_add_trPr()
    trHeight = OxmlElement("w:trHeight")
    trHeight.set(qn("w:val"), str(int(height_cm * 567)))
    trHeight.set(qn("w:hRule"), "atLeast")
    trPr.append(trHeight)
    lab = cell.paragraphs[0].add_run(label)
    lab.bold = True
    lab.font.size = Pt(10)


def _set_cell_margins(cell, top: int = 60, bottom: int = 60, left: int = 80, right: int = 80) -> None:
    """Set explicit cell padding in dxa (1 pt = 20 dxa) for exact rectangular alignment."""
    tcPr = cell._tc.get_or_add_tcPr()
    for old in tcPr.findall(qn("w:tcMar")):
        tcPr.remove(old)
    tcMar = OxmlElement("w:tcMar")
    for side, val in (("top", top), ("bottom", bottom), ("left", left), ("right", right)):
        node = OxmlElement(f"w:{side}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def _set_cell_valign(cell, val: str = "top") -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    for old in tcPr.findall(qn("w:vAlign")):
        tcPr.remove(old)
    v = OxmlElement("w:vAlign")
    v.set(qn("w:val"), val)
    tcPr.append(v)


def _set_run_font(run, font_name: str, size_pt: float, bold: bool = False) -> None:
    run.font.name = font_name
    run.font.size = Pt(size_pt)
    run.bold = bold
    rPr = run._r.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    rFonts.set(qn("w:ascii"), font_name)
    rFonts.set(qn("w:hAnsi"), font_name)
    rFonts.set(qn("w:cs"), font_name)


def add_staralex_letterhead(
    doc: Document,
    logo_path: Path | None,
    badge_text: str = "OCTOBER 2026  ·  MOCK",
    school_name: str = "STARALEX SCHOOL COMPLEX",
    motto: str = "MOTTO: Education is Power. Slogan: Happy Parents Our Pride.",
    contact: str = "For more info. About the school, please call: 026-2535-502/054-8028-300",
    candidate_labels: Sequence[str] | None = None,
    title_font: str = "Algeria",
    title_size_pt: float = 22.0,
    meta_size_pt: float = 8.5,
    logo_width_cm: float = 3.85,
) -> None:
    """Render the rectangular Staralex logo + letterhead (+ optional inline candidate fields)."""
    if logo_path and Path(logo_path).exists():
        head = doc.add_table(rows=1, cols=2)
        head.alignment = WD_TABLE_ALIGNMENT.CENTER
        head.autofit = False
        tblPr = head._tbl.tblPr
        tblLayout = OxmlElement("w:tblLayout")
        tblLayout.set(qn("w:type"), "fixed")
        tblPr.append(tblLayout)

        c_logo, c_school = head.rows[0].cells
        logo_col_cm, school_col_cm = 5.0, 12.0
        c_logo.width, c_school.width = Cm(logo_col_cm), Cm(school_col_cm)
        for cell, w_cm in ((c_logo, logo_col_cm), (c_school, school_col_cm)):
            tcPr = cell._tc.get_or_add_tcPr()
            for old in tcPr.findall(qn("w:tcW")):
                tcPr.remove(old)
            tcW = OxmlElement("w:tcW")
            tcW.set(qn("w:w"), str(int(round(w_cm * 566.929))))
            tcW.set(qn("w:type"), "dxa")
            tcPr.append(tcW)

        box_borders(c_logo)
        nil_borders(c_school)
        _set_cell_margins(c_logo, top=60, bottom=60, left=80, right=80)
        _set_cell_margins(c_school, top=40, bottom=60, left=220, right=0)
        _set_cell_valign(c_logo, "center")
        _set_cell_valign(c_school, "top")

        pl = c_logo.paragraphs[0]
        pl.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pl.paragraph_format.space_before = Pt(0)
        pl.paragraph_format.space_after = Pt(0)
        pl.paragraph_format.line_spacing = 1.0
        pl.add_run().add_picture(str(logo_path), width=Cm(logo_width_cm))

        pb = c_logo.add_paragraph()
        pb.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pb.paragraph_format.space_before = Pt(2)
        pb.paragraph_format.space_after = Pt(0)
        pb.paragraph_format.line_spacing = 1.0
        rb = pb.add_run(badge_text)
        _set_run_font(rb, "Times New Roman", 9.0, bold=True)

        # School title — Algeria font, zero before/after spacing
        t1 = c_school.paragraphs[0]
        t1.paragraph_format.space_before = Pt(0)
        t1.paragraph_format.space_after = Pt(0)
        t1.paragraph_format.line_spacing = 1.0
        r1 = t1.add_run(school_name)
        _set_run_font(r1, title_font, title_size_pt, bold=False)

        # Motto & Contact — smaller font, zero before/after spacing
        for text in (motto, contact):
            p_ = c_school.add_paragraph()
            p_.paragraph_format.space_before = Pt(0)
            p_.paragraph_format.space_after = Pt(0)
            p_.paragraph_format.line_spacing = 1.0
            rr = p_.add_run(text)
            _set_run_font(rr, "Times New Roman", meta_size_pt, bold=False)

        # Optional inline candidate particulars closing the gap level with the logo base
        if candidate_labels:
            right_tab_cm = school_col_cm - (220 / 566.929)
            n_labels = len(candidate_labels)
            for idx, label in enumerate(candidate_labels):
                pc = c_school.add_paragraph()
                pc.paragraph_format.space_before = Pt(11 if idx == 0 else 8.5)
                pc.paragraph_format.space_after = Pt(0 if idx == n_labels - 1 else 3)
                pc.paragraph_format.line_spacing = 1.0
                pc.paragraph_format.tab_stops.add_tab_stop(
                    Cm(right_tab_cm),
                    WD_TAB_ALIGNMENT.RIGHT,
                    WD_TAB_LEADER.DOTS,
                )
                rl = pc.add_run(f"{label} \t")
                _set_run_font(rl, "Times New Roman", 10.5, bold=False)
    else:
        centered(doc, school_name, size=title_size_pt)
        if candidate_labels:
            add_candidate_fields(doc, labels=candidate_labels)


def add_candidate_fields(
    doc: Document,
    labels: Sequence[str] = DEFAULT_CANDIDATE_LABELS,
    line_width: int = 84,
) -> None:
    line(doc, "", space_after=4)
    for label in labels:
        line(doc, label + "  " + "." * (line_width - len(label)), space_after=2)


def add_paper1_rubric(
    doc: Document,
    duration_label: str,
    sample_stem: str,
    sample_options: str,
    sample_explanation: str,
    sample_shading: str | None = None,
    marks_label: str = "40 MARKS",
    find_phrase: str = "Find out the **correct option**",
) -> None:
    """Render the authentic WAEC Paper 1 Objective Test header and rubric."""
    page_break(doc)
    centered(doc, "PAPER 1", space_after=0, size=13)
    centered(doc, f"OBJECTIVE TEST  ·  [{marks_label}]  ·  {duration_label}", space_after=10)
    line(doc, "**Answer all the questions.**", space_after=4)
    line(
        doc,
        f"Each question is followed by **four** options lettered **A to D**. {find_phrase} "
        "for **each** question and **shade in pencil** on your answer sheet the answer space "
        "which bears the same letter as the option you have chosen. Give only **one** answer to "
        "**each** question. An example is given below.",
        space_after=6,
    )
    line(doc, sample_stem, space_after=2)
    line(doc, sample_options, indent=1.0, space_after=2)
    line(doc, sample_explanation, space_after=2 if sample_shading else 6)
    if sample_shading:
        line(doc, sample_shading, indent=1.0, space_after=6)
    line(
        doc,
        "**Think carefully before you shade** the answer spaces. **Erase your first answer "
        "completely** and shade the appropriate space for the new answer. **Do all rough work in "
        "this paper.** **Now answer the following questions.**",
        space_after=12,
    )


def render_balanced_objectives(
    doc: Document,
    objectives: Sequence[tuple[str, Sequence[str]]],
    rng: random.Random,
    p1_key: list[tuple[int, str]],
) -> None:
    """Render 40 MCQs in 2 columns with a balanced 10×(A,B,C,D) shuffled key."""
    letters = "ABCD"
    letter_pool = list(letters) * (len(objectives) // 4)
    rng.shuffle(letter_pool)
    sec_body = doc.add_section(WD_SECTION.CONTINUOUS)
    set_cols(sec_body, 2)
    configure_a4_sections(doc)

    for i, (stem, opts) in enumerate(objectives, start=1):
        correct, others = opts[0], list(opts[1:])
        full = [correct] + others
        rng.shuffle(full)
        t = letters.index(letter_pool[i - 1])
        j = full.index(correct)
        k = (j - t) % 4
        full = full[k:] + full[:k]
        p1_key.append((i, letters[full.index(correct)]))

        stem_p = line(doc, "", space_before=8, space_after=2)
        num_run = stem_p.add_run(f"{i}.")
        num_run.bold = True
        add_runs(stem_p, f"  {stem}")
        for j2, opt in enumerate(full):
            line(doc, f"{letters[j2]}. {opt}", indent=0.5, space_after=1, size=11)

    sec_end = doc.add_section(WD_SECTION.CONTINUOUS)
    set_cols(sec_end, 1)
    centered(doc, "END OF PAPER", space_before=16)


def render_marking_scheme_p1_key(doc: Document, p1_key: Sequence[tuple[int, str]], per_row: int = 8) -> None:
    centered(doc, "PAPER 1 — OBJECTIVE TEST (one mark each = 40 marks)", space_after=6)
    for chunk_start in range(0, len(p1_key), per_row):
        chunk = p1_key[chunk_start : chunk_start + per_row]
        line(doc, "        ".join(f"{n}. {k}" for n, k in chunk), space_after=2)


def render_marking_scheme_sections(
    doc: Document,
    scheme: Iterable[tuple[str, Sequence[str]]],
) -> None:
    for header, points in scheme:
        line(doc, header, bold=True, space_before=8, space_after=2)
        for pt_ in points:
            p = line(doc, "", indent=0.8, space_after=1)
            add_runs(p, "• " + pt_)
