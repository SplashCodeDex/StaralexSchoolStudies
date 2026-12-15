# Lesson 09 — Electronic Spreadsheet I: Multi-Level Sorting, Auto-Filtering & Data Validation

**Subject:** Computing (Grade 9 / Basic 9)
**Strand 2:** Productivity Software | **Sub-strand 4:** Introduction to Electronic Spreadsheet
**NaCCA Indicator:** `B9.2.4.1.1` *(Perform data filtering, sorting and validation — Fields, Records, Structured vs Unstructured Tables, constructing a structured class table, Single- & Multi-Level Sorting, Auto-Filtering and Data Validation)*
**BECE Paper 2 Alignment:** Compulsory 24-mark practical / scenario (`Q1`) + 12-mark structured theory (`Q2–Q5`)

---

## Preamble

Imagine being the JHS 3 form master at a Ghanaian school with 120 learners across three classes (`9A`, `9B` and `9C`). At the end of the term, your headteacher asks for three urgent things in five minutes: first, arrange every learner by class from `9A` to `9C`, with the highest Computing score at the top of each class; second, display *only* the learners who scored below 50 marks so they can join remedial classes — without deleting anyone else's marks; and third, make sure no teacher ever accidentally types `150` instead of `50` or writes `"9-A"` instead of `"9A"` in the markbook.

Doing those three jobs manually on paper would take hours and invite careless errors. In Basic 7 and Basic 8, you learnt how Microsoft Excel organises rows, columns, cell addresses, statistical functions (`SUM`, `AVERAGE`, `COUNT`, `COUNTIF`, `MAX`, `MIN`) and absolute cell referencing (`$A$1`). In Grade 9, you step up to **advanced spreadsheet data management**: designing clean **Structured Tables**, executing **Multi-Level Sorting**, applying **Auto-Filtering** and locking cell accuracy with **Data Validation**. In BECE Computing Paper 1 and Paper 2, examiners regularly test **Fields vs Records**, **table grid dimensions**, **Excel sorting rules**, **AutoFilter vs deleting data**, **Data Validation settings and error alert styles**, and practical school markbook or tuck-shop inventory scenarios.

**Words to know first:**
- **Electronic spreadsheet** — an application software programme (such as **Microsoft Excel**, **Google Sheets** or **LibreOffice Calc**) that arranges data in a grid of rows and columns for automated calculation, analysis and record management.
- **Workbook** — a complete spreadsheet file (saved with the **`.xlsx`** file extension in modern MS Excel) that contains one or more individual worksheets.
- **Worksheet** — a single grid page of horizontal rows (numbered `1, 2, 3…`) and vertical columns (lettered `A, B, C…`) inside a workbook.
- **Range** — a rectangular group of adjacent cells containing related data, written by its top-left and bottom-right cell references separated by a colon (for example, `A1:E21`).
- **Field (Column)** — a single vertical column in a data table that stores one specific category or piece of information (attribute) across all entries, such as `Student ID`, `Full Name`, `Class` or `Score`.
- **Record (Row)** — a single horizontal row in a data table that holds all the related fields describing one complete item or person (for example, all details of one learner).
- **Header Row** — the dedicated top row of a table containing clear, unique titles (field names) that label the data stored in each column beneath it.
- **Structured Table** — a formally organised tabular dataset (created in MS Excel via **`Insert → Table`** or **`Ctrl+T`**) with one clear Header Row, uniform columns (fields), complete unbroken rows (records), zero blank separator rows or merged cells, and built-in AutoFilter dropdowns.
- **Unstructured Table (Raw / Unstructured Data)** — loosely laid-out worksheet data that lacks formal table definition and often contains scattered notes, merged title cells, blank rows, mixed data types or inconsistent column headings that break automated sorting and filtering.
- **Data Sorting** — rearranging the records of a table into a logical order based on one or more columns, either **Ascending** (`A → Z`, `Smallest → Largest`, oldest → newest) or **Descending** (`Z → A`, `Largest → Smallest`, newest → oldest).
- **Multi-Level Sorting** — sorting a dataset by two or more criteria in priority order (`Sort by` primary column, then `Then by` secondary column via **`Add Level`**) so ties in the first column are broken cleanly by the second column.
- **Auto-Filtering** — temporarily displaying only the records that satisfy chosen criteria (such as `Class = 9A` or `Score > 70`) while **hiding** — never deleting — all non-matching rows.
- **Data Validation** — an MS Excel control (**`Data → Data Tools → Data Validation`**) that restricts what type or range of values a user is allowed to enter into selected cells, preventing typing mistakes before they corrupt calculations.
- **Input Message** — an optional yellow guidance box inside Data Validation that appears automatically when a user selects a validated cell, telling them what valid format to type.
- **Error Alert** — a pop-up notification triggered by Data Validation whenever a user tries to enter data that violates the validation rule, configured as **Stop**, **Warning** or **Information**.
- **Freeze Panes** — a worksheet view feature (**`View → Freeze Panes`**) that locks specified top rows (such as the Header Row) or left columns on screen while you scroll through a long table.
- **Conditional Formatting** — an Excel styling feature (**`Home → Conditional Formatting`**) that automatically colours or highlights cells whose values meet a specified condition (such as red shading for scores below 50).

---

## Theory Questions and Answers

### A. Fields, Records & Structured vs Unstructured Tables (`B9.2.4.1.1`)

Q1. What is a **Field** in an Excel data table?
Ans. A **field** is a single vertical column in a data table that stores one specific piece of information (attribute) — such as `Full Name`, `Class` or `Score` — for every entry.

Q2. What is a **Record** in an Excel data table?
Ans. A **record** is a single horizontal row in a data table that brings together all the fields describing one complete person, transaction or item.

Q3. Why are columns named by **alphabets** and rows named by **numbers** in MS Excel?
Ans. Naming columns with letters (`A, B, C…`) and rows with numbers (`1, 2, 3…`) gives every cell intersection a unique, unambiguous **cell reference** (such as `B3` or `E7`) for formulas, sorting and validation.

Q4. How do you calculate the exact **grid size** (columns and rows) needed for a structured class table?
Ans. The number of **columns** equals the number of fields to record, while the number of **rows** equals the number of member records **plus one extra row** for the Header Row (for example, `Name` and `Role` for `10` club members requires **`2 columns and 11 rows`**).

Q5. Differentiate between a **Structured Table** and an **Unstructured Table** in MS Excel.
Ans.

| Feature | Structured Table (`Ctrl+T`) | Unstructured Table (Unstructured Range) |
| :--- | :--- | :--- |
| **Header Row** | Has one clear, unique Header Row automatically recognised by Excel (`My table has headers`). | Often lacks formal headers, mixes titles across multiple rows or uses merged header cells. |
| **Layout & Gaps** | Contains zero empty separator rows or blank columns; each column holds one consistent data type. | Often contains blank spacer rows, stray footnotes, inconsistent formats (`9A`, `9-A`, `Nine A`) or merged cells. |
| **Built-in Controls** | Automatically adds **AutoFilter dropdown arrows**, alternating banded rows and dynamic range expansion when new records are added. | Requires manual re-selection whenever new rows are added and easily breaks sorting or formula ranges. |
| **Formula & Analysis Readiness** | Supports reliable Multi-Level Sorting, Auto-Filtering, Data Validation, Charts and Pivot Tables immediately. | Frequently scrambles records during sorting or throws formula errors (`#VALUE!`) due to mixed text and numbers. |

The difference is that a **structured table** enforces a uniform, unbroken field-and-record architecture with formal headers and built-in table tools, whereas an **unstructured table** has irregular gaps, merged cells or mixed entries that hinder automated sorting and analysis.

Q6. State **four** practical rules to follow when constructing a **structured class data table** in MS Excel.
Ans.
- Place a clear, short, unique **field name** in every cell of the top Header Row (e.g. `Student ID`, `Full Name`, `Class`, `Gender`, `Score`).
- Store **one single data type per column** (for example, pure numbers in `Score` without writing `"85 marks"` or `"85%"` as text).
- Leave **no completely blank rows or blank columns** inside the table body, and avoid merging cells inside data rows.
- Convert the range into an official Excel Table using **`Insert → Table`** (or **`Ctrl+T`**) with **`My table has headers`** ticked.

Q7. Write **five** sequential steps to construct a **Structured Table** from a class dataset in cells `A1:E21` of MS Excel.
Ans.
1. Type clear, unique column headers in row `1` (`A1:E1`) and enter each learner's details in unbroken rows beneath (`A2:E21`).
2. Click any single cell inside the dataset (for example, `B2`) or select the entire range `A1:E21`.
3. Click the **Insert tab** on the Ribbon and choose **Table** in the **Tables group** (or press the keyboard shortcut **`Ctrl+T`**).
4. In the **Create Table** dialog box, confirm the detected range (`=$A$1:$E$21`) and ensure the checkbox **`My table has headers`** is ticked.
5. Click **OK** so Excel formats the range with banded rows, a shaded Header Row and built-in **AutoFilter dropdown arrows**.

![MS Excel Structured Table, Auto-Filter Controls and Multi-Level Sort Priority](diagrams/figure_01_structured_table_sort_filter.png)

*Figure 1: Annotated MS Excel structured JHS 3 markbook showing Field (`A`), Record (`B`), Header Row with AutoFilter dropdowns (`C`) and Structured Table body (`D`), paired with the `Data → Sort` Multi-Level Sort priority dialog (`Level 1: Class A→Z`, `Level 2: Score Largest→Smallest`).*

---

### B. Single-Level & Multi-Level Sorting and Auto-Filtering (`B9.2.4.1.1`)

Q8. What is **Single-Level Sorting**?
Ans. **Single-level sorting** rearranges all rows of a table according to the values in **one** column only — for instance, arranging learners alphabetically by `Full Name` (`A → Z`) or ranking scores from `Largest to Smallest`.

Q9. What is **Multi-Level Sorting** (Custom Sort)?
Ans. **Multi-level sorting** arranges a table using **two or more columns in hierarchical order** — sorting first by a primary field (`Sort by`, e.g. `Class` `A → Z`) and then breaking ties within each group using a secondary field (`Then by`, e.g. `Score` `Largest → Smallest`), as illustrated in **Figure 1**.

Q10. Differentiate between **Ascending Order** and **Descending Order** when sorting data.
Ans.

| Sort Order | Text Values | Numeric Values | Date Values |
| :--- | :--- | :--- | :--- |
| **Ascending Order** | `A → Z` *(e.g. Abena, Ama, Kofi)* | `Smallest → Largest` *(e.g. `45, 78, 92`)* | `Oldest → Newest` *(e.g. Jan → Dec)* |
| **Descending Order** | `Z → A` *(e.g. Yaw, Kofi, Ama)* | `Largest → Smallest` *(e.g. `94, 85, 74`)* | `Newest → Oldest` *(e.g. Dec → Jan)* |

The difference is that **ascending order** moves upward from lowest/earliest (`A→Z`, smallest to largest), whereas **descending order** moves downward from highest/latest (`Z→A`, largest to smallest).

Q11. Why must a user **never** highlight and sort a single column in isolation inside an unstructured markbook?
Ans. Sorting one column in isolation reorders only that single column while leaving all adjacent columns frozen, which **scrambles records** and permanently assigns one learner's exam score to the wrong classmate's name.

Q12. State **four** official Microsoft Excel sorting rules frequently tested in BECE Paper 1 objectives.
Ans.
- Data can be sorted in both **ascending** (`A → Z` / smallest to largest) and **descending** (`Z → A` / largest to smallest) order.
- Rows containing **blank cells** in the sort column are always placed at the **bottom** of the sorted list (whether sorting ascending or descending).
- Manually **hidden rows are not moved** during a standard range sort — so always unhide rows first to prevent misaligned data.
- In Excel's ascending sort sequence, **numbers stored as text (`'0–'9`) are sorted BEFORE letters (`A–Z`)**, never after text alone.

Q13. Write **five** sequential steps to perform a **Multi-Level Sort** in MS Excel (`Class: A to Z`, then `Score: Largest to Smallest`).
Ans.
1. Click any single cell inside the structured table (or select the entire table including headers).
2. Click the **Data tab** on the Ribbon and select **Sort** in the **Sort & Filter group**.
3. Confirm **`My data has headers`** is ticked; under **Level 1 (`Sort by`)**, choose **`Class`**, leave `Sort On` as `Cell Values` and set `Order` to **`A to Z`**.
4. Click **`Add Level`**; under **Level 2 (`Then by`)**, choose **`Score`**, leave `Sort On` as `Cell Values` and set `Order` to **`Largest to Smallest`**.
5. Click **OK** so Excel groups `9A`, `9B` and `9C` sequentially and ranks the highest scorers first within each class.

Q14. What is **Auto-Filtering**, and how does it differ from **deleting** rows?
Ans. **Auto-Filtering** (`Data → Filter` or `Ctrl+Shift+L`) displays only records that match chosen criteria while keeping non-matching rows safely **hidden** in memory, whereas **deleting** permanently removes rows from the worksheet and alters formulas.

Q15. Mention **four** types of filter criteria available inside an MS Excel AutoFilter dropdown menu.
Ans.
- **Checkbox selection:** ticking or unticking exact values (for example, showing only `9A` and `9B`).
- **Text Filters:** filtering text fields using rules such as `Equals`, `Begins With`, `Ends With` or `Contains` (e.g. surnames beginning with `"A"`).
- **Number Filters:** filtering numeric columns using rules such as `Greater Than`, `Less Than`, `Between`, `Top 10` or `Above Average`.
- **Date Filters & Filter by Colour:** isolating records within a specific month/term or displaying only cells shaded with a Conditional Formatting colour.

Q16. Write **five** sequential steps to apply a **Number Filter (`Greater Than 70`)** and later **Clear** the filter in MS Excel.
Ans.
1. Click any cell inside the table and turn on filter dropdown arrows via **`Data → Filter`** (or press **`Ctrl+Shift+L`**).
2. Click the **AutoFilter dropdown arrow** (`▼`) on the **`Score`** column header.
3. Hover over **`Number Filters`** and select **`Greater Than…`**.
4. Type **`70`** in the `is greater than` value box and click **OK** so only learners scoring above 70 remain visible (notice the funnel icon on the `Score` header and blue row numbers).
5. To restore every hidden record afterwards, click **`Data → Clear`** in the **Sort & Filter group** (or open the `Score` dropdown and click **`Clear Filter From "Score"`**).

---

### C. Data Validation, Alert Styles & Essential Excel Shortcuts (`B9.2.4.1.1`)

Q17. What is **Data Validation** in MS Excel, and where is it located on the Ribbon?
Ans. **Data Validation** is a preventive accuracy tool located at **`Data → Data Tools → Data Validation`** that enforces strict rules on selected cells so invalid entries are stopped or flagged immediately at data-entry time.

Q18. State the **three configuration tabs** of the MS Excel **Data Validation** dialog box shown in **Figure 2 (`T1–T3`)** and state the role of each tab.
Ans.
- **Settings (`T1`):** defines the actual **validation rule** under `Allow:` (such as `Whole number` between `0` and `100`, `Decimal`, `List`, `Date`, `Time` or `Text length`).
- **Input Message (`T2`):** creates an optional yellow **on-screen guidance tooltip** that appears automatically whenever a user selects the cell, explaining what input is expected before they start typing.
- **Error Alert (`T3`):** configures the **pop-up response** triggered whenever a user types a value that breaks the `Settings` rule, choosing among **Stop**, **Warning** or **Information** styles.

![MS Excel Data Validation Architecture and Invalid-Entry Rejection Flow](diagrams/figure_02_data_validation_architecture.png)

*Figure 2: MS Excel Data Validation three-tab architecture (`T1: Settings`, `T2: Input Message`, `T3: Error Alert` — Stop, Warning, Information) paired with a live invalid-entry rejection workflow (`Score = 125` blocked by a `0–100` Whole Number Stop rule).*

Q19. Differentiate among the **three Error Alert styles** on the **Error Alert** tab (`T3` in **Figure 2**).
Ans.

| Error Alert Style | Icon | Behaviour on Invalid Entry | Dialog Buttons | Best Practical Use |
| :--- | :--- | :--- | :--- | :--- |
| **Stop** *(Default)* | Red circle with white `X` | **Strictly blocks** invalid input; user cannot save the bad value into the cell. | `Retry` / `Cancel` | Exam scores (`0–100`), Student IDs, fixed class codes (`9A–9C`). |
| **Warning** | Amber triangle with `!` | Warns the user that the entry breaks the rule, **but permits override** if confirmed. | `Yes` / `No` / `Cancel` | Unusual stock prices or overtime hours that are rare but occasionally valid. |
| **Information** | Blue circle with `i` | Displays an advisory notice only and **accepts** the invalid entry once acknowledged. | `OK` / `Cancel` | Soft reminders or optional notes where strict blocking is unnecessary. |

The difference is that **Stop** strictly rejects invalid entries, **Warning** cautions the user while allowing manual override, and **Information** merely notifies the user before accepting the value.

Q20. Write **five** sequential steps to restrict a **`Score`** column (`E2:E41`) to whole numbers between `0` and `100` (with an Input Message and a Stop Error Alert) in MS Excel.
Ans.
1. Select the target cells **`E2:E41`** (excluding the header cell `E1`).
2. Click the **Data tab**, go to the **Data Tools group** and click **Data Validation**.
3. On the **Settings tab**, set **`Allow:`** to **`Whole number`**, set **`Data:`** to **`between`**, type **`0`** in `Minimum:` and **`100`** in `Maximum:`.
4. Click the **Input Message tab**, tick **`Show input message when cell is selected`**, enter a clear Title (e.g. `Enter Computing Score`) and Message (e.g. `Type a whole number from 0 to 100`).
5. Click the **Error Alert tab**, keep `Style:` set to **`Stop`**, enter an Error Message (e.g. `Invalid Score! Enter 0 to 100 only.`) and click **OK**.

Q21. How do you configure a **Dropdown List** using Data Validation so teachers can only pick `9A`, `9B` or `9C` in the `Class` column?
Ans. Select the `Class` cells (`C2:C41`), open **`Data → Data Validation → Settings`**, set **`Allow:`** to **`List`**, type **`9A, 9B, 9C`** (or select a clean reference range) inside **`Source:`**, ensure **`In-cell dropdown`** is ticked, and click **OK**.

Q22. Copy and study the table of **key MS Excel shortcuts, Ribbon paths and companion tools** for Lesson 09.
Ans.

| Feature / Tool | Shortcut / Ribbon Path | Primary Function |
| :--- | :--- | :--- |
| **Create Structured Table** | `Ctrl+T` / `Insert → Table` | Converts a data range into a formatted Excel Table with headers and filter buttons |
| **Toggle Auto-Filter** | `Ctrl+Shift+L` / `Data → Filter` | Turns column header AutoFilter dropdown arrows on or off |
| **Multi-Level Sort** | `Data → Sort → Add Level` | Sorts records by primary, secondary and additional priority columns |
| **Clear Active Filter** | `Data → Clear` | Restores all temporarily hidden rows without removing filter arrows |
| **Data Validation** | `Data → Data Tools → Data Validation` | Restricts cell input via `Settings`, `Input Message` and `Error Alert` |
| **Open Cell Dropdown List** | `Alt+Down Arrow` | Opens a Data Validation dropdown or AutoFilter list from the keyboard |
| **Freeze Panes** | `View → Freeze Panes` | Locks top header rows or left columns visible while scrolling long tables |
| **Conditional Formatting** | `Home → Conditional Formatting` | Colours cells automatically based on numeric or text rules |
| **Save / New Workbook** | `Ctrl+S` / `Ctrl+N` (`File → New`) | Saves changes (`.xlsx`) or opens a fresh blank Excel workbook |

---

## Worked BECE Examination Exemplars

*Study these authentic BECE Computing questions and model marking-scheme answers carefully before attempting the 40-question drill battery.*

### Exemplar 1 *(Authentic BECE Paper 1 Objective Trio — `Q_b9d5d70c5718`, `Q_c7add186f5dd` & `Q_b98f57572170`, 3 × 1 = 3 Marks)*

**Item A (`Q_b9d5d70c5718`):** A column in a data table is called a
A. unit        B. field        C. row        D. record

**Item B (`Q_c7add186f5dd`):** A student wants to insert a table that shows the "Name" and "Role" of 10 members. What is the appropriate table grid size?
A. 10 columns and 2 rows        B. 2 columns and 11 rows        C. 1 column and 10 rows        D. 5 columns and 5 rows

**Item C (`Q_b98f57572170`):** Which of the following is not true about sorting data in Excel?
A. Data can be sorted in ascending and descending order
B. Rows with blank cells are placed at the bottom of the sorted list
C. Hidden rows are not moved
D. Numbers used as text are sorted after text alone

**Model Answers:**
- **Item A: B — field** `[1 mark]`. *Why:* Each vertical column in a structured table stores one attribute and is called a **field**; each horizontal row is a **record**.
- **Item B: B — 2 columns and 11 rows** `[1 mark]`. *Why:* Two fields (`Name`, `Role`) need **2 columns**; `10` member records plus **1 Header Row** require `10 + 1 = 11` **rows**.
- **Item C: D — Numbers used as text are sorted after text alone** `[1 mark]`. *Why:* Statements A, B and C are all true in MS Excel. Statement D is false because in Excel's ascending sort sequence (`0–9`, punctuation, then `A–Z`), numbers stored as text are sorted **before** letters/text alone, not after.

---

### Exemplar 2 *(Authentic BECE Paper 2 Theory — `Q_3d574d7e3dc6` & `Q_a0eb61f423ec`, 7 Marks)*

**(a)** State **three** benefits of using electronic spreadsheet software. `[3 marks]`
**(b)** Write down the steps in the right order of creating a new workbook in Excel program. `[4 marks]`

**Model Marking-Scheme Answer:**
- **(a)** Any **three** valid benefits (`1 mark each × any 3 = 3 marks`):
  - Efficient data organisation and structured storage in rows and columns.
  - Automated calculations using built-in formulas and functions.
  - Easy data manipulation and analysis through sorting, filtering and validation.
  - Clear data visualisation through charts and graphs.
  - Improved collaboration and digital sharing of records.
- **(b)** Four sequential steps to create a new workbook (`1 mark each = 4 marks`):
  1. Launch Microsoft Excel from the Start menu or taskbar (or work inside an open Excel window).
  2. Click the **File tab** on the top-left corner of the Ribbon to open Backstage view.
  3. Click **New** from the left-hand menu panel.
  4. Click **Blank workbook** (or press the shortcut **`Ctrl+N`**) to open a fresh worksheet ready for data entry.

---

### Exemplar 3 *(BECE Compulsory Paper 2 Practical Scenario Model — `B9.2.4.1.1`, 8 Marks)*

The ICT Prefect of Koforidua JHS enters end-of-term marks for 35 learners into MS Excel (`Student ID`, `Full Name`, `Class`, `Score`). She notices that someone typed `118` in the `Score` column and wrote `"9-B"` instead of `"9B"`.
**(a)** State the exact MS Excel feature she should apply to prevent invalid scores and inconsistent class names during data entry. `[2 marks]`
**(b)** Specify the exact **`Settings`** tab configuration she must use for: (i) the **`Score`** column; (ii) the **`Class`** column (`9A`, `9B`, `9C`). `[4 marks]`
**(c)** State which **Error Alert** style she should choose so Excel completely blocks invalid entries, and explain why. `[2 marks]`

**Model Marking-Scheme Answer:**
- **(a)** **Data Validation** (`Data → Data Tools → Data Validation`) `(2 marks)`.
- **(b)** (`2 marks each = 4 marks`):
  - **(i) Score column:** `Allow: Whole number`, `Data: between`, `Minimum: 0`, `Maximum: 100`.
  - **(ii) Class column:** `Allow: List`, `Source: 9A, 9B, 9C` with `In-cell dropdown` ticked.
- **(c)** Choose the **Stop** Error Alert style `(1 mark)` because **Stop** strictly rejects any entry that breaks the rule and forces the user to click **Retry** or **Cancel**, preventing bad marks from entering the sheet `(1 mark)`. `(2 marks)`

---

<!-- pagebreak -->

## Exercises (BECE Paper 1 & Paper 2 Blueprint — 40 Questions)

### Section 1 — Paper 1: Core Definitions and Concept Identification *(5 × 1 = 5 marks)*

1. *(bank, `Q_b9d5d70c5718`)* A column in a data table is called a
   A. unit        B. field        C. row        D. record

2. *(bank, `Q_e8914413413f`)* A single piece of information in a database, such as a student's name, is a
   A. Record        B. Field        C. Table        D. File

3. *(bank, `Q_2fc533d6b9eb`)* In a spreadsheet a group of adjacent cells, often containing similar data is called a
   A. table.        B. range.        C. column.        D. row.

4. *(bank, `Q_9c579e37a59b`)* The electronic application used for financial records is known as
   A. accounts book.        B. grid lines.        C. presentation.        D. spreadsheet.

5. *(bank, `Q_d92e037ebe49`)* Columns are named by………….. and rows are named by……..
   A. Numbers, alphabets.        B. Alphabets, numbers        C. Symbols, numbers        D. Numbers, symbols

---

### Section 2 — Paper 1: Spreadsheet Features, Table Sizing and Validation Controls *(5 × 1 = 5 marks)*

6. *(bank, `Q_61e23f29e840`)* Bello formatted Microsoft Excel worksheet cells with different colours based on specific conditions and it was very beautiful. Which of the given features can a student use to achieve the same results as Bello?
   A. Conditional formatting        B. Conditional sorting        C. Conditional filtering        D. Conditional validation

7. *(bank, `Q_a2c692808732`)* The feature that allows a user to freeze specific rows or columns in a spreadsheet application is
   A. freeze tab.        B. freeze panes.        C. freeze cells.        D. freeze sheets.

8. *(bank, `Q_c7add186f5dd`)* A student wants to insert a table that shows the "Name" and "Role" of 10 members. What is the appropriate table grid size?
   A. 10 columns and 2 rows        B. 2 columns and 11 rows        C. 1 column and 10 rows        D. 5 columns and 5 rows

9. *(bank, `Q_1e0ef9e2fdf5`)* To perform a calculation in a spreadsheet, you need to use
   A. variable.        B. formula.        C. table.        D. picture.

10. Which MS Excel feature restricts cell entries to a predefined rule — such as whole numbers between `0` and `100` or a fixed dropdown list of classes — and blocks invalid values?
    A. Auto-Filter        B. Freeze Panes        C. Data Validation        D. Multi-Level Sort

---

### Section 3 — Paper 1: Exceptions (`NOT`), File Specs and Spiral Review *(5 × 1 = 5 marks)*

11. *(bank, `Q_b98f57572170`)* Which of the following is **not** true about sorting data in Excel?
    A. Data can be sorted in ascending and descending order        B. Rows with blank cells are placed at the bottom of the sorted list        C. Hidden rows are not moved        D. Numbers used as text are sorted after text alone

12. *(bank, `Q_44fd2851f5f0`)* Which of the following is the file extension for MS Excel
    A. `.exe`        B. `.docx`        C. `.xlsx`        D. `.mp4`

13. *(bank, `Q_c7cb9dc1f65d`)* In a spreadsheet application, the ready mode on the status bar means it is ready to
    A. accept data onto the worksheet.        B. display data on the worksheet.        C. calculate the values on the worksheet.        D. print the data on the worksheet.

14. *(bank, `Q_a5564089d892`) [Review — B8/B9 Spreadsheet Functions]* A teacher wants to count only the students in a list who scored above 50 marks, not just any numeric cell. Which function is used to count cells that meet a specific condition in a list?
    A. `COUNT`        B. `COUNTA`        C. `SUM`        D. `COUNTIF`

15. *(bank, `Q_f8cad6ca9c37`) [Review — B8/B9 Cell Referencing]* Cell address that is locked so that it won't change when copied is referred to as
    A. absolute cell reference.        B. passive cell reference.        C. active cell reference.        D. relative cell reference.

---

### Section 4 — Paper 2: Visual / Diagram Identification and Sketching *(5 Questions)*

16. Study the MS Excel markbook in **Figure 1**.
    (a) Identify the **four** labelled structural components **`A`**, **`B`**, **`C`** and **`D`** in Figure 1. `(4 marks)`
    (b) Explain why the **Header Row (`C`)** must be kept distinct from the student records beneath it when sorting or filtering. `(2 marks)`

17. Refer to the **Multi-Level Sort** panel on the right side of **Figure 1** (`Level 1: Class A→Z`, `Level 2: Score Largest→Smallest`).
    (a) Explain why **Ama Mensah (`92`)** appears above **Kwame Boateng (`85`)** and **Esi Owusu (`78`)**, yet **Kofi Asante (`94`)** appears below all three in the sorted table. `(3 marks)`
    (b) State what would go wrong in the markbook if a teacher selected *only* cells `E2:E7` (`Score`) and sorted them from Largest to Smallest without expanding the selection. `(2 marks)`

18. Study the three configuration tabs labelled **`T1`**, **`T2`** and **`T3`** at the top of **Figure 2**.
    (a) Name the three Data Validation tabs labelled **`T1`**, **`T2`** and **`T3`**. `(3 marks)`
    (b) State **one** specific function performed by each tab (`T1`, `T2` and `T3`). `(3 marks)`

19. Refer to **Tab `T3` (Error Alert)** and the **Live Invalid-Entry Rejection Flow** at the bottom of **Figure 2**.
    (a) Name the **three** Error Alert styles shown in `T3` and state the exact style that strictly blocks `125` from being saved into cell `E4`. `(4 marks)`
    (b) Explain what would happen differently if cell `E4` had been configured with the **Warning** style instead of **Stop** when the teacher accidentally typed `125`. `(2 marks)`

20. Draw a neat, labelled sketch of a **Structured MS Excel Table** (`4 columns × 5 rows`) for a JHS Science Club showing the headers **`Member ID`**, **`Full Name`**, **`Class`** and **`Dues (GH₵)`** with four sample student records. Draw small downward filter triangles in the Header Row and clearly label **one Field (Column)** and **one Record (Row)**. `(6 marks)`

---

### Section 5 — Paper 2: Structured Theory — Definitions and Enumerated Lists *(5 Questions)*

21. *(bank, `Q_3d574d7e3dc6` adapted)*
    (a) Define **Field**, **Record** and **Structured Table** as used in MS Excel. `(3 marks)`
    (b) State **three** benefits of using electronic spreadsheet software in a school. `(3 marks)`

22. (a) What is **Data Sorting** in MS Excel? `(2 marks)`
    (b) State **three** rules MS Excel follows when sorting a dataset (covering blank cells, hidden rows and numbers stored as text). `(3 marks)`

23. (a) What is **Auto-Filtering** in an electronic spreadsheet? `(2 marks)`
    (b) Mention **four** filter criteria options available inside an MS Excel AutoFilter menu. `(4 marks)`

24. (a) What is **Data Validation** in MS Excel? `(2 marks)`
    (b) List **four** validation criteria types found under the **`Allow:`** dropdown on the **Settings** tab. `(4 marks)`

25. (a) State **two** ways to convert an ordinary worksheet range into a **Structured Excel Table**. `(2 marks)`
    (b) Mention **three** practical advantages of converting a markbook into a structured table before sorting, filtering or adding new learners. `(3 marks)`

---

### Section 6 — Paper 2: Comparisons, Differentiations and Table Completion *(5 Questions)*

26. Differentiate between:
    (a) a **Structured Table** and an **Unstructured Table** in MS Excel; `(2 marks)`
    (b) **Single-Level Sorting** and **Multi-Level Sorting**. `(2 marks)`

27. Differentiate between:
    (a) **Auto-Filtering** records and **Deleting** records; `(2 marks)`
    (b) **Ascending order** and **Descending order**. `(2 marks)`

28. Differentiate between:
    (a) **Stop** and **Warning** Error Alert styles in Data Validation; `(2 marks)`
    (b) *(bank, `Q_424fd2c28c7b`) [Review]* a **Worksheet** and a **Workbook**. `(2 marks)`

29. Copy and complete the table below by writing the exact **Excel Feature / Rule** and **Ribbon Path** required for each Ghanaian school spreadsheet task. `(8 marks)`

| School Spreadsheet Task | Best Excel Feature / Rule | Ribbon Path |
| :--- | :--- | :--- |
| (i) Rank learners by `Class` (`A→Z`) and then `Score` (`Largest→Smallest`) | ……… | ……… |
| (ii) Temporarily display only the `Top 10` scorers without deleting others | ……… | ……… |
| (iii) Restrict the `Class` column to a dropdown (`9A, 9B, 9C`) | ……… | ……… |
| (iv) Keep Row `1` headers visible while scrolling down 150 rows | ……… | ……… |

30. *[Review — B9 Strand 1 L03 & L04]*
    (a) Differentiate between storing a school Excel markbook in **Cloud storage** (such as OneDrive or Google Drive) and storing it on a **local hard disk drive (HDD)** only. `(2 marks)`
    (b) Differentiate between **Conditional Formatting** (`Q_61e23f29e840`) and **Data Validation** in MS Excel. `(2 marks)`

---

### Section 7 — Paper 2: Procedural Steps, Shortcuts and Accuracy Controls *(5 Questions)*

31. Write **five** sequential steps to construct a **Structured Excel Table** from a class dataset occupying cells `A1:E21` using the **Insert** tab or keyboard shortcut. `(5 marks)`

32. Write **five** sequential steps to perform a **Multi-Level Sort** arranging a JHS 3 markbook first by **`Class` (`A to Z`)** and then by **`Score` (`Largest to Smallest`)**. `(5 marks)`

33. Write **five** sequential steps to turn on **Auto-Filter**, display only learners who scored **Greater Than `70`**, and then **Clear** the filter so all hidden records reappear. `(5 marks)`

34. Write **five** sequential steps to apply **Data Validation** to cells `E2:E41` so only whole numbers from `0` to `100` are accepted, complete with an **Input Message** and a **Stop** Error Alert. `(5 marks)`

35. (a) *(bank, `Q_a0eb61f423ec`)* Write down the steps in the right order of creating a new workbook in Excel program. `(4 marks)`
    (b) State the exact function of each MS Excel keyboard shortcut: (i) **`Ctrl+T`**; (ii) **`Ctrl+Shift+L`**. `(2 marks)`

---

### Section 8 — Paper 2: Real-World NaCCA Case-Study Scenarios and Spiral Review *(5 Questions)*

36. **Compulsory BECE Markbook Management Scenario (`10 marks`):** Mr. Boateng, the JHS 3 form master at Adabraka Model JHS, manages a 40-learner MS Excel markbook (`Student ID`, `Full Name`, `Class`, `Gender`, `Computing Score`). Last term an assistant accidentally typed **`150`** instead of **`50`**, entered **`"9-A"`** instead of **`"9A"`**, and highlighted only the `Computing Score` column before clicking Sort — mixing up learners' grades!
    (a) Explain **why** sorting the `Computing Score` column alone scrambled the learners' grades, and state **one** shortcut Mr. Boateng should use to turn the dataset into a structured table first. `(2 marks)`
    (b) State the exact **two sort levels** (`Sort by` and `Then by`, with orders) needed to list every class from `9A` to `9C` with the top scorer first in each class. `(2 marks)`
    (c) Specify the two **Data Validation** `Settings` rules Mr. Boateng should apply to stop `150` in `Computing Score` and `"9-A"` in `Class`, and state which **Error Alert** style must be chosen. `(4 marks)`
    (d) Explain how Mr. Boateng can use **Auto-Filter** to print a remedial list of learners scoring **`Less Than 50`** without losing the rest of the class records. `(2 marks)`

37. **School Tuck-Shop Inventory Scenario (`6 marks`):** The school tuck-shop prefect maintains an Excel inventory table (`Item Code`, `Item Name`, `Category`, `Unit Price GH₵`, `Qty In Stock`) with 180 items.
    (a) State how the prefect should combine a **Text Filter** and a **Number Filter** to view only items in Category **`Stationery`** whose `Qty In Stock` is **`Less Than or Equal To 20`**. `(2 marks)`
    (b) Specify a suitable **Data Validation** rule for `Qty In Stock` so negative numbers cannot be entered, and state why adding an **Input Message** helps new prefects. `(2 marks)`
    (c) State the Excel feature (`View` tab) that keeps Row `1` column titles visible as the prefect scrolls down to Row `180`. `(2 marks)`

38. *(bank, `Q_1bb056823ebf`, `Q_dae149202720` & `Q_7fc75acad948` part c) [Review — B8/B9 Excel Formulas & Errors]* While totalling her class's marks, Efuua's spreadsheet shows an unexpected message in a cell instead of a number.
    (a) How does a **formula error** occur in a spreadsheet, and what is the meaning of the error code **`#DIV/0!`**? `(3 marks)`
    (b) State the uses of the following MS Excel functions: (i) **`MAX`**; (ii) **`AVERAGE`**. `(2 marks)`

39. *[Review — B9 Strand 2 L06]* The headteacher wants to insert a clean visual diagram of the 4-stage grading workflow (`Enter Marks → Validate → Sort & Filter → Print Reports`) plus a live capture of the filtered Excel honour roll into a Microsoft Word report.
    (a) Name the Microsoft Word feature (**`Insert → Illustrations`**) best suited for building the 4-stage grading workflow diagram and state its category. `(2 marks)`
    (b) Outline **three** steps to capture and insert a **Screenshot** of the filtered Excel table directly inside Microsoft Word. `(3 marks)`

40. *[Review — B9 Strand 3 L12 & Strand 1 L05]* A school bursar collects PTA dues via **Mobile Money (MoMo)** and logs transactions into an Excel workbook for three hours every afternoon.
    (a) State **two** digital transaction security shields she must observe when verifying online bank or MoMo statements before entering receipts into Excel. `(2 marks)`
    (b) State **two** ergonomic habits — including the **20-20-20 visual rest rule** — she should follow to prevent eyestrain and wrist fatigue during prolonged spreadsheet work. `(2 marks)`

---

<!-- pagebreak -->

## Complete Answers and Marking Scheme

### Paper 1 — Objective Answers (Sections 1–3)

1. **B** — Each vertical column in a data table represents one attribute and is called a **field**.
2. **B** — A single piece of information such as a student's name is stored in one **field**.
3. **B** — A rectangular group of adjacent cells containing related data (e.g. `A1:E21`) is called a **range**.
4. **D** — A **spreadsheet** application (such as MS Excel) is designed for financial records, budgets and tabular calculations.
5. **B** — MS Excel names vertical columns using **alphabets** (`A, B, C…`) and horizontal rows using **numbers** (`1, 2, 3…`).
6. **A** — **Conditional formatting** automatically applies colours, icons or data bars to cells based on specified conditions.
7. **B** — **Freeze panes** (`View → Freeze Panes`) keeps selected top header rows or left columns visible while scrolling.
8. **B** — Two fields (`Name`, `Role`) require **2 columns**, and `10` member rows plus `1` Header Row require **11 rows**.
9. **B** — Calculations in a spreadsheet are executed using a **formula** (always starting with `=`).
10. **C** — **Data Validation** restricts allowable cell entries via rules (`Settings`) and blocks invalid inputs via an **Error Alert**.
11. **D** — Statement D is **not true**: in MS Excel's ascending sort order, numbers stored as text (`'0–'9`) sort **before** letters (`A–Z`), not after; A, B and C are all true Excel rules.
12. **C** — Modern MS Excel workbooks use the **`.xlsx`** file extension (`.docx` is Word, `.exe` is executable, `.mp4` is video).
13. **A** — **Ready** mode on the status bar indicates that the worksheet is idle and ready to **accept data** typed into the active cell.
14. **D** — `[Review]` **`COUNTIF`** counts only the cells inside a range that satisfy a given condition (such as `>50`).
15. **A** — `[Review]` An **absolute cell reference** (e.g. `$A$1`) uses dollar signs to lock its column and row so it does not shift when copied.

---

### Paper 2 — Theory Marking Scheme (Sections 4–8)

16. **(a)** Four components in Figure 1 (`1 mark each = 4 marks`):
    - **`A`:** Field (Column — `Full Name`)
    - **`B`:** Record (Row — Row `3`, `Kwame Boateng`)
    - **`C`:** Header Row with AutoFilter dropdown arrows (Row `1`)
    - **`D`:** Structured Excel Table body (`Ctrl+T`)
    **(b)** Keeping the Header Row distinct (with `My data has headers` checked) ensures Excel treats Row `1` as **fixed column labels** rather than shuffling the titles down into the alphabetical student records during sorting or filtering `(2 marks)`.

17. **(a)** Because **Level 1 (`Class: A to Z`)** has higher priority than **Level 2 (`Score: Largest to Smallest`)**, Excel places every **`9A`** learner (`Ama 92`, `Kwame 85`, `Esi 78`) ahead of **`9B`** (`Kofi 94`), and then applies Level 2 only to rank learners *within* each class group `(3 marks — Level 1 priority 2, tie-break explanation 1)`.
    **(b)** Only the scores in `E2:E7` would reorder while `Student ID`, `Full Name`, `Class` and `Gender` stayed put, **scrambling the records** and assigning wrong scores to students `(2 marks)`.

18. **(a)** Three Data Validation tabs (`1 mark each = 3 marks`): **`T1`:** `Settings`; **`T2`:** `Input Message`; **`T3`:** `Error Alert`.
    **(b)** Functions (`1 mark each = 3 marks`):
    - **`T1` (Settings):** specifies the validation rule (`Allow:` criteria such as Whole Number, List, Date or Text Length).
    - **`T2` (Input Message):** shows a guidance tooltip whenever a user clicks the validated cell to prevent typos before entry.
    - **`T3` (Error Alert):** controls how Excel responds (`Stop`, `Warning` or `Information`) when invalid data is entered.

19. **(a)** Three Error Alert styles (`1 mark each = 3 marks`): **Stop**, **Warning**, and **Information**; the style that strictly blocks `125` is **Stop** `(1 mark)`. `(4 marks)`
    **(b)** With **Warning**, Excel would pop up a caution alert (`Yes / No / Cancel`) telling the teacher `125` breaks the rule, **but** clicking **`Yes`** would still override the rule and allow the erroneous score `125` into cell `E4` `(2 marks)`.

20. Neat labelled sketch earning `6 marks`:
    - Clean `4 columns × 5 rows` grid containing exact headers (`Member ID`, `Full Name`, `Class`, `Dues (GH₵)`) and 4 consistent student rows `(3 marks)`;
    - Small AutoFilter dropdown triangles shown in the Header Row `(1 mark)`;
    - One vertical column clearly labelled **Field (Column)** and one horizontal data row clearly labelled **Record (Row)** `(2 marks)`.

21. **(a)** Definitions (`1 mark each = 3 marks`):
    - **Field:** a vertical column storing one specific attribute across all entries.
    - **Record:** a horizontal row storing all related fields for one complete entity.
    - **Structured Table:** an unbroken Excel table (`Ctrl+T`) with one distinct Header Row, uniform data types per column and built-in sort/filter controls.
    **(b)** Any **three** benefits (`1 mark each = 3 marks`): structured data organisation and storage; automated formulas and calculations; fast sorting, filtering and validation analysis; instant chart/graph visualisation; easy digital sharing.

22. **(a)** **Data Sorting** is rearranging records in a spreadsheet table into a defined order (ascending or descending) based on one or more column values `(2 marks)`.
    **(b)** Three official Excel sorting rules (`1 mark each = 3 marks`):
    - Rows with **blank cells** in the sort column are always moved to the **bottom** of the sorted list.
    - Manually **hidden rows are not moved** when sorting a range.
    - **Numbers stored as text** (`'0–'9`) are sorted **before** letters (`A–Z`), not after.

23. **(a)** **Auto-Filtering** is a spreadsheet feature that temporarily displays only rows matching chosen criteria while hiding non-matching rows without erasing them `(2 marks)`.
    **(b)** Any **four** AutoFilter criteria options (`1 mark each = 4 marks`): checkbox value selection; **Text Filters** (`Equals`, `Begins With`, `Contains`); **Number Filters** (`Greater Than`, `Less Than`, `Between`, `Top 10`, `Above Average`); **Date Filters**; **Filter by Colour**.

24. **(a)** **Data Validation** is a spreadsheet control (`Data → Data Tools → Data Validation`) that enforces input rules on cells to prevent inaccurate or wrongly formatted values from being entered `(2 marks)`.
    **(b)** Any **four** `Allow:` criteria (`1 mark each = 4 marks`): **Whole number**, **Decimal**, **List**, **Date**, **Time**, **Text length**, **Custom**.

25. **(a)** Two ways (`1 mark each = 2 marks`): click **`Insert → Table`**, or press the keyboard shortcut **`Ctrl+T`** (also `Home → Format as Table`).
    **(b)** Any **three** practical advantages (`1 mark each = 3 marks`): automatic AutoFilter dropdown arrows on every header; automatic range expansion when new student records are appended; alternating banded rows for readability; safer multi-level sorting without leaving columns behind.

26. **(a)** A **Structured Table** has one clear Header Row, zero blank rows/columns, consistent data types per column and built-in table controls (`Ctrl+T`), whereas an **Unstructured Table** has irregular gaps, merged cells or mixed entries that break automated sorting and filtering `(2 marks)`.
    **(b)** **Single-Level Sorting** orders records by **one** column only, whereas **Multi-Level Sorting** applies **two or more** columns in priority order (`Sort by` primary column, `Then by` secondary column) to break ties cleanly `(2 marks)`.

27. **(a)** **Auto-Filtering** temporarily **hides** rows that fail a criterion so they can be restored anytime via `Data → Clear`, whereas **Deleting** permanently **erases** rows from the worksheet `(2 marks)`.
    **(b)** **Ascending order** arranges data from lowest/earliest to highest/latest (`A→Z`, `Smallest→Largest`), whereas **Descending order** arranges data from highest/latest to lowest/earliest (`Z→A`, `Largest→Smallest`) `(2 marks)`.

28. **(a)** **Stop** strictly rejects invalid data (`Retry / Cancel` only) so bad values cannot enter the cell, whereas **Warning** notifies the user but allows them to override the rule and save the entry by clicking `Yes` `(2 marks)`.
    **(b)** `[Review]` A **Workbook** is the entire Excel file (`.xlsx`) containing one or more pages, whereas a **Worksheet** is a single individual grid page of rows and columns inside that workbook `(2 marks)`.

29. Completed table (`1 mark` per cell = `8 marks`):
    - (i) **Multi-Level Sort (Custom Sort)** | **`Data → Sort → Add Level`**
    - (ii) **Auto-Filter (`Number Filters → Top 10`)** | **`Data → Filter`** *(or `Ctrl+Shift+L`)*
    - (iii) **Data Validation (`Allow: List`)** | **`Data → Data Tools → Data Validation`**
    - (iv) **Freeze Panes (`Freeze Top Row`)** | **`View → Freeze Panes`**

30. `[Review — B9 Strand 1 L03 & L04]`
    **(a)** **Cloud storage** saves the workbook on remote Internet servers for anywhere access, automatic offsite backup and multi-teacher collaboration, whereas a **local HDD** stores the file only on one physical machine (works offline, but vulnerable to local drive failure or theft) `(2 marks)`.
    **(b)** **Conditional Formatting** changes the **visual appearance** (colour/fill) of existing cell values after entry without blocking them, whereas **Data Validation** controls and **restricts** which values are allowed to be entered in the first place `(2 marks)`.

31. Five sequential steps (`1 mark each = 5 marks`):
    1. Enter unique headers in `A1:E1` and unbroken student records in `A2:E21`.
    2. Click any cell inside `A1:E21` (or select the whole range).
    3. Click **`Insert → Table`** (or press **`Ctrl+T`**).
    4. Verify the detected range `=$A$1:$E$21` and tick **`My table has headers`**.
    5. Click **OK** to apply structured table formatting and AutoFilter arrows.

32. Five sequential steps (`1 mark each = 5 marks`):
    1. Click any single cell inside the structured markbook table.
    2. Click the **Data tab** and choose **Sort** in the **Sort & Filter group**.
    3. Tick **`My data has headers`** and set Level 1 (`Sort by`) to **`Class`** and Order to **`A to Z`**.
    4. Click **`Add Level`** and set Level 2 (`Then by`) to **`Score`** and Order to **`Largest to Smallest`**.
    5. Click **OK** to execute the two-level sort.

33. Five sequential steps (`1 mark each = 5 marks`):
    1. Click inside the table and enable Auto-Filter via **`Data → Filter`** (or **`Ctrl+Shift+L`**).
    2. Click the dropdown arrow (`▼`) on the **`Score`** column header.
    3. Select **`Number Filters → Greater Than…`**.
    4. Type **`70`** and click **OK** so only learners scoring above 70 are displayed.
    5. When finished, click **`Data → Clear`** (or `Clear Filter From "Score"`) to unhide and restore all records.

34. Five sequential steps (`1 mark each = 5 marks`):
    1. Select cells **`E2:E41`** (excluding header `E1`).
    2. Open **`Data → Data Tools → Data Validation`**.
    3. On the **Settings** tab, select `Allow: Whole number`, `Data: between`, `Minimum: 0`, `Maximum: 100`.
    4. On the **Input Message** tab, tick `Show input message when cell is selected` and type a clear guidance prompt.
    5. On the **Error Alert** tab, choose Style **`Stop`**, write an error message (e.g. `Enter a whole number between 0 and 100`), and click **OK**.

35. **(a)** Four ordered steps to create a new workbook (`1 mark each = 4 marks`):
    1. Open Microsoft Excel.
    2. Click the **File tab** on the Ribbon.
    3. Select **New** from the menu.
    4. Click **Blank workbook** *(full credit equally for pressing `Ctrl+N` after launching Excel)*.
    **(b)** Shortcuts (`1 mark each = 2 marks`):
    - (i) **`Ctrl+T`:** creates a **Structured Excel Table** from the selected data range.
    - (ii) **`Ctrl+Shift+L`:** toggles **Auto-Filter** dropdown arrows on or off.

36. **(a)** Sorting only the `Computing Score` column reordered scores while leaving student names and classes stationary, so learners were matched to the wrong scores `(1 mark)`. Shortcut to create a structured table first: **`Ctrl+T`** `(1 mark)`. `(2 marks)`
    **(b)** Level 1 (`Sort by`): **`Class` — `A to Z` (Ascending)** `(1 mark)`; Level 2 (`Then by`): **`Computing Score` — `Largest to Smallest` (Descending)** `(1 mark)`. `(2 marks)`
    **(c)** Validation rules and Error Alert (`4 marks`):
    - **`Computing Score`:** `Allow: Whole number`, `Data: between`, `Minimum: 0`, `Maximum: 100` `(1 mark)`.
    - **`Class`:** `Allow: List`, `Source: 9A, 9B, 9C` with `In-cell dropdown` ticked `(1 mark)`.
    - **Error Alert style:** **`Stop`** `(1 mark)` so Excel strictly blocks invalid entries rather than allowing bad marks or typos into the markbook `(1 mark)`.
    **(d)** Enable Auto-Filter (`Data → Filter`), click the `Computing Score` dropdown, choose **`Number Filters → Less Than…`** and type **`50`** `(1 mark)`; only learners scoring below 50 display for printing while all other learners stay safely hidden until **`Data → Clear`** is clicked `(1 mark)`. `(2 marks)`

37. **(a)** Turn on Auto-Filter (`Ctrl+Shift+L`): on `Category`, filter/tick **`Stationery`** (`Text Filter → Equals → Stationery`) `(1 mark)`; then on `Qty In Stock`, apply **`Number Filters → Less Than or Equal To… → 20`** `(1 mark)`. `(2 marks)`
    **(b)** Validation rule: **`Allow: Whole number`**, **`Data: greater than or equal to`**, **`Minimum: 0`** `(1 mark)`. An **Input Message** guides new prefects on the exact entry rule the instant they click a cell, reducing errors before typing `(1 mark)`. `(2 marks)`
    **(c)** **`Freeze Panes`** (`View → Freeze Panes → Freeze Top Row`) `(2 marks)`.

38. `[Review — B8/B9 Excel Formulas & Errors]`
    **(a)** A formula error occurs when a spreadsheet cannot evaluate a formula due to invalid syntax, wrong data types, deleted cell references or illegal mathematical operations `(2 marks)`. Specifically, **`#DIV/0!`** occurs when a formula attempts to **divide a number by zero or by an empty cell** `(1 mark)`. `(3 marks)`
    **(b)** (`1 mark each = 2 marks`):
    - (i) **`MAX`:** returns the **largest (maximum) numeric value** in a selected range of cells.
    - (ii) **`AVERAGE`:** calculates the **arithmetic mean** of a range of numeric cells.

39. `[Review — B9 Strand 2 L06]`
    **(a)** Feature: **SmartArt** `(1 mark)`; Category: **Process** `(1 mark)`. `(2 marks)`
    **(b)** Three steps (`1 mark each = 3 marks`):
    1. Keep the filtered MS Excel window open behind Microsoft Word and click where the image should appear in Word.
    2. Click **`Insert → Illustrations → Screenshot`**.
    3. Click the Excel window thumbnail (or choose **`Screen Clipping`** to drag tightly around the filtered table).

40. `[Review — B9 Strand 3 L12 & Strand 1 L05]`
    **(a)** Any **two** digital security shields (`1 mark each = 2 marks`): verify **`https://`** and the browser padlock on banking portals; never share her secret MoMo **PIN** or SMS **OTP**; verify wallet balances directly via official USSD (`*170#`) rather than trusting unsolicited SMS claims.
    **(b)** Any **two** ergonomic habits (`1 mark each = 2 marks`): apply the **20-20-20 rule** (every 20 minutes, look 20 feet / 6 metres away for 20 seconds); sit upright with screen top at eye level, elbows at 90°, wrists neutral and proper room lighting without glare.
