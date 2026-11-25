# -*- coding: utf-8 -*-
"""
Build the Staralex BECE Computing Second Mock (Paper 2 & Paper 1) as .docx.

Covers strictly the 6 topics taught for Mock 2 (from the teacher's lesson notebook
and Staralex Computing B7-B9 lessons, stopping at Q17 of Lesson 04):
  1. Part of the File Explorer (Address bar, Search box, Navigation pane, File/folder view)
  2. Quantum Computing (Qubit, Superposition, Entanglement, Google Sycamore 54/53 qubits,
     200 seconds vs 10,000 years, Quantum supremacy, Optical computer)
  3. Perceptual Computing & E-Paper / E-Reader up to Lesson 04 Q17 (Facial recognition,
     Gesture control, Voice processing, E-Paper, E-reader Figure 1 parts A-E & speaker D,
     Wearable display — NO device drivers or plug-and-play)
  4. Files and Folders (Definitions, creating folders, Rename, Cut/Copy/Paste, Recycle Bin)
  5. Part of Desktop (Wallpaper, Icons, Taskbar)
  6. Part of Taskbar (Start button, Programs area / taskbar buttons, System tray /
     Notification area)

Questions use the direct, clear lesson phrasing (e.g. 'What is a qubit?', 'What is
perceptual computing?', 'Which part of the e-reader in Figure 1 supports a learner
who cannot read small text?') so students are never confused.
"""
from __future__ import annotations

import random
import sys
from collections import Counter
from pathlib import Path

from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt

TOOLS_DIR = Path(__file__).resolve().parents[4] / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from waec_mock_docx import (  # noqa: E402
    add_paper1_rubric,
    add_runs,
    centered,
    dotted_rows as _dotted_rows,
    footer_code,
    line,
    new_waec_doc,
    nil_borders,
    page_break,
    page_number_header,
    picture,
    render_balanced_objectives,
    render_marking_scheme_p1_key,
    render_marking_scheme_sections,
    right_marks,
    set_cols,
)

HERE = Path(__file__).resolve().parent
FIQ = HERE / "diagrams"
OUT = HERE / "Staralex_Computing_Mock2_2027_Paper1_and_2.docx"
OUT_CANDIDATES = HERE / "Staralex_Computing_Mock2_2027_Candidates_Paper1_and_2.docx"
OUT_MARKING_SCHEME = HERE / "Staralex_Computing_Mock2_2027_Marking_Scheme.docx"

SUB_ROWS = {1: 2, 2: 2, 3: 3, 4: 3, 5: 4}

# ----------------------------------------------------------------------------- essay data
# question = (intro_text_or_None, intro_is_part_a, groups)
#   group = (letter, letter_text_or_None, subs_or_None, leaf_mark_or_None, image_info_or_None)
ESSAY = [
    # Q1 — Compulsory [24 marks]: E-Reader (Figure 1) + File Explorer, Desktop & Taskbar (Figure 2)
    (
        "Study **Figure 1** and **Figure 2** carefully and use them to answer the questions that follow.",
        False,
        [
            (
                "a",
                "**Figure 1** shows a portable electronic reading device used in the lesson.",
                [
                    ("i", 2, "What is the name of the device shown in **Figure 1**?"),
                    ("ii", 5, "Name the parts of the device labelled **A, B, C, D** and **E** in **Figure 1**."),
                    (
                        "iii",
                        3,
                        "Which part of the e-reader in **Figure 1** supports a learner who cannot "
                        "read small text, and why?",
                    ),
                ],
                None,
                ("figure_01_ereader_parts.png", 6.2, "*Figure 1: An e-reader with parts labelled A to E.*"),
            ),
            (
                "b",
                "**Figure 2** shows a Windows **desktop** with an open **File Explorer** window "
                "(labelled **P, Q, R, S**) and the **taskbar** at the bottom (labelled **T, U, V**).",
                [
                    ("i", 4, "Name the parts of the **File Explorer** window labelled **P, Q, R** and **S**."),
                    ("ii", 4, "State the function of part **P** and part **Q** in the File Explorer window."),
                ],
                None,
                (
                    None,
                    0.0,
                    "*Figure 2: [Insert File Explorer and Taskbar image here]*",
                ),
            ),
            (
                "c",
                None,
                [
                    ("i", 3, "Name the parts of the **taskbar** labelled **T, U** and **V** in **Figure 2**."),
                    ("ii", 3, "Mention **three** main parts of the computer **desktop**."),
                ],
                None,
                None,
            ),
        ],
    ),
    # Q2 — Quantum Computing [12 marks]
    (
        None,
        False,
        [
            (
                "a",
                None,
                [
                    ("i", 2, "What is **quantum computing**?"),
                    ("ii", 2, "What is a **qubit**?"),
                    ("iii", 2, "State the main difference between a **classical bit** and a **quantum qubit**."),
                ],
                None,
                None,
            ),
            (
                "b",
                None,
                [
                    ("i", 2, "What is **superposition** in quantum computing?"),
                    ("ii", 2, "What is **quantum entanglement**?"),
                ],
                None,
                None,
            ),
            (
                "c",
                "Mention **two** real-world fields that will benefit from quantum computing and "
                "next-generation supercomputing.",
                None,
                2,
                None,
            ),
        ],
    ),
    # Q3 — Perceptual Computing, E-Paper & Wearable Displays (up to Lesson 04 Q17) [12 marks]
    (
        None,
        False,
        [
            (
                "a",
                None,
                [
                    ("i", 2, "What is **perceptual computing**?"),
                    ("ii", 2, "What is **facial recognition**? State **one** everyday use of it."),
                    ("iii", 2, "What is **gesture control**? Give **one** example of gesture control in real life."),
                ],
                None,
                None,
            ),
            (
                "b",
                None,
                [
                    ("i", 2, "What is **E-Paper** (electronic paper)?"),
                    ("ii", 2, "State **two** advantages of E-Paper over a normal LCD phone screen for reading."),
                ],
                None,
                None,
            ),
            (
                "c",
                "What is a **wearable display**? Give **one** example.",
                None,
                2,
                None,
            ),
        ],
    ),
    # Q4 — Files and Folders & File Management [12 marks]
    (
        None,
        False,
        [
            (
                "a",
                None,
                [
                    ("i", 2, "What is a **file**?"),
                    ("ii", 2, "What is a **folder**?"),
                    ("iii", 2, "Why do we organise files into folders?"),
                ],
                None,
                None,
            ),
            (
                "b",
                None,
                [
                    ("i", 2, "What is an **operating system**? Give **one** example of an operating system."),
                    ("ii", 2, "What is **hardware**?"),
                    ("iii", 2, "What is **software**?"),
                ],
                None,
                None,
            ),
        ],
    ),
    # Q5 — Basic ICT Definitions: Computer, Types of Computer, Input & Output Devices [12 marks]
    (
        None,
        False,
        [
            (
                "a",
                None,
                [
                    ("i", 2, "What is a **computer**?"),
                    ("ii", 2, "Mention **four** types of computers."),
                ],
                None,
                None,
            ),
            (
                "b",
                None,
                [
                    ("i", 2, "What is an **input device**?"),
                    ("ii", 2, "Mention **four** examples of input devices."),
                ],
                None,
                None,
            ),
            (
                "c",
                None,
                [
                    ("i", 2, "What is an **output device**?"),
                    ("ii", 2, "Mention **four** examples of output devices."),
                ],
                None,
                None,
            ),
        ],
    ),
]


# ----------------------------------------------------------------------------- objectives (40 items)
# (stem, [correct option FIRST, distractor1, distractor2, distractor3])
OBJECTIVES: list[tuple[str, list[str]]] = [
    # Quantum Computing & Next-Generation Computers (8 items — Lesson 01)
    (
        "What is a **qubit** in quantum computing?",
        [
            "the basic unit of information in a quantum computer that can represent 0 and 1 simultaneously",
            "a physical cable used to connect a monitor to the system unit",
            "a classical binary digit that holds only 0 or 1 at any single moment",
            "a temporary folder that stores deleted files on the desktop",
        ],
    ),
    (
        "In quantum computing, what is **superposition**?",
        [
            "a quantum property that allows a qubit to exist in multiple states (0 and 1) at once",
            "the process of dividing a hard disk into two separate logical drives",
            "arranging desktop icons in alphabetical order",
            "switching a transistor completely off to represent zero",
        ],
    ),
    (
        "What is **quantum entanglement**?",
        [
            "a phenomenon where two or more qubits become linked so the state of one dictates the other",
            "a tangle of electrical power cables behind a computer workstation",
            "connecting a keyboard and a mouse to a USB port",
            "saving the same document inside two different folders",
        ],
    ),
    (
        "How many **physical qubits** were built into the **Google Sycamore** quantum processor?",
        ["54 qubits", "12 qubits", "100 qubits", "8 qubits"],
    ),
    (
        "During Google Sycamore's milestone demonstration, how many qubits were fully **operational**?",
        ["53 qubits", "54 qubits", "200 qubits", "10 qubits"],
    ),
    (
        "How long did it take the **Google Sycamore** processor to complete its benchmark task that "
        "would take a classical supercomputer 10,000 years?",
        ["200 seconds", "200 hours", "10,000 seconds", "54 minutes"],
    ),
    (
        "What is **quantum supremacy** (also called quantum advantage)?",
        [
            "the milestone where a quantum device solves a calculation no classical computer can complete in a feasible time",
            "upgrading a computer operating system from Windows 10 to Windows 11",
            "using a classical supercomputer to type word processing documents",
            "replacing an LCD monitor with a projector in a classroom",
        ],
    ),
    # Perceptual Computing, E-Paper & E-Reader up to Lesson 04 Q17 (7 items — Lesson 04)
    (
        "What is **perceptual computing**?",
        [
            "the use of computers that perceive the user through human senses such as face, voice and gestures",
            "the use of only a keyboard and mouse to enter text into a computer",
            "printing paper copies of documents using an impact printer",
            "storing backup files on a USB flash drive",
        ],
    ),
    (
        "What is **facial recognition**?",
        [
            "technology that identifies a person by measuring the unique shapes and distances of features of the face",
            "a program that checks spelling mistakes in a typed document",
            "a loudspeaker that reads text aloud to a learner",
            "a camera used only for printing passport photographs on paper",
        ],
    ),
    (
        "What is **gesture control** in perceptual computing?",
        [
            "commanding a computer using movements of the hand, arm or body instead of touching a keyboard or mouse",
            "pressing Ctrl + C and Ctrl + V on the computer keyboard",
            "clicking the right mouse button to open a context menu",
            "typing a password to unlock a desktop computer",
        ],
    ),
    (
        "When a computer takes in spoken words, understands the request and carries out a task, it is "
        "performing",
        ["voice processing", "word wrapping", "disk partitioning", "file compression"],
    ),
    (
        "What is **E-Paper** (electronic paper)?",
        [
            "a display technology that reflects light like real printed paper, produces no glare in sunlight and uses very little power",
            "ordinary A4 paper used inside a laser printer",
            "a shiny television screen that emits strong blue light",
            "a magnetic disk inside a hard disk drive",
        ],
    ),
    (
        "What is an **e-reader**?",
        [
            "a small, light device with an E-Paper screen designed mainly for storing and reading electronic books",
            "a machine that scans barcodes in a supermarket",
            "a printer that embosses raised dots on paper",
            "a program used to browse websites on the Internet",
        ],
    ),
    (
        "Which part of the **e-reader** supports a learner who cannot read small text by reading the "
        "text aloud through text-to-speech output?",
        ["the speaker", "the power button", "the page-turn button", "the E-Paper casing"],
    ),
    # Part of the File Explorer (5 items)
    (
        "Which Windows tool is used to locate, view and manage files and folders on a computer?",
        ["File Explorer", "Calculator", "Paint", "Sound Recorder"],
    ),
    (
        "What is the keyboard shortcut used to open **File Explorer** directly in Windows?",
        ["Windows key + E", "Ctrl + S", "Alt + F4", "Ctrl + P"],
    ),
    (
        "In **File Explorer**, which part shows the location (path) of the folder you are currently "
        "working in?",
        ["address bar", "scroll bar", "title bar", "taskbar"],
    ),
    (
        "In **File Explorer**, which part allows a learner to type a name to find a file or folder "
        "inside the current folder?",
        ["search box", "status bar", "minimize button", "wallpaper"],
    ),
    (
        "In **File Explorer**, the left-hand pane that gives quick access to common folders such as "
        "**Desktop**, **Downloads** and **Documents** is called the",
        ["navigation pane", "system tray", "notification area", "screen saver"],
    ),
    # Files and Folders (5 items — Grade 7 Lesson 01 & Grade 9 Lesson 02)
    (
        "What is a **file** on a computer?",
        [
            "a named collection of related data stored on a computer, such as a document, picture or song",
            "a plastic cover used to protect the keyboard from dust",
            "the background picture displayed on the monitor screen",
            "a physical cable that connects the mouse to the system unit",
        ],
    ),
    (
        "What is a **folder** on a computer?",
        [
            "a container that stores and organises related files and other folders together",
            "a moving arrow that follows the mouse on the screen",
            "an electronic chip inside a quantum computer",
            "a button used to turn the computer completely off",
        ],
    ),
    (
        "How do you **rename** a file or folder on a Windows computer?",
        [
            "right-click the file or folder, choose Rename, type the new name and press Enter",
            "drag the file or folder into the Recycle Bin",
            "press Ctrl + P on the keyboard",
            "unplug the monitor from the power socket",
        ],
    ),
    (
        "What is the difference between **Cut** (Ctrl + X) and **Copy** (Ctrl + C) when managing files?",
        [
            "Cut removes the file from its original place while Copy leaves the original file in place",
            "Cut creates two copies of the file while Copy deletes the file",
            "Cut renames the file while Copy prints the file on paper",
            "Cut shuts down the computer while Copy restarts it",
        ],
    ),
    (
        "Where do deleted files and folders go on a Windows computer?",
        ["Recycle Bin", "Address bar", "System tray", "Start menu"],
    ),
    # Part of Desktop: wallpaper, icons, taskbar (6 items — Grade 7 Lesson 01 & Grade 9 Lesson 04)
    (
        "What is the **computer desktop**?",
        [
            "the main screen that appears after booting, where icons, wallpaper and the taskbar are displayed",
            "the wooden table on which the computer monitor stands in the laboratory",
            "the internal memory chip mounted on the motherboard",
            "a printed sheet of paper produced by a printer",
        ],
    ),
    (
        "What is an **icon** on the computer desktop?",
        [
            "a small picture on the desktop that represents a program, a file or a folder",
            "the background colour behind the taskbar",
            "a cable that supplies electricity to the computer",
            "a fan that cools the processor inside the system unit",
        ],
    ),
    (
        "What is **wallpaper** on a computer desktop?",
        [
            "the background picture or colour displayed behind the icons on the desktop",
            "a paper poster pasted on the wall of the computer laboratory",
            "a small arrow that moves when you move the mouse",
            "a folder that stores deleted documents temporarily",
        ],
    ),
    (
        "Which of the following items is **not** a feature on the computer desktop?",
        ["Cursor", "Icon", "Wallpaper", "Taskbar"],
    ),
    (
        "The long horizontal bar at the bottom of the Windows desktop that holds the Start button, "
        "open programs and the system tray is called the",
        ["taskbar", "title bar", "address bar", "scroll bar"],
    ),
    # Part of Taskbar: system tray, notification area, programs (5 items)
    (
        "Which part of the **taskbar** is located at the far right corner and displays the clock, "
        "volume icon, network icon and battery status?",
        ["system tray", "Start button", "navigation pane", "desktop wallpaper"],
    ),
    (
        "On the Windows taskbar, the **system tray** is also known as the",
        ["notification area", "address bar", "Recycle Bin", "title bar"],
    ),
    (
        "What is the purpose of the **taskbar program buttons** in Windows?",
        [
            "they give quick access to open programs and pinned applications",
            "they permanently delete files from the hard disk drive",
            "they change the physical size of the computer monitor",
            "they cool down the central processing unit",
        ],
    ),
    (
        "What is the **Start button** on the Windows taskbar used for?",
        [
            "opening installed programs, search, settings and power options",
            "showing the path of the current folder in File Explorer",
            "holding deleted files before they are restored",
            "adjusting the paper tray of a printer",
        ],
    ),
    (
        "The primary location to find **All Programs** that have been installed on the computer is "
        "through the",
        ["Start menu", "system tray", "notification area", "Recycle Bin"],
    ),
    # Basic ICT Definitions: Computer, Types of Computer, Hardware/Software, OS, Input & Output (6 items)
    (
        "What is a **computer**?",
        [
            "an electronic machine that takes data in, processes it and gives results out",
            "a wooden desk used for writing notes in the classroom",
            "a paper file used to keep printed school reports",
            "an ordinary bulb that lights up the computer laboratory",
        ],
    ),
    (
        "Which of the following types of computers is the **largest, fastest and most powerful**, used "
        "for weather forecasting and advanced scientific research?",
        ["Supercomputer", "Microcomputer", "Smartphone", "E-reader"],
    ),
    (
        "Any physical part of a computer system that you can see and touch is referred to as",
        ["hardware", "software", "operating system", "file extension"],
    ),
    (
        "What is an **operating system**?",
        [
            "the main system software that runs the computer and manages hardware and all other programs",
            "a physical cable that connects the keyboard to the system unit",
            "a plastic cover placed over the monitor to keep away dust",
            "a printed textbook used to teach computing in school",
        ],
    ),
    (
        "Which of the following is an **input device** used to enter data and commands into a computer?",
        ["Keyboard", "Monitor", "Printer", "Loudspeaker"],
    ),
    (
        "Which of the following is an **output device** that displays processed information from a computer?",
        ["Monitor", "Mouse", "Microphone", "Barcode scanner"],
    ),
]
assert len(OBJECTIVES) == 40, len(OBJECTIVES)

# ----------------------------------------------------------------------------- build
rng = random.Random(20271125)
p1_key: list[tuple[int, str]] = []
doc = new_waec_doc()

# ------------------------------------------------------------------ cover
box = doc.add_table(rows=1, cols=2)
box.alignment = WD_TABLE_ALIGNMENT.CENTER
box.style = "Table Grid"
c_code, c_fields = box.rows[0].cells
c_code.width, c_fields.width = Cm(8.4), Cm(10.6)
nil_borders(c_fields)

code_lines = [
    ("1001027 / 2&1  ·  BECE", False),
    ("NOVEMBER 2026  ·  STARALEX SECOND MOCK", True),
    ("COMPUTING  2&1", True),
    ("Essay and Objective", False),
    ("2 hours", False),
]
for t, bold in code_lines:
    p = c_code.paragraphs[0] if t == code_lines[0][0] else c_code.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run(t)
    r.bold = bold

for i, label in enumerate(["Full Name:", "Index Number:", "Signature:", "Date of Examination:"]):
    p = c_fields.paragraphs[0] if i == 0 else c_fields.add_paragraph()
    p.paragraph_format.space_after = Pt(8)
    r = p.add_run(label + "  " + "." * (34 - len(label)))
    r.font.size = Pt(11)

line(doc, "", space_after=6)
centered(doc, "STARALEX SCHOOL COMPLEX", space_after=2)
centered(doc, "Basic Education Certificate Mock Examination — Second Mock", space_after=10)

centered(doc, "INSTRUCTIONS TO CANDIDATES", space_before=18, space_after=4)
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
    "**this booklet** in the spaces provided and **Paper 1** on your Objective Test answer "
    "sheet. **Paper 2** will last **1 hour 15 minutes** after which it will be collected. "
    "**Do not start Paper 1** until you are told to do so. **Paper 1** will last **45 minutes**.",
    italic=True,
    space_after=6,
)
line(
    doc,
    "Any candidate who tears off **any** part of this question paper will be severely penalized.",
    italic=True,
    space_after=6,
)
line(
    doc,
    "Whether you answer all the questions in this paper or not, hand in the **entire** question "
    "paper to the invigilator.",
    italic=True,
    space_after=6,
)

ex = doc.add_table(rows=3, cols=2)
ex.alignment = WD_TABLE_ALIGNMENT.CENTER
ex.style = "Table Grid"
hdr = ex.rows[0].cells
hdr[0].merge(hdr[1]).paragraphs[0].add_run("For Examiner's Use Only").bold = True
ex.rows[1].cells[0].paragraphs[0].add_run("Question Number").bold = True
ex.rows[1].cells[1].paragraphs[0].add_run("Mark").bold = True
ex.rows[2].cells[0].paragraphs[0].add_run("TOTAL").bold = True
ex.rows[1].height = Cm(4.2)
for row in ex.rows:
    for cell in row.cells:
        cell.width = Cm(6.0)
        for p in cell.paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER

# ------------------------------------------------------------------ PAPER 2
centered(doc, "PAPER 2", space_before=20, space_after=0, size=13)
centered(doc, "ESSAY  ·  [60 MARKS]  ·  1 HOUR 15 MINUTES", space_after=8)
line(doc, "**SECTION A  [24 MARKS]**", space_after=2)
line(doc, "Answer **Question 1** [Compulsory].", italic=True, space_after=8)


def dotted_rows(n: int, indent: float = 1.5) -> None:
    _dotted_rows(doc, n, indent=indent)


def render_question(num: int, intro: str | None, intro_is_a: bool, groups) -> None:
    first_p = line(doc, "", space_before=14, space_after=2)
    r = first_p.add_run(f"{num}.  ")
    r.bold = True
    if intro:
        add_runs(first_p, intro)
    for letter, text, subs, leaf_mark, img_info in groups:
        covers = intro_is_a and letter == "a"
        if subs:
            if not covers:
                p = line(doc, "", indent=0.6, space_before=10, space_after=0)
                if text:
                    add_runs(p, f"({letter}) {text}")
                else:
                    p.add_run(f"({letter})")
            if img_info:
                img_file, width_cm, caption_text = img_info
                if img_file:
                    picture(doc, FIQ / img_file, width_cm, space_before=4, space_after=2)
                else:
                    # Leave clean blank space for manual image insertion in Word
                    for _ in range(7):
                        line(doc, "", space_before=6, space_after=6)
                line(
                    doc,
                    caption_text,
                    italic=True,
                    align=WD_ALIGN_PARAGRAPH.CENTER,
                    space_after=4,
                    size=10.5,
                )
            for tag, marks, stext in subs:
                p = line(doc, "", indent=1.6, space_before=5, space_after=0)
                add_runs(p, f"({tag}) {stext}")
                dotted_rows(SUB_ROWS.get(marks, 2))
            right_marks(doc, f"[{sum(m for _, m, _ in subs)} marks]")
        else:
            p = line(doc, "", indent=0.6, space_before=10, space_after=0)
            add_runs(p, f"({letter}) {text}")
            if img_info:
                img_file, width_cm, caption_text = img_info
                if img_file:
                    picture(doc, FIQ / img_file, width_cm, space_before=4, space_after=2)
                else:
                    # Leave clean blank space for manual image insertion in Word
                    for _ in range(7):
                        line(doc, "", space_before=6, space_after=6)
                line(
                    doc,
                    caption_text,
                    italic=True,
                    align=WD_ALIGN_PARAGRAPH.CENTER,
                    space_after=4,
                    size=10.5,
                )
            dotted_rows(max(2, leaf_mark or 2))
            right_marks(doc, f"[{leaf_mark} marks]" if leaf_mark != 1 else "[1 mark]")


for q_idx, (intro, intro_is_a, groups) in enumerate(ESSAY, start=1):
    if q_idx == 2:
        centered(doc, "SECTION B  [36 MARKS]", space_before=18, space_after=0)
        line(doc, "Answer **three** questions only from this section.", italic=True, space_after=4)
    render_question(q_idx, intro, intro_is_a, groups)

centered(doc, "END OF SECTION B", bold=True, space_before=16)

# ------------------------------------------------------------------ PAPER 1
add_paper1_rubric(
    doc,
    duration_label="45 MINUTES",
    sample_stem="Which of the following is an example of an input device?",
    sample_options="A. Monitor       B. Printer       C. Keyboard       D. Speaker",
    sample_explanation=(
        "The correct answer is **Keyboard**, which is lettered **C**, and therefore answer space "
        "**C** would be shaded."
    ),
)
render_balanced_objectives(doc, OBJECTIVES, rng, p1_key)

page_number_header(doc.sections[0])
footer_code(doc.sections[0], code="26/1001027/2&1/stx/nov/bece")

def _save_safe(document, target_path: Path, label: str) -> None:
    try:
        document.save(target_path)
        print(f"saved {label}:", target_path)
    except PermissionError:
        alt = target_path.with_stem(target_path.stem + "_updated")
        document.save(alt)
        print(f"note: {target_path.name} is open in Word; saved updated copy to {alt}")


# Save Candidate-Only booklet before appending the teacher marking scheme
_save_safe(doc, OUT_CANDIDATES, "candidates")

# ------------------------------------------------------------------ MARKING SCHEME
page_break(doc)
sect_ms = doc.add_section(WD_SECTION.CONTINUOUS)
set_cols(sect_ms, 1)

centered(doc, "MARKING SCHEME — FOR TEACHERS / INVIGILATORS ONLY", space_after=2)
centered(doc, "STARALEX BECE COMPUTING SECOND MOCK — NOVEMBER 2026", space_after=10)

render_marking_scheme_p1_key(doc, p1_key)

line(doc, "", space_after=8)
centered(doc, "PAPER 2 — ESSAY (Question 1 + any three of Questions 2–5 = 60 marks)", space_after=6)
scheme = [
    (
        "Question 1 (24 marks)",
        [
            "1(a)(i) An **e-reader** (electronic book reader) — 2 marks",
            "1(a)(ii) **A** — power button (1 mark); **B** — E-Paper display / screen (1 mark); "
            "**C** — page-turn button (1 mark); **D** — speaker (1 mark); **E** — home button (1 mark) — 5 marks",
            "1(a)(iii) **The speaker (D)** (1 mark), because it can read the text aloud through "
            "**text-to-speech output** (2 marks) — 3 marks",
            "1(b)(i) **P** — Address bar (1 mark); **Q** — Search box (1 mark); "
            "**R** — Navigation pane / Quick access pane (1 mark); **S** — File and folder display area (1 mark) — 4 marks",
            "1(b)(ii) **P (Address bar):** shows the location or path of the folder currently opened (2 marks); "
            "**Q (Search box):** lets the user search for a file or folder in the current folder (2 marks) — 4 marks",
            "1(c)(i) **T** — Start button (1 mark); **U** — Pinned / open programs on the taskbar (1 mark); "
            "**V** — System tray / Notification area (1 mark) — 3 marks",
            "1(c)(ii) **Wallpaper** (background picture), **Icons**, and **Taskbar** (1 mark each) — 3 marks",
        ],
    ),
    (
        "Question 2 (12 marks)",
        [
            "2(a)(i) **Quantum computing** is a branch of computer science that uses the laws of quantum "
            "mechanics (qubits) to solve problems that are too complex for classical computers — 2 marks",
            "2(a)(ii) A **qubit** (quantum bit) is the basic unit of information in a quantum computer that "
            "can represent 0, 1, or any proportion of both simultaneously — 2 marks",
            "2(a)(iii) A **classical bit** can hold only one state (either 0 or 1) at a single moment, "
            "whereas a **qubit** can represent both 0 and 1 simultaneously through superposition — 2 marks",
            "2(b)(i) **Superposition** is the quantum property that allows a qubit to exist in multiple "
            "states (0 and 1) at once rather than being confined to a single state — 2 marks",
            "2(b)(ii) **Quantum entanglement** is a phenomenon where two or more qubits become linked so "
            "that the state of one instantly dictates the state of the other, regardless of distance — 2 marks",
            "2(c) Any two @ 1 mark each: pharmaceutical medicine / drug design; climate and weather "
            "modelling; cryptography and data security; materials science — 2 marks",
        ],
    ),
    (
        "Question 3 (12 marks)",
        [
            "3(a)(i) **Perceptual computing** is the use of computers that can perceive the user through "
            "human senses — recognising faces, voices, gestures and touch — so people interact naturally — 2 marks",
            "3(a)(ii) **Facial recognition** identifies a person by measuring the unique shapes and distances "
            "of features of the face (1 mark); e.g. unlocking a smartphone (face unlock) or controlling entry "
            "into secure buildings (1 mark) — 2 marks",
            "3(a)(iii) **Gesture control** is commanding a computer using movements of the hand, arm or body "
            "instead of touching a keyboard or mouse (1 mark); e.g. waving a hand in front of a smart TV, or "
            "swinging an arm in a motion-sensing game (1 mark) — 2 marks",
            "3(b)(i) **E-Paper** (electronic paper) is a display technology that reflects light like real "
            "printed paper, is readable in direct sunlight without glare, and consumes almost no power — 2 marks",
            "3(b)(ii) Any two @ 1 mark each: readable in bright sunlight without glare; uses far less battery "
            "power; does not emit blue light so it tires the eyes less; light and feels like real paper — 2 marks",
            "3(c) A **wearable display** is an output device worn on the body (such as spectacles) that shows "
            "information right in front of the user's eye (1 mark); e.g. Google Glass / smart glasses (1 mark) — 2 marks",
        ],
    ),
    (
        "Question 4 (12 marks)",
        [
            "4(a)(i) A **file** is a named collection of related data stored on a computer, such as a "
            "document, a picture or a song — 2 marks",
            "4(a)(ii) A **folder** is a container that stores and organises related files and other folders "
            "together — 2 marks",
            "4(a)(iii) We organise files into folders so that related data is easy to find and we avoid "
            "losing or misplacing files — 2 marks",
            "4(b)(i) An **operating system** is the main software that runs the computer and manages all "
            "hardware and other programs (1 mark); example: **Windows** (or macOS, Linux, Android, iOS) (1 mark) — 2 marks",
            "4(b)(ii) **Hardware** is any physical part of a computer system that you can see and touch — 2 marks",
            "4(b)(iii) **Software** is the set of programs or instructions that tell the computer hardware "
            "what to do — 2 marks",
        ],
    ),
    (
        "Question 5 (12 marks)",
        [
            "5(a)(i) A **computer** is an electronic machine that takes data in (input), processes it, "
            "and gives results out (output) — 2 marks",
            "5(a)(ii) Any four @ ½ mark each: **Supercomputer**; **Mainframe computer**; **Minicomputer**; "
            "**Microcomputer / Personal computer** (or **Desktop computer**, **Laptop**, **Tablet**, **Smartphone**) — 2 marks",
            "5(b)(i) An **input device** is a hardware tool that puts data and commands into a computer — 2 marks",
            "5(b)(ii) Any four @ ½ mark each: **Keyboard**; **Mouse**; **Scanner** (or Barcode scanner); "
            "**Microphone**; **Webcam**; **Touchscreen**; **Joystick** — 2 marks",
            "5(c)(i) An **output device** is a hardware tool that shows or produces the processed results "
            "from a computer — 2 marks",
            "5(c)(ii) Any four @ ½ mark each: **Monitor**; **Printer**; **Speakers**; **Data projector**; "
            "**Plotter**; **Headphones** — 2 marks",
        ],
    ),
]
render_marking_scheme_sections(doc, scheme)

_save_safe(doc, OUT, "master")

# Also save standalone Teacher Marking Scheme .docx
ms_doc = new_waec_doc()
page_number_header(ms_doc.sections[0])
footer_code(ms_doc.sections[0], code="26/1001027/2&1/stx/nov/bece/ms")
centered(ms_doc, "MARKING SCHEME — FOR TEACHERS / INVIGILATORS ONLY", space_after=2)
centered(ms_doc, "STARALEX BECE COMPUTING SECOND MOCK — NOVEMBER 2026", space_after=10)
render_marking_scheme_p1_key(ms_doc, p1_key)
line(ms_doc, "", space_after=8)
centered(ms_doc, "PAPER 2 — ESSAY (Question 1 + any three of Questions 2–5 = 60 marks)", space_after=6)
render_marking_scheme_sections(ms_doc, scheme)
_save_safe(ms_doc, OUT_MARKING_SCHEME, "marking scheme")
counts = Counter(k for _, k in p1_key)
print("Paper 1 key:", " ".join(f"{n}{k}" for n, k in p1_key))
print("key counts:", dict(counts))
assert dict(counts) == {"A": 10, "B": 10, "C": 10, "D": 10}
inline_shapes = sum(1 for r in doc.part.rels.values() if "image" in r.reltype)
print("embedded images:", inline_shapes)
assert inline_shapes == 1, f"expected 1 embedded image (Figure 1 e-reader A-E), got {inline_shapes}"

# Also export companion Markdown file with identical shuffled options and key
rng_md = random.Random(20271125)
letters = "ABCD"
pool = list(letters) * (len(OBJECTIVES) // 4)
rng_md.shuffle(pool)
md_lines = [
    "# STARALEX SCHOOL COMPLEX — GHANA",
    "## Basic Education Certificate Examination — **SECOND MOCK EXAMINATION**",
    "### COMPUTING 2&1 — ESSAY **AND** OBJECTIVE — 2 hours",
    "",
    "# PAPER 2 — ESSAY — [60 MARKS] — 1 hour 15 minutes",
    "",
    "## SECTION A [24 MARKS] — Answer Question 1 [Compulsory]",
    "",
]
for q_idx, (intro, _, groups) in enumerate(ESSAY, 1):
    if q_idx == 2:
        md_lines += [
            "---",
            "",
            "## SECTION B [36 MARKS] — Answer three questions only from this section.",
            "",
        ]
    md_lines.append(f"### Question {q_idx}")
    if intro:
        md_lines.append(intro)
    md_lines.append("")
    for letter, text, subs, leaf_mark, img_info in groups:
        md_lines.append(f"**({letter})** {text}" if text else f"**({letter})**")
        if img_info:
            cap_clean = img_info[2].strip("*")
            if img_info[0]:
                md_lines += ["", f"![{cap_clean}](diagrams/{img_info[0]})", img_info[2], ""]
            else:
                md_lines += ["", "> *(Space left blank for manual insertion of Figure 2: File Explorer and Taskbar image)*", "", img_info[2], ""]
        if subs:
            for tag, marks, stext in subs:
                md_lines.append(f"- **({tag})** {stext} `[{marks} marks]`")
        elif leaf_mark:
            md_lines[-1] += f" `[{leaf_mark} marks]`"
        md_lines.append("")

md_lines += ["---", "", "# PAPER 1 — OBJECTIVE TEST — [40 MARKS] — 45 minutes", ""]
for i, (stem, opts) in enumerate(OBJECTIVES, 1):
    correct, others = opts[0], list(opts[1:])
    full = [correct] + others
    rng_md.shuffle(full)
    t = letters.index(pool[i - 1])
    j = full.index(correct)
    k = (j - t) % 4
    full = full[k:] + full[:k]
    md_lines.append(f"**{i}.** {stem}")
    for j2, opt in enumerate(full):
        md_lines.append(f"{letters[j2]}. {opt}  ")
    md_lines.append("")

md_lines += ["---", "", "# MARKING SCHEME", "", "## PAPER 1 — OBJECTIVE KEY (40 marks)", ""]
for cs in range(0, 40, 8):
    chunk = p1_key[cs : cs + 8]
    md_lines.append(" · ".join(f"**{n}.** {k}" for n, k in chunk))
md_lines += ["", "## PAPER 2 — ESSAY MARKING SCHEME (60 marks)", ""]
for hdr_title, pts in scheme:
    md_lines.append(f"### {hdr_title}")
    for pt in pts:
        md_lines.append(f"- {pt}")
    md_lines.append("")

out_md = HERE / "BECE_Mock_Computing_Topic_Set2.md"
out_md.write_text("\n".join(md_lines), encoding="utf-8")
print("saved md:", out_md)
print("build checks passed")
