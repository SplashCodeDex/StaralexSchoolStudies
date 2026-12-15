# Lesson 19 — Algorithms: Flowchart Modeling, Structured Pseudocode & Bidirectional Translation

**Subject:** Computing (Grade 9 / Basic 9)
**Strand 4:** Computational Thinking | **Sub-strand 2:** Algorithm
**NaCCA Indicators:** `B9.4.2.1.1` *(Write a programme using flowchart and Pseudocode algorithm that includes sequence, selection and iteration choices in problem-solving)* & `B9.4.2.1.2` *(Translate a Flowchart algorithm to Pseudocode format and vice versa)*
**BECE Paper 2 Alignment:** Compulsory 24-mark practical / scenario (`Q1`) + 12-mark structured theory (`Q2–Q5`)

---

## Preamble

Before an architect lays a single cement block for a classroom block in Accra or Kumasi, she draws a clear architectural blueprint so builders do not guess where walls, doors and windows belong. Computer programmers work the exact same way. Before writing lines of code in Python, Scratch or JavaScript, a programmer designs a clear, step-by-step plan called an **algorithm** to solve the problem accurately and in the shortest possible time. Everyday routines you already perform — washing your hands properly before eating, preparing hot Milo with or without sugar and milk, checking a Mobile Money (MoMo) PIN, or grading an exam script — all follow exact algorithmic logic.

Programmers express and test algorithms in **two universal planning formats**: **Flowcharts** (visual diagrams built from standardised **ANSI** shapes connected by arrows) and **Structured Pseudocode** (plain, indented, English-like instructions written with uppercase keywords such as `START`, `INPUT`, `IF...THEN...ELSE`, `WHILE`, `FOR`, `OUTPUT` and `STOP`). Every computer programme in the world — from a simple school username generator to a nationwide MoMo payment engine — is built by combining just **three control structures**: **Sequence** (steps in order), **Selection** (making a Yes/No choice) and **Iteration** (repeating steps in a loop). In Grade 9 BECE Computing (including the compulsory 24-mark Paper 2 Question 1), examiners test your ability to identify ANSI symbols, write structured pseudocode, model real-world procedures efficiently, **translate bidirectionally between flowcharts and pseudocode**, and verify outputs step-by-step using **dry-run trace tables**.

**Words to know first:**
- **Algorithm** — a finite, clear, ordered step-by-step procedure designed to solve a specific problem or complete a task.
- **Computational thinking** — a logical problem-solving approach that breaks complex problems into smaller parts (**decomposition**), spots patterns, focuses on essential details (**abstraction**) and designs step-by-step **algorithms**.
- **Flowchart** — a visual diagram that represents the steps, decisions and flow of an algorithm using standard geometric shapes connected by directional arrows.
- **ANSI standard** — the *American National Standards Institute* convention defining universal flowchart shapes (oval, parallelogram, rectangle, diamond, circle and arrow) so every programmer reads a flowchart the same way.
- **Terminator** — the **oval (rounded capsule)** flowchart symbol used to mark `START` (beginning) or `STOP` (end) of an algorithm.
- **Input / Output (I/O) symbol** — the **parallelogram** flowchart symbol representing data entering the algorithm (`INPUT`, `READ`) or results displayed to the user (`OUTPUT`, `PRINT`, `DISPLAY`).
- **Process symbol** — the **rectangle** flowchart symbol representing calculations, variable assignments, arithmetic operations or physical actions (`SET`, `COMPUTE`).
- **Decision symbol** — the **diamond (rhombus)** flowchart symbol that evaluates a Yes/No (True/False) condition and always has **1 entry arrow** and **2 labelled exit arrows**.
- **Connector** — a **small circle** (carrying a matching letter or number) used to join separated sections of a flowchart cleanly on the same page without crossing flowlines.
- **Flowline** — a **directional arrow** linking flowchart symbols in execution order (normally top-to-bottom or left-to-right).
- **Structured pseudocode** — an informal, language-independent text outline of an algorithm written in structured, indented English using standard uppercase keywords so it can be translated directly into any programming language.
- **Keyword** — a reserved uppercase command word in pseudocode (`START`, `STOP`, `INPUT`, `SET`, `IF`, `THEN`, `ELSE`, `ENDIF`, `WHILE`, `DO`, `ENDWHILE`, `FOR`, `NEXT`, `REPEAT`, `UNTIL`, `OUTPUT`) that signals a specific algorithmic action.
- **Indentation** — shifting lines inside a decision (`IF...ELSE`) or loop (`WHILE`, `FOR`) rightward by consistent spaces to show clearly where a conditional or repeated block starts and ends.
- **Control structure (construct)** — one of the three fundamental ways instructions flow inside an algorithm: **Sequence**, **Selection** or **Iteration**.
- **Sequence** — executing instructions one after another in strict linear order from top to bottom, with no skipping or repeating.
- **Selection (branching)** — testing a condition (`IF...THEN...ELSE`) so the algorithm chooses exactly one path out of two or more alternatives.
- **Iteration (looping / repetition)** — repeating a block of instructions automatically until a stopping condition is satisfied (`WHILE`, `FOR`, `REPEAT...UNTIL`).
- **Infinite loop** — a programming error where a loop's exit condition never becomes false (for example, forgetting `Count = Count + 1`), causing the algorithm to repeat forever and violating finiteness.
- **Variable** — a named storage location in memory (such as `Score`, `Subtotal` or `Count`) whose stored value can change while the algorithm runs.
- **Assignment statement** — an instruction (such as `SET Total = A + B`) that computes a value and stores it inside a variable.
- **Bidirectional translation** — systematically converting a **Flowchart → Structured Pseudocode** and converting **Structured Pseudocode → Flowchart** while preserving the exact logic.
- **Dry run (desk check)** — manually stepping through an algorithm line-by-line on paper with sample test inputs to verify that its logic produces the right output before coding.
- **Trace table** — a structured grid recording the changing value of every variable, condition test and output at each step of a dry run.
- **Algorithm optimisation** — refining an algorithm so that it achieves the exact correct result with **zero redundant steps**, minimal resource waste and the **shortest execution time**.

---

## Theory Questions and Answers

### A. Algorithms and Their Essential Properties (`B9.4.2.1.1`)

Q1. What is an **algorithm** in computing?
Ans. An algorithm is a finite, unambiguous, step-by-step set of ordered instructions designed to solve a specific problem or accomplish a task.

Q2. State **five** essential properties (characteristics) of a good algorithm.
Ans.
- **Input:** Accepts zero or more clearly defined starting values (such as a student's `Score` or a customer's `Subtotal`).
- **Output:** Produces at least one clear, accurate result (such as `"PASS"`, `"FAIL"` or `NetPay` in `GH₵`).
- **Definiteness (unambiguity):** Every step is stated clearly and precisely so there is only one possible interpretation.
- **Finiteness:** Always terminates after a fixed, countable number of steps — never trapped in an endless (infinite) loop.
- **Effectiveness and efficiency (correctness & simplicity):** Every step is practical, produces the right output for all valid inputs, avoids unnecessary complexity and completes in the shortest sensible time.

Q3. State **three** reasons why programmers design a flowchart or write structured pseudocode before writing actual code in a programming language.
Ans.
- It helps the programmer plan and verify the problem-solving logic clearly before worrying about strict programming-language syntax.
- It makes logical errors (bugs), missing branches and infinite loops easy to spot and correct early on paper.
- It provides a universal, language-independent blueprint that team members can understand and implement in Python, Scratch, JavaScript or any other language.

Q4. What does it mean to **optimise** a real-world algorithm?
Ans. Optimising an algorithm means organising its steps so that the procedure guarantees **complete correctness** while eliminating wasted steps, waiting time or resources to achieve the **shortest execution time**.

---

### B. Standard ANSI Flowchart Symbols and Drawing Rules (`B9.4.2.1.1`)

Q5. What is a **flowchart**?
Ans. A flowchart is a diagrammatic representation of an algorithm that uses standard ANSI geometric symbols linked by directional arrows to show inputs, processes, decisions, loops and outputs visually.

Q6. Copy and study the **Standard ANSI Flowchart Symbols Reference Table** shown in **Figure 1** (badges `A`–`F`).
Ans.

| Badge | Symbol Name | Geometric Shape | Entry / Exit Rule | BECE Computing Function & Example |
| :---: | :--- | :--- | :--- | :--- |
| **`A`** | **Terminator** | Oval (rounded capsule) | `START`: 1 exit; `STOP`: 1 entry | Marks the beginning (`START`) or end (`STOP`) of a flowchart. |
| **`B`** | **Input / Output (I/O)** | Parallelogram | 1 entry, 1 exit | Receives user data (`INPUT Score`, `READ Price`) or displays results (`OUTPUT "PASS"`, `PRINT Total`). |
| **`C`** | **Process** | Rectangle | 1 entry, 1 exit | Performs calculations, assignments or physical actions (`Total = A + B`, `Count = Count + 1`). |
| **`D`** | **Decision** | Diamond (rhombus) | **1 entry, 2 exits** (`Yes`/`No`) | Evaluates a True/False condition for selection or looping (`Score >= 50?`, `Count <= 3?`). |
| **`E`** | **Connector** | Small circle | Links matching pairs (`1`→`1`) | Connects separated parts of a large flowchart on the same page cleanly without crossing lines. |
| **`F`** | **Flowline** | Directional arrow (`→`) | Joins consecutive symbols | Shows the exact logical sequence and direction of execution from one step to the next. |

![Standard ANSI Flowchart Symbols Reference Chart](diagrams/figure_01_ansi_flowchart_symbols.png)

*Figure 1: Standard ANSI Flowchart Symbols Reference Chart (Badges A–F) — exact geometric shapes, names and BECE Computing functions for Terminator, Input/Output, Process, Decision, Connector and Flowline.*

Q7. State **four** essential rules to follow when drawing a neat, BECE-compliant ANSI flowchart.
Ans.
- Always begin with a single **`START`** terminator oval at the top and conclude with a **`STOP`** terminator oval at the bottom.
- Direct flowlines cleanly from **top to bottom** and **left to right**, using arrowheads on every connecting line so direction is never ambiguous.
- Give every **Decision diamond** exactly **one entry arrow** and **two clearly labelled exit arrows** (`Yes` / `No` or `True` / `False`).
- Avoid crossing flowlines wherever possible; use matching **on-page connector circles** (for example, `1` and `1`) when a flowchart spans two columns.

Q8. Why must a **Process rectangle** never be used in place of a **Decision diamond**?
Ans. A Process rectangle carries out a single unconditional action with only one exit path, whereas a Decision diamond evaluates a True/False condition that splits execution into two distinct branches (`Yes` and `No`).

---

### C. Structured Pseudocode Conventions and Keywords (`B9.4.2.1.1`)

Q9. What is **structured pseudocode**?
Ans. Structured pseudocode is a plain, indented, English-like step-by-step outline of an algorithm using standard uppercase keywords to express Sequence, Selection and Iteration without being tied to any single programming language's syntax.

Q10. Copy and study the **Standard Pseudocode Keyword Reference Table** used in Grade 9 BECE Computing.
Ans.

| Pseudocode Keyword | Equivalent Flowchart Symbol | Purpose in an Algorithm | Short Example |
| :--- | :--- | :--- | :--- |
| **`START` / `STOP`** *(or `BEGIN` / `END`)* | Terminator (Oval) | Marks the start and termination of the algorithm. | `START` … `STOP` |
| **`INPUT` / `READ`** | Input / Output (Parallelogram) | Accepts data entered by the user into a variable. | `INPUT Score` |
| **`SET` / `COMPUTE`** | Process (Rectangle) | Assigns a value or calculation result to a variable. | `SET Area = Length * Width` |
| **`IF … THEN … ELSE … ENDIF`** | Decision (Diamond) with 2 branches | Selects one block when a condition is True and another when False. | `IF Score >= 50 THEN` |
| **`WHILE … DO … ENDWHILE`** | Decision diamond + loop-back arrow | **Pre-test loop:** checks condition first; repeats while True. | `WHILE Count <= 3 DO` |
| **`FOR … TO … NEXT`** | Initialiser + counter diamond + increment | **Count-controlled loop:** repeats a known, fixed number of times. | `FOR N = 1 TO 4` |
| **`REPEAT … UNTIL`** | Loop body + bottom decision diamond | **Post-test loop:** runs body at least once; stops when condition is True. | `REPEAT … UNTIL PIN = 2468` |
| **`OUTPUT` / `PRINT` / `DISPLAY`** | Input / Output (Parallelogram) | Displays calculated results or text messages to the user. | `OUTPUT "PASS"` |

Q11. State **four** formatting conventions that make structured pseudocode clean and full-marks-ready in BECE Paper 2.
Ans.
- Write all structural **keywords in UPPERCASE** (`START`, `INPUT`, `IF`, `THEN`, `ELSE`, `ENDIF`, `WHILE`, `ENDWHILE`, `OUTPUT`, `STOP`).
- Write **one clear statement per line** using meaningful, self-explanatory variable names (such as `firstName`, `Subtotal`, `NetPay` — never vague single letters where words clarify meaning).
- **Indent** every line inside `IF...ELSE`, `WHILE`, `FOR` and `REPEAT` blocks consistently so examiners can see the exact start and end of each conditional or loop body immediately.
- Always pair every opening block keyword with its explicit **closing keyword** (`IF` → `ENDIF`, `WHILE` → `ENDWHILE`, `FOR` → `NEXT`).

Q12. Differentiate between a **Flowchart** and **Structured Pseudocode**.
Ans.

| Feature | Flowchart | Structured Pseudocode |
| :--- | :--- | :--- |
| **Representation format** | **Visual / graphical** diagram made of standard ANSI shapes and directional arrows. | **Text-based** outline written in plain, indented English with uppercase keywords. |
| **Ease of editing & updating** | Slow to modify on paper — inserting one decision often forces redrawing half the page. | Fast and easy to edit — new lines can be inserted or indented in seconds. |
| **Best suited for** | Small-to-medium algorithms, visual explanations and tracing branching paths at a glance. | Medium-to-large complex algorithms and direct line-by-line conversion into code (Python, C, JS). |
| **Standardisation** | Strictly governed by **ANSI geometric shape standards** (`oval`, `diamond`, `rectangle`, `parallelogram`). | Flexible phrasing, governed by logical keywords (`IF`, `WHILE`, `FOR`) and clear indentation. |

The difference is that a flowchart models an algorithm visually using standardised ANSI geometric shapes and arrows, whereas structured pseudocode models the same logic in indented, keyword-driven text that edits easily and maps directly into programming code.

---

### D. The Three Control Structures and NaCCA Real-World Problem Modelling (`B9.4.2.1.1`)

Q13. State and define the **three** fundamental algorithm control structures shown in **Figure 2** (Panels `A`, `B` and `C`).
Ans.
- **Sequence (Panel `A`):** Instructions execute strictly one after another from top to bottom, with every step running exactly once.
- **Selection (Panel `B`):** A decision condition (`IF...THEN...ELSE`) is evaluated so execution branches along exactly one chosen path (`Yes` or `No`).
- **Iteration / Looping / Repetition (Panel `C`):** A set of instructions repeats automatically while a condition stays True (or for a fixed count) before exiting cleanly.

![The Three Algorithm Control Structures in Flowchart Form](diagrams/figure_02_control_structures_flowcharts.png)

*Figure 2: The three fundamental algorithm control structures — Panel A: Sequence (hand-washing steps); Panel B: Selection (beverage sugar decision branch); Panel C: Iteration (3-attempt MoMo PIN WHILE loop).*

Q14. Differentiate between the **three** loop types (`FOR`, `WHILE` and `REPEAT...UNTIL`), and explain what causes an **infinite loop**.
Ans.
- **`FOR ... TO ... NEXT` (Count-controlled loop):** Used when the exact number of repetitions is known beforehand (for example, summing the first `4` numbers or grading `30` pupils).
- **`WHILE ... DO ... ENDWHILE` (Pre-test condition loop):** Tests the condition **before** entering the loop body, so if the condition is False initially, the body runs **zero times**.
- **`REPEAT ... UNTIL` (Post-test condition loop):** Executes the loop body **first** and tests the condition at the **bottom**, guaranteeing the body runs **at least once** and stops as soon as the condition becomes True.
- **Infinite loop:** Occurs when the loop body fails to update the variable tested in the condition (such as omitting `SET Count = Count + 1`), so the exit condition is never reached and the programme hangs forever.

Q15. *(NaCCA `B9.4.2.1.1` Exemplar 1A — Hand-Washing)* Discuss **three** ways people wash their hands, then write an **optimised sequential algorithm** for proper hand-washing that guarantees both **hygiene correctness** and **shortest execution time / water efficiency**.
Ans. Three everyday approaches are: *(i)* a **quick water-only rinse** (fast, but fails hygiene correctness because germs and oil remain); *(ii)* **soap-and-water washing with the tap left running continuously** (hygienic, but wastes clean water); and *(iii)* the **optimised tap-off soap-lather procedure** (turns off the tap during the 20-second soap scrub, guaranteeing full WHO/GES hygiene with zero wasted water and zero redundant steps).

```text
START
SET SoapReady = "Yes"
Turn on tap and wet both hands with clean running water
Turn off tap (prevents water waste while scrubbing)
Apply liquid or bar soap and lather palms, backs, between fingers and nails for 20 seconds
Turn on tap and rinse all soap off thoroughly under clean running water
Turn off tap using elbow or paper towel
Dry hands completely with a clean towel or air dryer
STOP
```

Q16. *(NaCCA `B9.4.2.1.1` Exemplar 1B — Preparing a Hot Beverage)* Discuss **three** ways to prepare a hot beverage (Milo or tea) with or without sugar and/or milk, then write an **optimised structured pseudocode algorithm** using **Sequence + Selection** that executes in the shortest time.
Ans. Three preparation methods are: *(i)* **boiling water first and waiting idly** before fetching the cup, Milo, sugar and milk (correct, but slow); *(ii)* **mixing in cold water before heating** (causes clumping); and *(iii)* the **optimised method**, which boils water **first** while preparing the cup and dry Milo, then applies two **Selection** checks (`WantSugar`, `WantMilk`) and **one stir**.

```text
START
Switch on kettle to boil clean water
Place clean mug on table and add 2 teaspoons of Milo powder
INPUT WantSugar
IF WantSugar = "Yes" THEN
    Add 2 teaspoons of sugar to mug
ENDIF
INPUT WantMilk
IF WantMilk = "Yes" THEN
    Add 2 tablespoons of evaporated or powdered milk to mug
ENDIF
Pour boiled water from kettle into mug
Stir beverage thoroughly once until completely dissolved
OUTPUT "Hot Milo beverage ready to serve"
STOP
```

Q17. Study the **four execution paths** of the beverage-preparation algorithm in `Q16` to verify that every customer preference is handled cleanly.
Ans.

| Customer Order | `WantSugar` | `WantMilk` | Sugar Branch Run? | Milk Branch Run? | Final Beverage Served |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Order 1 (Abena)** | `"Yes"` | `"Yes"` | Yes (+2 tsp sugar) | Yes (+2 tbsp milk) | Sweetened Milo with milk |
| **Order 2 (Kwame)** | `"Yes"` | `"No"` | Yes (+2 tsp sugar) | Skipped | Sweetened black Milo (no milk) |
| **Order 3 (Esi)** | `"No"` | `"Yes"` | Skipped | Yes (+2 tbsp milk) | Unsweetened Milo with milk |
| **Order 4 (Kojo)** | `"No"` | `"No"` | Skipped | Skipped | Plain unsweetened black Milo |

Q18. Write the complete **structured pseudocode** for the **3-attempt Mobile Money (MoMo) PIN verification loop** (expanding **Panel `C`** of **Figure 2**) combining Sequence, Selection and Iteration.
Ans.

```text
START
SET CorrectPIN = 2468
SET Count = 1
SET Granted = "No"
WHILE Count <= 3 AND Granted = "No" DO
    INPUT EnteredPIN
    IF EnteredPIN = CorrectPIN THEN
        SET Granted = "Yes"
        OUTPUT "Access Granted"
    ELSE
        OUTPUT "Wrong PIN"
    ENDIF
    SET Count = Count + 1
ENDWHILE
IF Granted = "No" THEN
    OUTPUT "Account Locked"
ENDIF
STOP
```

---

### E. Bidirectional Translation (Flowchart ↔ Pseudocode) and Dry-Run Trace Tables (`B9.4.2.1.2`)

Q19. What is **bidirectional translation** in algorithm design?
Ans. Bidirectional translation is the ability to convert accurately in **both directions** — turning a visual **Flowchart into Structured Pseudocode** and turning **Structured Pseudocode back into a standard ANSI Flowchart** — without changing a single logical rule or output.

Q20. Copy and study the **Bidirectional Flowchart ↔ Pseudocode Translation Reference Table** illustrated in **Figure 3**.
Ans.

| Flowchart Element (Panel `A`) | Direction | Structured Pseudocode Equivalent (Panel `B`) |
| :--- | :---: | :--- |
| **Oval** (`START` / `STOP`) | ↔ | `START` / `STOP` *(first and last lines)* |
| **Parallelogram** (`INPUT Score`) | ↔ | `INPUT Score` *(or `READ Score`)* |
| **Parallelogram** (`OUTPUT "PASS"`) | ↔ | `OUTPUT "PASS"` *(or `PRINT "PASS"`)* |
| **Rectangle** (`Total = A + B`) | ↔ | `SET Total = A + B` *(or `COMPUTE Total = A + B`)* |
| **Diamond** with `Yes` and `No` branches that **merge downward** | ↔ | `IF <condition> THEN` … `ELSE` … `ENDIF` *(indented branches)* |
| **Diamond** with a **loop-back arrow** returning above the diamond | ↔ | `WHILE <condition> DO` … `ENDWHILE` *(or `FOR … TO … NEXT`)* |
| **Loop body** followed by a **bottom diamond** looping back upward | ↔ | `REPEAT` … `UNTIL <condition>` |
| **Downward flowline arrow** (`↓`) | ↔ | Moving straight down to the **next sequential line** of pseudocode |

![Bidirectional Translation Between Flowchart and Structured Pseudocode](diagrams/figure_03_flowchart_pseudocode_translation.png)

*Figure 3: Bidirectional Translation (B9.4.2.1.2) — Student Exam Pass/Fail Checker (`Score >= 50`) matching Visual Flowchart Format (Panel A) and Indented Structured Pseudocode Format (Panel B) step-by-step across matched pairs 1–6.*

Q21. Write **five** sequential procedural steps to translate a **Flowchart → Structured Pseudocode** (verified against **Panel `A` → Panel `B`** of **Figure 3**).
Ans.
1. Locate the top **`START`** oval and write `START` as line 1 of your pseudocode.
2. Follow the flowline arrows downward one symbol at a time: turn each **Parallelogram** into `INPUT` or `OUTPUT`, and each **Rectangle** into a `SET` assignment statement.
3. Whenever you reach a **Decision diamond** whose `Yes` and `No` arrows merge further down, write `IF <condition> THEN`, indent the `Yes`-branch statements underneath, write `ELSE`, indent the `No`-branch statements underneath, and close with `ENDIF` where both arrows rejoin.
4. Whenever an arrow loops **upward** back above a Decision diamond, wrap the repeated statements inside `WHILE <condition> DO` … `ENDWHILE` (indenting the loop body, including the counter update).
5. When the flowline reaches the bottom **`STOP`** oval, write `STOP` as the final line and dry-run one test input to verify identical outputs.

Q22. Write **five** sequential procedural steps to translate **Structured Pseudocode → Flowchart** (verified against **Panel `B` → Panel `A`** of **Figure 3**).
Ans.
1. Draw a **`START`** terminator oval at the top of the page for the `START` line.
2. Read the pseudocode top-to-bottom: draw a **Parallelogram** for every `INPUT`/`OUTPUT` line and a **Rectangle** for every `SET`/assignment line, linking consecutive shapes with downward arrows.
3. For each **`IF <condition> THEN ... ELSE ... ENDIF`** block, draw a **Decision diamond** containing `<condition>?` with two clearly labelled exit arrows (`Yes` left, `No` right), place the indented statements on their respective branches, and rejoin both arrows cleanly at `ENDIF`.
4. For each **`WHILE <condition> DO ... ENDWHILE`** block, draw a **Decision diamond** with its `Yes` arrow entering the loop body, draw a **loop-back arrow** from the last statement in the body back above the diamond, and route the `No` exit arrow past the loop to the next step.
5. Draw a **`STOP`** terminator oval for the final `STOP` line and verify that every arrow has an arrowhead and every diamond has 1 entry and 2 exits.

Q23. What are a **dry run (desk check)** and a **trace table**, and why are they essential in Grade 9 Computing?
Ans. A **dry run** is the manual step-by-step execution of an algorithm on paper using sample test inputs, and a **trace table** is the structured table recording every variable's changing value, condition result and printed output at each step to prove the logic is bug-free before coding.

Q24. Study the **four worked Ghanaian dry-run trace tables** below verifying Sequence, Selection and Iteration algorithms.
Ans.

**Worked Trace A — Exam Pass/Fail Checker (Figure 3: `Score >= 50`):**

| Test Pupil | Input `Score` | Condition `Score >= 50?` | Branch Followed | Output Displayed |
| :--- | :---: | :---: | :--- | :---: |
| **Ama** | `78` | `True` (`Yes`) | `THEN` (Step `4`) | `"PASS"` |
| **Yaw** *(boundary)* | `50` | `True` (`Yes`) | `THEN` (Step `4`) | `"PASS"` |
| **Kofi** | `42` | `False` (`No`) | `ELSE` (Step `5`) | `"FAIL"` |

**Worked Trace B — Computing Class Average of 3 Scores (Sequence):**

*Pseudocode:* `START` → `INPUT M1, M2, M3` → `SET Total = M1 + M2 + M3` → `SET Average = Total / 3` → `OUTPUT Total, Average` → `STOP`.

| Step | `M1` | `M2` | `M3` | `Total` | `Average` | Output Displayed |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `1` | `68` | `74` | `83` | — | — | — |
| `2` | `68` | `74` | `83` | `225` | — | — |
| `3` | `68` | `74` | `83` | `225` | `75.0` | `Total = 225, Average = 75.0` |

**Worked Trace C — MoMo 3-Attempt PIN Loop (from `Q18`, `CorrectPIN = 2468`, Test Inputs: `1111`, `3333`, `2468`):**

| Pass | `Count` (Start) | `Count <= 3 AND Granted = "No"?` | `EnteredPIN` | `EnteredPIN = 2468?` | `Granted` | Output Displayed | `Count` (After) |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| `1` | `1` | `True` | `1111` | `False` | `"No"` | `"Wrong PIN"` | `2` |
| `2` | `2` | `True` | `3333` | `False` | `"No"` | `"Wrong PIN"` | `3` |
| `3` | `3` | `True` | `2468` | `True` | `"Yes"` | `"Access Granted"` | `4` |
| Exit | `4` | `False` *(loop stops)* | — | — | `"Yes"` | *(No lock message)* | `4` |

*(If a user instead enters three wrong PINs `1111`, `2222`, `3333`, `Granted` remains `"No"` when `Count` becomes `4`, so the loop exits and the final `IF` outputs **`"Account Locked"`**.)*

**Worked Trace D — Ghanaian Shop 10% Discounted Total in `GH₵` (Selection + Arithmetic):**

*Rule:* `IF Subtotal >= 200.00 THEN SET Discount = Subtotal * 0.10 ELSE SET Discount = 0.00 ENDIF`; `SET Payable = Subtotal - Discount`; `OUTPUT Payable`.

| Customer | `Subtotal` (`GH₵`) | `Subtotal >= 200.00?` | `Discount` (`GH₵`) | `Payable` (`GH₵`) | Output Displayed |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Customer A** | `250.00` | `True` (`Yes`) | `25.00` | `225.00` | `GH₵ 225.00` |
| **Customer B** *(boundary)* | `200.00` | `True` (`Yes`) | `20.00` | `180.00` | `GH₵ 180.00` |
| **Customer C** | `150.00` | `False` (`No`) | `0.00` | `150.00` | `GH₵ 150.00` |

---

## Worked BECE Examination Exemplars

*Study these authentic BECE Computing questions and model marking-scheme answers carefully before attempting the 40-question drill battery.*

### Exemplar 1 *(Official WAEC BECE 2024, Paper 2 Question 1 — `Q_f1ae58e31dfc`, Compulsory 24 Marks)*

The Head of your school presented the program shown in **Fig. 1** to the school's Programming Club. The program creates usernames for students in the school. *(Original Fig. 1 flowchart chain: `Start` → `INPUT firstName` → `INPUT surname` → `name = first three letters of firstName` → `username = name + first two letters of surname` → `OUTPUT username` → `Stop`.)*

Using the process in Fig. 1, Kojo Baah's username would be **`KojBa`**.
**(a)** Write the name of Fig. 1. `[2 marks]`
**(b)** Using the process in Fig. 1, create the username for **Patience Mensah**. `[2 marks]`
**(c)** Draw the symbol that represents the processing stage of the program. `[2 marks]`
Fig. 1 is updated to create usernames as follows: **`username` is the last 3 letters of `surname` and the first 2 letters of `firstName`**.
**(d)** What will be the username for a student called **Mark Elolo** using the updated process? `[4 marks]`
**(e)** Write an algorithm for the updated process in **(d)**. `[14 marks]`

**Model Marking-Scheme Answer:**
- **(a)** **Flowchart** *(or Program Flowchart)* `[2 marks]`.
- **(b)** First 3 letters of `Patience` = **`Pat`**; first 2 letters of `Mensah` = **`Me`** → combined username: **`PatMe`** `[2 marks]`.
- **(c)** Draw a neat **Rectangle** (ANSI Process symbol) `[2 marks]`.
- **(d)** Last 3 letters of surname `Elolo` = **`olo`** `(2 marks)`; first 2 letters of first name `Mark` = **`Ma`** `(1 mark)` → combined username: **`oloMa`** `(1 mark)` `[4 marks]`.
- **(e)** Complete structured pseudocode algorithm for the updated process `[14 marks — 2 marks per accurate ordered step]`:

```text
START
INPUT firstName
INPUT surname
SET part1 = last three letters of surname
SET part2 = first two letters of firstName
SET username = part1 + part2
OUTPUT username
STOP
```

---

### Exemplar 2 *(Official BECE Paper 1 Objective — `Q_4134623de515` & `Q_7f9ff36468df`, 2 × 1 = 2 Marks)*

**Item A (`Q_4134623de515`):** A teacher tasked students to demonstrate an activity using a flowchart diagram. The appropriate symbol to use at the processing stage of the activity is
A. oval        B. rhombus        C. rectangle        D. parallelogram

**Item B (`Q_7f9ff36468df`):** The flowchart symbol that requires one point entry and two points exit is the
A. oval.        B. parallelogram.        C. rectangle.        D. diamond.

**Model Answers:**
- **Item A: C — rectangle** `[1 mark]`. *Why:* In ANSI flowcharting, the **rectangle** is the Process symbol for calculations, assignments and actions (Badge `C` in Figure 1).
- **Item B: D — diamond.** `[1 mark]`. *Why:* The **diamond** (rhombus) is the Decision symbol; it receives 1 flowline in and branches into 2 labelled exits (`Yes` and `No`, Badge `D` in Figure 1).

---

### Exemplar 3 *(Authentic BECE Mock Paper 2 Scenario — `Q_67dd8a95a050` parts (d) & (e), 10 Marks)*

Your school is organising a **Technology Awareness Day** overseen by the Computing Club.
**(a)** The club decided to write an algorithm for setting up a projector for the presentation. Write the algorithm using **structured pseudocode**. `[4 marks]`
**(b)** Draw a **flowchart** *(and write its equivalent pseudocode translation)* for serving a snack at the event based on the following condition: *If the amount donated by a visitor is more than **`GH₵ 200.00`**, serve **meat pie and malt**, otherwise serve **biscuit and water**.* `[6 marks]`

**Model Marking-Scheme Answer:**
- **(a)** Structured pseudocode for setting up the projector `[4 marks — START/STOP 1, logical ordered steps 3]`:

```text
START
Place projector on a stable surface facing the projection screen
Connect projector power cable to wall socket and switch on power
Connect HDMI or VGA cable from laptop to projector input port
Press power button on projector and select matching input source
Adjust focus ring and laptop display projection mode (Windows + P)
OUTPUT "Projector ready for presentation"
STOP
```

- **(b)** Flowchart structure & bidirectional pseudocode translation `[6 marks — oval START/STOP 1, parallelogram INPUT Amount 1, diamond Amount > 200.00? with Yes/No 2, two output/process branch boxes merging to STOP + matching pseudocode 2]`:
  - *Flowchart path:* Oval `START` → Parallelogram `INPUT Amount` → Diamond `Amount > 200.00?` → **`Yes`** branch: Parallelogram `OUTPUT "Serve meat pie and malt"` | **`No`** branch: Parallelogram `OUTPUT "Serve biscuit and water"` → both arrows merge → Oval `STOP`.
  - *Exact Pseudocode Translation:*

```text
START
INPUT Amount
IF Amount > 200.00 THEN
    OUTPUT "Serve meat pie and malt"
ELSE
    OUTPUT "Serve biscuit and water"
ENDIF
STOP
```

---

<!-- pagebreak -->

## Exercises (BECE Paper 1 & Paper 2 Blueprint — 40 Questions)

### Section 1 — Paper 1: Core Definitions and Concept Identification *(5 × 1 = 5 marks)*

1. *(bank, `Q_81b27a3c166c`)* What is the term for a sequence of instructions designed to perform a specific task?
   A. Algorithm        B. Firewall        C. Encryption        D. Authentication

2. *(bank, `Q_342422f7335d`)* Algorithm is a term used to describe
   A. how a software is created        B. the way a program is used        C. a problem you want to solve        D. a plan to solve a problem

3. *(bank, `Q_76145667aa52`)* The purpose of a flowchart in an algorithm design is to
   A. write code directly        B. represent steps visually        C. store data        D. connect to a network

4. *(bank, `Q_6ce9d232101a`)* Miss Fatima, the computing teacher taught the class basic programming terms. Explain to your friend what Miss Fatima said. Pseudocode is
   A. flowchart decisions using symbols.        B. compiled programming codes.        C. structured programming symbols.        D. step-by-step outline of a program using informal language.

5. *(bank, `Q_6bea8de7a8ce`)* What are the three algorithm constructs?
   A. Sequence, selection, repetition        B. Input, process, output        C. Input/output, decision, terminator        D. Loop, input/ output, process

---

### Section 2 — Paper 1: Flowchart Symbols, Pseudocode Keywords and Control-Structure Functions *(5 × 1 = 5 marks)*

6. *(bank, `Q_4134623de515`)* A teacher tasked students to demonstrate an activity using a flowchart diagram. The appropriate symbol to use at the processing stage of the activity is
   A. oval        B. rhombus        C. rectangle        D. parallelogram

7. *(bank, `Q_7f9ff36468df`)* The flowchart symbol that requires one point entry and two points exit is the
   A. oval.        B. parallelogram.        C. rectangle.        D. diamond.

8. *(bank, `Q_eef4adfe8a40`)* A student writes `IF Score > 50 THEN Pass`. This represents
   A. selection.        B. sequence.        C. loop.        D. debugging.

9. *(bank, `Q_8ca0c46101ab`)* In pseudocode, the keyword `FOR` indicates
   A. loop with fixed number of iterations in the code        B. variables or constants in the code        C. input or output structure in the code        D. decision control structure in the code

10. *(bank, `Q_3fb583aa3f1f`)* In pseudocode, which keyword is used to repeat an action a specific number of times?
    A. `IF`        B. `FOR`        C. `THEN`        D. `OUTPUT`

---

### Section 3 — Paper 1: Algorithm Properties, Exceptions (`NOT` / `EXCEPT`) and Spiral Review *(5 × 1 = 5 marks)*

11. *(bank, `Q_c7080fdafcf0`)* A programmer uses a good algorithm to write a software. The algorithm being used is characterized by the following except
    A. efficiency.        B. complexity.        C. correctness.        D. simplicity.

12. *(bank, `Q_60101e9a1a0e`)* Which of the following statements is **not** true of an algorithm?
    A. It is a plan to solve a problem        B. It sets out the steps in order        C. You can use it as a program plan        D. It sets out plans in disorderly style

13. *(bank, `Q_a9d45676505b`)* Which of the following is a benefit of computational thinking?
    A. Increased creativity        B. Decreased problem-solving skills        C. Limited imagination        D. Enhanced logical reasoning

14. *(bank, `Q_d1b17dca5752`) [Review — B9 Strand 4 L17]* Subtract `10₂` from `11₂`. The result is:
    A. `00₂`        B. `10₂`        C. `01₂`        D. `11₂`

15. *(bank, `Q_f3dac3aa5782`) [Review — B9 Strand 4 L17]* Arku entered `20` into a computer as quantity of pencils bought. How will the figure be represented in the computer for processing?
    A. `10011`        B. `10010`        C. `11001`        D. `10100`

---

### Section 4 — Paper 2: Visual / Flowchart Symbol & Diagram Identification and Sketching *(5 Questions)*

16. Study **Figure 1** (*Standard ANSI Flowchart Symbols Reference Chart*, badges `A`–`F`).
    (a) Identify by **symbol name** and **geometric shape** the symbols labelled **`A`**, **`B`**, **`C`** and **`D`**. `(4 marks)`
    (b) State the specific function of the symbols labelled **`E`** and **`F`**. `(2 marks)`

17. Study **Figure 2** (*The Three Algorithm Control Structures in Flowchart Form*, Panels `A`, `B` and `C`).
    (a) Identify the control structure illustrated in **Panel `A`**, **Panel `B`** and **Panel `C`**. `(3 marks)`
    (b) In **Panel `C`**, explain the purpose of the upward blue arrow labelled *"Repeat loop"* and state the exact value of **`Count`** when the loop exits along the **`No`** branch to `STOP`. `(3 marks)`

18. Study **Figure 3** (*Bidirectional Translation: Flowchart ↔ Structured Pseudocode*, Panels `A` and `B`, steps `1`–`6`).
    (a) Match numbered flowchart steps **`1`**, **`2`**, **`3`** and **`4`** in **Panel `A`** to their exact pseudocode lines in **Panel `B`**. `(4 marks)`
    (b) Explain why `OUTPUT "PASS"` and `OUTPUT "FAIL"` are **indented** in **Panel `B`**, and state the purpose of the closing keyword **`ENDIF`**. `(2 marks)`

19. *(bank, `Q_f1ae58e31dfc` part (c) + ANSI sketching)*
    (a) Draw and label neat sketches of **four** standard ANSI flowchart symbols: (i) **Terminator**; (ii) **Input / Output**; (iii) **Process** *(the symbol representing the processing stage)*; (iv) **Decision** *(clearly marking 1 entry and 2 labelled exits)*. `(4 marks)`
    (b) State **two** drawing rules that prevent flowlines from becoming confusing in a large flowchart. `(2 marks)`

20. Draw a neat, properly connected **ANSI flowchart** extending **Panel `B`** of **Figure 2** so that a guest preparing hot Milo answers **two** independent choices in sequence: first `WantSugar = "Yes"?` (add 2 spoons sugar vs skip sugar), and second `WantMilk = "Yes"?` (add milk vs skip milk), before stirring and serving the beverage. `(6 marks)`

---

### Section 5 — Paper 2: Structured Theory — Definitions and Enumerated Lists *(5 Questions)*

21. (a) What is an **algorithm** in computing? `(2 marks)`
    (b) State **four** essential properties of a good algorithm. `(4 marks)`

22. (a) Define each of the following terms:
        (i) **Flowchart**; `(2 marks)`
        (ii) **Structured pseudocode**. `(2 marks)`
    (b) State **two** advantages of designing an algorithm with a flowchart or pseudocode before typing actual code into an IDE. `(2 marks)`

23. *(bank, `Q_666ce344ed1c` indentation concept)*
    (a) List the **three** fundamental control structures of an algorithm and give **one** practical example of each. `(6 marks)`
    (b) A programmer indents lines inside a conditional block in pseudocode or code. State the main purpose of this **indentation**. `(2 marks)`

24. (a) Briefly explain the difference between a **pre-test loop** (`WHILE`), a **count-controlled loop** (`FOR`) and a **post-test loop** (`REPEAT...UNTIL`). `(3 marks)`
    (b) Explain what happens if a programmer forgets to include `SET Count = Count + 1` inside a `WHILE Count <= 3` loop, and name the resulting error. `(2 marks)`

25. *(bank, `Q_24304a6bbb41` concept + keywords)*
    (a) State the function of an **assignment statement** (such as `SET Total = Price * Qty`) in an algorithm. `(2 marks)`
    (b) State the exact action performed by each of these **four** pseudocode keywords: `INPUT`, `SET`, `IF...THEN...ELSE` and `OUTPUT`. `(4 marks)`

---

### Section 6 — Paper 2: Comparisons, Differentiations and Table Completion *(5 Questions)*

26. Differentiate between a **Flowchart** and **Structured Pseudocode** under the following **three** headings:
    (a) visual vs text representation; `(2 marks)`
    (b) ease of modification when requirements change; `(2 marks)`
    (c) suitability for large, multi-module programmes. `(2 marks)`

27. Differentiate between:
    (a) **Selection** and **Iteration** control structures; `(2 marks)`
    (b) an **Input/Output parallelogram** and a **Process rectangle** in ANSI flowcharting. `(2 marks)`

28. Differentiate between:
    (a) a **`WHILE` loop** and a **`FOR` loop**; `(2 marks)`
    (b) **Structured Pseudocode** and a **High-Level Programming Language** (such as Python). `(2 marks)`

29. Copy and complete the **Bidirectional Flowchart ↔ Pseudocode Mapping Table** below. `(6 marks)`

| ANSI Flowchart Element | Equivalent Structured Pseudocode Line / Keyword |
| :--- | :--- |
| **Terminator (Oval)** | ……… |
| ……… | `INPUT Mark` or `OUTPUT Grade` |
| **Process (Rectangle)** | ……… |
| ……… | `IF Amount >= 200 THEN ... ELSE ... ENDIF` |
| **Decision diamond with upward loop-back arrow** | ……… |
| ……… | Next sequential line directly below |

30. *[Review — B9 Strand 3 L12]* Copy and complete the comparison table distinguishing **E-Commerce** from **Traditional Brick-and-Mortar Commerce** (linking to automated MoMo checkout algorithms). `(4 marks)`

| Feature | E-Commerce (Online / MoMo Checkout) | Traditional Brick-and-Mortar Commerce |
| :--- | :--- | :--- |
| Operating hours & reach | ……… | ……… |
| Payment processing method | ……… | ……… |

---

### Section 7 — Paper 2: Bidirectional Translation, Dry-Run Tracing and Debugging *(5 Questions)*

31. **Flowchart → Pseudocode & Dry-Run Trace (Ghanaian Bookshop Discount):**
    A bookshop flowchart reads a customer's `Amount` in `GH₵`. A Decision diamond tests `Amount > 100?`. Along the **`Yes`** branch it computes `Discount = Amount * 0.05`; along the **`No`** branch it sets `Discount = 0`. Both branches merge into `NetPay = Amount - Discount`, followed by `OUTPUT NetPay` and `STOP`.
    (a) Translate this flowchart into complete, properly indented **structured pseudocode**. `(5 marks)`
    (b) Copy and complete a **dry-run trace table** (`Amount`, `Amount > 100?`, `Discount`, `NetPay`, `Output`) for two customers: **Customer 1 (`GH₵ 120.00`)** and **Customer 2 (`GH₵ 80.00`)**. `(4 marks)`

32. **Pseudocode → Flowchart & Dry-Run Trace (Sum of `1` to `4`):**
    Study the structured pseudocode below:

```text
START
SET Total = 0
FOR N = 1 TO 4
    SET Total = Total + N
NEXT N
OUTPUT Total
STOP
```

    (a) Translate this pseudocode into a labelled **ANSI flowchart** showing `START`, `SET Total = 0`, `SET N = 1`, the Decision diamond `N <= 4?`, the loop body (`Total = Total + N` and `N = N + 1`) with its upward loop-back arrow, `OUTPUT Total` on the `No` exit, and `STOP`. `(5 marks)`
    (b) Complete a **dry-run trace table** (`N`, `N <= 4?`, `Total`, `Output`) tracing every iteration until `STOP`. `(4 marks)`

33. **Dry-Run Tracing a `WHILE` Loop (Weekly MoMo Savings Tracker):**
    Trace the structured pseudocode below carefully:

```text
START
SET Savings = 0
SET Week = 1
WHILE Week <= 4 DO
    SET Savings = Savings + 25
    SET Week = Week + 1
ENDWHILE
OUTPUT Savings
STOP
```

    (a) Construct a complete **dry-run trace table** (`Week`, `Week <= 4?`, `Savings`, `Output`) showing every loop pass until termination. `(4 marks)`
    (b) State the final value displayed by `OUTPUT Savings` in `GH₵`, and state the exact value of `Week` when the `WHILE` condition first becomes `False`. `(2 marks)`

34. *(bank, `Q_af62274720f6` — 2026 BECE Essay format)*
    Study the numbered pseudocode below used to grade `3` pupils' Computing quiz marks:

```text
 1  START
 2  SET Count = 1
 3  WHILE Count <= 3 DO
 4      INPUT Mark
 5      IF Mark >= 50 THEN
 6          OUTPUT "PASS"
 7      ELSE
 8          OUTPUT "FAIL"
 9      ENDIF
10      SET Count = Count + 1
11  ENDWHILE
12  STOP
```

    Write the exact **line numbers and lines of pseudocode** that demonstrate each of the following in the algorithm:
    (a) **Sequence**; `(2 marks)`
    (b) **Selection**; `(2 marks)`
    (c) **Iteration**. `(2 marks)`

35. **Pseudocode Logic & Structural Debugging:**
    A Grade 9 pupil wrote the flawed pseudocode below to compute the **area of a rectangle** (`Length × Width`) and output `"Large"` if `Area >= 50` or `"Small"` otherwise:

```text
START
OUTPUT Length, Width
Area = Length + Width
IF Area >= 50
    PRINT "Large"
ELSE
    PRINT "Small"
STOP
```

    Identify **four** errors (logic or missing keyword errors) in the pupil's pseudocode and write the **corrected** structured pseudocode. `(6 marks)`

---

### Section 8 — Paper 2: Real-World BECE Case-Study Scenarios and Spiral Review *(5 Questions)*

36. *(bank, `Q_f1ae58e31dfc` — Official WAEC BECE 2024 Paper 2 Q1 Username Generator)*
    Your school's Programming Club adopts an updated username rule where `username` consists of the **last 3 letters of `surname`** joined to the **first 2 letters of `firstName`**.
    (a) Trace the updated rule to create the exact username for:
        (i) **Mark Elolo**; `(2 marks)`
        (ii) **Abena Osei**. `(2 marks)`
    (b) Write the complete **structured pseudocode** for this updated username generator, and name the **ANSI flowchart symbol** used for the processing step `SET username = part1 + part2`. `(6 marks)`

37. **NaCCA `B9.4.2.1.1` Real-World Optimisation Scenario (Canteen Hand-Washing & Beverage Station, `8 marks`):**
    At the Staralex JHS canteen, pupils must wash their hands properly before preparing hot Milo with optional sugar and/or milk.
    (a) State **two** ways a hand-washing algorithm can be optimised for both **hygiene correctness** and **shortest execution time / water efficiency**. `(2 marks)`
    (b) Write a complete **structured pseudocode** algorithm for preparing hot Milo with optional sugar (`WantSugar`) and optional milk (`WantMilk`), then trace the exact steps executed when **Kofi** enters `WantSugar = "No"` and `WantMilk = "Yes"`. `(6 marks)`

38. *[Review — B9 Strand 1 L01 & L04]*
    (a) Explain how a **classical computer** executing a sequential flowchart step-by-step differs from a **quantum computer** using **qubits** and **superposition**. `(3 marks)`
    (b) Describe **one** way a **voice-activated perceptual computing assistant** applies an Input → Process → Output algorithmic flow when answering a spoken question. `(2 marks)`

39. *[Review — B9 Strand 2 L06]* Your Computing Club is compiling a **Microsoft Word** user guide for your school's new **Library Book-Borrowing Flowchart**.
    (a) Name the best **SmartArt category** for illustrating a sequential book-borrowing workflow, and state the MS Word **Ribbon tab** that holds both **SmartArt** and **Shapes → Flowchart**. `(2 marks)`
    (b) State **two** other visual or multimedia elements (besides SmartArt) that improve clarity in a Word technical guide. `(2 marks)`

40. *[Review — B9 Strand 1 L05 & Strand 3 L12]* During a 90-minute computing lab session designing a **Mobile Money (MoMo)** cashless checkout flowchart:
    (a) State **two** algorithmic verification checks a MoMo checkout flowchart should evaluate in Decision diamonds before deducting `GH₵` from a customer's wallet. `(2 marks)`
    (b) State **two** practical ergonomic habits the student should practise during the 90-minute lab session to avoid **eyestrain** and **musculoskeletal (back/wrist) pain**. `(2 marks)`

---

<!-- pagebreak -->

## Complete Answers and Marking Scheme

### Paper 1 — Objective Answers (Sections 1–3)

1. **A** — An **algorithm** is a finite, ordered sequence of instructions designed to perform a specific task or solve a problem.
2. **D** — An algorithm is **a plan to solve a problem** written step-by-step before coding.
3. **B** — A flowchart's purpose in algorithm design is to **represent steps visually** using standard ANSI shapes and arrows.
4. **D** — **Pseudocode** is a **step-by-step outline of a program using informal, structured English-like language** (not compiled code or graphical symbols).
5. **A** — The three fundamental algorithm constructs (control structures) are **Sequence, selection and repetition (iteration)**.
6. **C** — The **rectangle** is the ANSI flowchart symbol used for the **processing stage** (calculations, assignments and actions).
7. **D** — The **diamond** (Decision symbol) always has **one point of entry** and **two points of exit** (`Yes`/`True` and `No`/`False`).
8. **A** — `IF Score > 50 THEN Pass` tests a condition to choose a branch, which demonstrates **selection**.
9. **A** — In pseudocode, the keyword **`FOR`** introduces a **count-controlled loop with a fixed number of iterations**.
10. **B** — **`FOR`** is the pseudocode keyword used to repeat an action a specific, known number of times (`IF`/`THEN` are for selection; `OUTPUT` displays results).
11. **B** — A good algorithm is characterised by efficiency, correctness and simplicity — **complexity** is *not* a desirable characteristic.
12. **D** — An algorithm sets out steps in **strict logical order**, so saying it sets out plans in a **disorderly style** is *not* true.
13. **D** — A core benefit of computational thinking is **enhanced logical reasoning** (options B and C are negative harms; D directly captures systematic algorithmic thinking).
14. **C** — `[Review — B9 L17]` In binary subtraction, `11₂ (3₁₀) − 10₂ (2₁₀) =` **`01₂`** (`1₁₀`).
15. **D** — `[Review — B9 L17]` Converting `20₁₀` to binary: `20 = 16 + 4 =` **`10100₂`** (`20÷2=10 R 0`, `10÷2=5 R 0`, `5÷2=2 R 1`, `2÷2=1 R 0`, `1÷2=0 R 1`, read bottom-to-top).

---

### Paper 2 — Theory Marking Scheme (Sections 4–8)

16. **(a)** Identification by name and geometric shape (`1 mark each = 4 marks`):
    - **`A`:** **Terminator** — Oval / rounded capsule
    - **`B`:** **Input / Output (I/O)** — Parallelogram
    - **`C`:** **Process** — Rectangle
    - **`D`:** **Decision** — Diamond / rhombus
    **(b)** Functions (`1 mark each = 2 marks`):
    - **`E` (Connector):** Links separated parts of a large flowchart on the same page using identical letters/numbers to avoid crossing lines.
    - **`F` (Flowline):** Connects flowchart symbols in logical order and shows the exact direction of execution.

17. **(a)** Control structures (`1 mark each = 3 marks`):
    - **Panel `A`:** **Sequence**
    - **Panel `B`:** **Selection**
    - **Panel `C`:** **Iteration** *(looping / repetition)*
    **(b)** In **Panel `C`**:
    - The upward blue *"Repeat loop"* arrow returns execution from `Count = Count + 1` back above the Decision diamond `Count <= 3?` so the PIN check repeats until the counter exceeds `3` `(2 marks)`.
    - Exact value of `Count` when the loop exits via the **`No`** branch: **`Count = 4`** *(because `4 <= 3` is False)* `(1 mark)`. `(3 marks)`

18. **(a)** Matching steps `1`–`4` (`1 mark each = 4 marks`):
    - **`1` (Start oval)** ↔ `START`
    - **`2` (Input parallelogram)** ↔ `INPUT Score`
    - **`3` (Decision diamond `Score >= 50?`)** ↔ `IF Score >= 50 THEN`
    - **`4` (Yes-branch Output parallelogram)** ↔ `OUTPUT "PASS"` *(indented inside `THEN`)*
    **(b)** `OUTPUT "PASS"` and `OUTPUT "FAIL"` are **indented** to show visually that they belong strictly inside the conditional `IF`/`ELSE` branches and execute only when their matching condition holds `(1 mark)`. **`ENDIF`** marks the exact end of the `IF...ELSE` selection block where both branches rejoin main execution `(1 mark)`. `(2 marks)`

19. **(a)** Neat labelled ANSI sketches (`1 mark each = 4 marks`):
    - (i) **Terminator:** rounded oval/capsule labelled `START` or `STOP`
    - (ii) **Input / Output:** slanted parallelogram labelled `INPUT` / `OUTPUT`
    - (iii) **Process:** crisp rectangle labelled with a calculation/action
    - (iv) **Decision:** diamond (rhombus) with 1 entry arrow at top and 2 exits clearly labelled `Yes` and `No`
    **(b)** Any **two** valid flowline drawing rules (`1 mark each = 2 marks`):
    - Flowlines must follow a consistent **top-to-bottom** and **left-to-right** direction with clear arrowheads.
    - Flowlines must **never cross**; use matching on-page **Connector** circles (`1` → `1`) whenever a line would cross another path.

20. Neat ANSI flowchart earning `6 marks`:
    - Oval `START` + Parallelogram `INPUT WantSugar` `(1 mark)`;
    - First Decision diamond `WantSugar = "Yes"?` with labelled **`Yes`** (`Add 2 spoons sugar`) and **`No`** (`Skip sugar`) boxes merging cleanly `(2 marks)`;
    - Parallelogram `INPUT WantMilk` + Second Decision diamond `WantMilk = "Yes"?` with labelled **`Yes`** (`Add milk`) and **`No`** (`Skip milk`) boxes merging cleanly `(2 marks)`;
    - Common Process box `Stir hot Milo & serve` → Oval `STOP` with proper arrowheads throughout `(1 mark)`.

21. **(a)** An **algorithm** is a finite, unambiguous, step-by-step set of ordered instructions designed to solve a specific problem or perform a task `(2 marks)`.
    **(b)** Any **four** properties (`1 mark each = 4 marks`): **Input**, **Output**, **Definiteness (unambiguity)**, **Finiteness**, **Effectiveness / Efficiency**, **Correctness / Simplicity**.

22. **(a)** Definitions (`2 marks each = 4 marks`):
    - (i) **Flowchart:** A visual diagram using standardised ANSI geometric symbols connected by directional arrows to represent the logical steps of an algorithm.
    - (ii) **Structured pseudocode:** An informal, language-independent, indented text outline of an algorithm written using standard uppercase keywords.
    **(b)** Any **two** advantages (`1 mark each = 2 marks`): catches logical errors/bugs before coding; separates problem-solving logic from strict programming syntax; serves as clear documentation for teams across any language.

23. **(a)** Three control structures with examples (`2 marks each: name + definition 1, example 1 = 6 marks`):
    - **Sequence:** Steps run strictly one after another in order *(e.g. proper hand-washing steps or computing `Total` then `Average`)*.
    - **Selection:** Tests a condition to choose one of two or more branches *(e.g. `IF Score >= 50 THEN "PASS" ELSE "FAIL"`, or choosing sugar/milk in Milo)*.
    - **Iteration (Looping):** Repeats a block of instructions until a condition is met *(e.g. a 3-attempt MoMo PIN check loop or summing marks for 30 pupils)*.
    **(b)** **Indentation** visually shows the **start, scope and end** of statements nested inside conditional (`IF...ELSE`) or loop (`WHILE`, `FOR`) blocks, making the algorithm much easier to read, trace and debug `(2 marks)`.

24. **(a)** Loop distinctions (`1 mark each = 3 marks`):
    - **`WHILE` (pre-test):** Evaluates condition *before* running the body (may run `0` times).
    - **`FOR` (count-controlled):** Repeats for a known, fixed count of iterations.
    - **`REPEAT...UNTIL` (post-test):** Runs body *first* and evaluates exit condition at the *bottom* (always runs at least `1` time).
    **(b)** Without `SET Count = Count + 1`, `Count` remains permanently stuck at `1`, so `Count <= 3` stays `True` forever and the algorithm never terminates `(1 mark)`. This error is called an **infinite loop** `(1 mark)`. `(2 marks)`

25. **(a)** An **assignment statement** evaluates an expression on the right-hand side and stores the resulting value inside the named variable on the left-hand side `(2 marks)`.
    **(b)** Four keywords (`1 mark each = 4 marks`):
    - **`INPUT`:** Accepts data entered by the user and stores it in a variable.
    - **`SET`:** Assigns a fixed value or computed expression result to a variable.
    - **`IF...THEN...ELSE`:** Tests a condition and runs one branch if True or the alternative branch if False.
    - **`OUTPUT`:** Displays results or text messages to the user.

26. Differentiating **Flowchart** vs **Structured Pseudocode** (`2 marks per heading = 6 marks`):
    - **(a) Representation:** A flowchart uses **visual ANSI shapes and arrows**, whereas pseudocode uses **indented plain-English text and uppercase keywords**.
    - **(b) Ease of modification:** Flowcharts are **time-consuming to edit** because adding steps requires redrawing boxes and arrows, whereas pseudocode is **fast to edit** by inserting or deleting lines of text.
    - **(c) Large programmes:** Flowcharts become **cluttered and spread over many pages** for complex systems, whereas pseudocode stays **compact, modular and easy to convert directly into code**.

27. **(a)** **Selection** evaluates a condition **once** to pick one branch among alternatives (`IF...ELSE`), whereas **Iteration** repeats a block of instructions **multiple times** until a stopping condition is reached (`WHILE`, `FOR`, `REPEAT`) `(2 marks)`.
    **(b)** An **Input/Output parallelogram** transfers data into or out of the system (`INPUT`, `OUTPUT`), whereas a **Process rectangle** carries out internal calculations, assignments or actions (`SET Total = A + B`) `(2 marks)`.

28. **(a)** A **`WHILE` loop** is condition-controlled and used when the number of repetitions is not fixed in advance (repeats while a condition remains True), whereas a **`FOR` loop** is count-controlled and used when the exact number of iterations is known beforehand `(2 marks)`.
    **(b)** **Structured pseudocode** is an informal human planning tool that cannot be compiled or executed directly by a computer, whereas a **high-level programming language** (such as Python) follows strict machine-readable syntax that a compiler or interpreter executes directly `(2 marks)`.

29. Completed Bidirectional Mapping Table (`1 mark` per blank cell = `6 marks`):
    - Row 1 (`Terminator (Oval)`): **`START` or `STOP`**
    - Row 2 (`INPUT Mark` / `OUTPUT Grade`): **Input / Output (Parallelogram)**
    - Row 3 (`Process (Rectangle)`): **`SET` / `COMPUTE` assignment statement** *(e.g. `SET Total = A + B`)*
    - Row 4 (`IF Amount >= 200 THEN ...`): **Decision (Diamond) with `Yes`/`No` branches merging downward**
    - Row 5 (`Decision diamond with upward loop-back arrow`): **`WHILE ... DO ... ENDWHILE`** *(or `FOR ... TO ... NEXT`)*
    - Row 6 (`Next sequential line directly below`): **Downward Flowline arrow (`↓`)**

30. `[Review — B9 Strand 3 L12]` Completed comparison table (`1 mark` per cell = `4 marks`):
    - **Operating hours & reach:** E-Commerce: **24/7 global/nationwide access from phone or PC** | Brick-and-Mortar: **Fixed opening hours tied to one physical shop location**
    - **Payment processing method:** E-Commerce: **Automated digital/cashless checkout (MoMo, Visa/Mastercard, GhIPSS QR)** | Brick-and-Mortar: **Mainly physical cash or manual in-person point-of-sale payment**

31. **(a)** Structured pseudocode for Bookshop `5%` Discount (`5 marks — START/STOP 1, INPUT Amount 1, IF/ELSE/ENDIF with indentation 2, NetPay & OUTPUT 1`):

```text
START
INPUT Amount
IF Amount > 100 THEN
    SET Discount = Amount * 0.05
ELSE
    SET Discount = 0
ENDIF
SET NetPay = Amount - Discount
OUTPUT NetPay
STOP
```

    **(b)** Dry-run trace table (`2 marks per customer row = 4 marks`):

| Customer | `Amount` (`GH₵`) | `Amount > 100?` | `Discount` (`GH₵`) | `NetPay` (`GH₵`) | Output |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Customer 1** | `120.00` | `True` (`Yes`) | `6.00` | `114.00` | `GH₵ 114.00` |
| **Customer 2** | `80.00` | `False` (`No`) | `0.00` | `80.00` | `GH₵ 80.00` |

32. **(a)** ANSI Flowchart translation (`5 marks`):
    - Oval `START` → Rectangle `SET Total = 0` → Rectangle `SET N = 1` `(1 mark)`;
    - Decision diamond `N <= 4?` with `Yes` and `No` exits labelled `(1 mark)`;
    - **`Yes`** branch: Rectangle `SET Total = Total + N` → Rectangle `SET N = N + 1` → upward loop-back arrow returning cleanly above `N <= 4?` `(2 marks)`;
    - **`No`** branch: Parallelogram `OUTPUT Total` → Oval `STOP` `(1 mark)`.
    **(b)** Dry-run trace table (`4 marks — 1 mark per iteration row + exit verification`):

| Step | `N` | `N <= 4?` | `Total` (After `Total + N`) | Output |
| :---: | :---: | :---: | :---: | :---: |
| Init | — | — | `0` | — |
| Pass `1` | `1` | `True` | `1` (`0 + 1`) | — |
| Pass `2` | `2` | `True` | `3` (`1 + 2`) | — |
| Pass `3` | `3` | `True` | `6` (`3 + 3`) | — |
| Pass `4` | `4` | `True` | `10` (`6 + 4`) | — |
| Exit | `5` | `False` | `10` | **`10`** |

33. **(a)** Complete dry-run trace table for Weekly MoMo Savings (`4 marks`):

| Pass | `Week` (Start) | `Week <= 4?` | `Savings` (After `+ 25`) | `Week` (After `+ 1`) | Output |
| :---: | :---: | :---: | :---: | :---: | :---: |
| Init | `1` | — | `0` | — | — |
| `1` | `1` | `True` | `25` | `2` | — |
| `2` | `2` | `True` | `50` | `3` | — |
| `3` | `3` | `True` | `75` | `4` | — |
| `4` | `4` | `True` | `100` | `5` | — |
| Exit | `5` | `False` | `100` | `5` | **`GH₵ 100`** |

    **(b)** Final value displayed: **`GH₵ 100`** `(1 mark)`. Value of `Week` when `Week <= 4` first evaluates to `False`: **`Week = 5`** `(1 mark)`. `(2 marks)`

34. Identifying the three control structures from the numbered lines (`2 marks each = 6 marks`):
    - **(a) Sequence:** Lines **`1–2`** (`START` followed by `SET Count = 1`), or lines **`4–5`** (`INPUT Mark` followed directly by the `IF` check), or lines **`9–10`** (`ENDIF` followed by `SET Count = Count + 1`) — statements running straight in order.
    - **(b) Selection:** Lines **`5–9`** (`IF Mark >= 50 THEN` / `OUTPUT "PASS"` / `ELSE` / `OUTPUT "FAIL"` / `ENDIF`).
    - **(c) Iteration:** Lines **`3–11`** (`WHILE Count <= 3 DO` … `SET Count = Count + 1` / `ENDWHILE`).

35. Four errors identified (`½ mark each = 2 marks`) + corrected structured pseudocode (`4 marks`) = `6 marks`:
    - **Error 1:** Line 2 uses `OUTPUT Length, Width` instead of **`INPUT Length, Width`** (the algorithm must read dimensions before computing).
    - **Error 2:** Line 3 uses addition (`Length + Width`) instead of multiplication (**`SET Area = Length * Width`**) to compute rectangle area.
    - **Error 3:** Line 4 omits the keyword **`THEN`** after `IF Area >= 50`.
    - **Error 4:** The `IF...ELSE` block is missing its closing keyword **`ENDIF`** before `STOP`.
    - **Corrected Structured Pseudocode:**

```text
START
INPUT Length, Width
SET Area = Length * Width
IF Area >= 50 THEN
    OUTPUT "Large"
ELSE
    OUTPUT "Small"
ENDIF
STOP
```

36. **(a)** Tracing the updated username rule (`2 marks each = 4 marks`):
    - (i) **Mark Elolo:** last 3 letters of `Elolo` (`olo`) + first 2 letters of `Mark` (`Ma`) = **`oloMa`**
    - (ii) **Abena Osei:** last 3 letters of `Osei` (`sei`) + first 2 letters of `Abena` (`Ab`) = **`seiAb`**
    **(b)** Structured pseudocode (`5 marks`) + ANSI symbol (`1 mark`) = `6 marks`:

```text
START
INPUT firstName
INPUT surname
SET part1 = last three letters of surname
SET part2 = first two letters of firstName
SET username = part1 + part2
OUTPUT username
STOP
```

    - ANSI flowchart symbol for `SET username = part1 + part2`: **Process symbol (Rectangle)** `(1 mark)`.

37. **(a)** Two hand-washing optimisations (`1 mark each = 2 marks`):
    - Turn **off** the tap while lathering soap for 20 seconds so clean water is conserved without sacrificing hygiene.
    - Keep soap and a clean towel/air dryer directly beside the basin so steps run in one unbroken sequence with zero wasted walking time.
    **(b)** Structured pseudocode (`4 marks`) + Trace for Kofi (`2 marks`) = `6 marks`:

```text
START
Switch on kettle to boil water
Add 2 teaspoons of Milo powder into a clean mug
INPUT WantSugar
IF WantSugar = "Yes" THEN
    Add 2 teaspoons of sugar
ENDIF
INPUT WantMilk
IF WantMilk = "Yes" THEN
    Add 2 tablespoons of milk
ENDIF
Pour boiled water into mug and stir once thoroughly
OUTPUT "Hot Milo ready"
STOP
```

    - **Trace for Kofi (`WantSugar = "No"`, `WantMilk = "Yes"`):** Kettle boils water → 2 tsp Milo added → `WantSugar = "Yes"?` is **False** (sugar skipped) → `WantMilk = "Yes"?` is **True** (2 tbsp milk added) → boiled water poured & stirred → outputs `"Hot Milo ready"` *(unsweetened Milo with milk)* `(2 marks)`.

38. `[Review — B9 Strand 1 L01 & L04]`
    **(a)** A **classical computer** stores data in binary bits (`0` OR `1` at a time) and evaluates flowchart paths one branch after another sequentially, whereas a **quantum computer** uses **qubits** that hold `0` and `1` simultaneously (**superposition**), allowing it to explore massive parallel solution spaces at once `(3 marks)`.
    **(b)** A voice-activated perceptual assistant captures spoken audio via a microphone (**Input**), converts speech to text and runs an intent-matching algorithm (**Process**), and speaks or displays the answer (**Output**) `(2 marks)`.

39. `[Review — B9 Strand 2 L06]`
    **(a)** **Process** SmartArt category `(1 mark)`; found under the **`Insert`** ribbon tab in Microsoft Word (`Insert` → `SmartArt` and `Insert` → `Shapes` → `Flowchart`) `(1 mark)`. `(2 marks)`
    **(b)** Any **two** visual/multimedia elements (`1 mark each = 2 marks`): labelled screenshots/pictures, structured tables, callout text boxes, icons, or embedded QR links to tutorial videos.

40. `[Review — B9 Strand 1 L05 & Strand 3 L12]`
    **(a)** Any **two** algorithmic security/verification checks (`1 mark each = 2 marks`): `PIN = CorrectPIN?` (within max 3 attempts); `WalletBalance >= PayableAmount?` (sufficient funds check); `ConfirmTransaction = "Yes"?` (explicit merchant confirmation).
    **(b)** Any **two** ergonomic habits (`1 mark each = 2 marks`): follow the **20-20-20 visual rest rule** (every 20 minutes, look 20 feet away for 20 seconds) and position the monitor top edge at eye level; sit upright with feet flat on the floor and wrists straight/neutral over the keyboard.
