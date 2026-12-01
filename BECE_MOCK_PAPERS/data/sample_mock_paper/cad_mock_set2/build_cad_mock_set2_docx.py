# -*- coding: utf-8 -*-
"""
Build the Staralex BECE Creative Arts & Design Second Mock (November 2026) as .docx + .md.

Strict WAEC BECE Creative Arts & Design 2&1 Scheme (2024-2026):
  - Paper 2 (Essay) FIRST: 60 marks (4 x 15 marks), 1 hour 20 minutes.
      * SECTION A - VISUAL ART [30 marks]: Q1 [Compulsory] + any one of Q2/Q3.
      * SECTION B - MUSIC [15 marks]: any one of Q4/Q5.
      * SECTION C - DANCE AND DRAMA [15 marks]: any one of Q6/Q7.
  - Paper 1 (Objective Test) SECOND: 40 marks (40 x 1 mark), 45 minutes, two-column layout,
    balanced A-D key (10 of each letter, deterministic shuffle).
  - Total duration: 2 hours 5 minutes.

Outputs:
  1. Staralex_CAD_Mock2_2027_Paper1_and_2.docx            (Combined master: Paper 2 + Paper 1 + Marking Scheme)
  2. Staralex_CAD_Mock2_2027_Candidates_Paper1_and_2.docx (Candidate booklet: Paper 2 + Paper 1 only)
  3. Staralex_CAD_Mock2_2027_Marking_Scheme.docx          (Teacher/Invigilator Marking Scheme only)
  4. BECE_Mock_CAD_Topic_Set2.md                          (Companion Markdown with identical shuffled key)
"""
from __future__ import annotations

import random
import shutil
import sys
from collections import Counter
from pathlib import Path

from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

TOOLS_DIR = Path(__file__).resolve().parents[4] / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from waec_mock_docx import (  # noqa: E402
    DEFAULT_CANDIDATE_LABELS,
    add_paper1_rubric,
    add_runs,
    add_staralex_letterhead,
    box_borders,
    centered,
    dotted_rows as _dotted_rows,
    drawing_box,
    footer_code,
    line,
    new_waec_doc,
    page_break,
    page_number_header,
    picture,
    render_balanced_objectives,
    render_marking_scheme_p1_key,
    render_marking_scheme_sections,
    right_marks,
    shaded_heading,
)

HERE = Path(__file__).resolve().parent
FIQ = HERE / "diagrams"
LOGO = HERE / "assets" / "logo_staralex.png"

OUT_MASTER = HERE / "Staralex_CAD_Mock2_2027_Paper1_and_2.docx"
OUT_CANDIDATES = HERE / "Staralex_CAD_Mock2_2027_Candidates_Paper1_and_2.docx"
OUT_MARKING_SCHEME = HERE / "Staralex_CAD_Mock2_2027_Marking_Scheme.docx"
OUT_MD = HERE / "BECE_Mock_CAD_Topic_Set2.md"

if not LOGO.exists():
    src_logo = HERE.parent / "creative_arts_and_design" / "assets" / "logo_staralex.png"
    LOGO.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src_logo, LOGO)

SUB_ROWS = {1: 2, 2: 2, 3: 3, 4: 4, 5: 5}


def _save_safe(document, target: Path, label: str) -> Path:
    try:
        document.save(target)
        print(f"saved {label}: {target}")
        return target
    except PermissionError:
        alt = target.with_stem(target.stem + "_updated")
        document.save(alt)
        print(f"saved {label} (original locked): {alt}")
        return alt


def _add_script_box(doc, lines_list: list[str]) -> None:
    """Render an authentic WAEC boxed/indented drama script excerpt."""
    t = doc.add_table(rows=1, cols=1)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = t.rows[0].cells[0]
    cell.width = Cm(15.6)
    box_borders(cell, size="6")
    # Subtle light tint for readability in print
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:fill"), "F7F7F7")
    tcPr.append(shd)
    # Cell margins
    tcMar = OxmlElement("w:tcMar")
    for side, val in (("top", "100"), ("bottom", "100"), ("left", "160"), ("right", "160")):
        node = OxmlElement(f"w:{side}")
        node.set(qn("w:w"), val)
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)

    for idx, entry in enumerate(lines_list):
        p = cell.paragraphs[0] if idx == 0 else cell.add_paragraph()
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(3)
        add_runs(p, entry)
        for run in p.runs:
            run.font.size = Pt(10.5)


def _add_ethnic_table(doc, headers: list[str], body_height_cm: float = 4.2) -> None:
    """Render a WAEC dance classification grid table."""
    t = doc.add_table(rows=2, cols=len(headers))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    col_w = 15.6 / len(headers)
    for j, h in enumerate(headers):
        cell = t.rows[0].cells[j]
        cell.width = Cm(col_w)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h)
        r.bold = True
        r.font.size = Pt(10.5)
        t.rows[1].cells[j].width = Cm(col_w)
    trPr = t.rows[1]._tr.get_or_add_trPr()
    trHeight = OxmlElement("w:trHeight")
    trHeight.set(qn("w:val"), str(int(body_height_cm * 567)))
    trHeight.set(qn("w:hRule"), "atLeast")
    trPr.append(trHeight)


# ----------------------------------------------------------------------------- ESSAY DATA
# Each question tuple: (q_num, intro_or_None, groups)
# Each group dict supports:
#   letter: "a" | "b" | "c" | "d"
#   text: lead text (optional if subs carry everything)
#   kind: "BOX" | "IMAGE_SUBS" | "SUBS" | "LEAF" | "ETHNIC_TABLE" | "SCRIPT_SUBS"
#   marks: group total (or computed from subs)
#   subs: list[(tag, marks, text)]
#   box_label, box_w, box_h  (for BOX)
#   image_file, image_w, image_caption  (for IMAGE_SUBS / question-level image)
#   table_headers  (for ETHNIC_TABLE)
#   script_lines   (for SCRIPT_SUBS)
ESSAY = [
    # ================================= SECTION A — VISUAL ART [30 MARKS]
    # Q1 [Compulsory, 15 marks]: Six-Point Colour Wheel + Three-Tone Shaded Object
    (
        1,
        None,
        None,
        [
            {
                "letter": "a",
                "text": (
                    "In **Box A** below, **draw** the **six-point colour wheel** and clearly label all **six** "
                    "colours in their correct order.\n"
                    "(i) Use the **stippling** technique to **shade** the **primary colours**.\n"
                    "(ii) Use the **hatching** technique to **shade** the **secondary colours**."
                ),
                "kind": "BOX",
                "box_label": "BOX A  —  Six-Point Colour Wheel  (Stipple Primary Colours; Hatch Secondary Colours)",
                "box_w": 15.2,
                "box_h": 6.4,
                "marks": 9,
            },
            {
                "letter": "b",
                "text": (
                    "In **Box B** below, **draw** a spherical fruit (such as an **orange**) resting on a flat surface "
                    "and **render** it solid (**three tones** — highlight, mid-tone and core shadow, plus a cast shadow) "
                    "using the **mass shading** technique. Show the direction of the **light source** with arrows."
                ),
                "kind": "BOX",
                "box_label": "BOX B  —  Three-Tone Shaded Object  (Mass Shading + Light Source Arrows)",
                "box_w": 15.2,
                "box_h": 6.0,
                "marks": 6,
            },
        ],
    ),
    # Q2 [15 marks]: Diagram of Three-Tone-Shaded Object (Figure 1), Shading, Colour Wheel & Drawings
    (
        2,
        None,
        None,
        [
            {
                "letter": "a",
                "text": (
                    "Study **Figure 1** carefully. It shows a **three-tone-shaded sphere** illuminated from one side."
                ),
                "kind": "IMAGE_SUBS",
                "image_file": "figure_01_three_tone_sphere.png",
                "image_w": 8.6,
                "image_caption": "Figure 1: A three-tone-shaded sphere with parts labelled A to E.",
                "subs": [
                    ("i", 5, "**Identify** the parts and tonal zones labelled **A, B, C, D** and **E** in **Figure 1**."),
                    ("ii", 2, "**Explain** briefly how dot spacing creates dark and light tones in **stippling**."),
                    ("iii", 2, "**Differentiate** between **hatching** and **cross-hatching**."),
                ],
            },
            {
                "letter": "b",
                "text": None,
                "kind": "SUBS",
                "subs": [
                    ("i", 3, "**List** the **three cool colours** found on the six-point colour wheel."),
                    ("ii", 3, "**State** **three** importance of **direct observation drawing** to a learner."),
                ],
            },
        ],
    ),
    # Q3 [15 marks]: Natural & Man-Made Environment, Elements of Design & Creativity
    (
        3,
        (
            "During a sightseeing walk around the school park, your Creative Arts teacher guided the class "
            "in a 10-minute observation exercise connecting **natural** and **man-made** objects to the "
            "**elements of design**."
        ),
        None,
        [
            {
                "letter": "a",
                "text": None,
                "kind": "SUBS",
                "subs": [
                    (
                        "i",
                        4,
                        "**Differentiate** between the **natural environment** and the **man-made environment**, "
                        "giving **one** example of each.",
                    ),
                    (
                        "ii",
                        4,
                        "**Identify** **two** natural objects that learners can associate with the element **dot** "
                        "and **two** natural objects that show the element **line**.",
                    ),
                    (
                        "iii",
                        2,
                        "**Explain** briefly how nature inspired **one** well-known man-made design "
                        "(such as Japan's bullet train or the Eastgate Building in Zimbabwe).",
                    ),
                ],
            },
            {
                "letter": "b",
                "text": None,
                "kind": "SUBS",
                "subs": [
                    ("i", 2, "**What is** **creativity** in Creative Arts and Design?"),
                    ("ii", 3, "**State** **three** ways learners can show **creativity** in the art room."),
                ],
            },
        ],
    ),
    # ================================= SECTION B — MUSIC [15 MARKS]
    # Q4 [15 marks]: Pitch, Diatonic Major Scale & Tones/Semitones (Lesson 19 Words + Q1-Q9)
    (
        4,
        None,
        None,
        [
            {
                "letter": "a",
                "text": None,
                "kind": "SUBS",
                "subs": [
                    ("i", 2, "**What is** **pitch** in music?"),
                    ("ii", 3, "**State** the **three** general levels of pitch heard in a musical scale."),
                ],
            },
            {
                "letter": "b",
                "text": None,
                "kind": "SUBS",
                "subs": [
                    (
                        "i",
                        4,
                        "**Explain** the term **diatonic major scale**, and **write** its exact ascending interval "
                        "formula of **tones (T)** and **semitones (S)**.",
                    ),
                    (
                        "ii",
                        4,
                        "**Between** which **two** pairs of scale degrees do the **semitones** always occur in every "
                        "ascending major scale? **Give** the matching **C major** letter-name pair for each.",
                    ),
                ],
            },
            {
                "letter": "c",
                "text": "**Why** is the **C major scale** called the foundational \"natural\" major scale?",
                "kind": "LEAF",
                "marks": 2,
                "rows": 2,
            },
        ],
    ),
    # Q5 [15 marks]: Musical Staff, Treble & Bass Clefs and Letter Names (Lesson 19 Q11-Q15)
    (
        5,
        "Study **Figure 2A** and **Figure 2B** carefully and answer the questions that follow.",
        ("figure_02_treble_bass_staves.png", 14.4, "Figure 2: Two five-line musical staves with clefs."),
        [
            {
                "letter": "a",
                "text": None,
                "kind": "SUBS",
                "subs": [
                    (
                        "i",
                        3,
                        "**What is** a **musical staff (stave)**, and in which direction are its lines and spaces "
                        "always counted?",
                    ),
                    (
                        "ii",
                        4,
                        "**Identify** the musical clefs shown in **Figure 2A** and **Figure 2B**, and **state** "
                        "why each has its letter name (**G-clef** / **F-clef**).",
                    ),
                ],
            },
            {
                "letter": "b",
                "text": None,
                "kind": "SUBS",
                "subs": [
                    (
                        "i",
                        4,
                        "**Write** the exact **five line letter names** and **four space letter names** "
                        "(from bottom to top) for the clef shown in **Figure 2A**.",
                    ),
                    (
                        "ii",
                        4,
                        "**Write** the exact **five line letter names** and **four space letter names** "
                        "(from bottom to top) for the clef shown in **Figure 2B**.",
                    ),
                ],
            },
        ],
    ),
    # ================================= SECTION C — DANCE AND DRAMA [15 MARKS]
    # Q6 [15 marks]: Ethnic Dances Table, Small/Large Space, Locomotor/Non-Locomotor & Gestures
    (
        6,
        None,
        None,
        [
            {
                "letter": "a",
                "text": (
                    "Ghanaian traditional dances belong to different ethnic groups. In the table provided below, "
                    "**group** the listed traditional dances under their appropriate ethnic groups.\n"
                    "DANCES: **Adowa, Atsiagbekor, Kpanlogo, Bamaya, Fontomfrom, Bɔbɔɔbɔ, Klama, Takai**."
                ),
                "kind": "ETHNIC_TABLE",
                "table_headers": ["AKAN", "EWE", "GA-DANGME", "MOLE-DAGBANI"],
                "marks": 4,
            },
            {
                "letter": "b",
                "text": (
                    "**Differentiate** between **small space dances** and **large space dances**, giving **one** "
                    "Ghanaian traditional dance example of each."
                ),
                "kind": "LEAF",
                "marks": 4,
                "rows": 3,
            },
            {
                "letter": "c",
                "text": (
                    "**Differentiate** between **locomotor movements** and **non-locomotor movements** in dance, "
                    "giving **one** example of each."
                ),
                "kind": "LEAF",
                "marks": 4,
                "rows": 3,
            },
            {
                "letter": "d",
                "text": "**State** the non-verbal message communicated by **each** of the following Ghanaian dance gestures:",
                "kind": "SUBS",
                "subs": [
                    ("i", 1, "kneeling or bowing low before a chief;"),
                    ("ii", 1, "clasping both hands behind the back in **Adowa** or **Kete**;"),
                    ("iii", 1, "waving a white handkerchief or lifting open arms upward."),
                ],
            },
        ],
    ),
    # Q7 [15 marks]: Drama, Plot, Characters (Protagonist/Antagonist) & BECE Script Excerpt
    (
        7,
        None,
        None,
        [
            {
                "letter": "a",
                "text": None,
                "kind": "SUBS",
                "subs": [
                    ("i", 2, "**What is** **drama**?"),
                    ("ii", 2, "**Differentiate** between a **protagonist** and an **antagonist** in a play."),
                    ("iii", 2, "**Differentiate** between **plot** and **setting** in drama."),
                ],
            },
            {
                "letter": "b",
                "text": "**State** any **four** stages of a dramatic **plot** structure in a play or dance drama.",
                "kind": "LEAF",
                "marks": 4,
                "rows": 3,
            },
            {
                "letter": "c",
                "text": "Read the short drama script excerpt below carefully and answer the questions that follow:",
                "kind": "SCRIPT_SUBS",
                "script_lines": [
                    "**Setting:** A dusty school compound after morning break. Plastic water sachets and food "
                    "wrappers lie scattered beside an empty dustbin.",
                    "**Abena (Prefect):** (pointing to the littered yard) \"Look at our compound! If the rains "
                    "come today, these plastics will choke every gutter and breed mosquitoes.\"",
                    "**Kwame:** (shrugging carelessly) \"One sachet cannot flood a whole school, Abena. Let the "
                    "cleaners sweep it.\"",
                    "**Chorus of Learners:** (picking up brooms and refuse bags together) \"Clean hands, clean "
                    "compound! Good health begins with all of us!\"",
                    "**Kwame:** (ashamed, bending to pick up his sachet) \"You are right. Pass me a broom — I "
                    "will not litter again.\"",
                ],
                "subs": [
                    ("i", 2, "In **not more than four words**, **suggest** a suitable title for this script."),
                    ("ii", 2, "**Identify** the **protagonist** and the **antagonist** in the script above."),
                    ("iii", 1, "**Name** **one** **prop** mentioned in the script."),
                ],
            },
        ],
    ),
]


# Verify exact 15 marks per Paper 2 question
for q_num, _intro, _qimg, groups in ESSAY:
    q_total = 0
    for g in groups:
        if "subs" in g:
            q_total += sum(m for _, m, _ in g["subs"])
        else:
            q_total += g["marks"]
    assert q_total == 15, f"Question {q_num} totals {q_total} marks, expected 15"


# ----------------------------------------------------------------------------- PAPER 1 OBJECTIVES (40 items)
# (stem, [correct, d1, d2, d3]) — correct stored FIRST; balanced 10x(A,B,C,D) shuffle at build time.
OBJECTIVES = [
    # ---- Visual Art (1-16): Natural/Man-Made Env, Elements of Design, 6-Colour Wheel, Shadings, Drawings, Creativity
    (
        "Which of the following is an example of a design found in the **natural environment**?",
        ["A honeycomb of a bee", "A woven Kente cloth", "A wooden classroom chair", "A concrete footbridge"],
    ),
    (
        "Using designs, shapes and systems found in nature as inspiration to solve human problems is known as",
        ["biomimicry.", "printmaking.", "stippling.", "choreography."],
    ),
    (
        "The streamlined pointed nose of Japan's fast Shinkansen bullet train was inspired by the beak of the",
        ["kingfisher bird.", "domestic hen.", "woodpecker.", "weaver bird."],
    ),
    (
        "During an observation walk in the school park, learners looked for natural objects that represent the "
        "element **dot**. Which set should they select?",
        [
            "Sand particles, small stones and seeds",
            "Tree branches, rivers and creepers",
            "Leaves, honeycombs and banana skins",
            "Benches, signboards and dustbins",
        ],
    ),
    (
        "Which element of design is used to define the outer boundary or **outline** of a flat shape?",
        ["Line", "Value", "Texture", "Form"],
    ),
    (
        "A three-dimensional **form** developed from a flat two-dimensional **square** is a",
        ["cube.", "cone.", "cylinder.", "sphere."],
    ),
    (
        "An artist mixes equal amounts of **yellow** and **blue** poster colours on a palette. What secondary "
        "colour will the artist obtain?",
        ["Green", "Orange", "Violet", "Brown"],
    ),
    (
        "Kofi wants to paint a poster using **cool colours** from the six-point colour wheel. Which set of "
        "colours should he choose?",
        [
            "Blue, green and violet",
            "Red, yellow and orange",
            "Blue, yellow and red",
            "Orange, green and red",
        ],
    ),
    (
        "Two colours that sit **directly opposite** each other on the six-point colour wheel, such as red and "
        "green, are called",
        ["complementary colours.", "primary colours.", "warm colours.", "neutral colours."],
    ),
    (
        "Which shading technique uses **two or more sets of intersecting parallel lines** crossing at angles to "
        "create darker tones?",
        ["Cross-hatching", "Hatching", "Stippling", "Smoothing"],
    ),
    (
        "On a three-tone-shaded sphere, the **brightest spot** where light rays strike the surface directly is "
        "called the",
        ["highlight.", "core shadow.", "cast shadow.", "mid-tone."],
    ),
    (
        "Which of the following pencil grades is **most suitable** for shading the deep **dark tones** "
        "(core shadow) of a still-life drawing?",
        ["4B", "4H", "2H", "H"],
    ),
    (
        "Drawing a festival scene from the mind based on events the artist **previously witnessed** is called",
        ["memory drawing.", "direct observation drawing.", "outline drawing.", "isometric drawing."],
    ),
    (
        "Drawing only the outer boundary structure of an object **without** adding shading or interior details "
        "is known as",
        ["outline drawing.", "still-life shading.", "imaginative painting.", "mass shading."],
    ),
    (
        "Between **creativity** and **innovation**, which one always comes first when developing a new design "
        "solution?",
        [
            "Creativity, because the new idea must first be formed in the mind.",
            "Innovation, because the product must be built before thinking.",
            "Imitation, because designers always copy existing products first.",
            "Exhibition, because artworks are displayed before planning.",
        ],
    ),
    (
        "Adding wheels and a pull-handle to a heavy school bag so learners can roll it easily to school best "
        "demonstrates",
        ["innovation.", "copying.", "appreciation.", "stippling."],
    ),
    # ---- Music (17-28): STRICTLY Grade 7 Lesson 19 Words + Q1-Q9 + Q11-Q15
    (
        "In music, the degree of **highness or lowness** of a musical sound is referred to as",
        ["pitch.", "staff.", "clef.", "octave."],
    ),
    (
        "The **first (1st)** and home note of a musical scale (**doh**), which gives the scale its name, is "
        "called the",
        ["tonic.", "semitone.", "ledger line.", "clef."],
    ),
    (
        "Every ascending **diatonic major scale** is built strictly on the interval formula",
        [
            "T – T – S – T – T – T – S.",
            "T – S – T – T – S – T – T.",
            "S – T – T – T – S – T – T.",
            "T – T – T – S – T – T – S.",
        ],
    ),
    (
        "How many **distinct** musical notes make up a diatonic major scale before the octave repeats the "
        "starting note?",
        ["Seven", "Five", "Six", "Nine"],
    ),
    (
        "In every ascending major scale, the two **semitones** always occur between scale degrees",
        [
            "3rd–4th and 7th–8th.",
            "1st–2nd and 4th–5th.",
            "2nd–3rd and 5th–6th.",
            "1st–2nd and 7th–8th.",
        ],
    ),
    (
        "A full pitch step equal to **two semitones** (such as C to D or doh to ray) is called a",
        ["tone (whole step).", "semitone (half step).", "ledger line.", "clef."],
    ),
    (
        "When singing an **ascending** major scale using **John Curwen's hand signs**, the singer's hand "
        "moves step by step from",
        [
            "waist level up to forehead level.",
            "forehead level down to waist level.",
            "left shoulder across to right shoulder.",
            "knee level down to the floor.",
        ],
    ),
    (
        "A standard **musical staff (stave)** consists of",
        [
            "five parallel horizontal lines and four spaces counted from bottom to top.",
            "four parallel horizontal lines and five spaces counted from top to bottom.",
            "six parallel horizontal lines and five spaces counted from bottom to top.",
            "five vertical lines and four spaces counted from left to right.",
        ],
    ),
    (
        "What are the **seven letter names** of the musical alphabet, and which letter follows **G** at a "
        "higher pitch?",
        [
            "A, B, C, D, E, F, G — cycling back to A",
            "A, B, C, D, E, F, G — continuing to H",
            "C, D, E, F, G, H, I — cycling back to C",
            "A, B, C, D, E, F — cycling back to A",
        ],
    ),
    (
        "Reading from **bottom to top**, the letter names of the **five lines** of the **treble clef (G-clef)** "
        "staff are",
        ["E – G – B – D – F.", "F – A – C – E – G.", "G – B – D – F – A.", "A – C – E – G – B."],
    ),
    (
        "Reading from **bottom to top**, the letter names of the **four spaces** of the **bass clef (F-clef)** "
        "staff are",
        ["A – C – E – G.", "F – A – C – E.", "E – G – B – D.", "G – B – D – F."],
    ),
    (
        "A short extra horizontal line drawn **above or below** the five-line staff to write notes such as "
        "**Middle C** is called a",
        ["ledger line.", "bass clef.", "tonic.", "solfège."],
    ),
    # ---- Dance & Drama (29-40): Ethnic groups, Small/Large space, Movements, Gestures, Plot, Characters, Props
    (
        "Which lively urban Ghanaian traditional dance is very popular among the **Ga** people of Greater Accra?",
        ["Kpanlogo", "Agbadza", "Adowa", "Bamaya"],
    ),
    (
        "The **Atsiagbekor** dance of the **Anlo-Ewe** people of the Volta Region is traditionally classified as a",
        ["war dance.", "puberty ritual dance.", "royal court dance.", "lullaby dance."],
    ),
    (
        "Which of the following Ghanaian traditional dances is typically performed in a **small space** using "
        "compact, delicate hand and foot gestures?",
        ["Adowa", "Atsiagbekor", "Bawa", "Nagla"],
    ),
    (
        "Which set of Ghanaian traditional dances requires a **large open space** for wide travelling circles, "
        "vigorous leaps or martial formations?",
        [
            "Atsiagbekor, Bawa and Agbadza",
            "Adowa, Kete and Kpatse",
            "Kete, Adowa and Klama",
            "Kpatse, Adowa and Akom",
        ],
    ),
    (
        "Dance movements performed **on the spot** without displacing the dancer's body to a new location are "
        "called",
        ["non-locomotor movements.", "locomotor movements.", "circular formations.", "stage entrances."],
    ),
    (
        "All the following are **non-locomotor** movements in dance **except**",
        ["walking.", "bending.", "twisting.", "shaking."],
    ),
    (
        "Which of the following is the recommended order for teaching a beginner Ghanaian dance body movement "
        "patterns?",
        [
            "Leg, arm, torso and head movement patterns",
            "Head, arm, leg and torso movement patterns",
            "Torso, head, leg and arm movement patterns",
            "Arm, head, torso and leg movement patterns",
        ],
    ),
    (
        "In **Adowa** and **Kete** dances, when a performer **clasps both hands behind the back**, it "
        "communicates",
        [
            "loneliness or bereavement.",
            "great joy and victory.",
            "anger and battle readiness.",
            "wealth and abundance.",
        ],
    ),
    (
        "In Dance and Drama, hand gestures and facial expressions are used primarily to communicate",
        [
            "non-verbally and show emotion.",
            "through loud shouting on stage.",
            "by replacing the written script.",
            "to measure the size of the hall.",
        ],
    ),
    (
        "Select the statement that **best** describes a **plot** in drama.",
        [
            "An orderly arrangement of events in a play from beginning to resolution",
            "A list of clothes and beads worn by performers on stage",
            "The painted backdrop placed behind actors on stage",
            "The group of spectators seated in the auditorium",
        ],
    ),
    (
        "The **main central character** in a play whose struggle drives the story forward is called the",
        ["protagonist.", "antagonist.", "playwright.", "choreographer."],
    ),
    (
        "Movable objects such as brooms, flags, calabashes or drums handled by actors on stage to make a scene "
        "realistic are called",
        ["props.", "costumes.", "plots.", "themes."],
    ),
]

assert len(OBJECTIVES) == 40, f"Expected 40 objectives, got {len(OBJECTIVES)}"


# ----------------------------------------------------------------------------- MARKING SCHEME
SCHEME = [
    (
        "SECTION A — VISUAL ART [30 marks: Question 1 Compulsory + any one of Q2 or Q3]",
        [
            "**Question 1 (15 marks) — Practical Drawing, Six-Point Colour Wheel & Three-Tone Shading**",
            "1(a) **Six-point colour wheel in Box A (9 marks):** Neat circle divided into six equal sectors "
            "(1 mark); correct alternating order of all six named colours — **Red – Orange – Yellow – Green – "
            "Blue – Violet** (3 marks; ½ mark per colour in exact order); **stippling** (closely/evenly placed "
            "dots) applied accurately to the three **primary colours** (**Red, Yellow, Blue**) (2½ marks); "
            "**hatching** (neat parallel lines) applied accurately to the three **secondary colours** "
            "(**Orange, Green, Violet**) (2½ marks) — **9 marks**.",
            "1(b) **Three-tone shaded spherical fruit in Box B (6 marks):** Recognisable spherical fruit "
            "(e.g. orange) resting on a surface line with neat proportion (1 mark); **light source arrows** "
            "clearly indicated on one side (1 mark); **three distinct tones** rendered cleanly using **mass "
            "shading** (broad flat-lead smooth tone without harsh lines) — **highlight** facing light (1 mark), "
            "**mid-tone** across body (1 mark), **core shadow** away from light (1 mark); **cast shadow** "
            "placed on the surface opposite the light source (1 mark) — **6 marks**.",
        ],
    ),
    (
        "Question 2 (15 marks) — Three-Tone Sphere Diagram, Shading, Cool Colours & Drawings",
        [
            "2(a)(i) **Figure 1 labels (1 mark each = 5 marks):** **A** — Light source (light rays); "
            "**B** — Highlight (light tone); **C** — Mid-tone (halftone); **D** — Core shadow (dark tone); "
            "**E** — Cast shadow — **5 marks**.",
            "2(a)(ii) **Stippling dot spacing (2 marks):** Placing dots **close together** (high density) "
            "produces dark shadows/tones (1 mark), while placing dots **far apart** (low density) creates "
            "light areas/tones (1 mark) — **2 marks**.",
            "2(a)(iii) **Hatching vs Cross-hatching (2 marks):** **Hatching** uses a single set of parallel "
            "lines drawn in one direction to build tone (1 mark), whereas **cross-hatching** uses two or more "
            "sets of parallel lines intersecting at an angle to create darker tones (1 mark) — **2 marks**.",
            "2(b)(i) **Three cool colours on the six-point colour wheel (1 mark each = 3 marks):** "
            "**Blue**; **Green**; **Violet** (Purple) — **3 marks**.",
            "2(b)(ii) **Three importance of direct observation drawing (1 mark each × any 3 = 3 marks):** "
            "Trains the eyes to see true shapes, proportions and details; builds steady hand-and-eye control; "
            "builds a storehouse of visual images for memory and imagination drawing; develops patience and "
            "accuracy — **3 marks**.",
        ],
    ),
    (
        "Question 3 (15 marks) — Natural & Man-Made Environment, Elements of Design & Creativity",
        [
            "3(a)(i) **Natural vs Man-made environment (4 marks):** The **natural environment** consists of "
            "everything made by nature without human hands (1 mark), e.g. rivers, hills, trees, animals, "
            "spider's web (1 mark); the **man-made environment** consists of everything planned and made by "
            "human beings (1 mark), e.g. houses, roads, chairs, phones, Kente cloth (1 mark) — **4 marks**.",
            "3(a)(ii) **Natural objects for dot and line (4 marks):** **Dot** — any two @ 1 mark each: "
            "sand particles/grains, seeds, small stones, raindrops (2 marks); **Line** — any two @ 1 mark each: "
            "tree branches, slender plant stems/creepers, flowing river, spider-web threads (2 marks) — **4 marks**.",
            "3(a)(iii) **Nature inspiring a man-made design (2 marks):** Example 1 — The sharp, pointed beak "
            "of the **kingfisher bird** (1 mark) inspired the streamlined nose of **Japan's Shinkansen bullet "
            "train** so it cuts quietly and swiftly through the air (1 mark); OR Example 2 — The natural "
            "ventilation structure of the **termite anthill** (1 mark) inspired the **Eastgate Building in "
            "Zimbabwe** to stay cool naturally (1 mark) — **2 marks**.",
            "3(b)(i) **Creativity (2 marks):** Creativity is the ability to produce **new and useful ideas**, "
            "things or solutions from existing materials or situations — **2 marks**.",
            "3(b)(ii) **Three ways learners show creativity in the art room (1 mark each × any 3 = 3 marks):** "
            "Imagining new uses for old or discarded objects; combining different materials in one design; "
            "colouring or patterning common objects in fresh ways; sketching original motifs or design solutions "
            "— **3 marks**.",
        ],
    ),
    (
        "SECTION B — MUSIC [15 marks: Answer either Question 4 or Question 5]",
        [
            "**Question 4 (15 marks) — Pitch, Diatonic Major Scale & Tones/Semitones**",
            "4(a)(i) **Pitch (2 marks):** Pitch is the degree of **highness or lowness** of a musical sound "
            "— **2 marks**.",
            "4(a)(ii) **Three general levels of pitch (1 mark each = 3 marks):** **Low pitch** (bottom notes "
            "beginning on low doh); **Medium (middle) pitch** (middle notes around fah and soh); **High pitch** "
            "(upper notes rising towards te and high doh') — **3 marks**.",
            "4(b)(i) **Diatonic major scale & formula (4 marks):** A bright-sounding **seven-note scale** "
            "(eight notes including the upper octave) built on a fixed sequence of tones and semitones "
            "(2 marks); ascending interval formula: **Tone – Tone – Semitone – Tone – Tone – Tone – Semitone** "
            "(**T – T – S – T – T – T – S**) (2 marks) — **4 marks**.",
            "4(b)(ii) **Two semitone positions & C major pairs (4 marks):** Between the **3rd and 4th degrees** "
            "(me – fah) (1 mark) → **E – F** in C major (1 mark); between the **7th and 8th degrees** "
            "(te – doh') (1 mark) → **B – C'** in C major (1 mark) — **4 marks**.",
            "4(c) **Why C major is the foundational 'natural' major scale (2 marks):** Starting on **C** and "
            "stepping through the seven natural letter names (**C – D – E – F – G – A – B – C'**) automatically "
            "satisfies the **T – T – S – T – T – T – S** formula with **no sharps and no flats** — **2 marks**.",
        ],
    ),
    (
        "Question 5 (15 marks) — Musical Staff, Treble & Bass Clefs and Letter Names",
        [
            "5(a)(i) **Musical staff & counting direction (3 marks):** A musical staff (stave) is a set of "
            "**five parallel horizontal lines** and **four spaces** between them on which musical notes are "
            "written to show pitch (2 marks); lines and spaces are always counted **from bottom to top** "
            "(Line 1 lowest to Line 5 highest; Space 1 lowest to Space 4 highest) (1 mark) — **3 marks**.",
            "5(a)(ii) **Identifying Figure 2A & Figure 2B and letter-name reasons (4 marks):** **Figure 2A** is "
            "the **Treble clef (G-clef)** (1 mark), so named because its inner spiral curls around **Line 2 (G)** "
            "from the bottom (1 mark); **Figure 2B** is the **Bass clef (F-clef)** (1 mark), so named because "
            "its two dots sit on either side of **Line 4 (F)** from the bottom (1 mark) — **4 marks**.",
            "5(b)(i) **Treble clef (Figure 2A) letter names from bottom to top (4 marks):** Five lines: "
            "**E – G – B – D – F** (Every Good Boy Deserves Fruit) (2 marks); four spaces: **F – A – C – E** "
            "(FACE) (2 marks) — **4 marks**.",
            "5(b)(ii) **Bass clef (Figure 2B) letter names from bottom to top (4 marks):** Five lines: "
            "**G – B – D – F – A** (Good Boys Deserve Fruit Always) (2 marks); four spaces: **A – C – E – G** "
            "(All Cows Eat Grass) (2 marks) — **4 marks**.",
        ],
    ),
    (
        "SECTION C — DANCE AND DRAMA [15 marks: Answer either Question 6 or Question 7]",
        [
            "**Question 6 (15 marks) — Ethnic Dances, Space Requirements, Dance Movements & Gestures**",
            "6(a) **Ethnic group classification table (½ mark per correct placement × 8 = 4 marks):** "
            "**AKAN:** Adowa, Fontomfrom; **EWE:** Atsiagbekor, Bɔbɔɔbɔ; **GA-DANGME:** Kpanlogo, Klama; "
            "**MOLE-DAGBANI:** Bamaya, Takai — **4 marks**.",
            "6(b) **Small space vs Large space dances (4 marks):** **Small space dances** are performed within "
            "a compact area by a soloist or small pair emphasising delicate hand, wrist, head and subtle foot "
            "gestures (1 mark), e.g. **Adowa**, **Kete** or **Kpatse** (1 mark); **Large space dances** are "
            "performed across a wide open arena by large groups using wide circles, vigorous leaps or martial "
            "formations (1 mark), e.g. **Atsiagbekor**, **Agbadza**, **Bawa**, **Nagla**, **Bɔbɔɔbɔ** or "
            "**Asafo** (1 mark) — **4 marks**.",
            "6(c) **Locomotor vs Non-locomotor movements (4 marks):** **Locomotor movements** are travelling "
            "movements in which the whole body moves from one location to another across space (1 mark), e.g. "
            "walking, running, leaping, hopping, skipping, gliding (1 mark); **Non-locomotor movements** are "
            "on-the-spot movements of the body or limbs without changing location (1 mark), e.g. bending, "
            "twisting, swaying, bouncing, shaking, kneeling (1 mark) — **4 marks**.",
            "6(d) **Non-verbal messages of Ghanaian dance gestures (1 mark each = 3 marks):** "
            "(i) Respect, humility and submission (1 mark); "
            "(ii) Loneliness, bereavement or helplessness (1 mark); "
            "(iii) Joy, victory, purity or gratitude (1 mark) — **3 marks**.",
        ],
    ),
    (
        "Question 7 (15 marks) — Drama, Plot, Characters & Topical Script Analysis",
        [
            "7(a)(i) **Drama (2 marks):** Drama is a performing art in which actors impersonate characters and "
            "act out a story through dialogue, gesture and movement on a stage before an audience — **2 marks**.",
            "7(a)(ii) **Protagonist vs Antagonist (2 marks):** The **protagonist** is the main central character "
            "whose struggle drives the story forward (1 mark), whereas the **antagonist** is the character or "
            "force that opposes the protagonist and creates conflict (1 mark) — **2 marks**.",
            "7(a)(iii) **Plot vs Setting (2 marks):** **Plot** is the organised, logical sequence of events "
            "driving the story from conflict to resolution (1 mark), whereas **setting** is the time, place and "
            "environment in which those events take place (1 mark) — **2 marks**.",
            "7(b) **Any four stages of a dramatic plot (1 mark each × any 4 = 4 marks):** **Exposition**; "
            "**Inciting incident**; **Rising action**; **Climax**; **Falling action**; **Resolution (denouement)** "
            "— **4 marks**.",
            "7(c)(i) **Suitable title in not more than four words (2 marks):** e.g. \"Keep Our School Clean\", "
            "\"Stop Littering Now\", \"Clean Compound, Good Health\", or \"Say No To Litter\" (award 2 marks for any "
            "fitting title of **4 words or fewer**; penalise if more than 4 words) — **2 marks**.",
            "7(c)(ii) **Protagonist & Antagonist (2 marks):** **Protagonist:** Abena (the Prefect) (1 mark); "
            "**Antagonist:** Kwame (1 mark) — **2 marks**.",
            "7(c)(iii) **Any one prop mentioned in the script (1 mark):** Plastic water sachet / food wrapper / "
            "empty dustbin / broom / refuse bag — **1 mark**.",
        ],
    ),
]


# ----------------------------------------------------------------------------- DOCUMENT BUILDER
def render_essay_question(doc, q_num: int, intro: str | None, q_img, groups) -> None:
    first_p = line(doc, "", space_before=12, space_after=2)
    first_p.paragraph_format.keep_with_next = True
    r = first_p.add_run(f"{q_num}.  ")
    r.bold = True
    if intro:
        add_runs(first_p, intro)
    if q_img:
        img_file, img_w, img_cap = q_img
        img_p = picture(doc, FIQ / img_file, img_w, space_before=3, space_after=2)
        img_p.paragraph_format.keep_with_next = True
        cap_p = line(doc, img_cap, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=3, size=10.5)
        cap_p.paragraph_format.keep_with_next = True

    for g in groups:
        letter = g["letter"]
        text = g.get("text")
        kind = g["kind"]
        p = line(doc, "", indent=0.6, space_before=7, space_after=1)
        p.paragraph_format.keep_with_next = True
        if text:
            chunks = text.split("\n")
            add_runs(p, f"({letter}) {chunks[0]}")
            for extra in chunks[1:]:
                p_extra = line(doc, "", indent=1.4, space_before=2, space_after=1)
                p_extra.paragraph_format.keep_with_next = True
                add_runs(p_extra, extra)
        else:
            p.add_run(f"({letter})").bold = True

        if kind == "BOX":
            drawing_box(doc, g["box_label"], width_cm=g["box_w"], height_cm=g["box_h"])
            right_marks(doc, f"[{g['marks']} marks]")

        elif kind == "IMAGE_SUBS":
            img_p = picture(doc, FIQ / g["image_file"], g["image_w"], space_before=3, space_after=2)
            img_p.paragraph_format.keep_with_next = True
            cap_p = line(doc, g["image_caption"], italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=3, size=10.5)
            cap_p.paragraph_format.keep_with_next = True
            for tag, marks, stext in g["subs"]:
                sp = line(doc, "", indent=1.6, space_before=4, space_after=0)
                sp.paragraph_format.keep_with_next = True
                add_runs(sp, f"({tag}) {stext}")
                _dotted_rows(doc, SUB_ROWS.get(marks, 2), indent=1.8)
            right_marks(doc, f"[{sum(m for _, m, _ in g['subs'])} marks]")

        elif kind == "SUBS":
            for tag, marks, stext in g["subs"]:
                sp = line(doc, "", indent=1.6, space_before=4, space_after=0)
                sp.paragraph_format.keep_with_next = True
                add_runs(sp, f"({tag}) {stext}")
                _dotted_rows(doc, SUB_ROWS.get(marks, 2), indent=1.8)
            right_marks(doc, f"[{sum(m for _, m, _ in g['subs'])} marks]")

        elif kind == "ETHNIC_TABLE":
            _add_ethnic_table(doc, g["table_headers"], body_height_cm=2.8)
            right_marks(doc, f"[{g['marks']} marks]")

        elif kind == "SCRIPT_SUBS":
            _add_script_box(doc, g["script_lines"])
            for tag, marks, stext in g["subs"]:
                sp = line(doc, "", indent=1.6, space_before=4, space_after=0)
                sp.paragraph_format.keep_with_next = True
                add_runs(sp, f"({tag}) {stext}")
                _dotted_rows(doc, SUB_ROWS.get(marks, 2), indent=1.8)
            right_marks(doc, f"[{sum(m for _, m, _ in g['subs'])} marks]")

        elif kind == "LEAF":
            _dotted_rows(doc, g.get("rows", max(2, g["marks"])), indent=1.6)
            right_marks(doc, f"[{g['marks']} marks]" if g["marks"] != 1 else "[1 mark]")


def build_exam_body(include_marking_scheme: bool) -> tuple[object, list[tuple[int, str]]]:
    rng = random.Random(20271128)
    p1_key: list[tuple[int, str]] = []
    doc = new_waec_doc()

    # ------------------------------------------------------------------ COVER PAGE
    add_staralex_letterhead(
        doc,
        LOGO,
        badge_text="NOVEMBER 2026  ·  MOCK 2",
        candidate_labels=DEFAULT_CANDIDATE_LABELS,
    )

    shaded_heading(doc, "Basic Education Certificate Mock Examination — Second Mock", space_before=10, space_after=2)
    centered(doc, "CREATIVE ARTS AND DESIGN  2&1", space_after=2)
    centered(doc, "Essay and Objective: 2 hours 5 minutes", bold=False, space_after=8)

    centered(doc, "INSTRUCTIONS TO CANDIDATES", space_before=10, space_after=4)
    line(
        doc,
        "**Do not** open this booklet until you are told to do so. While you are waiting, read and "
        "observe the following instructions carefully.",
        italic=True,
        space_after=5,
    )
    line(
        doc,
        "Write your **name**, **index number** and **date of examination** in **ink** in the spaces "
        "provided above.",
        italic=True,
        space_after=5,
    )
    line(
        doc,
        "This booklet consists of **two papers**. Answer **Paper 2, which comes first**, in **this "
        "booklet** in the spaces provided and **Paper 1** on your Objective Test answer sheet. "
        "**Paper 2** will last **1 hour 20 minutes** after which it will be collected. "
        "**Do not start Paper 1** until you are told to do so. **Paper 1** will last **45 minutes**.",
        italic=True,
        space_after=5,
    )
    line(
        doc,
        "Any candidate who tears off **any** part of this question paper will be severely penalized.",
        italic=True,
        space_after=5,
    )
    line(
        doc,
        "Whether you answer all the questions in this paper or not, hand in the **entire** question "
        "paper to the invigilator.",
        italic=True,
        space_after=8,
    )

    ex = doc.add_table(rows=3, cols=2)
    ex.alignment = WD_TABLE_ALIGNMENT.CENTER
    ex.style = "Table Grid"
    hdr = ex.rows[0].cells
    hdr[0].merge(hdr[1]).paragraphs[0].add_run("For Examiner's Use Only").bold = True
    ex.rows[1].cells[0].paragraphs[0].add_run("Question Number").bold = True
    ex.rows[1].cells[1].paragraphs[0].add_run("Mark").bold = True
    ex.rows[2].cells[0].paragraphs[0].add_run("TOTAL").bold = True
    trPr = ex.rows[1]._tr.get_or_add_trPr()
    trHeight = OxmlElement("w:trHeight")
    trHeight.set(qn("w:val"), str(int(3.6 * 567)))
    trHeight.set(qn("w:hRule"), "atLeast")
    trPr.append(trHeight)
    for row in ex.rows:
        for cell in row.cells:
            cell.width = Cm(6.0)
            for p in cell.paragraphs:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # ------------------------------------------------------------------ PAPER 2
    page_break(doc)
    centered(doc, "PAPER 2", space_before=4, space_after=0, size=13)
    centered(doc, "ESSAY  ·  [60 MARKS]  ·  1 HOUR 20 MINUTES", space_after=6)
    line(
        doc,
        "**Answer four questions only. All the questions carry equal marks.**",
        space_after=2,
    )
    line(
        doc,
        "In **Section A**, **Question 1 is compulsory**; answer it together with any **one** other question "
        "from Section A. Answer **one** question from **Section B** and **one** question from **Section C**.",
        space_after=8,
    )
    centered(doc, "SECTION A — VISUAL ART  [30 MARKS]", space_before=6, space_after=2)
    line(
        doc,
        "Answer **two** questions only from this section: **Question 1 [Compulsory]** and any **one** other question.",
        italic=True,
        space_after=6,
    )

    for q_num, intro, q_img, groups in ESSAY:
        if q_num == 2:
            page_break(doc)
        elif q_num == 3:
            page_break(doc)
        elif q_num == 4:
            page_break(doc)
            centered(doc, "SECTION B — MUSIC  [15 MARKS]", space_before=4, space_after=2)
            line(doc, "Answer **one** question only from this section.", italic=True, space_after=6)
        elif q_num == 5:
            page_break(doc)
        elif q_num == 6:
            page_break(doc)
            centered(doc, "SECTION C — DANCE AND DRAMA  [15 MARKS]", space_before=4, space_after=2)
            line(doc, "Answer **one** question only from this section.", italic=True, space_after=6)
        elif q_num == 7:
            page_break(doc)
        render_essay_question(doc, q_num, intro, q_img, groups)

    centered(doc, "END OF PAPER 2", bold=True, space_before=14)

    # ------------------------------------------------------------------ PAPER 1
    add_paper1_rubric(
        doc,
        duration_label="45 MINUTES",
        sample_stem="Tools are oiled after use to",
        sample_options=(
            "A. ensure they remain accurate.     B. prevent them from rusting.\n"
            "C. preserve the cutting edges.      D. maintain their attractiveness."
        ),
        sample_explanation=(
            "The correct answer is **prevent them from rusting**, which is lettered **B**, "
            "and therefore answer space **B** would be shaded."
        ),
    )
    render_balanced_objectives(doc, OBJECTIVES, rng, p1_key)

    page_number_header(doc.sections[0])
    footer_code(doc.sections[0], code="26/1001028/2&1/stx/nov/bece")

    # ------------------------------------------------------------------ MARKING SCHEME (Master only)
    if include_marking_scheme:
        page_break(doc)
        centered(doc, "MARKING SCHEME — FOR TEACHERS / INVIGILATORS ONLY", space_after=2)
        centered(doc, "STARALEX BECE CREATIVE ARTS AND DESIGN SECOND MOCK — NOVEMBER 2026", space_after=10)
        render_marking_scheme_p1_key(doc, p1_key)
        line(doc, "", space_after=6)
        centered(
            doc,
            "PAPER 2 — ESSAY (Section A: Q1 + Q2/Q3 [30] · Section B: Q4/Q5 [15] · Section C: Q6/Q7 [15] = 60 marks)",
            space_before=6,
            space_after=6,
        )
        render_marking_scheme_sections(doc, SCHEME)

    return doc, p1_key


def build_standalone_marking_scheme(p1_key: list[tuple[int, str]]) -> None:
    ms_doc = new_waec_doc()
    page_number_header(ms_doc.sections[0])
    footer_code(ms_doc.sections[0], code="26/1001028/2&1/stx/nov/bece/ms")
    centered(ms_doc, "MARKING SCHEME — FOR TEACHERS / INVIGILATORS ONLY", space_after=2)
    centered(ms_doc, "STARALEX BECE CREATIVE ARTS AND DESIGN SECOND MOCK — NOVEMBER 2026", space_after=10)
    render_marking_scheme_p1_key(ms_doc, p1_key)
    line(ms_doc, "", space_after=6)
    centered(
        ms_doc,
        "PAPER 2 — ESSAY (Section A: Q1 + Q2/Q3 [30] · Section B: Q4/Q5 [15] · Section C: Q6/Q7 [15] = 60 marks)",
        space_before=6,
        space_after=6,
    )
    render_marking_scheme_sections(ms_doc, SCHEME)
    _save_safe(ms_doc, OUT_MARKING_SCHEME, "marking scheme")


def export_markdown(p1_key: list[tuple[int, str]]) -> None:
    rng_md = random.Random(20271128)
    letters = "ABCD"
    pool = list(letters) * (len(OBJECTIVES) // 4)
    rng_md.shuffle(pool)

    md_lines = [
        "# STARALEX SCHOOL COMPLEX — GHANA",
        "## Basic Education Certificate Mock Examination — **SECOND MOCK (NOVEMBER 2026)**",
        "### CREATIVE ARTS AND DESIGN 2&1 — ESSAY AND OBJECTIVE — 2 hours 5 minutes",
        "",
        "---",
        "",
        "# PAPER 2 — ESSAY — [60 MARKS] — 1 hour 20 minutes",
        "",
        "**Answer four questions only. All the questions carry equal marks.**  ",
        "In **Section A**, **Question 1 is compulsory**; answer it together with any **one** other question "
        "from Section A. Answer **one** question from **Section B** and **one** question from **Section C**.",
        "",
        "## SECTION A — VISUAL ART [30 MARKS]",
        "*Answer two questions only from this section: Question 1 [Compulsory] and any one other question.*",
        "",
    ]

    for q_num, intro, q_img, groups in ESSAY:
        if q_num == 4:
            md_lines += [
                "---",
                "",
                "## SECTION B — MUSIC [15 MARKS]",
                "*Answer one question only from this section.*",
                "",
            ]
        elif q_num == 6:
            md_lines += [
                "---",
                "",
                "## SECTION C — DANCE AND DRAMA [15 MARKS]",
                "*Answer one question only from this section.*",
                "",
            ]
        md_lines.append(f"### Question {q_num} `[15 marks]`")
        if intro:
            md_lines.append(intro)
            md_lines.append("")
        if q_img:
            md_lines += [f"![{q_img[2]}](diagrams/{q_img[0]})", f"*{q_img[2]}*", ""]
        for g in groups:
            letter = g["letter"]
            text = g.get("text")
            kind = g["kind"]
            if text:
                md_lines.append(f"**({letter})** {text}")
            else:
                md_lines.append(f"**({letter})**")
            if kind == "BOX":
                md_lines += ["", f"> *[{g['box_label']}]* `[{g['marks']} marks]`", ""]
            elif kind == "IMAGE_SUBS":
                md_lines += ["", f"![{g['image_caption']}](diagrams/{g['image_file']})", f"*{g['image_caption']}*", ""]
                for tag, marks, stext in g["subs"]:
                    md_lines.append(f"- **({tag})** {stext} `[{marks} marks]`")
                md_lines.append("")
            elif kind == "SUBS":
                for tag, marks, stext in g["subs"]:
                    md_lines.append(f"- **({tag})** {stext} `[{marks} marks]`")
                md_lines.append("")
            elif kind == "ETHNIC_TABLE":
                hdr_row = "| " + " | ".join(g["table_headers"]) + " |"
                sep_row = "| " + " | ".join(":---:" for _ in g["table_headers"]) + " |"
                emp_row = "| " + " | ".join(" " for _ in g["table_headers"]) + " |"
                md_lines += ["", hdr_row, sep_row, emp_row, "", f"`[{g['marks']} marks]`", ""]
            elif kind == "SCRIPT_SUBS":
                md_lines.append("")
                for sl in g["script_lines"]:
                    md_lines.append(f"> {sl}")
                md_lines.append("")
                for tag, marks, stext in g["subs"]:
                    md_lines.append(f"- **({tag})** {stext} `[{marks} marks]`")
                md_lines.append("")
            elif kind == "LEAF":
                md_lines[-1] += f" `[{g['marks']} marks]`"
                md_lines.append("")

    md_lines += ["---", "", "# PAPER 1 — OBJECTIVE TEST — [40 MARKS] — 45 minutes", ""]
    for i, (stem, opts) in enumerate(OBJECTIVES, start=1):
        correct, others = opts[0], list(opts[1:])
        full = [correct] + others
        rng_md.shuffle(full)
        t = letters.index(pool[i - 1])
        j = full.index(correct)
        k = (j - t) % 4
        full = full[k:] + full[:k]
        assert letters[full.index(correct)] == p1_key[i - 1][1], f"MD key drift at Q{i}"
        md_lines.append(f"**{i}.** {stem}")
        for j2, opt in enumerate(full):
            md_lines.append(f"{letters[j2]}. {opt}  ")
        md_lines.append("")

    md_lines += ["---", "", "# MARKING SCHEME", "", "## PAPER 1 — OBJECTIVE KEY (40 marks)", ""]
    for cs in range(0, 40, 8):
        chunk = p1_key[cs : cs + 8]
        md_lines.append(" · ".join(f"**{n}.** {k}" for n, k in chunk))
    md_lines += ["", "## PAPER 2 — ESSAY MARKING SCHEME (60 marks)", ""]
    for hdr_title, pts in SCHEME:
        md_lines.append(f"### {hdr_title}")
        for pt in pts:
            md_lines.append(f"- {pt}")
        md_lines.append("")

    OUT_MD.write_text("\n".join(md_lines), encoding="utf-8")
    print(f"saved md: {OUT_MD}")


def main() -> None:
    master_doc, p1_key = build_exam_body(include_marking_scheme=True)
    _save_safe(master_doc, OUT_MASTER, "master")

    cand_doc, cand_key = build_exam_body(include_marking_scheme=False)
    assert cand_key == p1_key, "Candidate Paper 1 key diverged from Master!"
    _save_safe(cand_doc, OUT_CANDIDATES, "candidates")

    build_standalone_marking_scheme(p1_key)
    export_markdown(p1_key)

    counts = Counter(k for _, k in p1_key)
    print("Paper 1 key:", " ".join(f"{n}{k}" for n, k in p1_key))
    print("key counts:", dict(counts))
    assert dict(counts) == {"A": 10, "B": 10, "C": 10, "D": 10}

    inline_shapes = sum(1 for r in master_doc.part.rels.values() if "image" in r.reltype)
    print("embedded images (logo + Figure 1 + Figure 2):", inline_shapes)
    assert inline_shapes == 3, f"expected 3 embedded images (logo + Fig 1 + Fig 2), got {inline_shapes}"
    print("ALL CAD MOCK 2 CHECKS PASSED!")


if __name__ == "__main__":
    main()
