# Strand 2: Algebra
## Sub-strand 2: Algebraic Expressions
### Lesson 2: Change of Subject of Formulae & Quadratic Factorisation (Difference of Squares & Trinomials)

---

## 1. Curriculum Standard and Overview

- **Strand**: 2 — Algebra
- **Sub-strand**: 2 — Algebraic Expressions
- **Content Standard**: `B9.2.2.1` — Demonstrate an understanding of (i) change of subject, (ii) substituting values to evaluate expressions, and (iii) factorise expressions that have simple binomial as a factor.
- **Indicators**:
  - **B9.2.2.1.1** — Perform change of subject of a given formula and use it to solve problems.
  - **B9.2.2.1.3** — Factorise expressions that have simple binomial.
- **Scope of this lesson**:
  1. Words to know first: formula, subject, transposition, inverse operation, reciprocal, radical, factorise, monomial, binomial, grouping, difference of two squares, monic and non-monic quadratic trinomials.
  2. Changing the subject of linear, bracketed, fractional, reciprocal, repeated-variable, power, and square-root (radical) formulae — including `v = u + at`, `A = ½(a + b)h`, `S = (n/2)(a + l)`, `I = PTR/100`, `R = 1/r₁ + 1/r₂`, `V = πr²h`, `v² = u² + 2as`, and `T = 2π√(l/g)` — followed by numerical substitution.
  3. Factorising expressions with a simple binomial factor: common monomial factors, common binomial factors, factorisation by grouping (four terms), difference of two squares (`a² − b²` and numerical mental calculation), monic quadratic trinomials (`x² + bx + c`), and non-monic quadratic trinomials (`ax² + bx + c`) via the AC (splitting the middle term) method.
  4. Verifying every factorisation by expanding back to confirm exact equivalence.
- **Authentic BECE and Mock Bank links integrated**:
  - **Change of Subject (`B9.2.2.1.1`)**: `Q_006ad7788ca3` (BECE 1997), `Q_b465b3cbaef4`, `Q_e52aaa34d72f`, `Q_4c4d89de083f`, `Q_81aa5d1a0314`, `Q_a54c4ba311e4`, `Q_6f39f79c520f`, `Q_fca1228c02f3` (BECE 2009 Paper 2), `Q_dc739f258464`, `Q_a06633c761ce`, `Q_48c0fce6306d` (Mock 2023).
  - **Factorisation (`B9.2.2.1.3`)**: `Q_dccd3a8a6d08` / `Q_da406a942ca7` (BECE 2010 Paper 2), `Q_d2a1d3ff3f17`, `Q_8e830ca2c529` (BECE 1996), `Q_2901c9c277fb` (BECE 1995), `Q_320571246dcd` (BECE 2021), `Q_348ec9fbe528` (Mock 2023), `Q_6140d46bb712` (BECE 2024), `Q_d0d9fb981d41` / `Q_1d7f8996329f` (BECE 1994), `Q_545fc6c6c288`, `Q_b84d271fc544`, `Q_044060141dfe` (BECE 2005), `Q_075e9acd0813` (BECE 2004 Paper 2), `Q_20890b90252b` (BECE 1990 Paper 2), `Q_5263f53e4504` (BECE 2010), `Q_75226baf1f2e` (BECE 2011), `Q_c44f32b41ede`, `Q_6c71e7d7ecc2`, `Q_29afaaf9cae7`, `Q_593245abe06e`, `Q_60fc86876287`, `Q_84b5176d440e` (BECE 2009), `Q_332c9b6e4a33` (BECE 1998), `Q_1e30e6003169`, `Q_24b514bc2cf9`.
  - **Spiral Review (`[Review]`)**: `Q_724cd40050a2` (Mock 2023), `Q_497eca70d821`, `Q_2ce45b3478c4`, `Q_1ad345ab4577` (BECE 2021), `Q_62c3f51e7036` (BECE 2021), `Q_8823232ed495`, plus Grade 9 Strand 1 Surds and VAT.
- **Exercise quota**: **8 exercise sections × 5 questions = 40 questions** (Paper 1 Objective Sections 1–3 and Paper 2 Structured Theory Sections 4–8 with `[marks]`), including **15% spiral review (`6/40` questions tagged `[Review]`)** from Grade 9 Strand 1 and `B9.2.2.1.2` / `B9.2.2.1.4`, plus complete step-by-step worked solutions verified with SymPy.

---

## 2. Preamble — Turning Rules Inside Out and Taking Products Apart

Suppose you know the rule for finding the area of a rectangular farm plot: **Area = Length × Breadth** (`A = lb`). That rule is perfect when you know the length and breadth and want the area. Now imagine a surveyor in Tamale already knows the **area** (`A = 240 m²`) and the **length** (`l = 20 m`), and wants the **breadth** (`b`). Instead of guessing, you turn the rule inside out to get `b = A/l`. That skill is called **changing the subject of a formula**. You use it everywhere: in physics (speed, acceleration, pendulums), in geometry (trapeziums, cylinders), and in banking (simple interest and VAT).

The second half of this lesson is the exact reverse of expanding brackets. In Lesson 1, you multiplied `(x + 3)(x + 2)` to get `x² + 5x + 6`. Here, we start with `x² + 5x + 6` (or a four-term expression, or `a² − b²`) and break it back down into its neat bracketed **factors**. Notice how the two halves of this lesson even work together: whenever the letter you want as the new subject appears **more than once** in a formula, **factorising** is the exact move that pulls that letter out into one clean spot!

### Words to know first

| Term | Plain-English meaning | Quick example |
| :--- | :--- | :--- |
| **Formula** | A mathematical rule written with an equals sign (`=`) connecting two or more quantities. | `v = u + at` or `A = ½(a + b)h` |
| **Subject of a formula** | The single letter standing **alone** on one side of the equals sign (usually the left), with coefficient `+1` and power `1`, and NOT appearing on the other side. | In `v = u + at`, `v` is the subject. |
| **Change of subject** | Rearranging a formula (also called **transposition**) so that a **different** letter stands alone on one side. | From `v = u + at` to `t = (v − u)/a` |
| **Inverse operation** | The "undo" operation that reverses another operation. | `+` undoes `−`; `×` undoes `÷`; `√` undoes `( )²` |
| **Reciprocal** | Flipping a fraction upside down (turning `x` into `1/x`, or `p/q` into `q/p`). | The reciprocal of `3/4` is `4/3`; of `1/a` is `a`. |
| **Radical (square root)** | A root sign (`√`) asking which positive number squared gives the value inside. | `√(l/g)` is a radical expression. |
| **Factorise** | Rewrite a sum or difference of terms as a **product** (multiplication) of simpler factors — the reverse of expanding brackets. | `6x + 9 = 3(2x + 3)` |
| **Common monomial factor** | A single-term factor (number, letter, or both) that divides cleanly into every term of an expression. | In `3a²b − 9ab²`, the HCF is `3ab`. |
| **Binomial** | An algebraic expression with exactly **two** terms joined by `+` or `−`. | `(x + 3)`, `(2a − b)`, `(m + n)` |
| **Factorisation by grouping** | Splitting a four-term expression into two pairs, taking out a common factor from each pair, and pulling out the matching binomial bracket. | `ax + 3x + a + 3 = (a + 3)(x + 1)` |
| **Difference of two squares** | One squared quantity **minus** another squared quantity, which always splits into sum × difference. | `a² − b² = (a + b)(a − b)` |
| **Quadratic trinomial** | A three-term expression whose highest power of the variable is `2` (`ax² + bx + c`, with `a ≠ 0`). | `x² − 5x + 6` or `5x² − 18x − 8` |
| **Monic vs Non-monic** | **Monic** means the coefficient of `x²` is `1` (`x² + bx + c`); **non-monic** means `a ≠ 1` (`5x² − 18x − 8`). | `x² + 5x + 6` (monic); `2x² + 7x + 3` (non-monic) |
| **Expanding (check)** | Multiplying out brackets to verify that your factorised answer reproduces the exact original expression. | `(x − 3)(x − 2) = x² − 5x + 6` (verified) |

---

## 3. Change of Subject of a Formula (`B9.2.2.1.1`)

Think of a formula as a balanced weighing scale. Whatever you do to the left-hand side, you **must** do to the exact entire right-hand side so the scale stays balanced. To free the target letter, peel off the layers surrounding it from the **outside in** (the reverse of BODMAS).

| Operation applied to the target letter | Inverse operation to undo it |
| :--- | :--- |
| Adding `+ c` | Subtract `c` from both sides |
| Subtracting `− c` | Add `c` to both sides |
| Multiplying by `k` | Divide both sides by `k` |
| Dividing by `d` (fraction denominator) | Multiply both sides by `d` |
| Squaring `( )²` | Take the square root `√( )` of both sides |
| Square root `√( )` | Square `( )²` both sides |

### 3.1 Linear and Two-Step Formulae

Move any terms **added to or subtracted from** the target term first, then divide by the coefficient attached to the target letter. For `v = u + at`, making `t` the subject:

$$v = u + at \implies v - u = at \implies t = \frac{v - u}{a}\rule[-2.2em]{0pt}{0pt}$$

### 3.2 Fractional and Bracketed Formulae

Whenever a formula has a fraction denominator (like `2`, `3`, `100`, or `c`), **clear the fraction first** by multiplying both sides by that denominator. Look at the **trapezium** in **Figure 3(a)** below, whose area is:

$$A = \frac{1}{2}(a + b)h\rule[-2.2em]{0pt}{0pt}$$

1. Multiply both sides by `2` to clear the `½`:
$$2A = (a + b)h$$
2. To make `h` the subject, divide both sides by `(a + b)`:
$$h = \frac{2A}{a + b}\rule[-2.2em]{0pt}{0pt}$$
3. To make `a` (inside the brackets!) the subject, divide both sides by `h` first to free `(a + b)`, then subtract `b`:
$$\frac{2A}{h} = a + b \implies a = \frac{2A}{h} - b\rule[-2.2em]{0pt}{0pt}$$

Notice the same two moves work for the sum of an arithmetic series, `S = (n/2)(a + l)`: multiply by `2` (`2S = n(a + l)`), divide by `n` (`2S/n = a + l`), then subtract `a` or `l`!

### 3.3 Reciprocal Formulae (Fractions with Variables in the Denominator)

Equations like `1/a = 1/b − 1/c` or `R = 1/r₁ + 1/r₂` appear frequently in BECE and science.

> **Classic BECE Trap — Never flip term by term!** From `1/a = 1/b − 1/c`, writing `a = b − c` is **WRONG**. Always **combine the other side into ONE single fraction first** (using a common denominator), and **only then** take the reciprocal of both sides!

For `R = 1/r₁ + 1/r₂`, making `r₁` the subject:
1. Isolate the term with `r₁`:
$$\frac{1}{r_1} = R - \frac{1}{r_2}\rule[-2.2em]{0pt}{0pt}$$
2. Combine the right-hand side into **one single fraction** over `r₂`:
$$\frac{1}{r_1} = \frac{Rr_2 - 1}{r_2}\rule[-2.2em]{0pt}{0pt}$$
3. Take the reciprocal of both sides (flip both fractions upside down):
$$r_1 = \frac{r_2}{Rr_2 - 1}\rule[-2.2em]{0pt}{0pt}$$

### 3.4 Repeated Target Variable (Factorising to Isolate)

What if the target letter shows up **twice** (for example, in both the numerator and denominator of `y = (r + p)/(r − p)`)? Use this unbreakable 4-step routine:
1. **Clear fractions** (multiply both sides by the denominator).
2. **Expand brackets** that contain the target letter.
3. **Collect** every term containing the target letter on one side, and every other term on the opposite side.
4. **Factorise** the target letter out into a single copy, then divide by the bracket beside it!

### 3.5 Powers and Square Roots (Radicals)

- **Rule 1 (Undoing a square):** Isolate the squared term (`r²` or `u²`) **completely** before taking `√` of both sides. In `V = πr²h`, divide by `πh` first, then take the positive square root (for physical lengths):
$$r^2 = \frac{V}{\pi h} \implies r = \sqrt{\frac{V}{\pi h}}\rule[-2.2em]{0pt}{0pt}$$
- **Rule 2 (Undoing a square root):** Isolate the square-root sign **completely** before squaring both sides. Look at the **simple pendulum** in **Figure 3(b)** below, where period `T` depends on string length `l` and gravitational acceleration `g`:

$$T = 2\pi\sqrt{\frac{l}{g}}\rule[-2.2em]{0pt}{0pt}$$

Divide by `2π` first (`T/(2π) = √(l/g)`), then square both sides (remember to square **both** `2` and `π`, giving `4π²`!):

$$\frac{T^2}{4\pi^2} = \frac{l}{g} \implies l = \frac{gT^2}{4\pi^2}\rule[-2.2em]{0pt}{0pt}$$

![Figure 3: Labelled trapezium and simple pendulum showing the quantities in the area and period formulae](diagrams/figure_03_formula_geometry_trapezium_pendulum.png)

*Figure 3: (a) A trapezium with parallel sides `a` and `b` and perpendicular height `h`, giving `A = ½(a + b)h`; (b) a simple pendulum of string length `l` under gravity `g`, giving `T = 2π√(l/g)`.*

### 3.6 Substituting Values to Evaluate the New Subject

Many BECE Paper 2 questions have two parts: **(i) Make letter X the subject**, then **(ii) Find X when given numbers**.
1. Write your rearranged formula cleanly.
2. Substitute each given number inside **brackets** (crucial when numbers are negative or squared).
3. Simplify step by step using BODMAS and include the correct **units** (`cm`, `m`, `%`, `GH₵`).

---

## 4. Factorising Expressions with a Simple Binomial Factor (`B9.2.2.1.3`)

Factorising is the opposite of expanding. Whenever you meet a "Factorise completely" question in BECE, run down this **5-Step Master Checklist** in order — never skip Step 1!

| Step | Ask yourself... | Method to use | Example |
| :---: | :--- | :--- | :--- |
| **1** | Do **all** terms share a common number or letter? | **Take out the HCF first!** | `3x² − 27y² = 3(x² − 9y²)` |
| **2** | Do the terms share a matching **bracket**? | **Common binomial factor** | `(m + n)(2x − y) − x(m + n) = (m + n)(x − y)` |
| **3** | Are there **4 terms** with no single overall HCF? | **Factorisation by grouping** (2 pairs) | `ax + 3x + a + 3 = (a + 3)(x + 1)` |
| **4** | Are there **2 terms** that are a square **minus** a square? | **Difference of two squares** | `9p² − 16q² = (3p − 4q)(3p + 4q)` |
| **5** | Are there **3 terms** of quadratic form `ax² + bx + c`? | **Monic** (`a = 1`: sum & product) or **Non-monic** (`a ≠ 1`: AC method) | `x² − 5x + 6 = (x − 3)(x − 2)` |

### 4.1 Common Monomial and Common Binomial Factors

- **Common monomial factor:** Find the Highest Common Factor (HCF) of all numerical coefficients AND the lowest power of each shared variable. Put the HCF outside a bracket, and divide every original term by the HCF to get what goes inside:
$$3a^2b - 9ab^2 = 3ab(a - 3b)$$
- **Common binomial factor:** Treat an entire repeated bracket like `(m + n)` as a single block (just like a single letter `B`). Pull the whole bracket to the front, and gather whatever sat outside each copy into a second bracket:
$$(m + n)(2x - y) - x(m + n) = (m + n)\big[(2x - y) - x\big] = (m + n)(x - y)$$

### 4.2 Factorisation by Grouping (Four Terms)

When an expression has **four terms** (such as `2xy − 8x + 3y − 12`):
1. Group the terms into two pairs: `(2xy − 8x) + (3y − 12)`. (If the first pairing does not produce matching brackets, swap the middle two terms and try again.)
2. Take the HCF out of each pair: `2x(y − 4) + 3(y − 4)`.
3. Pull out the matching binomial bracket `(y − 4)`: `(2x + 3)(y − 4)`.

> **Negative Sign Trap in Grouping:** Look carefully at `3ax + 6a − x − 2`. When the third term is negative (`−x`), factor out a **negative** common factor (`−1`) from the second pair so the signs inside the bracket match the first bracket (check: `−1 × x = −x` and `−1 × (+2) = −2`, verified):

$$3ax + 6a - x - 2 = 3a(x + 2) - 1(x + 2) = (3a - 1)(x + 2)$$

### 4.3 Difference of Two Squares (`a² − b²`)

Whenever one perfect square is **subtracted** from another perfect square, it factorises straight into the **sum** times the **difference** of their square roots:

$$a^2 - b^2 = (a + b)(a - b)$$

Why is this always true? Look at **Figure 1** below. Start with a big square of side `a` (area `a²`) and cut away a smaller `b × b` corner (area `b²`). The remaining L-shaped region has area `a² − b²`. Slice it along the horizontal dashed line into Region **I** (`a × (a − b)`) and Region **II** (`b × (a − b)`), rotate Region **II** by `90°`, and slide it beside Region **I**. Together they form ONE single rectangle of width `(a + b)` and height `(a − b)` — proving visually that `a² − b² = (a + b)(a − b)`!

![Figure 1: Geometric dissection proof of the difference of two squares identity a^2 - b^2 = (a + b)(a - b)](diagrams/figure_01_difference_of_squares_dissection.png)

*Figure 1: Geometric proof of the difference of two squares — removing a `b × b` corner from an `a × a` square and rearranging the two strips produces a single rectangle of area `(a + b)(a − b)`.*

**Three essential facts about difference of two squares:**
1. **Check for a common factor first!** `3x² − 27y²` does not look like perfect squares until you pull out `3`: `3(x² − 9y²) = 3(x − 3y)(x + 3y)`.
2. **Mental arithmetic shortcut (no calculator!):** `97² − 3² = (97 + 3)(97 − 3) = 100 × 94 = 9,400`.
3. **Warning — Sum of two squares (`a² + b²`) DOES NOT factorise** into real linear brackets! Check: `(a + b)² = a² + 2ab + b² ≠ a² + b²`.

### 4.4 Monic Quadratic Trinomials (`x² + bx + c`)

When the coefficient of `x²` is `1`, look for two integers `p` and `q` such that:

$$p + q = b \quad (\text{Sum = middle coefficient}) \qquad \text{and} \qquad p \times q = c \quad (\text{Product = constant term})$$

Then:

$$x^2 + bx + c = (x + p)(x + q)$$

**Figure 2** shows why this works geometrically for `x² + 5x + 6`. Putting the `x²` square in the top-left corner and the `+6` unit block in the bottom-right corner forces the two sides of the `+6` block to be `3` and `2` (`3 × 2 = 6`), which creates the two strips `+3x` and `+2x` whose sum is `5x`!

![Figure 2: Area-model grid illustrating quadratic factorisation (x + 3)(x + 2) = x^2 + 5x + 6](diagrams/figure_02_quadratic_area_model.png)

*Figure 2: Area-model view of `x² + 5x + 6 = (x + 3)(x + 2)` — the two numbers `3` and `2` add to the middle coefficient (`5`) and multiply to the constant corner (`6`).*

**Quick Sign Guide for `x² + bx + c`:**

| Sign of `c` (Product) | Sign of `b` (Sum) | Signs of `p` and `q` | Example |
| :---: | :---: | :--- | :--- |
| `+` | `+` | Both **positive** (`+`, `+`) | `x² + 5x + 6 = (x + 3)(x + 2)` |
| `+` | `−` | Both **negative** (`−`, `−`) | `x² − 5x + 6 = (x − 3)(x − 2)` |
| `−` | `+` | **Opposite signs**; larger magnitude is `+` | `x² + 2x − 15 = (x + 5)(x − 3)` |
| `−` | `−` | **Opposite signs**; larger magnitude is `−` | `y² − 3y − 28 = (y − 7)(y + 4)` |

### 4.5 Non-Monic Quadratic Trinomials (`ax² + bx + c`, where `a ≠ 1`)

When `a ≠ 1` (for example, `5x² − 18x − 8`), use the **AC Method (Splitting the Middle Term)**:
1. **Check for an overall HCF first** (if all three coefficients share a factor, pull it out first!).
2. Multiply `a × c` (including their signs).
3. Find two numbers `p` and `q` such that `p × q = ac` and `p + q = b`.
4. **Split the middle term** `bx` into `px + qx`, turning the 3-term trinomial into a **4-term expression**.
5. **Factorise by grouping** into two pairs!

### 4.6 The 10-Second Verification Rule

Never leave a factorisation unchecked in an exam. Expand your final brackets back (using FOIL: First, Outer, Inner, Last) and confirm every term and every sign matches the original expression!

---

## 5. Step-by-Step Worked Examples

### Example 1 — Linear Formula and Evaluation (`B9.2.2.1.1`)
Given the motion formula `v = u + at`: (a) make `t` the subject; (b) calculate `t` when `v = 35`, `u = 11`, and `a = 4`.

**Solution:**
- (a) Subtract `u` from both sides, then divide both sides by `a`:
$$v - u = at \implies t = \frac{v - u}{a}\rule[-2.2em]{0pt}{0pt}$$
- (b) Substitute `v = 35`, `u = 11`, `a = 4`:
$$t = \frac{35 - 11}{4} = \frac{24}{4} = 6\rule[-2.2em]{0pt}{0pt}$$

---

### Example 2 — Two-Step Linear Relation (`Q_006ad7788ca3`, BECE 1997 Paper 1)
Make `n` the subject of the relation `2n + 5 = 7a`.

**Solution:**
Subtract `5` from both sides, then divide by `2`:
$$2n = 7a - 5 \implies n = \frac{7a - 5}{2} = \frac{1}{2}(7a - 5)\rule[-2.2em]{0pt}{0pt}$$

---

### Example 3 — Trapezium Formula and Substitution (Matches Figure 3a)
For the trapezium in **Figure 3(a)**, `A = ½(a + b)h`. (a) Make `h` the subject. (b) Make `b` the subject. (c) Find `b` when `A = 60 cm²`, `h = 5 cm`, and `a = 9 cm`.

**Solution:**
- Clear the fraction by multiplying both sides by `2`:
$$2A = (a + b)h$$
- (a) Divide both sides by `(a + b)`:
$$h = \frac{2A}{a + b}\rule[-2.2em]{0pt}{0pt}$$
- (b) Starting from `2A = (a + b)h`, divide both sides by `h`, then subtract `a`:
$$\frac{2A}{h} = a + b \implies b = \frac{2A}{h} - a\rule[-2.2em]{0pt}{0pt}$$
- (c) Substitute `A = 60`, `h = 5`, `a = 9`:
$$b = \frac{2(60)}{5} - 9 = \frac{120}{5} - 9 = 24 - 9 = 15\text{ cm}\rule[-2.2em]{0pt}{0pt}$$

---

### Example 4 — Clearing Fractions with a Negative Target (`Q_e52aaa34d72f`, Authentic Bank)
Make `y` the subject of the relation:
$$p = \frac{r - 4y}{3}\rule[-2.2em]{0pt}{0pt}$$

**Solution:**
Multiply both sides by `3`:
$$3p = r - 4y$$
Add `4y` to both sides and subtract `3p` from both sides so `4y` becomes positive:
$$4y = r - 3p \implies y = \frac{r - 3p}{4} = \frac{1}{4}(r - 3p)\rule[-2.2em]{0pt}{0pt}$$

---

### Example 5 — Simple Interest Formula and Evaluation (`Q_fca1228c02f3`, BECE 2009 Paper 2)
The simple interest formula `I = PTR/100` gives the interest `I` on a principal `P` invested at rate `R` per annum for time `T` years.
(i) Find the simple interest on `GH₵ 3,600.00` at `15%` per annum for `2` years.
(ii) Make `R` the subject of the formula.
(iii) At what rate per annum will `GH₵ 6,000.00` earn `GH₵ 2,400.00` simple interest in `2` years?

**Solution:**
- (i) Substitute `P = 3,600`, `T = 2`, `R = 15`:
$$I = \frac{3600 \times 2 \times 15}{100} = 36 \times 30 = 1{,}080\rule[-2.2em]{0pt}{0pt}$$
Therefore, the simple interest is **`GH₵ 1,080.00`**.
- (ii) Multiply by `100`, then divide by `PT`:
$$100I = PTR \implies R = \frac{100I}{PT}\rule[-2.2em]{0pt}{0pt}$$
- (iii) Substitute `I = 2,400`, `P = 6,000`, `T = 2`:
$$R = \frac{100 \times 2400}{6000 \times 2} = \frac{240000}{12000} = 20\%\text{ per annum}\rule[-2.2em]{0pt}{0pt}$$

---

### Example 6 — Sum of an Arithmetic Series (`S = (n/2)(a + l)`)
Given `S = (n/2)(a + l)`: (a) make `a` the subject; (b) find `a` when `S = 135`, `n = 9`, and `l = 23`.

**Solution:**
- (a) Multiply by `2`, divide by `n`, then subtract `l`:
$$2S = n(a + l) \implies \frac{2S}{n} = a + l \implies a = \frac{2S}{n} - l\rule[-2.2em]{0pt}{0pt}$$
- (b) Substitute `S = 135`, `n = 9`, `l = 23`:
$$a = \frac{2(135)}{9} - 23 = \frac{270}{9} - 23 = 30 - 23 = 7\rule[-2.2em]{0pt}{0pt}$$

---

### Example 7 — Reciprocal Formulae (`R = 1/r₁ + 1/r₂` and `Q_4c4d89de083f`)
(a) Make `r₁` the subject of `R = 1/r₁ + 1/r₂`.
(b) *(Bank `Q_4c4d89de083f`)* Make `a` the subject of `1/a = 1/b − 1/c`.

**Solution:**
- (a) Subtract `1/r₂` from both sides, combine into one fraction, then invert:
$$\frac{1}{r_1} = R - \frac{1}{r_2} = \frac{Rr_2 - 1}{r_2} \implies r_1 = \frac{r_2}{Rr_2 - 1}\rule[-2.2em]{0pt}{0pt}$$
- (b) Combine the right-hand side over the common denominator `bc`, then invert:
$$\frac{1}{a} = \frac{c - b}{bc} \implies a = \frac{bc}{c - b}\rule[-2.2em]{0pt}{0pt}$$

---

### Example 8 — Repeated Target Variable (`Q_a54c4ba311e4`, Authentic Bank)
Make `p` the subject of the relation:
$$y = \frac{r + p}{r - p}\rule[-2.2em]{0pt}{0pt}$$

**Solution:**
1. Multiply both sides by `(r − p)` and expand:
$$y(r - p) = r + p \implies ry - py = r + p$$
2. Collect all `p`-terms on the right and all other terms on the left:
$$ry - r = p + py$$
3. **Factorise** both sides (`r` on the left, `p` on the right), then divide by `(y + 1)`:
$$r(y - 1) = p(1 + y) \implies p = \frac{r(y - 1)}{y + 1}\rule[-2.2em]{0pt}{0pt}$$

---

### Example 9 — Power Formula: Cylinder Volume (`Q_b465b3cbaef4` Extended)
The volume of a cylinder is `V = πr²h`. (a) Make `r` the subject (`r > 0`). (b) Find `r` when `V = 308 cm³` and `h = 2 cm` `[Take π = 22/7]`.

**Solution:**
- (a) Divide both sides by `πh`, then take the positive square root:
$$r^2 = \frac{V}{\pi h} \implies r = \sqrt{\frac{V}{\pi h}}\rule[-2.2em]{0pt}{0pt}$$
- (b) Substitute `V = 308`, `h = 2`, and `π = 22/7`:
$$r = \sqrt{\frac{308}{\frac{22}{7} \times 2}} = \sqrt{\frac{308 \times 7}{44}} = \sqrt{7 \times 7} = \sqrt{49} = 7\text{ cm}\rule[-2.6em]{0pt}{0pt}$$

---

### Example 10 — Square-Root Formula: Simple Pendulum (Matches Figure 3b)
For the simple pendulum in **Figure 3(b)**, `T = 2π√(l/g)`. (a) Make `l` the subject. (b) Make `g` the subject. (c) Find `l` when `T = 4.4 s` and `g = 10 m/s²` `[Take π = 22/7]`.

**Solution:**
- (a) Divide both sides by `2π` to isolate the square root, then square both sides, then multiply by `g`:
$$\frac{T}{2\pi} = \sqrt{\frac{l}{g}} \implies \frac{T^2}{4\pi^2} = \frac{l}{g} \implies l = \frac{gT^2}{4\pi^2}\rule[-2.2em]{0pt}{0pt}$$
- (b) From `T²/(4π²) = l/g`, cross-multiply to get `gT² = 4π²l`, so:
$$g = \frac{4\pi^2 l}{T^2}\rule[-2.2em]{0pt}{0pt}$$
- (c) Substitute `T = 4.4 = 22/5`, `g = 10`, and `π = 22/7`:
$$l = \frac{10 \times \left(\frac{22}{5}\right)^2}{4 \times \left(\frac{22}{7}\right)^2} = \frac{10 \times \frac{484}{25}}{4 \times \frac{484}{49}} = \frac{10 \times 49}{4 \times 25} = \frac{490}{100} = 4.9\text{ m}\rule[-2.8em]{0pt}{0pt}$$

---

### Example 11 — Common Monomial Factor (`Q_d2a1d3ff3f17` & `Q_2901c9c277fb`, BECE 1995)
Factorise completely: (a) `3a²b − 9ab²`; (b) `5xy + 10ny`.

**Solution:**
- (a) HCF of `3` and `9` is `3`; shared letters at lowest powers are `a` and `b`, so HCF = `3ab`:
$$3a^2b - 9ab^2 = 3ab(a - 3b)$$
*(Check: `3ab(a) − 3ab(3b) = 3a²b − 9ab²` — verified)*
- (b) HCF of `5xy` and `10ny` is `5y`:
$$5xy + 10ny = 5y(x + 2n)$$
*(Check: `5y(x) + 5y(2n) = 5xy + 10ny` — verified)*

---

### Example 12 — Common Binomial Factor (`Q_dccd3a8a6d08` / `Q_da406a942ca7`, BECE 2010 Paper 2)
Factorise completely: `(m + n)(2x − y) − x(m + n)`.

**Solution:**
Both terms contain the common binomial bracket `(m + n)`. Pull `(m + n)` to the front and simplify what remains inside the square brackets:
$$(m + n)(2x - y) - x(m + n) = (m + n)\big[(2x - y) - x\big] = (m + n)(2x - x - y) = (m + n)(x - y)$$
*(Check: `(m + n)(x − y) = mx − my + nx − ny`, matching `(2mx − my + 2nx − ny) − (mx + nx)` — verified)*

---

### Example 13 — Factorisation by Grouping (`Q_84b5176d440e` BECE 2009 & `Q_332c9b6e4a33` BECE 1998)
Factorise completely: (a) `ax + 3x + a + 3`; (b) `2xy − 8x + 5y − 20`.

**Solution:**
- (a) Group into two pairs and pull out `x` from the first pair and `+1` from the second pair:
$$(ax + 3x) + (a + 3) = x(a + 3) + 1(a + 3) = (a + 3)(x + 1)$$
- (b) Group into two pairs and pull out `2x` and `+5`:
$$(2xy - 8x) + (5y - 20) = 2x(y - 4) + 5(y - 4) = (2x + 5)(y - 4)$$
*(Check: `(2x + 5)(y − 4) = 2xy − 8x + 5y − 20` — verified)*

---

### Example 14 — Grouping with Negative Signs & Evaluation (`Q_075e9acd0813` BECE 2004 & `Q_1e30e6003169`)
(a) Factorise completely `2xy − 8x + 3y − 12`, then evaluate it when `x = 5` and `y = 7`.
(b) *(Bank `Q_1e30e6003169`)* Factorise completely `xy − xm − my + m²`.

**Solution:**
- (a) Group and factorise:
$$2xy - 8x + 3y - 12 = 2x(y - 4) + 3(y - 4) = (2x + 3)(y - 4)$$
Substitute `x = 5` and `y = 7` into the factored form (much faster than substituting into four terms!):
$$(2(5) + 3)(7 - 4) = (13)(3) = 39$$
- (b) Notice the third term is `−my`, so factor out `−m` from the second pair (`−my + m² = −m(y − m)`):
$$xy - xm - my + m^2 = x(y - m) - m(y - m) = (x - m)(y - m)$$
*(Check: `(x − m)(y − m) = xy − xm − my + m²` — verified)*

---

### Example 15 — Difference of Two Squares: Algebraic Forms (Matches Figure 1)
Factorise completely: (a) `x² − 25`; (b) `9p² − 16q²`; (c) `3x² − 27y²`; (d) `(x + 2)² − 9`.

**Solution:**
- (a) Rewrite as squares: `x² − 5² = (x − 5)(x + 5)`.
- (b) Rewrite as `(3p)² − (4q)²`:
$$9p^2 - 16q^2 = (3p - 4q)(3p + 4q)$$
- (c) **Take out the HCF (`3`) first!**
$$3x^2 - 27y^2 = 3(x^2 - 9y^2) = 3(x - 3y)(x + 3y)$$
- (d) Treat `(x + 2)` as `a` and `3` as `b` (since `9 = 3²`):
$$(x + 2)^2 - 3^2 = \big[(x + 2) - 3\big]\big[(x + 2) + 3\big] = (x - 1)(x + 5)$$

---

### Example 16 — Difference of Two Squares: Fast Mental Calculation
Without a calculator, evaluate: (a) `97² − 3²`; (b) `103² − 97²`; (c) `7.5² − 2.5²`.

**Solution:**
Use `a² − b² = (a + b)(a − b)` so one bracket becomes a clean multiple of `10`:
- (a) `97² − 3² = (97 + 3)(97 − 3) = 100 × 94 = 9,400`.
- (b) `103² − 97² = (103 + 97)(103 − 97) = 200 × 6 = 1,200`.
- (c) `7.5² − 2.5² = (7.5 + 2.5)(7.5 − 2.5) = 10 × 5 = 50`.

---

### Example 17 — Monic Quadratic Trinomials with Positive Constant (Figure 2 & `Q_d0d9fb981d41`, BECE 1994)
Factorise completely: (a) `x² + 5x + 6`; (b) `x² − 5x + 6`.

**Solution:**
- (a) Need `p × q = +6` and `p + q = +5`. Both are positive: `p = +3`, `q = +2` (see **Figure 2**):
$$x^2 + 5x + 6 = (x + 3)(x + 2)$$
- (b) Need `p × q = +6` and `p + q = −5`. Positive product with negative sum means **both numbers are negative**: `−3` and `−2` (`(−3)(−2) = +6`, `−3 + (−2) = −5`):
$$x^2 - 5x + 6 = (x - 3)(x - 2)$$
*(Check: `(x − 3)(x − 2) = x² − 2x − 3x + 6 = x² − 5x + 6` — verified)*

---

### Example 18 — Monic Quadratic Trinomials with Negative Constant
Factorise completely: (a) `x² + 2x − 15`; (b) `y² − 3y − 28`.

**Solution:**
- (a) Product `= −15` (opposite signs), sum `= +2` (larger number is `+`). Pair: `+5` and `−3` (`5 × (−3) = −15`, `5 − 3 = +2`):
$$x^2 + 2x - 15 = (x + 5)(x - 3)$$
- (b) Product `= −28` (opposite signs), sum `= −3` (larger number is `−`). Pair: `−7` and `+4` (`(−7)(4) = −28`, `−7 + 4 = −3`):
$$y^2 - 3y - 28 = (y - 7)(y + 4)$$
*(Check: `(y − 7)(y + 4) = y² + 4y − 7y − 28 = y² − 3y − 28` — verified)*

---

### Example 19 — Non-Monic Quadratic Trinomial via AC Method (`Q_545fc6c6c288`, Authentic Bank)
Factorise completely: `5x² − 18x − 8`.

**Solution:**
Here `a = 5`, `b = −18`, `c = −8`.
1. Compute `ac = 5 × (−8) = −40`.
2. Find two numbers multiplying to `−40` and adding to `−18`: **`−20` and `+2`** (`(−20)(2) = −40`, `−20 + 2 = −18`).
3. Split the middle term `−18x` into `−20x + 2x` and group:
$$5x^2 - 18x - 8 = 5x^2 - 20x + 2x - 8 = 5x(x - 4) + 2(x - 4) = (x - 4)(5x + 2)$$
*(Check: `(x − 4)(5x + 2) = 5x² + 2x − 20x − 8 = 5x² − 18x − 8` — verified)*

---

### Example 20 — Non-Monic Quadratic with HCF First & Simplifying Fractions (`Q_2ce45b3478c4`)
(a) Factorise completely `6x² + 15x − 9`.
(b) *(Bank `Q_2ce45b3478c4`)* Simplify:
$$\frac{2(u - v)(2u + 3v)}{4u + 6v}\rule[-2.2em]{0pt}{0pt}$$

**Solution:**
- (a) **Always take out the HCF (`3`) first!**
$$6x^2 + 15x - 9 = 3(2x^2 + 5x - 3)$$
Now factorise `2x² + 5x − 3`: `ac = 2 × (−3) = −6`; pair adding to `+5` is `+6` and `−1`:
$$2x^2 + 6x - x - 3 = 2x(x + 3) - 1(x + 3) = (2x - 1)(x + 3)$$
So the complete factorisation is:
$$6x^2 + 15x - 9 = 3(2x - 1)(x + 3)$$
- (b) Factorise the denominator `4u + 6v = 2(2u + 3v)`, then cancel common factors:
$$\frac{2(u - v)(2u + 3v)}{2(2u + 3v)} = u - v\rule[-2.2em]{0pt}{0pt}$$

---

## 6. BECE-Shaped Exercises (8 Sections × 5 Questions = 40 Questions)

### Section 1 — Paper 1 Objective: Change of Subject (Linear, Fractional & Reciprocal)
*Choose the correct option A–D.*

1. *(Bank `Q_006ad7788ca3`, BECE 1997)* Make `n` the subject of the relation `2n + 5 = 7a`.
   A. `n = ½(7a + 5)`
   B. `n = ½(7a − 5)`
   C. `n = 2(7a + 5)`
   D. `n = 2(7a − 5)`
2. *(Bank `Q_b465b3cbaef4`)* Make `h` the subject of the relation `V = πr²h`.
   A. `h = (πr²)²`
   B. `h = V/(πr²)`
   C. `h = √(πr²)`
   D. `h = (πr²)/V`
3. *(Bank `Q_e52aaa34d72f`)* Make `y` the subject of the relation `p = (r − 4y)/3`.
   A. `y = ¼(r + 3p)`
   B. `y = ¼(r + p)`
   C. `y = ¼(r − 3p)`
   D. `y = ¼(3p − r)`
4. *(Bank `Q_4c4d89de083f`)* Make `a` the subject of the relation `1/a = 1/b − 1/c`.
   A. `a = bc/(c − b)`
   B. `a = (c − b)/(bc)`
   C. `a = bc/(c + b)`
   D. `a = (c + b)/(bc)`
5. *(Bank `Q_81aa5d1a0314`)* Make `n` the subject of the relation `θ = 180 − 360/n`.
   A. `n = (θ + 180)/2`
   B. `n = (θ − 180)/2`
   C. `n = 360/(180 − θ)`
   D. `n = 360/(180 + θ)`

### Section 2 — Paper 1 Objective: Repeated-Variable Transposition & Common Factors

6. *(Bank `Q_a54c4ba311e4`)* Make `p` the subject of the relation `y = (r + p)/(r − p)`.
   A. `p = (2r − y)/(r + y)`
   B. `p = (ry − 1)/(y + 1)`
   C. `p = r(y − 1)/(y + 1)`
   D. `p = ry/(y + 1)`
7. *(Bank `Q_6f39f79c520f`)* If `(m + 1)/(m − 2) = r`, express `m` in terms of `r`.
   A. `m = (2r + 1)/(r − 1)`
   B. `m = (2r + 1)/(r + 1)`
   C. `m = (2r − 1)/(r − 1)`
   D. `m = (2r − 1)/(r + 1)`
8. *(Bank `Q_d2a1d3ff3f17`)* Factorise `3a²b − 9ab²`.
   A. `3ab(b − 3a)`
   B. `3ab(a − 3b)`
   C. `ab(3b − a)`
   D. `ab(3a − b)`
9. *(Bank `Q_320571246dcd`, BECE 2021)* Factorise `3ax + 6a − x − 2`.
   A. `(3a + 1)(x − 2)`
   B. `(3a − 1)(x + 2)`
   C. `3a(x − 2)`
   D. `(3a + 1)(x + 2)`
10. *(Bank `Q_348ec9fbe528`, Mock 2023)* Factorise `(2a − b)(3r + 2t) − 2r(2a − b)`.
    A. `(2a − b)(r − 2t)`
    B. `(2a + b)(r + 2t)`
    C. `(4a − 2b)(5r + 2t)`
    D. `(2a − b)(r + 2t)`

### Section 3 — Paper 1 Objective: Grouping, Quadratic Trinomials & Spiral Review

11. *(Bank `Q_6140d46bb712`, BECE 2024)* Factorise `2pq + 6p − 6q − 18`.
    A. `2(p + 3)(q − 3)`
    B. `2(p − 3)(q − 3)`
    C. `2(p + 3)(q + 3)`
    D. `2(p − 3)(q + 3)`
12. *(Bank `Q_d0d9fb981d41` / `Q_1d7f8996329f`, BECE 1994)* Factorise `x² − 5x + 6`.
    A. `(x + 3)(x − 2)`
    B. `(x − 3)(x − 2)`
    C. `(x + 1)(x − 6)`
    D. `(x + 6)(x − 1)`
13. *(Bank `Q_545fc6c6c288`)* Factorise completely `5x² − 18x − 8`.
    A. `(x + 4)(5x + 2)`
    B. `(x + 4)(5x − 2)`
    C. `(x − 4)(5x − 2)`
    D. `(x − 4)(5x + 2)`
14. **[Review — Bank `Q_724cd40050a2`, Mock 2023]** Expand `(3m + n)(n − 3m)`.
    A. `6mn − 9m² − 3n²`
    B. `6mn − 9m² + n²`
    C. `9m² − n²`
    D. `n² − 9m²`
15. **[Review — Bank `Q_497eca70d821`]** What is the value of `3x² + 2x − 7` when `x = −3`?
    A. `26`
    B. `−40`
    C. `−33`
    D. `14`

### Section 4 — Paper 2 Structured: Visual & Geometric Applications (Figures 1, 2 & 3)

16. Refer to **Figure 3(a)** (Trapezium with parallel sides `a`, `b`, height `h`, and area `A = ½(a + b)h`).
    (a) Make `a` the subject of the formula. `[2 marks]`
    (b) Calculate the length `a` when `A = 54 cm²`, `h = 6 cm`, and `b = 11 cm`. `[2 marks]`
17. Refer to **Figure 3(b)** (Simple Pendulum with period `T = 2π√(l/g)`).
    (a) Make `l` the subject of the formula. `[3 marks]`
    (b) Calculate the exact length `l` (in metres) when `T = 2.2 s` and `g = 10 m/s²` `[Take π = 22/7]`. `[2 marks]`
18. Refer to **Figure 1** (Difference of two squares dissection). A square zinc sheet of side `a = 43 cm` has a square corner of side `b = 17 cm` cut away.
    (a) Write an expression for the remaining area in factored form using `a` and `b`. `[1 mark]`
    (b) Use the rearranged rectangle `(a + b)(a − b)` to calculate the exact remaining area without long multiplication. `[3 marks]`
19. Refer to **Figure 2** (Quadratic area model). A rectangular hall floor has area `(x² + 9x + 20) m²`.
    (a) Factorise `x² + 9x + 20` to find expressions for its length and breadth. `[2 marks]`
    (b) Write an expression for the perimeter of the floor in simplest form. `[2 marks]`
    (c) Find the actual perimeter when `x = 4`. `[1 mark]`
20. Refer to **Figure 3(a)**. A trapezium-shaped school garden has height `h = (x + 2) m`, top parallel side `a = (x + 1) m`, and bottom parallel side `b = (3x − 5) m`.
    (a) Show that the area is `A = (2x − 2)(x + 2)` and expand it to `2x² + 2x − 4`. `[3 marks]`
    (b) Factorise `2x² + 2x − 4` completely and verify your answer by substituting `x = 5` into both forms. `[2 marks]`

### Section 5 — Paper 2 Structured: Change of Subject & Formula Evaluation

21. *(Bank `Q_fca1228c02f3`, BECE 2009 Paper 2)* The simple interest formula `I = PTR/100` gives the interest `I` on a principal `P` invested at rate `R` per annum for `T` years.
    (a) Find the simple interest on `GH₵ 3,600.00` at `15%` per annum for `2` years. `[2 marks]`
    (b) Make `R` the subject of the simple interest formula. `[2 marks]`
    (c) At what rate per annum will `GH₵ 6,000.00` earn `GH₵ 2,400.00` simple interest in `2` years? `[2 marks]`
22. *(Bank `Q_dc739f258464` & `Q_a06633c761ce`)*
    (a) Make `Z` the subject of the relation:
    $$\frac{m}{t} + g = \frac{1}{Z}\rule[-2.2em]{0pt}{0pt}$$
    `[2 marks]`
    (b) Make `w` the subject of the relation:
    $$\frac{1}{y} = \frac{a}{x} + \frac{b}{w}\rule[-2.2em]{0pt}{0pt}$$
    `[3 marks]`
23. The sum `S` of an arithmetic series is given by:
    $$S = \frac{n}{2}(a + l)\rule[-2.2em]{0pt}{0pt}$$
    (a) Make `l` the subject of the formula. `[2 marks]`
    (b) Evaluate `l` when `S = 180`, `n = 12`, and `a = 5`. `[2 marks]`
24. Given the kinematics formula `v² = u² + 2as`:
    (a) Make `a` the subject of the formula. `[2 marks]`
    (b) Make `u` the subject of the formula (assuming `u > 0`). `[2 marks]`
    (c) Find `u` when `v = 13`, `a = 6`, and `s = 12`. `[2 marks]`
25. In an electrical circuit, two variables satisfy:
    $$R = \frac{1}{r_1} + \frac{1}{r_2}\rule[-2.2em]{0pt}{0pt}$$
    (a) Make `r₁` the subject of the formula. `[3 marks]`
    (b) Calculate `r₁` when `R = 5/6` and `r₂ = 3`. `[2 marks]`

### Section 6 — Paper 2 Structured: Common Binomial Factors & Factorisation by Grouping

26. *(Bank `Q_b84d271fc544` & `Q_044060141dfe`, BECE 2005)* Factorise completely:
    (a) `(x + y)(2m − n) − m(x + y)` `[2 marks]`
    (b) `4ab² − 20ba²` `[2 marks]`
27. *(Bank `Q_075e9acd0813`, BECE 2004 Paper 2)*
    (a) Factorise completely the expression `2xy − 8x + 3y − 12`. `[3 marks]`
    (b) Evaluate the expression in (a) when `x = 5` and `y = 7`. `[2 marks]`
28. *(Bank `Q_20890b90252b` BECE 1990, `Q_5263f53e4504` BECE 2010 & `Q_75226baf1f2e` BECE 2011)* Factorise completely:
    (a) `3a² + 2ab − 12ac − 8bc` `[2 marks]`
    (b) `xy + 5x + 2y + 10` `[2 marks]`
    (c) `b² + fb − mb − fm` `[2 marks]`
29. *(Bank `Q_c44f32b41ede` & `Q_6c71e7d7ecc2`)* Factorise completely:
    (a) `x(x − 2) − 3xy + 6y` `[2 marks]`
    (b) `12mn + 6m − 2n² − n` `[3 marks]`
30. *(Bank `Q_29afaaf9cae7`, `Q_593245abe06e` & `Q_60fc86876287`)* Factorise completely:
    (a) `5ay − by + 15a − 3b` `[2 marks]`
    (b) `kx + 2xt − 4k − 8t` `[2 marks]`
    (c) `xy + 3y − x − 3` `[2 marks]`

### Section 7 — Paper 2 Structured: Difference of Two Squares & Quadratic Trinomials

31. Factorise each expression completely using the difference of two squares:
    (a) `49p² − 16q²` `[2 marks]`
    (b) `5x² − 45y²` `[2 marks]`
    (c) `(2k + 1)² − 9` `[2 marks]`
32. Without using a calculator, use the difference of two squares to evaluate:
    (a) `97² − 3²` `[2 marks]`
    (b) `65² − 35²` `[2 marks]`
    (c) `7.4² − 2.6²` `[2 marks]`
33. Factorise each monic quadratic trinomial completely and verify part (c) by expanding:
    (a) `x² + 11x + 24` `[2 marks]`
    (b) `y² − 9y + 20` `[2 marks]`
    (c) `m² + 3m − 28` `[2 marks]`
34. Factorise each non-monic quadratic trinomial completely using the AC (splitting the middle term) method:
    (a) `2x² + 7x + 3` `[2 marks]`
    (b) `3p² − 11p + 6` `[2 marks]`
    (c) `6y² + 11y − 10` `[3 marks]`
35. *(Bank `Q_24b514bc2cf9` + extension)*
    (a) One of the factors of `2x² + 6x − x − 3` is `(x + 3)`. Find the other factor. `[2 marks]`
    (b) Factorise `4x² − 16x + 12` completely (remember to check for a common numerical factor first). `[3 marks]`

### Section 8 — Paper 2 Structured: Integrated Applications & Spiral Review

36. *(Bank `Q_48c0fce6306d`, Mock 2023 + evaluation)* Given the relation:
    $$m = \frac{2(b - t)}{c}\rule[-2.2em]{0pt}{0pt}$$
    (a) Make `t` the subject of the relation. `[2 marks]`
    (b) Calculate `t` when `m = 4`, `b = 15`, and `c = 3`. `[2 marks]`
37. **[Review — Bank `Q_2ce45b3478c4`, Algebraic Fractions]** Simplify completely:
    $$\frac{2(u - v)(2u + 3v)}{4u + 6v}\rule[-2.2em]{0pt}{0pt}$$
    and evaluate your simplified result when `u = 11` and `v = −4`. `[4 marks]`
38. **[Review — Bank `Q_1ad345ab4577` & `Q_62c3f51e7036`, BECE 2021, `B9.2.2.1.2`]**
    (a) Expand and simplify `(7r − 5)(3r + 4)`. `[2 marks]`
    (b) Simplify `3(5a² + 2c) − 2a(1 − 3a) − 6c`. `[2 marks]`
39. **[Review — Grade 9 Strand 1 & `B9.2.2.1.4`: Indices & Surds]**
    (a) Simplify `(2x²)³ × 3x⁻⁴` leaving your answer with a positive index *(extends Bank `Q_8823232ed495`)*. `[2 marks]`
    (b) Simplify `√72 − √32 + √8` leaving your answer in exact surd form. `[2 marks]`
40. **[Review — Grade 9 Strand 1: Commercial VAT via Change of Subject]** A Kumasi electronics dealer prices items using the VAT-inclusive formula `P = 1.15C`, where `P` is the final price paid and `C` is the VAT-exclusive cost price in `GH₵`.
    (a) Make `C` the subject of the formula. `[1 mark]`
    (b) If a buyer pays `P = GH₵ 460.00` (inclusive of `15%` VAT), calculate the VAT-exclusive price `C` and the VAT amount paid. `[3 marks]`

---

## 7. Complete Worked Solutions & Marking Scheme

### Sections 1–3 — Paper 1 Objective Keys (with Reasons)

1. **B (`n = ½(7a − 5)`)** — `2n = 7a − 5`, then divide by `2` to get `n = ½(7a − 5)`.
2. **B (`h = V/(πr²)`)** — Divide both sides of `V = πr²h` by `πr²`.
3. **C (`y = ¼(r − 3p)`)** — `3p = r − 4y → 4y = r − 3p → y = ¼(r − 3p)`.
4. **A (`a = bc/(c − b)`)** — `1/a = (c − b)/(bc)`, then invert both sides.
5. **C (`n = 360/(180 − θ)`)** — `360/n = 180 − θ → n = 360/(180 − θ)`.
6. **C (`p = r(y − 1)/(y + 1)`)** — `yr − yp = r + p → r(y − 1) = p(y + 1) → p = r(y − 1)/(y + 1)`.
7. **A (`m = (2r + 1)/(r − 1)`)** — `m + 1 = rm − 2r → 2r + 1 = m(r − 1) → m = (2r + 1)/(r − 1)`.
8. **B (`3ab(a − 3b)`)** — HCF of `3a²b` and `9ab²` is `3ab`; dividing leaves `a − 3b`.
9. **B (`(3a − 1)(x + 2)`)** — `3a(x + 2) − 1(x + 2) = (3a − 1)(x + 2)`.
10. **D (`(2a − b)(r + 2t)`)** — Common bracket `(2a − b)[(3r + 2t) − 2r] = (2a − b)(r + 2t)`.
11. **D (`2(p − 3)(q + 3)`)** — Pull out `2` first: `2(pq + 3p − 3q − 9) = 2[p(q + 3) − 3(q + 3)] = 2(p − 3)(q + 3)`.
12. **B (`(x − 3)(x − 2)`)** — `(−3)(−2) = +6` and `(−3) + (−2) = −5`.
13. **D (`(x − 4)(5x + 2)`)** — `ac = −40`, split `−18x = −20x + 2x → 5x(x − 4) + 2(x − 4) = (x − 4)(5x + 2)`.
14. **D (`n² − 9m²`)** — `[Review]` `(n + 3m)(n − 3m) = n² − (3m)² = n² − 9m²`.
15. **D (`14`)** — `[Review]` `3(−3)² + 2(−3) − 7 = 3(9) − 6 − 7 = 27 − 13 = 14`.

### Section 4 — Solutions (Visual & Geometric Applications)

16. (a) Multiply by `2`: `2A = (a + b)h` `[1 mark]`. Divide by `h` and subtract `b` `[1 mark]`:
    $$a = \frac{2A}{h} - b\rule[-2.2em]{0pt}{0pt}$$
    (b) Substitute `A = 54`, `h = 6`, `b = 11` `[2 marks]`:
    $$a = \frac{2(54)}{6} - 11 = \frac{108}{6} - 11 = 18 - 11 = 7\text{ cm}\rule[-2.2em]{0pt}{0pt}$$
17. (a) Divide by `2π`: `T/(2π) = √(l/g)` `[1 mark]`. Square both sides: `T²/(4π²) = l/g` `[1 mark]`. Multiply by `g` `[1 mark]`:
    $$l = \frac{gT^2}{4\pi^2}\rule[-2.2em]{0pt}{0pt}$$
    (b) Substitute `T = 2.2 = 11/5`, `g = 10`, `π = 22/7` `[2 marks]`:
    $$l = \frac{10 \times \left(\frac{11}{5}\right)^2}{4 \times \left(\frac{22}{7}\right)^2} = \frac{10 \times \frac{121}{25}}{4 \times \frac{484}{49}} = \frac{10 \times 121 \times 49}{25 \times 4 \times 484} = \frac{49}{40} = 1.225\text{ m}\rule[-2.8em]{0pt}{0pt}$$
18. (a) Remaining area `= a² − b² = (a + b)(a − b)` `[1 mark]`.
    (b) Substitute `a = 43`, `b = 17` `[3 marks — setup 1, brackets 60 & 26 = 1, product 1,560 cm² = 1]`:
    $$(43 + 17)(43 - 17) = 60 \times 26 = 1{,}560\text{ cm}^2$$
19. (a) Numbers with product `+20` and sum `+9` are `+5` and `+4`: `x² + 9x + 20 = (x + 5)(x + 4)`. Length `= (x + 5) m`, breadth `= (x + 4) m` `[2 marks]`.
    (b) Perimeter `= 2[(x + 5) + (x + 4)] = 2(2x + 9) = (4x + 18) m` `[2 marks]`.
    (c) When `x = 4`: Perimeter `= 4(4) + 18 = 16 + 18 = 34 m` `[1 mark]`.
20. (a) Substitute into `A = ½(a + b)h` `[2 marks]`:
    $$A = \frac{1}{2}\big[(x + 1) + (3x - 5)\big](x + 2) = \frac{1}{2}(4x - 4)(x + 2) = (2x - 2)(x + 2)\rule[-2.2em]{0pt}{0pt}$$
    Expand: `(2x − 2)(x + 2) = 2x² + 4x − 2x − 4 = 2x² + 2x − 4` `[1 mark]`.
    (b) Pull out HCF `2`: `2(x² + x − 2) = 2(x − 1)(x + 2)` `[1 mark]`. Verify at `x = 5`: expanded form `= 2(25) + 2(5) − 4 = 56 m²`; factored form `= 2(5 − 1)(5 + 2) = 2(4)(7) = 56 m²` (exact match) `[1 mark]`.

### Section 5 — Solutions (Change of Subject & Formula Evaluation)

21. (a) `I = (3,600 × 2 × 15)/100 = 36 × 30 = 1,080`, so `I = GH₵ 1,080.00` `[2 marks]`.
    (b) `100I = PTR`, so `R = 100I/(PT)` `[2 marks]`.
    (c) `R = (100 × 2,400)/(6,000 × 2) = 240,000/12,000 = 20%` per annum `[2 marks]`.
22. (a) Combine LHS over denominator `t`: `(m + tg)/t = 1/Z` `[1 mark]`. Invert both sides `[1 mark]`:
    $$Z = \frac{t}{m + tg}\rule[-2.2em]{0pt}{0pt}$$
    (b) Isolate `b/w`: `b/w = 1/y − a/x = (x − ay)/(xy)` `[1.5 marks]`. Invert and multiply by `b` `[1.5 marks]`:
    $$w = \frac{bxy}{x - ay}\rule[-2.2em]{0pt}{0pt}$$
23. (a) Multiply by `2` and divide by `n`: `2S = n(a + l) → 2S/n = a + l`, so `l = 2S/n − a` `[2 marks]`.
    (b) `l = 2(180)/12 − 5 = 360/12 − 5 = 30 − 5 = 25` `[2 marks]`.
24. (a) Subtract `u²` and divide by `2s` `[2 marks]`:
    $$a = \frac{v^2 - u^2}{2s}\rule[-2.2em]{0pt}{0pt}$$
    (b) Subtract `2as` and take the positive square root (since `u > 0`) `[2 marks]`:
    $$u = \sqrt{v^2 - 2as}\rule[-2.2em]{0pt}{0pt}$$
    (c) Substitute `v = 13`, `a = 6`, `s = 12`: `u = √(13² − 2(6)(12)) = √(169 − 144) = √25 = 5` `[2 marks]`.
25. (a) `1/r₁ = R − 1/r₂ = (Rr₂ − 1)/r₂` `[2 marks]`. Invert both sides `[1 mark]`:
    $$r_1 = \frac{r_2}{Rr_2 - 1}\rule[-2.2em]{0pt}{0pt}$$
    (b) Substitute `R = 5/6` and `r₂ = 3` `[2 marks]` *(Quick check: `½ + ⅓ = 5/6`, verified)*:
    $$r_1 = \frac{3}{\left(\frac{5}{6}\right)(3) - 1} = \frac{3}{\frac{5}{2} - 1} = \frac{3}{\frac{3}{2}} = 2\rule[-2.6em]{0pt}{0pt}$$

### Section 6 — Solutions (Common Binomial Factors & Grouping)

26. (a) `(x + y)[(2m − n) − m] = (x + y)(m − n)` `[2 marks]`.
    (b) HCF is `4ab`: `4ab(b − 5a)` `[2 marks]`.
27. (a) Group: `(2xy − 8x) + (3y − 12) = 2x(y − 4) + 3(y − 4) = (2x + 3)(y − 4)` `[3 marks]`.
    (b) When `x = 5`, `y = 7`: `(2(5) + 3)(7 − 4) = 13 × 3 = 39` `[2 marks]`.
28. (a) `(3a² + 2ab) − (12ac + 8bc) = a(3a + 2b) − 4c(3a + 2b) = (3a + 2b)(a − 4c)` `[2 marks]`.
    (b) `x(y + 5) + 2(y + 5) = (x + 2)(y + 5)` `[2 marks]`.
    (c) `b(b + f) − m(b + f) = (b + f)(b − m)` `[2 marks]`.
29. (a) `x(x − 2) − 3y(x − 2) = (x − 2)(x − 3y)` `[2 marks]`.
    (b) `6m(2n + 1) − n(2n + 1) = (6m − n)(2n + 1)` `[3 marks]`.
30. (a) `y(5a − b) + 3(5a − b) = (y + 3)(5a − b)` `[2 marks]`.
    (b) `x(k + 2t) − 4(k + 2t) = (k + 2t)(x − 4)` `[2 marks]`.
    (c) `y(x + 3) − 1(x + 3) = (y − 1)(x + 3)` `[2 marks]`.

### Section 7 — Solutions (Difference of Two Squares & Quadratic Trinomials)

31. (a) `(7p)² − (4q)² = (7p − 4q)(7p + 4q)` `[2 marks]`.
    (b) Take out HCF `5` first: `5(x² − 9y²) = 5(x − 3y)(x + 3y)` `[2 marks]`.
    (c) `(2k + 1)² − 3² = [(2k + 1) − 3][(2k + 1) + 3] = (2k − 2)(2k + 4)` `[1 mark]`. Do **not** stop here — pull `2` out of each bracket to factorise completely: `2(k − 1) × 2(k + 2) = 4(k − 1)(k + 2)` `[1 mark]`.
32. (a) `(97 + 3)(97 − 3) = 100 × 94 = 9,400` `[2 marks]`.
    (b) `(65 + 35)(65 − 35) = 100 × 30 = 3,000` `[2 marks]`.
    (c) `(7.4 + 2.6)(7.4 − 2.6) = 10 × 4.8 = 48` `[2 marks]`.
33. (a) Pair `(+3, +8)`: `(x + 3)(x + 8)` `[2 marks]`.
    (b) Pair `(−4, −5)`: `(y − 4)(y − 5)` `[2 marks]`.
    (c) Pair `(+7, −4)`: `(m + 7)(m − 4)` `[1 mark]`. Verification: `(m + 7)(m − 4) = m² − 4m + 7m − 28 = m² + 3m − 28` (verified) `[1 mark]`.
34. (a) `ac = 6`, pair `(+1, +6)`: `2x² + 6x + x + 3 = 2x(x + 3) + 1(x + 3) = (2x + 1)(x + 3)` `[2 marks]`.
    (b) `ac = 18`, pair `(−2, −9)`: `3p² − 9p − 2p + 6 = 3p(p − 3) − 2(p − 3) = (3p − 2)(p − 3)` `[2 marks]`.
    (c) `ac = −60`, pair `(+15, −4)`: `6y² + 15y − 4y − 10 = 3y(2y + 5) − 2(2y + 5) = (3y − 2)(2y + 5)` `[3 marks]`.
35. (a) Group: `2x(x + 3) − 1(x + 3) = (2x − 1)(x + 3)`, so the other factor is `(2x − 1)` `[2 marks]`.
    (b) Pull out HCF `4` first: `4(x² − 4x + 3)` `[1 mark]`. Factorise the monic trinomial `(−1, −3)`: `4(x − 1)(x − 3)` `[2 marks]`.

### Section 8 — Solutions (Integrated Applications & Spiral Review)

36. (a) Multiply by `c`: `mc = 2b − 2t → 2t = 2b − mc` `[2 marks]`:
    $$t = \frac{2b - mc}{2} = b - \frac{mc}{2}\rule[-2.2em]{0pt}{0pt}$$
    (b) Substitute `m = 4`, `b = 15`, `c = 3` `[2 marks]`:
    $$t = 15 - \frac{4 \times 3}{2} = 15 - 6 = 9\rule[-2.2em]{0pt}{0pt}$$
37. `[Review]` Factorise denominator `4u + 6v = 2(2u + 3v)` `[1 mark]`. Cancel `2(2u + 3v)` from numerator and denominator to leave `u − v` `[1.5 marks]`. Evaluate at `u = 11`, `v = −4`: `11 − (−4) = 11 + 4 = 15` `[1.5 marks]`.
38. `[Review]` (a) `(7r − 5)(3r + 4) = 21r² + 28r − 15r − 20 = 21r² + 13r − 20` `[2 marks]`.
    (b) `15a² + 6c − 2a + 6a² − 6c = (15a² + 6a²) − 2a + (6c − 6c) = 21a² − 2a` `[2 marks]`.
39. `[Review]` (a) `(2x²)³ = 8x⁶` `[1 mark]`; `8x⁶ × 3x⁻⁴ = 24x⁶⁻⁴ = 24x²` `[1 mark]`.
    (b) `√72 = 6√2`, `√32 = 4√2`, `√8 = 2√2` `[1 mark]`; `6√2 − 4√2 + 2√2 = 4√2` `[1 mark]`.
40. `[Review]` (a) Divide both sides by `1.15` (noting `1.15 = 23/20`) `[1 mark]`:
    $$C = \frac{P}{1.15} = \frac{20P}{23}\rule[-2.2em]{0pt}{0pt}$$
    (b) Substitute `P = 460.00` `[2 marks]`:
    $$C = \frac{20 \times 460}{23} = 20 \times 20 = 400\rule[-2.2em]{0pt}{0pt}$$
    Therefore, the VAT-exclusive price is **`GH₵ 400.00`**, and the VAT amount is `460.00 − 400.00 = GH₵ 60.00` `[1 mark]`.

---

*Lesson prepared under `Mathematics/Rules.md` — plain British English, LaTeX-typeset equations, 300 DPI TikZ figures, authentic BECE/Mock bank coverage, and full workings verified computationally with SymPy.*
