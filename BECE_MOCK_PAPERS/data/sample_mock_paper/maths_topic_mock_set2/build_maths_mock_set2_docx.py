# -*- coding: utf-8 -*-
"""
Build the Staralex BECE Mathematics Second Mock (Paper 2 & Paper 1) as .docx.

Covers strictly the 10 topics taught for Mock 2 (from the teacher's lesson notebook
and Google AI Mode sessions + Staralex B7-B9 Mathematics lessons):
  1. Venn Diagrams & Sets
  2. Standard Form (A x 10^n)
  3. Indices & Exponential Equations
  4. Change of Subject
  5. BODMAS (Order of Operations with Whole Numbers & Fractions)
  6. Algebraic Expressions (Substitution, Expansion, Factorisation, Modelling)
  7. Angles and Transversals (Parallel Lines, Straight Line, Triangle Exterior/Isosceles)
  8. Metric Conversion (Objective Questions: km/m/cm, m^2/cm^2, litres/cm^3)
  9. Geometric Construction & Loci
  10. Polygons (Interior & Exterior Angle Properties)

Formatting adheres to the WAEC BECE Mathematics 2&1 schema:
  - A4, Times New Roman, Staralex letterhead cover + candidate fields.
  - Paper 2 (Essay) FIRST: 6 equal 15-mark questions, answer 4 (60 marks), 1 hour,
    no calculators, no per-part mark tags printed on the question paper.
  - Paper 1 (Objective) SECOND: WAEC rubric with worked example (3n + 2 = 8 -> D),
    40 x 1-mark items in two-column newspaper layout, balanced key (10 each of A,B,C,D).
  - Full step-by-step WAEC M1/A1/B1 marking scheme at the end.
"""
from __future__ import annotations

import shutil
import sys
from collections import Counter
from pathlib import Path

from docx.enum.section import WD_SECTION
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm

TOOLS_DIR = Path(__file__).resolve().parents[4] / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from waec_mock_docx import (  # noqa: E402
    add_candidate_fields,
    add_paper1_rubric,
    add_runs,
    add_staralex_letterhead,
    centered,
    footer_code,
    line,
    new_waec_doc,
    page_break,
    page_number_header,
    picture,
    render_marking_scheme_p1_key,
    render_marking_scheme_sections,
    set_cols,
)

HERE = Path(__file__).resolve().parent
FIQ = HERE / "diagrams"
LOGO = HERE / "assets" / "logo_staralex.png"
OUT = HERE / "Staralex_Mathematics_Mock2_2027_Paper1_and_2.docx"
OUT_CANDIDATES = HERE / "Staralex_Mathematics_Mock2_2027_Candidates_Paper1_and_2.docx"
OUT_MARKING_SCHEME = HERE / "Staralex_Mathematics_Mock2_2027_Marking_Scheme.docx"

if not LOGO.exists():
    src = HERE.parent / "creative_arts_and_design" / "assets" / "logo_staralex.png"
    LOGO.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, LOGO)

p1_key: list[tuple[int, str]] = []
doc = new_waec_doc()

# ------------------------------------------------------------------ cover
add_staralex_letterhead(doc, LOGO, badge_text="NOVEMBER 2026  ·  MOCK 2")
add_candidate_fields(doc)

centered(
    doc,
    "Basic Education Certificate Mock Examination — Second Mock",
    space_before=10,
    space_after=2,
    size=13,
    shaded=True,
)
centered(doc, "MATHEMATICS  2&1", space_after=2)
centered(doc, "Essay and Objective: 2 hours", bold=False, space_after=8)

centered(doc, "INSTRUCTIONS TO CANDIDATES", space_before=14, space_after=4)
line(
    doc,
    "**Do not** open this booklet until you are told to do so. While you are waiting, read and "
    "observe the following instructions carefully.",
    italic=True,
    space_after=6,
)
line(
    doc,
    "Write your **name**, **index number** and **date of examination** in **ink** in the spaces "
    "provided above.",
    italic=True,
    space_after=6,
)
line(
    doc,
    "This booklet consists of **two papers**. Answer **Paper 2, which comes first**, in "
    "**your answer booklet** and **Paper 1** on your Objective Test answer sheet. "
    "**Paper 2** will last **1 hour** after which the answer booklet will be collected. "
    "**Do not start Paper 1** until you are told to do so. **Paper 1** will last **1 hour**.",
    italic=True,
    space_after=6,
)
line(
    doc,
    "The use of calculators is **not** allowed. Rough work may be done on the back of this booklet.",
    italic=True,
    space_after=6,
)
line(
    doc,
    "Any candidate who tears off **any** part of this question paper will be severely penalized. "
    "Whether you answer all the questions in this paper or not, hand in the **entire** question "
    "paper to the invigilator.",
    italic=True,
    space_after=6,
)

# ------------------------------------------------------------------ PAPER 2
centered(doc, "PAPER 2", space_before=16, space_after=0, size=13)
centered(doc, "ESSAY  ·  [60 MARKS]  ·  1 HOUR", space_after=6)
line(doc, "**Answer four questions only.**", space_after=1)
line(doc, "**All questions carry equal marks.**", space_after=1)
line(
    doc,
    "**All** working must be clearly shown. Marks will **not** be awarded for **correct** "
    "answers without corresponding working.",
    space_after=6,
)


def essay_q(
    doc,
    num: int,
    intro_or_None: str | None,
    parts: list[tuple[str, str | None, list[tuple[str, str]] | None]],
    picture_part: str | None = None,
    image_name: str | None = None,
    width_cm: float = 9.0,
) -> None:
    first_p = line(doc, "", space_before=14, space_after=2)
    r = first_p.add_run(f"{num}.  ")
    r.bold = True
    if intro_or_None:
        add_runs(first_p, intro_or_None)
    for letter, text, subs in parts:
        p = line(doc, "", indent=0.6, space_before=9, space_after=0)
        add_runs(p, f"({letter}) {text}" if text else f"({letter})")
        if picture_part == letter and image_name:
            line(doc, "", space_after=2)
            picture(doc, FIQ / image_name, width_cm)
            line(
                doc,
                "Diagram **not** drawn to scale.",
                italic=True,
                align=WD_ALIGN_PARAGRAPH.CENTER,
                space_after=4,
            )
        if subs is not None:
            for tag, stext in subs:
                sp = line(doc, "", indent=1.6, space_before=4, space_after=0)
                add_runs(sp, f"({tag}) {stext}")


# Q1: Venn Diagram & Standard Form
essay_q(
    doc,
    1,
    None,
    [
        (
            "a",
            "In a class of 40 learners, 25 like Mathematics (M), 20 like Science (S), and 5 like "
            "neither subject.",
            [
                ("i", "Illustrate the information on a Venn diagram."),
                ("ii", "Find the number of learners who like **both** subjects."),
                ("iii", "Find the number of learners who like **only one** subject."),
            ],
        ),
        (
            "b",
            "Evaluate (0.036 × 0.002) ÷ 0.0004, leaving your final answer in standard form.",
            None,
        ),
        (
            "c",
            "Given that P = 3 × 10⁵ and Q = 4.2 × 10⁴, evaluate 2P − Q, leaving your answer in "
            "standard form.",
            None,
        ),
    ],
)

# Q2: BODMAS & Indices
essay_q(
    doc,
    2,
    None,
    [
        (
            "a",
            "Using the order of operations (BODMAS), evaluate: (⅔ × ¼) + (⅖ ÷ 14/15).",
            None,
        ),
        (
            "b",
            "Find the value of x in the exponential equation: 8ˣ⁻¹ = 4ˣ⁺².",
            None,
        ),
        (
            "c",
            None,
            [
                ("i", "Simplify completely: (2m²n³)⁴ ÷ (8m⁵n⁷)."),
                ("ii", "Evaluate (125/64)⁻²/³ without using a calculator."),
            ],
        ),
    ],
)

# Q3: Change of Subject & Algebraic Expressions
essay_q(
    doc,
    3,
    None,
    [
        (
            "a",
            "Make x the subject of the relation: (2x + y)/3 = (z − x)/2.",
            None,
        ),
        (
            "b",
            "Using your answer in **(a)** above, find the value of x when y = 4 and z = 11.",
            None,
        ),
        (
            "c",
            "Make g the subject of the pendulum relation: T = 2π √(l/g).",
            None,
        ),
        (
            "d",
            "A rectangular route has length (x + 2) km and breadth (2x + 1) km. If its perimeter "
            "is 48 km, find the value of x.",
            None,
        ),
    ],
)

# Q4: Polygons & Angle Properties
essay_q(
    doc,
    4,
    None,
    [
        (
            "a",
            "In the diagram below, an irregular convex hexagon has interior angles 120°, "
            "(5x − 6)°, (4x + 14)°, 7x°, (8x − 8)° and 6x°.",
            [
                ("i", "Calculate the sum of the interior angles of the hexagon."),
                ("ii", "Find the value of x."),
                ("iii", "Calculate the size of the smallest interior angle of the hexagon."),
            ],
        ),
        (
            "b",
            "Each interior angle of a regular polygon is 135°.",
            [
                ("i", "Find the size of each exterior angle of the polygon."),
                ("ii", "Find the number of sides of the polygon and state its name."),
            ],
        ),
    ],
    picture_part="a",
    image_name="hexagon_angles_diagram.png",
    width_cm=7.8,
)

# Q5: Angles and Transversal
essay_q(
    doc,
    5,
    None,
    [
        (
            "a",
            "In the diagram below, AB and CD are parallel lines cut by a transversal EF at P and Q "
            "respectively, where ∠APQ = (3x + 15)°, ∠PQD = (2x + 35)° and ∠CQP = y°.",
            [
                ("i", "State the geometric relationship between ∠APQ and ∠PQD."),
                ("ii", "Find the value of x and hence calculate the size of ∠APQ."),
                ("iii", "Find the value of y."),
            ],
        ),
        (
            "b",
            "In a triangle, two interior opposite angles are 25° and (x + 15)°, and the exterior "
            "angle opposite to these two angles is (3x − 10)°.",
            [
                ("i", "Find the value of x."),
                ("ii", "Hence, calculate the size of the exterior angle."),
            ],
        ),
    ],
    picture_part="a",
    image_name="diagram_mockset2_transversal_parallel_ab_cd.png",
    width_cm=8.4,
)

# Q6: Geometric Construction
essay_q(
    doc,
    6,
    None,
    [
        (
            "a",
            "Using a ruler and a pair of compasses only,",
            [
                ("i", "construct triangle ABC such that |BC| = 9 cm, |AC| = 8 cm and |AB| = 6 cm;"),
                ("ii", "construct the perpendicular bisector of BC;"),
                (
                    "iii",
                    "construct the bisector of ∠ACB to meet the perpendicular bisector of BC at Y.",
                ),
            ],
        ),
        (
            "b",
            "Join B to Y and measure |BY| and |YC|.",
            None,
        ),
        (
            "c",
            "State the type of triangle BYC is, giving a reason for your answer.",
            None,
        ),
    ],
)

centered(doc, "END OF ESSAY TEST", bold=True, space_before=16)

# ------------------------------------------------------------------ PAPER 1
add_paper1_rubric(
    doc,
    duration_label="1 HOUR",
    sample_stem="If 3n + 2 = 8, find the value of n.",
    sample_options="A. 10       B. 6       C. 3       D. 2",
    sample_explanation=(
        "The correct answer is 2, which is lettered **D**, and therefore answer space **D** "
        "would be shaded."
    ),
    sample_shading="A ☐      B ☐      C ☐      D ☑",
    find_phrase="Find the **correct** option",
)

# Balanced 40-item key: 10 A, 10 B, 10 C, 10 D
KEY = list("BACD BCDA ABCD ABDC BCAD BDAC DABC DCBA CBDA BACD".replace(" ", ""))
assert len(KEY) == 40, len(KEY)
assert Counter(KEY) == {"A": 10, "B": 10, "C": 10, "D": 10}, Counter(KEY)

# Each item: (stem, [option_A, option_B, option_C, option_D]) matching KEY[i]
ITEMS: list[tuple[str, list[str]]] = [
    # 1 (B) - Standard Form
    (
        "Express 0.0000407 in standard form.",
        ["4.07 × 10⁻⁴", "4.07 × 10⁻⁵", "40.7 × 10⁻⁶", "4.07 × 10⁵"],
    ),
    # 2 (A) - Standard Form
    (
        "Express 648,000 in standard form.",
        ["6.48 × 10⁵", "6.48 × 10³", "64.8 × 10⁴", "6.48 × 10⁻⁵"],
    ),
    # 3 (C) - Standard Form
    (
        "Evaluate (4.8 × 10⁶) ÷ (1.2 × 10²), leaving your answer in standard form.",
        ["4.0 × 10³", "4.0 × 10⁸", "4.0 × 10⁴", "0.4 × 10⁴"],
    ),
    # 4 (D) - Standard Form
    (
        "Find the value of (2.3 × 10⁴) + (5 × 10³) in standard form.",
        ["7.3 × 10⁴", "2.35 × 10⁴", "2.8 × 10³", "2.8 × 10⁴"],
    ),
    # 5 (B) - Standard Form
    (
        "Write 3.05 × 10⁵ as an ordinary number.",
        ["30,500", "305,000", "3,050,000", "3,050"],
    ),
    # 6 (C) - Indices
    (
        "Simplify the expression: x⁷ × x⁻³ ÷ x².",
        ["x⁶", "x³", "x²", "x⁴"],
    ),
    # 7 (D) - Indices
    (
        "Evaluate (5x)⁰ + 5x⁰.",
        ["1", "5", "10", "6"],
    ),
    # 8 (A) - Indices
    (
        "Find the value of 27²/³.",
        ["9", "3", "18", "81"],
    ),
    # 9 (A) - Indices
    (
        "Solve for y if 3²ʸ⁻¹ = 27.",
        ["y = 2", "y = 3", "y = 1", "y = 4"],
    ),
    # 10 (B) - Indices
    (
        "Simplify (16a⁵b²) ÷ (4a²b⁻²).",
        ["4a³", "4a³b⁴", "4a⁷b⁰", "12a³b⁴"],
    ),
    # 11 (C) - Change of Subject
    (
        "Make x the subject of the relation y = 3x − 7.",
        ["x = (y − 7)/3", "x = 3y + 7", "x = (y + 7)/3", "x = (7 − y)/3"],
    ),
    # 12 (D) - Change of Subject
    (
        "Make t the subject of the formula v = u − at.",
        ["t = (v − u)/a", "t = (u + v)/a", "t = a(u − v)", "t = (u − v)/a"],
    ),
    # 13 (A) - Change of Subject
    (
        "Given that V = πr²h, express r in terms of V, π and h.",
        ["r = √(V / (πh))", "r = V / (πh)", "r = √((πh) / V)", "r = (V / (πh))²"],
    ),
    # 14 (B) - Change of Subject
    (
        "Make m the subject of the formula P = (m + 1) / (m − 2).",
        ["m = (2P − 1) / (P + 1)", "m = (2P + 1) / (P − 1)", "m = (P + 2) / (P − 1)", "m = (1 − 2P) / (P − 1)"],
    ),
    # 15 (D) - BODMAS
    (
        "Using BODMAS, evaluate 48 ÷ 6 + 5 × 2.",
        ["26", "13", "8", "18"],
    ),
    # 16 (C) - BODMAS
    (
        "Evaluate: ½ + ⅓ × ¾.",
        ["⅝", "5/12", "¾", "⅔"],
    ),
    # 17 (B) - BODMAS
    (
        "Evaluate: 24 − 3(5 − 2) + 6 ÷ 2.",
        ["12", "18", "21", "66"],
    ),
    # 18 (C) - BODMAS
    (
        "Evaluate: 2½ − (⅓ ÷ 2/9).",
        ["2⅓", "1½", "1", "3½"],
    ),
    # 19 (A) - Algebraic Expression
    (
        "Find the value of 12x + 9q when x = 11 and q = 3.",
        ["159", "141", "123", "169"],
    ),
    # 20 (D) - Algebraic Expression
    (
        "Sam has 5xy toffees and Joe has 20xy toffees. Find the difference between their toffees.",
        ["4xy", "25xy", "100xy", "15xy"],
    ),
    # 21 (B) - Algebraic Expression
    (
        "Expand and simplify: 3(2x + 1) − 2(x − 4).",
        ["4x − 5", "4x + 11", "8x + 11", "4x − 3"],
    ),
    # 22 (D) - Algebraic Expression
    (
        "Simplify: 5a²b + 3a²b − 2ab².",
        ["6a²b", "8a⁴b² − 2ab²", "10a²b²", "8a²b − 2ab²"],
    ),
    # 23 (A) - Venn Diagrams & Sets
    (
        "If A = {1, 2, 3, 4} and B = {3, 4, 5, 6}, find A ∩ B.",
        ["{3, 4}", "{1, 2, 3, 4, 5, 6}", "{1, 2}", "{5, 6}"],
    ),
    # 24 (C) - Venn Diagrams & Sets
    (
        "Which of the following sets of numbers is the **largest**?",
        ["{natural numbers}", "{whole numbers}", "{integers}", "{composite numbers}"],
    ),
    # 25 (D) - Venn Diagrams & Sets (with shaded Venn diagram)
    (
        "In the Venn diagram below, which set notation describes the shaded region?",
        ["A ∩ B", "A ∪ B", "A′ ∩ B", "A ∩ B′"],
    ),
    # 26 (A) - Venn Diagrams & Sets (linked diagram pair)
    (
        "How many learners speak **both** Ga and Twi?",
        ["17", "11", "28", "24"],
    ),
    # 27 (B) - Venn Diagrams & Sets (linked diagram pair)
    (
        "How many learners speak **only one** of the two languages?",
        ["11", "18", "28", "35"],
    ),
    # 28 (C) - Metric Conversion (Objective Question)
    (
        "Convert 2.5 km to metres.",
        ["25 m", "250 m", "2,500 m", "25,000 m"],
    ),
    # 29 (D) - Metric Conversion (Objective Question)
    (
        "Convert 2.5 m² to square centimetres (cm²).",
        ["250 cm²", "2,500 cm²", "250,000 cm²", "25,000 cm²"],
    ),
    # 30 (C) - Metric Conversion (Objective Question)
    (
        "Express 3.5 litres in cubic centimetres (cm³).",
        ["35 cm³", "350 cm³", "3,500 cm³", "35,000 cm³"],
    ),
    # 31 (B) - Metric Conversion (Objective Question)
    (
        "Convert 45,000 cm² to square metres (m²).",
        ["0.45 m²", "4.5 m²", "45 m²", "450 m²"],
    ),
    # 32 (A) - Angles and Transversal
    (
        "When a transversal intersects two parallel lines, the co-interior (allied) angles are",
        ["supplementary", "complementary", "equal", "reflex"],
    ),
    # 33 (C) - Angles and Transversal (with straight-line diagram)
    (
        "In the diagram below, PQR is a straight line. Find the value of x.",
        ["24", "34", "26", "39"],
    ),
    # 34 (B) - Angles and Transversal
    (
        "In an isosceles triangle XYZ, |XY| = |YZ| and ∠XYZ = 42°. Find the size of ∠YXZ.",
        ["42°", "69°", "59°", "138°"],
    ),
    # 35 (D) - Construction (with 30 deg diagram)
    (
        "In the diagram below, the construction shown is for constructing an angle of",
        ["60°", "45°", "90°", "30°"],
    ),
    # 36 (A) - Construction (with perpendicular bisector diagram)
    (
        "In the diagram below, the dashed line PQ constructed across line segment AB is the",
        [
            "perpendicular bisector of AB",
            "bisector of angle APB",
            "locus of points 4 cm from A",
            "parallel line to AB",
        ],
    ),
    # 37 (B) - Construction & Loci
    (
        "A point P moves in a plane such that it is always at an equal distance from two fixed "
        "points A and B. The locus of P is",
        [
            "a circle with centre A",
            "the perpendicular bisector of line AB",
            "the bisector of angle PAB",
            "two lines parallel to AB",
        ],
    ),
    # 38 (A) - Polygons
    (
        "Find the sum of the interior angles of a regular pentagon (5 sides).",
        ["540°", "360°", "720°", "180°"],
    ),
    # 39 (C) - Polygons (with pentagon diagram)
    (
        "In the diagram below, the interior angles of the pentagon are X, 2X, 3X, 4X and 5X. "
        "Find the value of X.",
        ["24°", "30°", "36°", "72°"],
    ),
    # 40 (D) - Polygons
    (
        "Find the number of sides of a regular polygon whose exterior angle is 30°.",
        ["6", "8", "10", "12"],
    ),
]
assert len(ITEMS) == 40, len(ITEMS)


def objective(
    num: int,
    stem: str,
    opts: list[str],
    image_name: str | None = None,
    ndts: bool = False,
    width: float = 7.2,
) -> None:
    stem_p = line(doc, "", space_before=8, space_after=2)
    num_run = stem_p.add_run(f"{num}.")
    num_run.bold = True
    add_runs(stem_p, f"  {stem}")
    if image_name:
        picture(doc, FIQ / image_name, width, space_before=2, space_after=2)
        if ndts:
            line(
                doc,
                "Diagram **not** drawn to scale.",
                italic=True,
                size=10,
                align=WD_ALIGN_PARAGRAPH.CENTER,
                space_after=2,
            )
    for j2, opt in enumerate("ABCD"):
        line(doc, f"{opt}. {opts[j2]}", indent=0.5, space_after=1, size=11)
    p1_key.append((num, KEY[num - 1]))


sec_body = doc.add_section(WD_SECTION.CONTINUOUS)
set_cols(sec_body, 2)
for sec in doc.sections:
    sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
    sec.top_margin, sec.bottom_margin = Cm(1.8), Cm(1.8)
    sec.left_margin, sec.right_margin = Cm(2.0), Cm(2.0)

for i, (stem, opts) in enumerate(ITEMS, start=1):
    if i == 25:
        objective(i, stem, opts, image_name="diagram_mockset2_venn_shaded_a_only.png", width=6.8)
    elif i == 26:
        line(
            doc,
            "*Use the Venn diagram below to answer questions **26** and **27**.*",
            italic=True,
            space_before=8,
            space_after=2,
        )
        line(
            doc,
            "The Venn diagram shows a class of 40 learners (μ = 40) and the number of learners "
            "who speak Ga or Twi.",
            space_after=2,
        )
        picture(doc, FIQ / "diagram_04_venn_two_sets.png", 6.8, space_before=2, space_after=2)
        objective(i, stem, opts)
    elif i == 33:
        objective(i, stem, opts, image_name="diagram_14_straight_line_angles.png", ndts=True)
    elif i == 35:
        objective(i, stem, opts, image_name="diagram_20_construction_30_degrees.png", width=6.6)
    elif i == 36:
        objective(i, stem, opts, image_name="diagram_26_perpendicular_bisector.png", width=6.8)
    elif i == 39:
        objective(i, stem, opts, image_name="diagram_11_polygon_interior_angles.png", ndts=True, width=6.6)
    else:
        objective(i, stem, opts)

sec_end = doc.add_section(WD_SECTION.CONTINUOUS)
set_cols(sec_end, 1)
centered(doc, "END OF PAPER", space_before=16)

page_number_header(doc.sections[0])
footer_code(doc.sections[0], code="26/030020/2&1/stx/nov/bece")

# Save Candidate-Only booklet before appending the teacher marking scheme
doc.save(OUT_CANDIDATES)
print("saved candidates:", OUT_CANDIDATES)

# ------------------------------------------------------------------ MARKING SCHEME
page_break(doc)
centered(doc, "MARKING SCHEME — FOR TEACHERS / INVIGILATORS ONLY", space_after=2)
centered(doc, "STARALEX BECE MATHEMATICS SECOND MOCK — NOVEMBER 2026", space_after=10)
line(
    doc,
    "(Method = **M1**, Accuracy = **A1**, Independent result = **B1**; −1 ou/wu or 2 dp, "
    "once only, per paper. Every question = 15 marks; candidates earn four questions × 15 "
    "= 60 marks on Paper 2.)",
    italic=True,
    space_after=8,
)

render_marking_scheme_p1_key(doc, p1_key)

line(doc, "", space_after=8)
centered(doc, "PAPER 2 — ESSAY (any four of the six questions × 15 marks = 60 marks)", space_after=6)
scheme = [
    (
        "Question 1 (15 marks)",
        [
            "1(a)(i) Venn diagram rectangle labelled U = 40, two overlapping circles M (25) and S (20) "
            "with regions (25 − x), x, (20 − x) and outside 5 — **B2**",
            "1(a)(ii) Forming equation: (25 − x) + x + (20 − x) + 5 = 40 (**M1**) → 50 − x = 40 (**M1**) "
            "→ **x = 10 learners** like both subjects (**A1**)",
            "1(a)(iii) M only = 25 − 10 = 15; S only = 20 − 10 = 10 (**M1**) → Only one subject "
            "= 15 + 10 = **25 learners** (**A1**)",
            "1(b) 0.036 = 3.6 × 10⁻², 0.002 = 2 × 10⁻³, 0.0004 = 4 × 10⁻⁴ (**M1**) → numerator "
            "= 7.2 × 10⁻⁵ (**A1**) → (7.2 ÷ 4) × 10⁻⁵⁻⁽⁻⁴⁾ (**M1**) = **1.8 × 10⁻¹** (**A1**)",
            "1(c) 2P = 2(3 × 10⁵) = 6.0 × 10⁵ (**B1**); matching powers: Q = 4.2 × 10⁴ = 0.42 × 10⁵ "
            "(**M1**) → 2P − Q = (6.0 − 0.42) × 10⁵ (**M1**) = **5.58 × 10⁵** (**A1**)",
        ],
    ),
    (
        "Question 2 (15 marks)",
        [
            "2(a) BODMAS multiplication first: ⅔ × ¼ = 2/12 = **⅙** (**M1 A1**); division second: "
            "⅖ ÷ 14/15 = ⅖ × 15/14 = **3/7** (**M1 A1**); addition last: ⅙ + 3/7 = (7 + 18)/42 "
            "= **25/42** (**M1 A1**)",
            "2(b) Expressing in base 2: 8 = 2³ and 4 = 2² (**M1**) → (2³)ˣ⁻¹ = (2²)ˣ⁺² → 2³ˣ⁻³ = 2²ˣ⁺⁴ "
            "(**M1**); equating powers: 3x − 3 = 2x + 4 (**M1**) → **x = 7** (**A1**)",
            "2(c)(i) Numerator: 2⁴ m²ˣ⁴ n³ˣ⁴ = 16m⁸n¹² (**M1**) → (16 ÷ 8)m⁸⁻⁵n¹²⁻⁷ (**M1**) "
            "= **2m³n⁵** (**A1**)",
            "2(c)(ii) Negative index flips fraction: (64/125)²/³ (**M1**) → cube root first: "
            "(³√64 / ³√125)² = (4/5)² = **16/25** (**A1**)",
        ],
    ),
    (
        "Question 3 (15 marks)",
        [
            "3(a) Cross-multiplying: 2(2x + y) = 3(z − x) (**M1**) → 4x + 2y = 3z − 3x (**A1**); "
            "collecting x terms: 4x + 3x = 3z − 2y → 7x = 3z − 2y (**M1**) → **x = (3z − 2y)/7** (**A1**)",
            "3(b) Substituting y = 4, z = 11: x = (3(11) − 2(4))/7 = (33 − 8)/7 (**M1**) "
            "= **25/7** or **3⁴/₇** (**A1**)",
            "3(c) Divide by 2π: T/(2π) = √(l/g) (**M1**); square both sides: T²/(4π²) = l/g (**M1**); "
            "rearrange for g: **g = 4π²l / T²** (**M1 A1**)",
            "3(d) Perimeter formula: 2[(x + 2) + (2x + 1)] = 48 (**M1**) → 2(3x + 3) = 48 (**M1**) "
            "→ 6x + 6 = 48 → 6x = 42 (**M1**) → **x = 7 km** (**A1 B1**)",
        ],
    ),
    (
        "Question 4 (15 marks)",
        [
            "4(a)(i) Sum of interior angles of hexagon (n = 6): S = (6 − 2) × 180° = 4 × 180° "
            "= **720°** (**M1 A1**)",
            "4(a)(ii) Forming equation: 120 + (5x − 6) + (4x + 14) + 7x + (8x − 8) + 6x = 720 (**M1**) "
            "→ 30x + 120 = 720 (**A1**) → 30x = 600 (**M1**) → **x = 20** (**A1**)",
            "4(a)(iii) Remaining angles: 5(20) − 6 = **94°**, 4(20) + 14 = **94°**, 7(20) = **140°**, "
            "8(20) − 8 = **152°**, 6(20) = **120°** (**M1 A1**); smallest interior angle = **94°** (**A1**)",
            "4(b)(i) Exterior angle = 180° − 135° = **45°** (**M1 A1**)",
            "4(b)(ii) Number of sides n = 360° ÷ 45° = **8 sides** (**M1 A1**); name: **Octagon** (**B2**)",
        ],
    ),
    (
        "Question 5 (15 marks)",
        [
            "5(a)(i) ∠APQ and ∠PQD are **alternate angles** (and are equal) — **B2**",
            "5(a)(ii) Equating alternate angles: 3x + 15 = 2x + 35 (**M1**) → 3x − 2x = 35 − 15 "
            "(**M1**) → **x = 20** (**A1**); ∠APQ = 3(20)° + 15° = **75°** (**M1 A1**)",
            "5(a)(iii) Angles on straight line CD (or co-interior angles): y + 75 = 180 (**M1**) "
            "→ **y = 105** (**A1 B1**)",
            "5(b)(i) Exterior angle theorem: 25 + (x + 15) = 3x − 10 (**M1**) → x + 40 = 3x − 10 "
            "(**M1**) → 2x = 50 → **x = 25** (**A1**)",
            "5(b)(ii) Exterior angle = 3(25)° − 10° = **65°** (check: 25° + 40° = 65°) — **M1 A1 B1**",
        ],
    ),
    (
        "Question 6 (15 marks)",
        [
            "6(a)(i) Base |BC| = 9 cm drawn; arcs of 8 cm from C and 6 cm from B intersecting at A; "
            "triangle ABC completed with construction arcs visible — **M2 A2**",
            "6(a)(ii) Perpendicular bisector of BC constructed with equal-radius arcs (> 4.5 cm) "
            "above and below BC from B and C — **M2 A1**",
            "6(a)(iii) Angle bisector of ∠ACB constructed with arcs cutting AC and BC and second "
            "equal-radius arc pair meeting, ruled to intersect perpendicular bisector at Y — **M2 A1**",
            "6(b) Line BY joined; measured lengths **|BY| = 4.8 cm (±0.1 cm)** and "
            "**|YC| = 4.8 cm (±0.1 cm)** — **B1 B1**",
            "6(c) Triangle BYC is an **isosceles triangle** (**B1**) because point Y lies on the "
            "**perpendicular bisector of BC** and is therefore equidistant from B and C (|BY| = |YC|) — **B2**",
        ],
    ),
]
render_marking_scheme_sections(doc, scheme)

line(doc, "", space_after=8)
centered(doc, "PAPER 1 — WORKING NOTES (selected items)", space_after=6)
notes = [
    "1. Move decimal 5 places right after 4 → **4.07 × 10⁻⁵** (B).",
    "4. Match powers of 10: 5 × 10³ = 0.5 × 10⁴ → (2.3 + 0.5) × 10⁴ = **2.8 × 10⁴** (D).",
    "7. (5x)⁰ = 1 and 5x⁰ = 5(1) = 5 → 1 + 5 = **6** (D).",
    "8. 27²/³ = (³√27)² = 3² = **9** (A).",
    "10. (16 ÷ 4) a⁵⁻² b²⁻⁽⁻²⁾ = **4a³b⁴** (B).",
    "14. P(m − 2) = m + 1 → Pm − 2P = m + 1 → m(P − 1) = 2P + 1 → **m = (2P + 1)/(P − 1)** (B).",
    "16. Multiply first (BODMAS): ⅓ × ¾ = ¼ → ½ + ¼ = **¾** (C).",
    "18. Divide first: ⅓ ÷ 2/9 = ⅓ × 9/2 = 1½ → 2½ − 1½ = **1** (C).",
    "25. Left crescent of A excluding overlap with B = A only = **A ∩ B′** (D).",
    "27. Learners who speak only one language = Ga only (11) + Twi only (7) = **18** (B).",
    "29. 1 m = 100 cm → 1 m² = 10,000 cm² → 2.5 × 10,000 = **25,000 cm²** (D).",
    "33. Angles on a straight line: x + 102 + 2x = 180 → 3x = 78 → **x = 26** (C).",
    "35. Three arc sets (60° equilateral arc then bisected) = **30°** (D).",
    "39. Pentagon interior sum = (5 − 2) × 180° = 540° → 15X = 540° → **X = 36°** (C).",
]
for pt_ in notes:
    p = line(doc, "", indent=0.8, space_after=1)
    add_runs(p, "• " + pt_)

doc.save(OUT)
print("saved:", OUT)

# Also save standalone Teacher Marking Scheme .docx
ms_doc = new_waec_doc()
page_number_header(ms_doc.sections[0])
footer_code(ms_doc.sections[0], code="26/030020/2&1/stx/nov/bece/ms")
centered(ms_doc, "MARKING SCHEME — FOR TEACHERS / INVIGILATORS ONLY", space_after=2)
centered(ms_doc, "STARALEX BECE MATHEMATICS SECOND MOCK — NOVEMBER 2026", space_after=10)
line(
    ms_doc,
    "(Method = **M1**, Accuracy = **A1**, Independent result = **B1**; −1 ou/wu or 2 dp, "
    "once only, per paper. Every question = 15 marks; candidates earn four questions × 15 "
    "= 60 marks on Paper 2.)",
    italic=True,
    space_after=8,
)
render_marking_scheme_p1_key(ms_doc, p1_key)
line(ms_doc, "", space_after=8)
centered(ms_doc, "PAPER 2 — ESSAY (any four of the six questions × 15 marks = 60 marks)", space_after=6)
render_marking_scheme_sections(ms_doc, scheme)
line(ms_doc, "", space_after=8)
centered(ms_doc, "PAPER 1 — WORKING NOTES (selected items)", space_after=6)
for pt_ in notes:
    p = line(ms_doc, "", indent=0.8, space_after=1)
    add_runs(p, "• " + pt_)
ms_doc.save(OUT_MARKING_SCHEME)
print("saved marking scheme:", OUT_MARKING_SCHEME)
counts = Counter(k for _, k in p1_key)
print("Paper 1 key:", " ".join(f"{n}{k}" for n, k in p1_key))
print("key counts:", dict(counts))
assert dict(counts) == {"A": 10, "B": 10, "C": 10, "D": 10}

inline_shapes = sum(1 for r in doc.part.rels.values() if "image" in r.reltype)
print("embedded images:", inline_shapes)
assert inline_shapes == 9, f"expected 9 embedded images (2 essay + 6 objective diagrams + logo), got {inline_shapes}"
print("build checks passed")
