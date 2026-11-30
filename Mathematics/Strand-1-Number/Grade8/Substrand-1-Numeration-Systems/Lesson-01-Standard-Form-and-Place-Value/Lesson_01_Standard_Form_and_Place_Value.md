# Strand 1: Number
## Sub-strand 1: Number and Numeration Systems
### Lesson 01: Large Numbers, Skip Counting, Standard Form & Significant Rounding

**Subject:** Mathematics · **Grade:** Basic 8 (JHS 2)  
**Strand 1:** Number · **Sub-strand 1:** Number and Numeration Systems  
**NaCCA Indicators:** `B8.1.1.1.1` (place value beyond 1,000,000,000) · `B8.1.1.1.2` (skip counting forwards & backwards in 10,000s, 100,000s, 500,000s) · `B8.1.1.1.3` (comparing & ordering whole numbers using `>`, `<`, `=`) · `B8.1.1.1.4` (standard form A × 10ⁿ) · `B8.1.1.1.5` (rounding to significant figures & decimal places) · `B8.1.1.1.6` (real-life word problems on place value)  
**Source coverage:** NaCCA Common Core Programme (CCP) Mathematics Curriculum (B7–B9) · BECE Past Examinations (1990–2024) · 2026 Ghanaian Mock Papers.

---

## 1. Preamble — Why Do We Need Place Value Beyond Billions and Standard Form?

Open a Ghanaian newspaper on Budget Day and you will see headlines such as *"Ministry allocates GH₵ 4,326,250,000 for education infrastructure"* or *"Ghana's national population exceeds 33,480,000."* Look the other way into a hospital science laboratory in Accra or Kumasi, and a biologist measures the width of a malaria parasite as `0.0000056 m`, while a physicist measures the wavelength of green light as `0.00000055 m`.

Writing strings of ten, twelve, or fifteen zeros by hand is slow and dangerously easy to miscount — dropping a single zero from a national budget turns GH₵ 4 billion into GH₵ 400 million! Mathematicians and scientists solved this problem using three connected tools built directly on our base-10 place-value system:

1. **Grouped place-value charts beyond billions** (grouping digits in threes — Units, Thousands, Millions, Billions — and extending into tenths, hundredths, and thousandths after the decimal point).
2. **Standard form** (scientific notation), which packs any enormous or microscopic number cleanly into A × 10ⁿ, where 1 ≤ A < 10 and n is an integer.
3. **Rounding to decimal places and significant figures**, which trims long measurements cleanly to the exact precision a real-world situation needs without distorting the size of the number.

In this lesson, we unpack every single rule from first principles so that large numbers, skip counting, comparisons, standard form, and rounding become effortless.

---

## 2. Words to Know First

| Term | Plain-English Meaning | Example |
| :--- | :--- | :--- |
| **Digit** | One of the ten single number symbols `0, 1, 2, 3, 4, 5, 6, 7, 8, 9` used to build every number. | In `485`, the digits are `4`, `8`, and `5` |
| **Place value** | The position (column name) where a digit sits in a number. | In `5,647,893`, the place value of `4` is **ten thousands** |
| **Total value (value)** | The actual worth of a digit — found by multiplying the digit by its column value. | In `5,647,893`, the value of `4` is `4 × 10,000 = 40,000` |
| **Period** | A block of three digits separated by commas from right to left (Units, Thousands, Millions, Billions). | `347,285,609,412` has four periods |
| **Billion** | One thousand million (`1,000,000,000` or 10⁹). *(International British & NaCCA standard.)* | `3,000,000,000` = three billion |
| **Expanded form** | Writing a number as the sum of the values of each non-zero digit (often using powers of 10). | `4,205 = 4 × 10³ + 2 × 10² + 5 × 10⁰` |
| **Skip counting** | Counting forwards (adding) or backwards (subtracting) in equal jumps such as `10,000`, `100,000`, or `500,000`. | `100,000, 200,000, 300,000, …` |
| **Ascending / Descending** | **Ascending** = smallest to largest (`<`); **Descending** = largest to smallest (`>`). | Ascending: `1.88 < 9.5 < 15.8` |
| **Standard form** | Writing a number as A × 10ⁿ, where 1 ≤ A < 10 (one non-zero digit before the decimal point) and n is an integer. | `45,600,000 = 4.56 × 10⁷`; `0.00038 = 3.8 × 10⁻⁴` |
| **Index (exponent)** | The small raised power n in 10ⁿ telling how many times 10 multiplies (n > 0) or divides (n < 0). | In `6.7 × 10⁻³`, the index is `−3` |
| **Decimal places (d.p.)** | The count of digits strictly **after** (to the right of) the decimal point. | `133.0` has 1 d.p.; `0.028` has 3 d.p. |
| **Significant figures (s.f.)** | The meaningful digits of a number starting from the **first non-zero digit** on the left. | `0.00541` has 3 s.f. (`5`, `4`, `1`) |
| **Place-holding zero** | A zero kept to preserve the true size of a number even though it is not counted as significant. | In `454,000` (3 s.f.), the three end zeros hold place value |

> **Golden rule of place value:** Moving **one column to the left** multiplies a digit's value by **10**; moving **one column to the right** divides its value by **10**.

---

## 3. Reading, Writing & Expanding Numbers Over 1,000,000,000 (`B8.1.1.1.1`)

Look closely at **Figure 1**. Every column is exactly **10 times** larger than the column immediately to its right, and every column maps straight onto a power of 10 from 10¹¹ (Hundred Billions) down to 10⁰ (Units), then across the decimal point into negative powers 10⁻¹ (tenths) down to 10⁻⁴ (ten-thousandths).

![Figure 1: Place-value chart beyond billions showing periods from Hundred Billions to Ten-Thousandths and powers of 10](diagrams/figure_01_billions_place_value_chart.png)

*Figure 1: Place-value chart spanning 10¹¹ (Hundred Billions) to 10⁰ (Units) and decimal fractions 10⁻¹ (tenths) to 10⁻⁴ (ten-thousandths), illustrating the number 347,285,609,412.5806.*

### How to read any large number cleanly in British English

1. **Group digits in threes** starting from the right (just before the decimal point): `347 | 285 | 609 | 412`.
2. **Name the four periods from left to right:** **Billions**, **Millions**, **Thousands**, **Units**.
3. **Read each three-digit block normally**, inserting the British English word **"and"** between hundreds and tens/units inside any block, then attach its period name:
   - `347,285,609,412` reads: *three hundred **and** forty-seven billion, two hundred **and** eighty-five million, six hundred **and** nine thousand, four hundred **and** twelve*.
4. **Read digits after the decimal point one digit at a time** (never as a whole number): `.5806` reads *"point five eight zero six"* (NOT *"point five thousand eight hundred and six"*).

### Expanded form using powers of 10

Every digit contributes `digit × power of 10`. For example, for `3,408,050,000`:

$$3{,}408{,}050{,}000 = (3 \times 10^{9}) + (4 \times 10^{8}) + (8 \times 10^{6}) + (5 \times 10^{4})$$

Notice that zero digits (`0` in Ten Millions, Hundred Thousands, Thousands, Hundreds, Tens, Units) contribute nothing to the sum — **yet you MUST keep them as placeholders when writing the numeral in figures**, otherwise the remaining digits collapse into the wrong columns!

---

## 4. Skip Counting Forwards & Backwards (`B8.1.1.1.2`)

**Skip counting** builds instant mental control over place-value columns:

- **Skip counting in `10,000`s:** Only the **Ten Thousands (`TTh`)** digit changes by `+1` (forwards) or `−1` (backwards) until it crosses `9` → `0` or `0` → `9`, which carries or borrows across to the **Hundred Thousands (`HTh`)** column.
- **Skip counting in `100,000`s:** Only the **Hundred Thousands (`HTh`)** digit changes by `±1` until it crosses into the **Millions (`M`)** column.
- **Skip counting in `500,000`s:** Every two steps equal exactly `1,000,000` (one million)! Watch the `HTh` digit alternate cleanly (`2 → 7 → 2 → 7`, or `4 → 9 → 4 → 9`), carrying `+1` into Millions every time it passes `9`.

For instance, skip counting **forwards in `500,000`s** from `1,400,000,000`:

$$1{,}400{,}000{,}000 \;\longrightarrow\; 1{,}400{,}500{,}000 \;\longrightarrow\; 1{,}401{,}000{,}000 \;\longrightarrow\; 1{,}401{,}500{,}000$$

---

## 5. Comparing & Ordering Whole Numbers and Decimals (`B8.1.1.1.3`)

We compare quantities using three symbols:
- **`<`** means *"is less than"* (the narrow tip always points to the smaller number).
- **`>`** means *"is greater than"* (the wide open mouth faces the larger number).
- **`=`** means *"is equal to"* (exact same numerical value).

### Foolproof 3-step comparison method

1. **For whole numbers, count the digits first:** A whole number with **more digits** is always larger (`1,000,000,000 > 999,999,999`).
2. **If digit counts are equal, scan strictly from LEFT to RIGHT:** Compare the highest place-value column first. At the very first column where two digits differ, the larger digit wins!
3. **For decimals, line up the decimal points** (and pad trailing zeros mentally so both have the same decimal length): comparing `9.5` and `9.48` → write `9.50` vs `9.48` → since `5 > 4` in the tenths column, `9.5 > 9.48`.

---

## 6. Standard Form (Scientific Notation) (`B8.1.1.1.4`)

A number is written in **standard form** when it has the exact structure:

$$A \times 10^{n} \qquad \text{where } 1 \le A < 10 \text{ and } n \text{ is an integer } (n \in \mathbb{Z})$$

Check the **two strict rules** on A:
- A must be **at least 1** and **strictly less than 10** — meaning **exactly ONE non-zero digit sits to the left of the decimal point** (e.g. `4.56`, `9`, `1.003`).
- `45.6 × 10⁶` is **NOT** valid standard form (45.6 ≥ 10); `0.456 × 10⁸` is **NOT** valid standard form (0.456 < 1).

Look closely at **Figure 2** to see how counting decimal-point hops gives the exact index n every single time.

![Figure 2: Visual decimal-point shift for standard form showing positive index for large numbers and negative index for small decimals](diagrams/figure_02_standard_form_decimal_shift.png)

*Figure 2: Decimal-point shift rule for standard form — shifting left 7 places on 45,600,000 gives a positive index (+7); shifting right 4 places on 0.00038 gives a negative index (−4).*

### Quick conversion rules

| Number Size | Direction to Move Decimal Point | Sign of Index n | Example |
| :--- | :--- | :---: | :--- |
| **Large number (≥ 10)** | Move **LEFT** until 1 non-zero digit stays on the left | **Positive (n > 0)** | `45,600,000 = 4.56 × 10⁷` |
| **Number already 1 ≤ x < 10** | Do **not** move (`0` places) | **Zero (n = 0)** | `7.4 = 7.4 × 10⁰` |
| **Small decimal (0 < x < 1)** | Move **RIGHT** past the first non-zero digit | **Negative (n < 0)** | `0.00038 = 3.8 × 10⁻⁴` |

### Multiplying and dividing in standard form

Use the laws of powers of 10 — multiply or divide the A parts separately from the 10ⁿ parts, then **re-normalise** if your new A falls outside 1 ≤ A < 10:

$$(A \times 10^{m}) \times (B \times 10^{k}) = (A \times B) \times 10^{m + k}$$

$$\frac{A \times 10^{m}}{B \times 10^{k}} = \left(\frac{A}{B}\right) \times 10^{m - k}$$

**Re-normalising reminder:**
- If A ≥ 10 (e.g. 21.45 × 10¹), divide A by 10 and **add 1** to the power: 2.145 × 10².
- If A < 1 (e.g. 0.4 × 10⁻⁵), multiply A by 10 and **subtract 1** from the power: 4.0 × 10⁻⁶.

---

## 7. Rounding to Decimal Places & Significant Figures (`B8.1.1.1.5`)

### The universal rounding rule ("5 or more, raise the score")

To round any number to a chosen **cut-off position** (nearest thousand, 2 decimal places, 3 significant figures, etc.):
1. Locate the **last digit you want to keep** (the cut-off digit).
2. Look strictly at the **very next digit to its right** (the decider digit):
   - If the decider digit is **`0, 1, 2, 3, or 4`** → **round down** (keep the cut-off digit unchanged).
   - If the decider digit is **`5, 6, 7, 8, or 9`** → **round up** (add `1` to the cut-off digit; if it was `9`, it becomes `0` and carries `1` left!).
3. **Whole-number positions:** Replace dropped whole-number digits to the right of the cut-off with **place-holding zeros** so the number keeps its true magnitude (`453,789` → `454,000`, NEVER `454`!).
4. **Decimal positions:** Simply drop digits after the cut-off (do NOT add extra zeros unless required to show the requested decimal places or significant figures).

### All four ZERO rules for Significant Figures (crucial for BECE!)

| Zero Type | Significant? | Reason & Example |
| :--- | :---: | :--- |
| **1. Non-zero digits (`1–9`)** | **ALWAYS YES** | Every digit from `1` to `9` carries value (`472` has 3 s.f.). |
| **2. Captive (trapped) zeros** between non-zero digits | **ALWAYS YES** | `508` has 3 s.f.; `0.0054086` has 5 s.f. (`5, 4, 0, 8, 6`). |
| **3. Leading zeros** before the first non-zero digit | **NEVER** | Only mark decimal position (`0.003858` starts counting at `3` → 4 s.f.). |
| **4a. Trailing zeros AFTER a decimal point** | **ALWAYS YES** | Recorded deliberately for precision (`7.10` has 3 s.f.; `40.0` has 3 s.f.). |
| **4b. Trailing zeros in a rounded WHOLE number** | **NOT counted** (unless stated) | Place-holding zeros only (`454,000` rounded to 3 s.f. has 3 s.f.: `4, 5, 4`). |

---

## 8. Eighteen Step-by-Step Worked Examples (Verified Computationally)

### Example 1 — Reading & expanding a number beyond a billion (`B8.1.1.1.1`)
**Write `3,408,520,917` in (a) British English words and (b) expanded form using powers of 10.**

**(a) Words:** Split into periods `3 | 408 | 520 | 917`:  
*Three billion, four hundred and eight million, five hundred and twenty thousand, nine hundred and seventeen.*

**(b) Expanded form:**

$$3{,}408{,}520{,}917 = (3 \times 10^{9}) + (4 \times 10^{8}) + (8 \times 10^{6}) + (5 \times 10^{5}) + (2 \times 10^{4}) + (9 \times 10^{2}) + (1 \times 10^{1}) + (7 \times 10^{0})$$

---

### Example 2 — Place value in whole numbers & decimals (Bank `Q_022c09391b68` & `Q_3a2e2d8dbb15`)
**(a) What is the place value and total value of `4` in `5,647,893`?**  
**(b) What is the place value of `7` in `24.376`?** *(Note: the scraped bank key for `Q_3a2e2d8dbb15` mistakenly listed A = Unit; we solve rigorously.)*

- **(a)** Counting columns from the right: `3` (U), `9` (T), `8` (H), `7` (Th), **`4` (TTh)**.  
  Place value = **Ten thousands**; total value = 4 × 10,000 = 40,000.
- **(b)** Counting right of the decimal point: `3` is tenths (10⁻¹), **`7` is hundredths (10⁻²)**, `6` is thousandths (10⁻³).  
  Place value = **Hundredth** (Option D; value = 7/100 = 0.07).

---

### Example 3 — Skip counting forwards by 100,000 (2026 P1 — Bank `Q_839cc5e8b2b2`)
**Skip count `71,012,300` forward by `100,000` to find the next two numbers.**

Add `100,000` (increasing the Hundred Thousands digit by `1` each jump):

$$71{,}012{,}300 + 100{,}000 = 71{,}112{,}300$$

$$71{,}112{,}300 + 100{,}000 = 71{,}212{,}300$$

**Final answer: `71,112,300` and `71,212,300` (Option B).**

---

### Example 4 — Skip counting backwards by 500,000 across a million boundary (`B8.1.1.1.2`)
**Skip count backwards in `500,000`s for three steps starting from `1,250,400,000`.**

Subtract `500,000` repeatedly:
1. 1,250,400,000 − 500,000 = 1,249,900,000 *(borrows 1 million because 400,000 < 500,000)*
2. 1,249,900,000 − 500,000 = 1,249,400,000
3. 1,249,400,000 − 500,000 = 1,248,900,000

**Next three numbers:** `1,249,900,000`, `1,249,400,000`, `1,248,900,000`.

---

### Example 5 — Comparing & ordering numbers beyond billions (`B8.1.1.1.3`)
**(a) Compare `4,809,750,000` and `4,810,050,000` using `<`, `>`, or `=`.**  
**(b) Arrange `2,150,000,000`, `985,400,000`, `2,105,999,999`, and `2,150,000,100` in ascending order.**

- **(a)** Both have 10 digits. Comparing left to right: Billions (`4 = 4`), Hundred Millions (`8 = 8`), Ten Millions (`0 < 1`). Therefore:  
  `4,809,750,000 < 4,810,050,000`.
- **(b)** `985,400,000` has only 9 digits, so it is smallest. Comparing the three 10-digit numbers left to right gives:  
  `985,400,000 < 2,105,999,999 < 2,150,000,000 < 2,150,000,100`.

---

### Example 6 — Ordering decimals in ascending order (Bank `Q_3315ed7c44e3`)
**Arrange the following numbers in ascending order: `9.5`, `1.88`, `15.8`.**

Compare whole-number parts first: `1 < 9 < 15`.  
**Ascending order:** `1.88, 9.5, 15.8` **(Option C)**.

---

### Example 7 — Large whole numbers in standard form (Bank `Q_7bc0112049a2` & 2026 P2 `Q_0e4682de7315`)
**Express in standard form: (a) `85,000,000`; (b) `602,000,000,000,000`.**

- **(a)** Move the decimal point **7 places left** so it sits between `8` and `5`:

$$85{,}000{,}000 = 8.5 \times 10^{7}$$

  *(Note: the scraped bank key for `Q_7bc0112049a2` erroneously listed A = 8.5 × 10⁸; exact answer is **Option B: 8.5 × 10⁷**.)*
- **(b)** Move the decimal point **14 places left** so it sits between `6` and `0`:

$$602{,}000{,}000{,}000{,}000 = 6.02 \times 10^{14}$$

---

### Example 8 — Small decimals in standard form (Bank `Q_d309c3e86c0f` & `Q_f0838bfda371`)
**Express in standard form: (a) `0.0067`; (b) `0.0000056`.**

- **(a)** Move the decimal point **3 places right** to land between `6` and `7`:

$$0.0067 = 6.7 \times 10^{-3}$$

  *(Note: the scraped bank key for `Q_d309c3e86c0f` mistakenly listed A = 6.7 × 10⁻²; exact answer is **Option B: 6.7 × 10⁻³**.)*
- **(b)** Count zeros after the decimal point (five zeros + pass the `5` = **6 places right**):

$$0.0000056 = 5.6 \times 10^{-6}$$

---

### Example 9 — Mixed decimal numbers in standard form (BECE 1995 `Q_bb695ba02ce1` & `Q_585432994db8`)
**Write in standard form: (a) `356.07`; (b) `1930.54`.**

- **(a)** Move decimal point **2 places left** (do NOT drop the captive zero or `.07`):

$$356.07 = 3.5607 \times 10^{2}$$

- **(b)** Move decimal point **3 places left**:

$$1930.54 = 1.93054 \times 10^{3}$$

---

### Example 10 — Converting from standard form back to ordinary numbers (`B8.1.1.1.4`)
**Write as ordinary numbers: (a) 5.04 × 10⁶; (b) 7.2 × 10⁻⁵.**

- **(a)** Index `+6` means move the decimal point **6 places right** (padding four zeros after `4`):

$$5.04 \times 10^{6} = 5{,}040{,}000$$

- **(b)** Index `−5` means move the decimal point **5 places left** (padding four leading zeros after the decimal point):

$$7.2 \times 10^{-5} = 0.000072$$

---

### Example 11 — Multiplying in standard form with re-normalisation (Bank `Q_d8bbc432be3a`)
**Calculate (6.5 × 10⁻³) × (3.3 × 10⁴), leaving your answer in standard form.**

Group the decimal parts and the powers of 10 separately:

$$(6.5 \times 3.3) \times (10^{-3} \times 10^{4}) = 21.45 \times 10^{-3 + 4} = 21.45 \times 10^{1}$$

Because 21.45 ≥ 10, re-normalise by writing 21.45 = 2.145 × 10¹:

$$21.45 \times 10^{1} = (2.145 \times 10^{1}) \times 10^{1} = 2.145 \times 10^{2}$$

**Final answer: 2.145 × 10² (Option C).**

---

### Example 12 — Multiplying & dividing decimals into standard form (Bank `Q_2c916bfabd52` & 2024 P1 `Q_581c9848a014`)
**(a) Divide `64.5` by `0.015`, leaving your answer in standard form.**  
**(b) Find the product of `0.0409` and `0.0021`, leaving your answer in standard form.**

- **(a)** Convert both numbers to standard form (or clear decimals by multiplying top and bottom by `1,000`):

$$\frac{64.5}{0.015} = \frac{64{,}500}{15} = 4{,}300 = 4.3 \times 10^{3}$$

- **(b)** Multiply 409 × 21 = 8,589, then count total decimal places (4 + 4 = 8 d.p.) — or use standard form directly:

$$(4.09 \times 10^{-2}) \times (2.1 \times 10^{-3}) = (4.09 \times 2.1) \times 10^{-2 + (-3)} = 8.589 \times 10^{-5}$$

**Final answers: (a) 4.3 × 10³ (Option B); (b) 8.589 × 10⁻⁵ (Option B).**

---

### Example 13 — Rounding to decimal places with carry-over across 9s (BECE 2011 `Q_e073c232a3e1` & 2023 `Q_b9091a4eede1`)
**(a) Correct `0.02751` to 3 decimal places.**  
**(b) The temperature of a melted metal is `132.974 °C`. Correct it to 1 decimal place.**

- **(a)** The 3rd decimal digit is `7`; the decider digit next to it is `5` (≥ 5, so round up `7 → 8`):  
  `0.02751 ≈ 0.028` (3 d.p.) **(Option B)**.
- **(b)** The 1st decimal digit is `9`; the decider digit is `7` (≥ 5). Adding `1` to `9` gives `10`, carrying `1` into the Units column (`132 + 1 = 133`) while keeping `.0` to display 1 d.p.:  
  `132.974 °C ≈ 133.0 °C` (1 d.p.) **(Option A)**.

---

### Example 14 — Rounding large numbers to significant figures (Bank `Q_d5469659afeb` & `Q_752eca443fcb`)
**Correct each number to 3 significant figures: (a) `453,789`; (b) `7352.4658`.**

- **(a)** First 3 s.f. are `4, 5, 3`; decider digit is `7` (≥ 5, raise `3 → 4`). Replace the remaining three whole-number places (`789`) with place-holding zeros:  
  `453,789 ≈ 454,000` (3 s.f.) **(Option D)**.
- **(b)** First 3 s.f. are `7, 3, 5`; decider digit is `2` (< 5, keep `5`). Replace the dropped whole-number units digit `2` with a place-holding `0` and drop the decimal fraction:  
  `7352.4658 ≈ 7,350` (3 s.f.).  
  *(Note: the scraped bank key for `Q_752eca443fcb` mistakenly chose B = 735, which drops a whole order of magnitude! Exact answer is **Option C: 7,350**.)*

---

### Example 15 — Rounding decimals with leading & carry-over zeros to significant figures (BECE 2006 `Q_bb9c42d08fe2` & `Q_c9b4fca54e3d`)
**(a) Correct `0.003858` to 3 significant figures.**  
**(b) The height of a seedling is `7.0959 cm`. Correct this value to 3 significant figures.**

- **(a)** Skip the leading zeros (`0.00`); the first 3 s.f. are `3, 8, 5`; the decider digit is `8` (≥ 5, raise `5 → 6`):  
  `0.003858 ≈ 0.00386` (3 s.f.) **(Option B)**.
- **(b)** First 3 s.f. are `7, 0, 9` (the `0` is trapped between `7` and `9`, so it IS significant!); decider digit is `5` (≥ 5). Raising `09 → 10` gives `7.10` — keep the trailing `0` after the decimal point so all 3 significant figures remain visible:  
  `7.0959 cm ≈ 7.10 cm` (3 s.f.) **(Option C)**.

---

### Example 16 — Rounding a Ghanaian bank balance to the nearest thousand (Bank `Q_92b8d7a40fc3`)
**Mrs. Adu has `GH₵ 468,527.00` in her bank account. The bank rounds all balances to the nearest thousand Ghana cedis. What is Mrs. Adu's new balance?**

The Thousands digit is `8` (`468,527`); the decider digit in the Hundreds column is `5` (≥ 5, so round `8 → 9` and set `527 → 000`):  
**New balance = `GH₵ 469,000.00` (Option C).**

---

### Example 17 — Company revenue in standard form & digit value (2026 P2 — Bank `Q_b5de140780c4`)
**A company earns `GH₵ 4,750,000` in a year. Write this in standard form and state the value of the digit `7`.**

- **Standard form:** Move the decimal point **6 places left**:  
  $$4{,}750{,}000 = 4.75 \times 10^{6}$$
  So annual earnings = **GH₵ 4.75 × 10⁶**.
- **Value of `7`:** The digit `7` sits in the **Hundred Thousands (`10⁵`)** column, so its value is:  
  $$7 \times 100{,}000 = 700{,}000$$
  So the value of `7` is **GH₵ 700,000**.

---

### Example 18 — Ghanaian national population & infrastructure allocation (`B8.1.1.1.6`)
**Suppose Ghana's population is estimated at `33,480,000` and a national infrastructure fund totals `GH₵ 1,674,000,000`. (a) Write both numbers in standard form. (b) Find the average allocation per person in Ghana cedis.**

- **(a)** Population = 3.348 × 10⁷; Infrastructure fund = GH₵  1.674 × 10⁹.
- **(b)** Divide in standard form:

$$\text{Allocation per person} = \frac{1.674 \times 10^{9}}{3.348 \times 10^{7}} = \left(\frac{1.674}{3.348}\right) \times 10^{9 - 7} = 0.5 \times 10^{2} = 50.00$$

Therefore, the average allocation is **GH₵ 50.00** per person.

*(Check: 50 × 33,480,000 = 1,674,000,000. Exact!)*

---

<!-- pagebreak -->

## 9. Exercises (8 Sections × 5 Questions = 40 Questions)

*Sections 1–3 follow Paper 1 Objective format (choose A–D). Sections 4–8 follow Paper 2 Structured Essay format with mark allocations. Items tagged `[Review]` revisit Grade 7 Strand 1 Number Operations, Prime Factors, Fractions, Percentages, and Ratio (`15%` spiral review = `6/40` questions).*

### Exercise 1 — Paper 1: Place Value, Skip Counting & Ordering

**1.1** What is the place value of the digit `4` in the number `5,647,893`? *(Authentic Bank `Q_022c09391b68`)*  
A. Ten thousands  
B. Hundred thousands  
C. Thousands  
D. Millions  

**1.2** What is the place value of `7` in `24.376`? *(Authentic Bank `Q_3a2e2d8dbb15`)*  
A. Unit  
B. Ten  
C. Tenth  
D. Hundredth  

**1.3** Skip count `71,012,300` forward by `100,000` to find the next two numbers. *(Authentic 2026 P1 `Q_839cc5e8b2b2`)*  
A. `71,112,300, 71,211,300`  
B. `71,112,300, 71,212,300`  
C. `71,111,300, 71,212,300`  
D. `71,112,300, 71,012,300`  

**1.4** Arrange the following numbers in ascending order: `9.5, 1.88, 15.8`. *(Authentic Bank `Q_3315ed7c44e3`)*  
A. `9.5, 15.8, 1.88`  
B. `9.5, 1.88, 15.8`  
C. `1.88, 9.5, 15.8`  
D. `15.8, 1.88, 9.5`  

**1.5** `[Review]` Find the product of `24.5` and `100`. *(Authentic 2026 P1 `Q_5e794c261f96`)*  
A. `245`  
B. `2,450`  
C. `24,500`  
D. `245,000`  

---

### Exercise 2 — Paper 1: Converting Numbers into Standard Form

**2.1** Write `2,340,000` in standard form. *(Authentic BECE 2009 `Q_c5ec32c2d89b`)*  
A. `2.34 × 10⁻⁶`  
B. `2.34 × 10⁻⁵`  
C. `2.34 × 10⁶`  
D. `2.34 × 10⁷`  

**2.2** Express `625.13` in standard form. *(Authentic Bank `Q_3c37317b804b`)*  
A. `6.2513 × 10⁻²`  
B. `6.2513 × 10⁻⁴`  
C. `6.2513 × 10²`  
D. `6.2513 × 10⁴`  

**2.3** Write `0.000437` in standard form. *(Authentic Bank `Q_5b810bf72442`)*  
A. `4.37 × 10⁻³`  
B. `4.37 × 10³`  
C. `4.37 × 10⁴`  
D. `4.37 × 10⁻⁴`  

**2.4** Write `0.01723` in standard form. *(Authentic Bank `Q_8f2edbf01075`)*  
A. `1.723 × 10²`  
B. `0.01723 × 10⁻²`  
C. `0.01723 × 10²`  
D. `1.723 × 10⁻²`  

**2.5** `[Review]` Express `72` as a product of its prime factors. *(Authentic 2026 P1 `Q_4194cbc79d7f`)*  
A. `2 × 3³`  
B. `2² × 3³`  
C. `2³ × 3`  
D. `2³ × 3²`  

---

### Exercise 3 — Paper 1: Operations in Standard Form & Rounding

**3.1** Express the product of `0.06` and `0.09` in standard form. *(Authentic Bank `Q_1bdb70444cc9`)*  
A. `5.4 × 10⁴`  
B. `5.4 × 10⁻⁴`  
C. `5.4 × 10³`  
D. `5.4 × 10⁻³`  

**3.2** Calculate `82.5 ÷ 0.25`, expressing the answer in standard form. *(Authentic BECE 2005 `Q_fadc866fd582`)*  
A. `3.3 × 10⁻³`  
B. `3.3 × 10¹`  
C. `3.3 × 10²`  
D. `3.3 × 10³`  

**3.3** Express `0.0054086` correct to three significant figures. *(Authentic Bank `Q_357f31832f21`)*  
A. `0.0054`  
B. `0.0050`  
C. `0.00541`  
D. `0.005`  

**3.4** Find the value of `124.3 + 0.275 + 74.06`, correct to one decimal place. *(Authentic 2026 P1 `Q_f41cbf8aff88`)*  
A. `198.6`  
B. `198.7`  
C. `892.0`  
D. `892.4`  

**3.5** `[Review]` A tank contains `400 litres` of water. If `100 litres` is used, what percentage is left? *(Authentic BECE 2012 `Q_ef38858f9631`)*  
A. `25%`  
B. `30%`  
C. `40%`  
D. `75%`  

---

### Exercise 4 — Paper 2: Visual Charts, Place Value, Skip Counting & Ordering

**4.1** Study **Figure 1** (`347,285,609,412.5806`) carefully.  
(a) Write the whole-number part (`347,285,609,412`) in British English words. `[2 marks]`  
(b) State the **place value** and **total value** of the digit `8` in the Millions period, and the digit `8` in the Decimal Fractions period. `[2 marks]`  
(c) Explain briefly why the digit `0` in the Ten Thousands (`TTh`) column cannot be left out when writing the numeral. `[1 mark]`

**4.2** Study **Figure 2** (Decimal-Point Shift for Standard Form).  
(a) Explain why the power of 10 is **positive (`+7`)** in Case 1 (`45,600,000`) and **negative (`−4`)** in Case 2 (`0.00038`). `[2 marks]`  
(b) Using the same decimal-shift method, express `9,040,000,000` and `0.0000075` in standard form. `[2 marks]`

**4.3** (`B8.1.1.1.1`)  
(a) Write *"eight billion, sixty-four million, two hundred and five thousand, and nineteen"* in figures. `[2 marks]`  
(b) Write `4,305,080,000` in expanded form using powers of 10. `[2 marks]`

**4.4** (`B8.1.1.1.2`)  
(a) Skip count **forwards** in `500,000`s from `2,499,200,000` to find the next three numbers. `[3 marks]`  
(b) Skip count **backwards** in `10,000`s from `1,000,025,600` to find the next three numbers. `[3 marks]`

**4.5** (`B8.1.1.1.3`)  
(a) Insert `<`, `>`, or `=` in each blank:  
(i) `6,049,899,999 ___ 6,050,000,000`  
(ii) `3.8 × 10⁶ ___ 3,800,000`  
(iii) `4.5 × 10⁻³ ___ 4.5 × 10⁻²` `[3 marks]`  
(b) Arrange `1,045,200,000`, `998,750,000`, `1,054,000,000`, and `1,045,099,999` in **descending** order. `[2 marks]`

---

### Exercise 5 — Paper 2: Standard Form Conversions (Authentic BECE & Mock)

**5.1** *(Authentic 2026 P2 `Q_2aa0def4712b`, `Q_0e4682de7315` & Bank `Q_1e466bd0a5e8`)* Write each number in standard form:  
(a) `47,300` `[1 mark]`  
(b) `602,000,000,000,000` `[2 marks]`  
(c) `257,000` `[1 mark]`

**5.2** *(Authentic 2026 P2 `Q_381727afd323`, `Q_8c2f2d310901` & 2023 `Q_a4d24bc66b73`)* Express each decimal in standard form:  
(a) `0.00056` `[1 mark]`  
(b) `0.000000034` `[2 marks]`  
(c) `0.0000529` `[2 marks]`

**5.3** *(Authentic BECE 1991 `Q_fcce43b015e1` & BECE 1990 `Q_5d21bfd14175`)*  
(a) Write `4,687.02` in standard form. `[2 marks]`  
(b) The distance between two towns is `12,875 km`. Express this distance in standard form. `[2 marks]`  
(c) Explain why a student's answer `12.875 × 10³ km` is **not** accepted as standard form. `[1 mark]`

**5.4** Convert each standard-form number back into an ordinary number:  
(a) `7.09 × 10⁵` `[1 mark]`  
(b) `1.45 × 10⁹` `[2 marks]`  
(c) `8.3 × 10⁻⁴` `[2 marks]`

**5.5** `[Review]` *(Authentic 2026 P1 `Q_79d8e19d1372` & 2023 `Q_1d35f1fcac2c`)*  
(a) Express `63` as a product of its prime factors in index form. `[2 marks]`  
(b) Find the Highest Common Factor (HCF) of `35` and `70`. `[2 marks]`

---

### Exercise 6 — Paper 2: Arithmetic Operations in Standard Form

**6.1** *(Authentic Bank `Q_ca326de15a2f` & BECE 2002 `Q_752bfb8d1eba`)* Evaluate and leave each answer in standard form:  
(a) `0.036 × 2.5` `[2 marks]`  
(b) `0.1 × 0.02 × 0.003` `[2 marks]`

**6.2** *(Authentic BECE 2007 `Q_b5fd1528af70` & BECE 1996 `Q_3b92221d40f9`)* Simplify and express each result in standard form:  
(a) `200 × 0.01 × 372` `[2 marks]`  
(b) `162.5 × 0.5` `[2 marks]`

**6.3** *(Authentic 2026 P2 `Q_bcd5f9644525` & `Q_65642ab1004e`)* Convert the following time durations and express your answers in standard form:  
(a) `31 days` into minutes `[2 marks]`  
(b) `6 hours` into seconds `[2 marks]`  
(c) `2 days 3 hours` into minutes `[2 marks]`

**6.4** Evaluate each expression, leaving your final answer in standard form:  
(a) `(4.5 × 10⁵) × (6.0 × 10³)` `[2 marks]`  
(b) `(8.4 × 10⁹) ÷ (2.1 × 10⁴)` `[2 marks]`  
(c) `(3.6 × 10⁻²) ÷ (9.0 × 10³)` `[2 marks]`

**6.5** `[Review]` *(Authentic 2024 P1 `Q_5470f2709a27`)* A student spent ¼ of her money on books and ⅓ on transport.  
(a) What fraction of her money did she spend altogether? `[2 marks]`  
(b) What fraction of her money was left? `[2 marks]`

---

### Exercise 7 — Paper 2: Rounding to Decimal Places, Significant Figures & Nearest Place Value

**7.1** *(Authentic BECE 2010 `Q_07af63f606fc` & 2026 P2 `Q_548f6faaa69d`)*  
(a) Find the sum of `2,483.65`, `701.532`, and `102.7`, giving your answer correct to 1 decimal place. `[3 marks]`  
(b) Evaluate `0.893 × 14.7`, correct to 4 decimal places. `[2 marks]`

**7.2** *(Authentic BECE 1993 `Q_f0afd3dfc8e3`, BECE 2002 `Q_ae7d8d166488` & Bank `Q_d9f53d740a17`)* Round each value as instructed:  
(a) `39.975 km` correct to 3 significant figures `[2 marks]`  
(b) `0.00025` correct to 1 significant figure `[1 mark]`  
(c) `9.678` correct to 3 significant figures `[1 mark]`

**7.3** *(Authentic BECE 2008 `Q_2c0a1090c16f` & BECE 2004 `Q_3972b199eca8`)*  
(a) Round `8,921,465` to the nearest hundred. `[1 mark]`  
(b) Write `78,910` correct to the nearest thousand. `[1 mark]`  
(c) State the exact number of significant figures in each value: (i) `0.00405`; (ii) `30,200` *(as a rounded whole number)*; (iii) `6.50`. `[3 marks]`

**7.4** *(Authentic Bank `Q_a441fbad1f0e` & `Q_1fbf2def1795`)*  
(a) Farida covers a distance of `43.609 km` each day. Find the total distance she covers in `40 days`, correct to 2 significant figures. `[3 marks]`  
(b) Convert `5,694 ml` to litres, leaving your answer correct to 3 significant figures. `[2 marks]`

**7.5** *(Authentic BECE 2001 `Q_7ed4a6877d51` & BECE 1999 `Q_636409a71512`)*  
(a) Evaluate `0.25 × 0.006`, correct to 3 decimal places. `[2 marks]`  
(b) Calculate `0.61 ÷ 0.8`, correct to 2 decimal places. `[2 marks]`

---

### Exercise 8 — Paper 2: Ghanaian Word Problems (`B8.1.1.1.6`) & Cumulative Spiral Review

**8.1** *(Authentic 2026 P2 `Q_891564697ae1` + Astronomy Extension)*  
(a) The wavelength of green light is about `0.000 000 55 m`. Write this in standard form. `[2 marks]`  
(b) The mean distance from the Earth to the Sun is approximately `149,600,000,000 m`. Express this distance in standard form, and then round it to 3 significant figures in standard form. `[3 marks]`

**8.2** **Ghanaian National Education Budget (`B8.1.1.1.6`):** In a financial year, a government ministry allocates `GH₵ 2,450,800,000` for Senior High School infrastructure and `GH₵ 1,875,450,000` for Junior High School STEM laboratories.  
(a) Calculate the total combined allocation and write your answer in both figures and British English words. `[3 marks]`  
(b) Express the combined allocation in standard form, correct to 3 significant figures. `[2 marks]`

**8.3** **Ghanaian Regional Census Data (`B8.1.1.1.1`, `B8.1.1.1.3`, `B8.1.1.1.6`):** Four Ghanaian regions recorded the following population counts in a census survey: Greater Accra `5,455,692`, Ashanti `5,440,463`, Eastern `2,925,653`, and Northern `2,310,939`.  
(a) Arrange the four populations in ascending order using `<`. `[2 marks]`  
(b) Find how many more people live in Greater Accra than in Ashanti. `[1 mark]`  
(c) Calculate the combined population of all four regions and round your answer to the nearest million. `[2 marks]`

**8.4** **Ghanaian Cocoa Export Revenue (`B8.1.1.1.4`, `B8.1.1.1.5`, `B8.1.1.1.6`):** A cocoa cooperative exported `625,000` bags of dried cocoa beans at `GH₵ 2,400.00` per bag.  
(a) Calculate the total export revenue in Ghana cedis and express it in standard form. `[3 marks]`  
(b) If the cooperative paid `GH₵ 18,450,000` for transport and warehousing, find the net earnings and round your answer to 3 significant figures. `[2 marks]`

**8.5** `[Review]` *(Authentic BECE 2011 `Q_eb8af6b9b10b` & BECE 2001 `Q_d9d01cc45223`)*  
(a) The ratio of mangoes to oranges in a basket is `3 : 2`. If there are `36` mangoes, how many oranges are in the basket? `[2 marks]`  
(b) Express ⅝ as an exact decimal fraction. `[2 marks]`

---

<!-- pagebreak -->

## 10. Complete Step-by-Step Worked Solutions & Marking Scheme

### Solutions — Exercise 1 (Paper 1)
- **1.1 — A.** Counting columns right-to-left in `5,647,893`: `3` (U), `9` (T), `8` (H), `7` (Th), `4` (**Ten thousands**).
- **1.2 — D.** In `24.376`, `3` sits in the tenths column and `7` sits in the **hundredths** column. *(Corrects scraped bank key `A`.)*
- **1.3 — B.** 71,012,300 + 100,000 = 71,112,300; + 100,000 = 71,212,300.
- **1.4 — C.** Comparing whole-number parts (`1 < 9 < 15`) gives `1.88, 9.5, 15.8`.
- **1.5 — B.** `[Review]` Multiplying by `100` shifts the decimal point 2 places right: 24.5 × 100 = 2,450.

### Solutions — Exercise 2 (Paper 1)
- **2.1 — C.** Moving the decimal point 6 places left gives 2,340,000 = 2.34 × 10⁶.
- **2.2 — C.** Moving the decimal point 2 places left gives 625.13 = 6.2513 × 10².
- **2.3 — D.** Moving the decimal point 4 places right gives 0.000437 = 4.37 × 10⁻⁴.
- **2.4 — D.** Moving the decimal point 2 places right gives 0.01723 = 1.723 × 10⁻². *(Corrects scraped bank key `A`.)*
- **2.5 — D.** `[Review]` 72 = 8 × 9 = 2³ × 3².

### Solutions — Exercise 3 (Paper 1)
- **3.1 — D.** 0.06 × 0.09 = 0.0054 = 5.4 × 10⁻³. *(Corrects scraped bank key `A`.)*
- **3.2 — C.** 82.5 ÷ 0.25 = 82.5 × 4 = 330 = 3.3 × 10².
- **3.3 — C.** Skipping leading zeros `0.00`, the first 3 s.f. are `5, 4, 0`; decider digit `8 ≥ 5` raises `0 → 1`, giving `0.00541`.
- **3.4 — A.** 124.3 + 0.275 + 74.06 = 198.635 ≈ 198.6 (1 d.p., since decider `3 < 5`).
- **3.5 — D.** `[Review]` Water left = 400 − 100 = 300 L; percentage left = 300/400 × 100% = 75%.

---

### Solutions — Exercise 4 (Paper 2)

**4.1** `[5 marks]`
- **(a)** *Three hundred and forty-seven billion, two hundred and eighty-five million, six hundred and nine thousand, four hundred and twelve.* `[2 marks — correct period names 1, accurate British English wording 1]`
- **(b)** `8` in Millions period: **Ten millions (`10⁷`)**, total value = 80,000,000 `[1 mark]`. `8` in Decimal Fractions period: **Hundredths (`10⁻²`)**, total value = 8/100 = 0.08 `[1 mark]`.
- **(c)** The `0` is a **placeholder** that keeps `6` in Hundred Thousands (`10⁵`) and every digit to its left in the correct column; omitting it would shrink the entire number by a factor of 10 `[1 mark]`.

**4.2** `[4 marks]`
- **(a)** For a large number (≥ 10), moving the decimal point **left** makes the coefficient smaller, so we must multiply by a **positive** power of 10 (`10⁷`) to keep the value unchanged `[1 mark]`. For a small decimal (< 1), moving the decimal point **right** makes the coefficient larger, so we must multiply by a **negative** power of 10 (`10⁻⁴`, i.e. dividing by 10,000) `[1 mark]`.
- **(b)** `9,040,000,000` (9 places left) = 9.04 × 10⁹ `[1 mark]`; `0.0000075` (6 places right) = 7.5 × 10⁻⁶ `[1 mark]`.

**4.3** `[4 marks]`
- **(a)** `8,064,205,019` `[2 marks — correct period grouping with zero placeholders]`.
- **(b)**

$$4{,}305{,}080{,}000 = (4 \times 10^{9}) + (3 \times 10^{8}) + (5 \times 10^{6}) + (8 \times 10^{4})$$

  `[2 marks — all four non-zero terms with exact powers of 10]`

**4.4** `[6 marks]`
- **(a)** Forwards by `+500,000` from `2,499,200,000` `[1 mark each = 3 marks]`:  
  `2,499,700,000`, `2,500,200,000`, `2,500,700,000`.
- **(b)** Backwards by `−10,000` from `1,000,025,600` `[1 mark each = 3 marks]`:  
  `1,000,015,600`, `1,000,005,600`, `999,995,600`.

**4.5** `[5 marks]`
- **(a)** (i) `<` (`4` ten-millions `< 5` ten-millions); (ii) `=` (3.8 × 10⁶ = 3,800,000); (iii) `<` (0.0045 < 0.045). `[1 mark each = 3 marks]`
- **(b)** Descending order (largest to smallest):  
  `1,054,000,000 > 1,045,200,000 > 1,045,099,999 > 998,750,000`. `[2 marks]`

---

### Solutions — Exercise 5 (Paper 2)

**5.1** `[4 marks]`
- **(a)** 47,300 = 4.73 × 10⁴ `[1 mark]`
- **(b)** 602,000,000,000,000 = 6.02 × 10¹⁴ `[2 marks — 6.02 1, 10¹⁴ 1]`
- **(c)** 257,000 = 2.57 × 10⁵ `[1 mark]`

**5.2** `[5 marks]`
- **(a)** 0.00056 = 5.6 × 10⁻⁴ `[1 mark]`
- **(b)** 0.000000034 = 3.4 × 10⁻⁸ `[2 marks]`
- **(c)** 0.0000529 = 5.29 × 10⁻⁵ `[2 marks]`

**5.3** `[5 marks]`
- **(a)** 4,687.02 = 4.68702 × 10³ `[2 marks]`
- **(b)** 12,875 km = 1.2875 × 10⁴ km `[2 marks]`
- **(c)** In standard form A × 10ⁿ, the coefficient A must satisfy 1 ≤ A < 10; since 12.875 ≥ 10, it is not in standard form `[1 mark]`.

**5.4** `[5 marks]`
- **(a)** 7.09 × 10⁵ = 709,000 `[1 mark]`
- **(b)** 1.45 × 10⁹ = 1,450,000,000 `[2 marks]`
- **(c)** 8.3 × 10⁻⁴ = 0.00083 `[2 marks]`

**5.5** `[Review · 4 marks]`
- **(a)** 63 = 9 × 7 = 3² × 7 `[2 marks]`
- **(b)** Factors of 35: {1, 5, 7, 35}; 70 = 2 × 35. Hence HCF(35, 70) = 35 `[2 marks]`.

---

### Solutions — Exercise 6 (Paper 2)

**6.1** `[4 marks]`
- **(a)** 0.036 × 2.5 = 0.09 = 9 × 10⁻² *(or 9.0 × 10⁻²)* `[2 marks]`
- **(b)** (1 × 10⁻¹) × (2 × 10⁻²) × (3 × 10⁻³) = 6 × 10⁻⁶ `[2 marks]`

**6.2** `[4 marks]`
- **(a)** 200 × 0.01 × 372 = 2 × 372 = 744 = 7.44 × 10² `[2 marks]`
- **(b)** 162.5 × 0.5 = 81.25 = 8.125 × 10¹ `[2 marks]`

**6.3** `[6 marks]`
- **(a)** 31 days = 31 × 24 × 60 = 44,640 min = 4.464 × 10⁴ min `[2 marks]`
- **(b)** 6 hours = 6 × 60 × 60 = 21,600 s = 2.16 × 10⁴ s `[2 marks]`
- **(c)** 2 days  3 hours = (48 + 3) hours = 51 × 60 = 3,060 min = 3.06 × 10³ min `[2 marks]`

**6.4** `[6 marks]`
- **(a)**

$$(4.5 \times 6.0) \times 10^{5 + 3} = 27 \times 10^{8} = 2.7 \times 10^{9}$$

  `[2 marks — 27 × 10⁸ 1, re-normalised 2.7 × 10⁹ 1]`
- **(b)**

$$\left(\frac{8.4}{2.1}\right) \times 10^{9 - 4} = 4.0 \times 10^{5}$$

  `[2 marks]`
- **(c)**

$$\left(\frac{3.6}{9.0}\right) \times 10^{-2 - 3} = 0.4 \times 10^{-5} = 4.0 \times 10^{-6}$$

  `[2 marks — 0.4 × 10⁻⁵ 1, re-normalised 4.0 × 10⁻⁶ 1]`

**6.5** `[Review · 4 marks]`
- **(a)** Fraction spent:

$$\frac{1}{4} + \frac{1}{3} = \frac{3 + 4}{12} = \frac{7}{12}$$

  `[2 marks]`
- **(b)** Fraction left:

$$1 - \frac{7}{12} = \frac{12 - 7}{12} = \frac{5}{12}$$

  `[2 marks]`

---

### Solutions — Exercise 7 (Paper 2)

**7.1** `[5 marks]`
- **(a)** Align decimal points: 2,483.650 + 701.532 + 102.700 = 3,287.882. Decider digit in 2nd d.p. is `8 ≥ 5`, so 3,287.882 ≈ 3,287.9 (1 d.p.) `[3 marks — exact sum 2, rounded 1]`.
- **(b)** 0.893 × 14.7 = 13.1271 (already exact to 4 decimal places) `[2 marks]`.

**7.2** `[4 marks]`
- **(a)** First 3 s.f. of `39.975` are `3, 9, 9`; decider is `7 ≥ 5`, carrying across both 9s to give **`40.0 km`** (keep `.0` for 3 s.f.) `[2 marks]`.
- **(b)** First s.f. of `0.00025` is `2`; decider is `5 ≥ 5`, giving **`0.0003`** `[1 mark]`.
- **(c)** First 3 s.f. of `9.678` are `9, 6, 7`; decider is `8 ≥ 5`, giving **`9.68`** `[1 mark]`.

**7.3** `[5 marks]`
- **(a)** `8,921,465` → Hundreds digit `4`, decider `6 ≥ 5` → **`8,921,500`** `[1 mark]`.
- **(b)** `78,910` → Thousands digit `8`, decider `9 ≥ 5` → **`79,000`** `[1 mark]`.
- **(c)** (i) `0.00405` → **3 s.f.** (`4, 0, 5`; leading zeros do not count, captive zero counts); (ii) `30,200` → **3 s.f.** (`3, 0, 2`; captive zero counts, trailing placeholders do not); (iii) `6.50` → **3 s.f.** (trailing zero after a decimal point counts). `[1 mark each = 3 marks]`

**7.4** `[5 marks]`
- **(a)** Total distance = 43.609 × 40 = 1,744.36 km. First 2 s.f. are `1, 7`; decider `4 < 5` → **`1,700 km`** `[3 marks — multiplication 2, rounding to 2 s.f. 1]`.
- **(b)** 5,694 ml ÷ 1,000 = 5.694 L ≈ **5.69 L** (3 s.f.) `[2 marks]`.

**7.5** `[4 marks]`
- **(a)** 0.25 × 0.006 = 0.0015 ≈ **0.002** (3 d.p., since decider `5 ≥ 5`) `[2 marks]`.
- **(b)** 0.61 ÷ 0.8 = 0.7625 ≈ **0.76** (2 d.p., since decider `2 < 5`) `[2 marks]`.

---

### Solutions — Exercise 8 (Paper 2)

**8.1** `[5 marks]`
- **(a)** 0.00000055 m = **5.5 × 10⁻⁷ m** `[2 marks]`.
- **(b)** Standard form: 149,600,000,000 m = **1.496 × 10¹¹ m** `[2 marks]`. Rounded to 3 s.f.: decider digit `6 ≥ 5` raises `1.49 → 1.50`, giving **1.50 × 10¹¹ m** `[1 mark]`.

**8.2** `[5 marks]`
- **(a)** Combined allocation:

$$2{,}450{,}800{,}000 + 1{,}875{,}450{,}000 = 4{,}326{,}250{,}000$$

  Total combined allocation = **GH₵ 4,326,250,000**.

  In British English words: *Four billion, three hundred and twenty-six million, two hundred and fifty thousand Ghana cedis.* `[3 marks — addition 2, exact words 1]`
- **(b)** Standard form = GH₵  4.32625 × 10⁹ ≈ **GH₵  4.33 × 10⁹** (3 s.f., since decider `6 ≥ 5`) `[2 marks]`.

**8.3** `[5 marks]`
- **(a)** Ascending order: `2,310,939 < 2,925,653 < 5,440,463 < 5,455,692` *(Northern < Eastern < Ashanti < Greater Accra)* `[2 marks]`.
- **(b)** Difference = 5,455,692 − 5,440,463 = **15,229** people `[1 mark]`.
- **(c)** Combined population = 5,455,692 + 5,440,463 + 2,925,653 + 2,310,939 = 16,132,747. Decider digit in Hundred Thousands is `1 < 5`, so nearest million = **16,000,000** `[2 marks]`.

**8.4** `[5 marks]`
- **(a)** Total revenue:

$$625{,}000 \times 2{,}400 = (6.25 \times 10^{5}) \times (2.4 \times 10^{3}) = 15 \times 10^{8} = 1{,}500{,}000{,}000 = 1.5 \times 10^{9}$$

  Total export revenue = **GH₵ 1,500,000,000** = **GH₵ 1.5 × 10⁹**.

  `[3 marks — exact product 2, standard form 1]`
- **(b)** Net earnings = 1,500,000,000 − 18,450,000 = GH₵  1,481,550,000. First 3 s.f. are `1, 4, 8`; decider `1 < 5` → **`GH₵ 1,480,000,000`** (or GH₵  1.48 × 10⁹) `[2 marks]`.

**8.5** `[Review · 4 marks]`
- **(a)** Ratio `mangoes : oranges = 3 : 2`. Since `3` parts = 36 mangoes, `1` part = 36 ÷ 3 = 12. Hence oranges = 2 × 12 = **24** `[2 marks]`.
- **(b)** ⅝ = 5 ÷ 8 = **0.625** `[2 marks]`.
