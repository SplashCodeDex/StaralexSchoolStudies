# Strand 2: Algebra
## Sub-strand 1: Patterns and Relations
### Lesson 1: Patterns, Verbal Rules, Mappings and Tables of Values

---

## 1. Curriculum Standard and Overview

- **Strand**: 2 — Algebra
- **Sub-strand**: 1 — Patterns and Relations
- **Content Standard**: `B7.2.1.1` — Derive the rule for a set of points of a relation, draw a table of values to graph the relation in a number plane, and make predictions about subsequent elements of the relation.
- **Indicators**:
  - **B7.2.1.1.1** — Extend a given relation presented with and without symbolic materials and explain how each element differs from the preceding one.
  - **B7.2.1.1.2** — Describe rules for continuing a sequence verbally using clear mathematical phrases.
  - **B7.2.1.1.3** — Identify the relation or mapping rule (`x → ax + b`) from patterns or tables and predict distant elements (such as the 20th or 50th term) or missing domain/codomain values.
  - **B7.2.1.1.4** — Generate a table of values for a given linear relation and plot the resulting ordered pairs `(x, y)` on a Cartesian coordinate plane.
- **Scope of this lesson**:
  1. Words to know first: pattern, sequence, term, constant difference, relation, mapping, domain, codomain, image, pre-image, ordered pair and Cartesian plane.
  2. Extending numerical sequences (constant addition/subtraction, growing differences, multiplication and square patterns) and geometric matchstick/dot patterns.
  3. Expressing pattern rules clearly in words and translating between verbal rules and algebraic mapping rules.
  4. Deducing linear mapping rules (`x → ax + b`) systematically using the **Constant Difference Method** — including positive, negative, direct-multiple and square patterns.
  5. Finding missing codomain values (images), missing domain values (pre-images) and distant terms (20th, 30th or 50th term).
  6. Constructing tables of values for linear relations (`y = ax + b`), listing ordered pairs `(x, y)` and plotting straight-line graphs on the Cartesian plane.
- **Authentic BECE and Mock Bank links covered**:
  - Bank `Q_30bf3a167b79` (BECE 1999), `Q_f5841240a6dc`, `Q_004e3422aa17` (BECE 2002), `Q_de1aa53dc404` (BECE 2006), `Q_438ace50f288`, `Q_a86de0750113` *(key audited & corrected)* — extending numerical sequences.
  - Bank `Q_9c2a3746a0cd` / `Q_ebc89cf995cd` (BECE 2010), `Q_44ae7a9f285c` / `Q_f8593bd9b34a` (BECE 2011), `Q_23fd523d955b`, `Q_24155bb41976`, `Q_e93071b3782d` — deducing linear and square mapping rules.
  - Bank `Q_1f19c818b74e` (BECE 1998), `Q_2a32104b0777` (BECE 2001), `Q_50d7310a70b6` (BECE 2002), `Q_35e9349a9b58` (BECE 2004), `Q_20ecd4fc506b` (BECE 2008), `Q_a15fb5415e15` — finding images under mappings.
  - Bank `Q_b861c3b17cae`, `Q_37fb3367bfb2` & `Q_3ff3043737b4` (BECE 2002 P2) — checking ordered pairs, completing tables of values for `y = 2x + 1` and reading values from Cartesian graphs.
- **Exercise quota**: **8 exercise sections × 5 questions = 40 questions** (Paper 1 Objective Sections 1–3 and Paper 2 Structured Theory Sections 4–8 with `[marks]`), including **15% spiral review (`6/40` questions tagged `[Review]`)** from Grade 7 Strand 1 Number, Fractions, Percentages and Ratio, plus complete SymPy-verified step-by-step solutions.

---

## 2. Preamble — Why Patterns and Relations Are the Gateway to Algebra

Every day across Ghana, people rely on patterns without calling them algebra. A *Kente* weaver in Bonwire repeats a fixed stripe sequence so the cloth comes out balanced. A caterer in Kumasi knows how many chairs fit around $1, 2, 3$ or $20$ joined tables without setting up all $20$ tables first. A taxi driver in Cape Coast or Accra knows the exact fare for any distance once the boarding fee and cost per kilometre are fixed.

In each situation, there is a **predictable rule** linking one changing number (the **input**, such as the number of tables or kilometres) to another changing number (the **output**, such as the number of guests or total fare in GH₵). When you discover that rule, you no longer have to count term by term up to $50$ or $100$ — one short formula gives you the exact answer in seconds, and plotting the pairs on a graph lets you **see** the relationship as a straight line!

### Words to know first

| Term | Plain-English meaning | Examples |
| :--- | :--- | :--- |
| **Pattern / Sequence** | An ordered list of numbers or shapes arranged according to a definite rule. | $4, 7, 10, 13, 16, \dots$ |
| **Term (Tₙ)** | An individual number or figure at position $n$ in a sequence. | In $4, 7, 10, 13$, the 3rd term is T₃ = 10 |
| **Constant difference ($d$)** | The fixed number added (or subtracted) to move from one term to the very next term. | In $4, 7, 10, 13$, $d = +3$ |
| **Relation** | A rule that pairs elements of one set (inputs) with elements of another set (outputs). | $y = 2x + 1$ |
| **Mapping** | A relation that assigns each input $x$ to a specific output $y$, written with an arrow `→`. | $x \to 4x + 3$ |
| **Domain** | The set of all **input** values ($x$-values) fed into a mapping. | $\{1, 2, 3, 4, 5\}$ |
| **Codomain (Range)** | The set containing the **output** values ($y$-values) produced by the mapping. | $\{7, 11, 15, 19, 23\}$ |
| **Image** | The specific output value produced by a given input under the rule. | Under $x \to 4x + 3$, the image of $2$ is $11$ |
| **Pre-image** | The input value in the domain that maps to a given output value. | Under $x \to 4x + 3$, the pre-image of $19$ is $4$ |
| **Table of values** | A two-row (or two-column) table listing matched pairs of $x$ and $y$ values. | $x = 0, 1, 2 \implies y = 1, 3, 5$ |
| **Ordered pair $(x, y)$** | Two numbers written in brackets with the horizontal $x$-value **always first** and vertical $y$-value **second**. | $(2, 5)$ means $x = 2$, $y = 5$ |
| **Cartesian plane** | A flat grid formed by a horizontal $x$-axis and vertical $y$-axis crossing at the origin $O(0, 0)$. | See **Figure 3** |

---

## 3. Extending Numerical and Geometric Patterns (`B7.2.1.1.1`)

To extend any pattern reliably, always ask: **"How does each term change to become the very next term?"** Check the step between neighbouring terms in this order:

1. **Constant addition or subtraction (linear / arithmetic pattern):**
   Subtract each term from the next one. If the difference is identical every time, keep adding (or subtracting) that same number.
   - Example: $4, 8, 12, \dots$ adds $+4$ each step → next terms are $16, 20, 24$.
   - Example: $20, 17, 14, \dots$ subtracts $3$ ($d = -3$) each step → next terms are $11, 8, 5$.
2. **Growing or changing differences:**
   If the first differences are not identical, inspect how the *differences themselves* change!
   - Example: $2, 5, 9, 14, 20, \dots$ has differences $+3, +4, +5, +6$. The next differences are $+7$ and $+8$, giving $20 + 7 = 27$ and $27 + 8 = 35$.
3. **Constant multiplication or division (geometric pattern):**
   Divide each term by the previous term. If the ratio is fixed, keep multiplying by that factor.
   - Example: $3, 6, 12, 24, \dots$ multiplies by $2$ each step → next term is $24 \times 2 = 48$.
4. **Square numbers ($n²$):**
   Recognise the squares $1, 4, 9, 16, 25, 36, 49, \dots$ and shifts of them (such as $n² + 1$: $2, 5, 10, 17, 26, 37, \dots$).

### Seeing a geometric pattern visually (**Figure 1**)

Look carefully at **Figure 1**. Suppose you build a row of joined squares using matchsticks:
- Term $n = 1$ (1 square): $4$ matchsticks.
- Term $n = 2$ (2 joined squares): $7$ matchsticks.
- Term $n = 3$ (3 joined squares): $10$ matchsticks.
- Term $n = 4$ (4 joined squares): $13$ matchsticks.

![Geometric matchstick square sequence for Term 1 to Term 4 showing T_n = 3n + 1](diagrams/figure_01_geometric_matchstick_pattern.png)

*Figure 1: Joined square matchstick sequence for $n = 1, 2, 3, 4$, illustrating the fixed initial vertical matchstick ($1$, in red) plus $n$ repeating three-stick groups ($3n$, in blue), giving Tₙ = 3n + 1.*

Notice **why** the matchsticks increase by $+3$ rather than $+4$: the very first left edge uses $1$ red matchstick, and every new square only adds $3$ blue matchsticks (top, right and bottom). Therefore, for $n$ squares:

$$T_n = 1 + 3n = 3n + 1$$

---

## 4. Verbal Pattern Rules (`B7.2.1.1.2`)

A **verbal rule** states clearly in plain English how to obtain the output term from the input position $n$ (or $x$). Watch the exact wording carefully — order matters greatly in subtraction!

| Algebraic Mapping Rule | Plain-English Verbal Rule | Check with $n = 4$ |
| :--- | :--- | :--- |
| $n \to 3n + 1$ | "One more than three times $n$" *(or "multiply $n$ by $3$, then add $1$")* | $3(4) + 1 = 13$ |
| $n \to 2n - 3$ | "Three less than twice $n$" *(or "multiply $n$ by $2$, then subtract $3$")* | $2(4) - 3 = 5$ |
| $x \to 4x + 3$ | "Three more than four times $x$" | $4(4) + 3 = 19$ |
| $x \to 6 - 2x$ | "Six minus twice $x$" *(or "subtract twice $x$ from $6$")* | $6 - 2(4) = -2$ |
| $x \to 15x$ | "Fifteen times $x$" | $15(4) = 60$ |
| $x \to x²$ | "The square of $x$" *(or "multiply $x$ by itself")* | $4² = 16$ |

> **Warning on "less than":** *"Three less than twice $n$"* means start with $2n$ and take away $3$, which is **$2n - 3$** — NOT $3 - 2n$!

---

## 5. Deducing Linear Mapping Rules — The Constant Difference Method (`B7.2.1.1.3`)

Every straight-line (linear) mapping has the standard form:

$$x \longrightarrow ax + b \qquad \text{or} \qquad y = ax + b$$

where $a$ is the constant rate of change (how much $y$ changes when $x$ increases by $1$) and $b$ is the fixed starting adjustment (the value of $y$ when $x = 0$).

### The 4-Step Constant Difference Method (Works for EVERY Linear Mapping!)

Suppose you are given matched domain ($x$) and codomain ($y$) values, such as **Figure 2** (authentic BECE 2010):

![Arrow mapping diagram from Domain x to Codomain y illustrating x -> 4x + 3](diagrams/figure_02_mapping_arrow_diagram.png)

*Figure 2: Arrow mapping diagram for x = 1, 2, 3, 4, 5 and y = 7, 11, 15, 19, 23, demonstrating the Constant Difference Method to deduce $x \to 4x + 3$.*

1. **Step 1 — Check the $x$-step ($Δx$) and $y$-step ($Δy$):**
   In **Figure 2**, each consecutive $x$-value increases by $+1$, and each consecutive $y$-value increases by $+4$. Because the $y$-differences are **constant**, the mapping is **linear**.
2. **Step 2 — Calculate the multiplier $a$:**
   $$a = \frac{\text{constant change in } y}{\text{constant change in } x} = \frac{\Delta y}{\vphantom{g}\Delta x} = \frac{4}{1} = 4$$
   So the rule starts as $y = 4x + b$.
3. **Step 3 — Find the constant $b$ using the first pair (x₁, y₁) = (1, 7):**
   Substitute $x = 1$ and $y = 7$ into $y = 4x + b$:
   $$7 = 4(1) + b \implies b = 7 - 4 = 3$$
4. **Step 4 — Write the rule and verify with TWO other pairs:**
   Rule: **$x \to 4x + 3$** (or $y = 4x + 3$).
   - Check $x = 3$: $4(3) + 3 = 15$ (matches!).
   - Check $x = 5$: $4(5) + 3 = 23$ (matches!).

### Working Forwards vs Working Backwards

- **To find an image (codomain value $y$):** substitute the given $x$ directly into the rule (follow **BODMAS**: brackets and powers first, then multiply, then add/subtract).
- **To find a pre-image (domain value $x$):** set $ax + b$ equal to the given output $y$ and solve backwards for $x$ (undo $+b$ first, then divide by $a$).
- **What if the first differences are NOT constant?** Check whether the outputs are squares ($x²$, $x² - 1$, $2x² - 1$) or powers (2ˣ).

---

## 6. Tables of Values and Plotting Ordered Pairs on the Cartesian Plane (`B7.2.1.1.4`)

Once you have a linear relation such as $y = 2x + 1$, you can visualise every input-output pair as a point on a **Cartesian coordinate plane**:

1. **Build the table of values:** choose evenly spaced $x$-values (for example, $x = -3, -2, -1, 0, 1, 2, 3$), substitute each into $y = 2x + 1$, and record each matching $y$-value cleanly:

| $x$ | $-3$ | $-2$ | $-1$ | $0$ | $1$ | $2$ | $3$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $2x$ | $-6$ | $-4$ | $-2$ | $0$ | $2$ | $4$ | $6$ |
| $y = 2x + 1$ | **$-5$** | **$-3$** | **$-1$** | **$1$** | **$3$** | **$5$** | **$7$** |

2. **Write the ordered pairs $(x, y)$:**
   $$(-3, -5),\quad (-2, -3),\quad (-1, -1),\quad (0, 1),\quad (1, 3),\quad (2, 5),\quad (3, 7)$$
3. **Plot each point carefully:** start at the origin $O(0, 0)$, move **horizontally** along the $x$-axis first (right for $+$, left for $-$), then **vertically** parallel to the $y$-axis (up for $+$, down for $-$). Remember the easy phrase: **"Along the corridor ($x$), then up or down the stairs ($y$)."**
4. **Join with a ruler:** for every linear relation $y = ax + b$, all plotted points lie on **one single straight line** (**Figure 3**). If one dot sits off the straight line, recheck your arithmetic for that row!

![Cartesian coordinate graph plotting ordered pairs for y = 2x + 1 from x = -3 to x = 3](diagrams/figure_03_cartesian_table_plot.png)

*Figure 3: Cartesian plane plotting the ordered pairs for $y = 2x + 1$ from $x = -3$ to $x = 3$, joined with a straight line, with dashed red guide lines illustrating the graph read-off $(1.5, 4)$.*

Look at the red dashed guide lines in **Figure 3**: to read $x$ when $y = 4$, start at $4$ on the $y$-axis, move horizontally to hit the straight line, then drop vertically down to the $x$-axis to read **$x = 1.5$**. Check algebraically: $2(1.5) + 1 = 3 + 1 = 4$.

---

## 7. Eighteen SymPy-Verified Worked Examples (NaCCA & Authentic BECE Items)

### Example 1 — Extending a constant-difference sequence (BECE 1999 `Q_30bf3a167b79`)
**Find the missing numbers in the sequence 4, 8, 12, ……, ……, ……, 28.**

Check the step between consecutive terms: $8 - 4 = 4$ and $12 - 8 = 4$. The rule is **"add $4$ to the previous term"**.
- 4th term: $12 + 4 = 16$
- 5th term: $16 + 4 = 20$
- 6th term: $20 + 4 = 24$
- Check 7th term: $24 + 4 = 28$ (matches!).

**Answer: $16, 20, 24$ (Option D).**

---

### Example 2 — Missing term in a negative-to-positive integer sequence (BECE Bank `Q_f5841240a6dc`)
**Given the sequence $-9, -5, m, 3, 7, 11$, find the value of $m$.**

Check the constant difference using known adjacent pairs:
$$(-5) - (-9) = +4, \qquad 7 - 3 = +4, \qquad 11 - 7 = +4$$

Add $+4$ to $-5$:
$$m = -5 + 4 = -1$$

Check the next step: $-1 + 4 = 3$ (matches!).  
**Answer: $m = -1$ (Option D).**

---

### Example 3 — Sequence with growing differences (BECE 2002 `Q_004e3422aa17`)
**Find the next two numbers in the sequence 2, 5, 9, 14, 20, ……, …….**

Calculate the differences between neighbouring terms:
$$5 - 2 = 3, \quad 9 - 5 = 4, \quad 14 - 9 = 5, \quad 20 - 14 = 6$$

The differences increase by $1$ each time, so the next two differences are $+7$ and $+8$:
- 6th term: $20 + 7 = 27$
- 7th term: $27 + 8 = 35$

**Answer: $27, 35$ (Option D).**

---

### Example 4 — Multiplicative and square-based sequences (BECE 2006 `Q_de1aa53dc404` & `Q_438ace50f288`)
**(a) Find the next term in $3, 6, 12, 24, \dots$.  
(b) Find the next two terms of $2, 5, 10, 17, \dots$.**

- **(a)** Divide adjacent terms: $\frac{6}{3} = 2$, $\frac{12}{6} = 2$, $\frac{24}{12} = 2$. Each term doubles the previous term, so the next term is $24 \times 2 = 48$ (**Option D**).
- **(b)** Differences are $+3, +5, +7$ (consecutive odd numbers — also notice Tₙ = n² + 1). The next two differences are $+9$ and $+11$:
  - 5th term: $17 + 9 = 26$ *(check: $5² + 1 = 26$)*
  - 6th term: $26 + 11 = 37$ *(check: $6² + 1 = 37$)*

**Answers: (a) $48$; (b) $26, 37$ (Option B).**

---

### Example 5 — Predicting distant terms from a geometric pattern (Figure 1, `B7.2.1.1.3`)
**For the joined matchstick squares in Figure 1 ($4, 7, 10, 13, \dots$), write (a) the verbal rule, (b) the formula Tₙ, and (c) the number of matchsticks needed for the 20th term and the 50th term.**

- **(a)** Verbal rule: *"One more than three times the term number $n$."*
- **(b)** Formula: constant difference $a = 3$, initial stick $b = 4 - 3(1) = 1$, so Tₙ = 3n + 1.
- **(c)** Substitute $n = 20$ and $n = 50$:
$$T_{20} = 3(20) + 1 = 60 + 1 = 61 \qquad \text{and} \qquad T_{50} = 3(50) + 1 = 150 + 1 = 151$$

**Answers: T₂₀ = 61 matchsticks; T₅₀ = 151 matchsticks.**

---

### Example 6 — Translating verbal rules and algebraic mappings (`B7.2.1.1.2`)
**(a) Write *"three more than twice $n$"* as a mapping rule.  
(b) Write *"five less than four times $x$"* as a mapping rule.  
(c) Express $x \to 10 - 2x$ in clear words.**

- **(a)** Twice $n$ is $2n$; three more adds $3$ → **$n \to 2n + 3$**.
- **(b)** Four times $x$ is $4x$; five less subtracts $5$ from $4x$ → **$x \to 4x - 5$**.
- **(c)** **$x \to 10 - 2x$** means **"ten minus twice $x$"** *(or "twice $x$ subtracted from $10$")*.

---

### Example 7 — Constant Difference Method on a positive linear mapping (BECE 2010 `Q_9c2a3746a0cd`, Figure 2)
**Find the rule of the mapping: $x: 1, 2, 3, 4, 5$ mapping to $y: 7, 11, 15, 19, 23$.**

1. Constant steps: $Δx = 1$, $Δy = 11 - 7 = 4$.
2. Multiplier: $a = \frac{4}{1} = 4$, so $y = 4x + b$.
3. Substitute $(1, 7)$: $7 = 4(1) + b \implies b = 3$.
4. Check $(4, 19)$: $4(4) + 3 = 19$ (correct).

**Answer: $x \to 4x + 3$ (Option C).**

---

### Example 8 — Direct-multiple mapping with zero adjustment (BECE 2011 `Q_44ae7a9f285c`)
**State the rule for the mapping $x: 1, 2, 3, 4$ mapping to $y: 15, 30, 45, 60$, and find the image of $20$.**

Constant difference: $Δy = 30 - 15 = 15$, $Δx = 1$, so $a = 15$.  
Find $b$ using $(1, 15)$: $b = 15 - 15(1) = 0$.  
Therefore the rule is **$x \to 15x$** (**Option C**).  
Image of $20$: $15(20) = 300$.

---

### Example 9 — Linear mapping and predicting the 50th term (BECE Bank `Q_23fd523d955b`)
**Find the rule for the mapping $x: 1, 2, 3, 4, 5$ mapping to $y: 5, 9, 13, 17, 21$, and predict $y$ when $x = 50$.**

- Constant steps: $Δx = 1$, $Δy = 9 - 5 = 4$, so $a = 4$.
- Substitute $(1, 5)$: $5 = 4(1) + b \implies b = 1$.
- Rule: **$y = 4x + 1$** (**Option C**). Check $x = 5$: $4(5) + 1 = 21$.
- When $x = 50$: $y = 4(50) + 1 = 200 + 1 = 201$.

---

### Example 10 — Decreasing (negative-difference) linear mapping (BECE Bank `Q_24155bb41976`)
**Find the rule for the mapping $x: 1, 2, 3, 4, 5$ mapping to $y: 4, 2, 0, -2, -4$.**

Watch the signs carefully! As $x$ increases by $+1$, $y$ **decreases** by $2$:
$$\Delta y = 2 - 4 = -2, \qquad a = \frac{-2}{\vphantom{g}1} = -2$$

Substitute $(1, 4)$ into $y = -2x + b$:
$$4 = -2(1) + b \implies b = 4 + 2 = 6$$

Rule: **$y = -2x + 6$** *(equivalently $y = 6 - 2x$)*. Check $x = 5$: $-2(5) + 6 = -10 + 6 = -4$ (matches!).  
**Answer: $y = -2x + 6$ (Option A).**

---

### Example 11 — Identifying a non-linear (square) mapping (BECE Bank `Q_e93071b3782d`)
**Find the rule for the mapping $x: 1, 2, 3, 4, 5$ mapping to $y: 1, 4, 9, 16, 25$.**

First differences of $y$: $4 - 1 = 3$, $9 - 4 = 5$, $16 - 9 = 7$, $25 - 16 = 9$. They are **not constant**, so the mapping is **not linear**.  
Compare each $y$ directly to $x$: $1 = 1²$, $4 = 2²$, $9 = 3²$, $16 = 4²$, $25 = 5²$.  
**Answer: $x \to x²$ (or $y = x²$, Option C).**

---

### Example 12 — Finding images under linear mappings (BECE 1998 `Q_1f19c818b74e` & BECE 2001 `Q_2a32104b0777`)
**(a) What is the image of $3$ in the mapping $x \to 3x + 7$?  
(b) A mapping is defined by $n \to 2n - 3$. What is the image of $-2$ under the mapping?**

- **(a)** Substitute $x = 3$:
$$3(3) + 7 = 9 + 7 = 16$$
- **(b)** Substitute $n = -2$:
$$2(-2) - 3 = -4 - 3 = -7$$

**Answers: (a) $16$ (Option C); (b) $-7$ (Option C).**

---

### Example 13 — Finding images with brackets and squares (BECE 2008 `Q_20ecd4fc506b` & BECE 2002 `Q_50d7310a70b6`)
**(a) Find the image of $-3$ under the mapping $x \to 2(x + 3)$.  
(b) A mapping is defined by $x \to x² - 1$. What is the image of $3$ under the mapping?**

- **(a)** Evaluate inside the brackets first (BODMAS):
$$2(-3 + 3) = 2(0) = 0$$
- **(b)** Square $3$ first, then subtract $1$:
$$3^2 - 1 = 9 - 1 = 8$$

**Answers: (a) $0$ (Option A); (b) $8$ (Option D).**

---

### Example 14 — Finding a missing domain value (working backwards) (`B7.2.1.1.3`)
**Under the mapping $x \to 5x - 4$, which value in the domain maps to $31$?**

Set the rule expression equal to the output $31$ and solve backwards:
$$5x - 4 = 31 ,\qquad 5x = 31 + 4 = 35 ,\qquad x = \frac{35}{\vphantom{g}5} = 7$$

Check: $5(7) - 4 = 35 - 4 = 31$ (correct!).  
**Answer: $x = 7$.**

---

### Example 15 — Completing a mixed domain/codomain mapping table (`B7.2.1.1.3`)
**Under the mapping $x \to 3x - 2$, find the missing values $a, b, p, c$ and $q$ in the table:**

| Domain ($x$) | $-1$ | $0$ | $p$ | $4$ | $q$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Codomain ($y$) | $a$ | $b$ | $7$ | $c$ | $28$ |

- $a = 3(-1) - 2 = -3 - 2 = -5$
- $b = 3(0) - 2 = 0 - 2 = -2$
- $3p - 2 = 7 \implies 3p = 9 \implies p = 3$
- $c = 3(4) - 2 = 12 - 2 = 10$
- $3q - 2 = 28 \implies 3q = 30 \implies q = 10$

**Answers: $a = -5,\; b = -2,\; p = 3,\; c = 10,\; q = 10$.**

---

### Example 16 — Testing ordered pairs against a linear equation (BECE Bank `Q_b861c3b17cae`)
**Which ordered pair is a solution to the equation $y = 5x - 4$?  
A. $(2, 5)$  |  B. $(5, -3)$  |  C. $(2, 6)$  |  D. $(-1, -7)$**

Test each $(x, y)$ by substituting $x$ into $5x - 4$:
- A $(2, 5)$: $5(2) - 4 = 6 \ne 5$ (false)
- B $(5, -3)$: $5(5) - 4 = 21 \ne -3$ (false)
- C $(2, 6)$: $5(2) - 4 = 6$ (true!)
- D $(-1, -7)$: $5(-1) - 4 = -9 \ne -7$ (false)

**Answer: C — $(2, 6)$.**

---

### Example 17 — Full BECE table of values and graph read-off (BECE 2002 `Q_37fb3367bfb2` & `Q_3ff3043737b4`, Figure 3)
**(a) Complete the table of values for $y = 2x + 1$ for $x$ from $-3$ to $3$.  
(b) Using Figure 3, find (i) $x$ when $y = 4$, and (ii) $y$ when $x = -2.5$.**

- **(a)** Substituting each $x$ gives: $(-3, -5)$, $(-2, -3)$, $(-1, -1)$, $(0, 1)$, $(1, 3)$, $(2, 5)$, $(3, 7)$.
- **(b)(i)** From **Figure 3**, moving across from $y = 4$ to the line and down to the $x$-axis gives **$x = 1.5$**. Algebraic check: $2x + 1 = 4 \implies 2x = 3 \implies x = 1.5$.
- **(b)(ii)** From $x = -2.5$, dropping vertically to the line and across to the $y$-axis gives **$y = -4$**. Algebraic check: $y = 2(-2.5) + 1 = -5 + 1 = -4$.

---

### Example 18 — Real-world Ghanaian catering seating pattern (`B7.2.1.1.3` & `B7.2.1.1.4`)
**A Kumasi caterer arranges identical rectangular tables end-to-end in one long row. Each table seats $2$ guests along the top side and $2$ guests along the bottom side, plus $1$ guest at each of the two outer ends of the whole row. (a) Find the number of guests seated at $1, 2, 3$ and $4$ joined tables. (b) Write the rule $G$ for $n$ joined tables. (c) How many guests can sit at $20$ joined tables? (d) How many tables are needed for $102$ guests?**

- **(a)** For $n = 1$: $4(1) + 2 = 6$; for $n = 2$: $10$; for $n = 3$: $14$; for $n = 4$: $18$ guests (constant difference $+4$).
- **(b)** Each extra table adds $4$ seats, plus $2$ fixed end seats → **$G = 4n + 2$**.
- **(c)** For $n = 20$: $G = 4(20) + 2 = 80 + 2 = 82$ guests.
- **(d)** Solve $4n + 2 = 102$:
$$4n = 102 - 2 = 100 ,\qquad n = \frac{100}{\vphantom{g}4} = 25\text{ tables}$$

---

<!-- pagebreak -->

## 8. Exercises (8 Sections × 5 Questions = 40 Questions)

*Sections 1–3 follow BECE Paper 1 Objective format (choose A–D). Sections 4–8 follow BECE Paper 2 Structured Essay format with explicit mark allocations. Items tagged `[Review]` revisit Grade 7 Strand 1 Number, Fractions, Percentages and Ratio (`15%` spiral review).*

### Exercise 1 — Paper 1: Extending Numerical Patterns and Sequences *(5 × 1 = 5 marks)*

**1.1** *(Authentic BECE 1999 `Q_30bf3a167b79`)* Find the missing numbers in the sequence 4, 8, 12, ……, ……, ……, 28.  
**A.** $14, 16, 22$    |  **B.** $14, 18, 22$    |  **C.** $16, 18, 22$    |  **D.** $16, 20, 24$

**1.2** *(Authentic Bank `Q_f5841240a6dc`)* Given the sequence $-9, -5, m, 3, 7, 11$, find the value of $m$.  
**A.** $1$    |  **B.** $-2$    |  **C.** $-3$    |  **D.** $-1$

**1.3** *(Authentic BECE 2002 `Q_004e3422aa17`)* Find the next two numbers in the sequence 2, 5, 9, 14, 20, ……, …….  
**A.** $26, 34$    |  **B.** $26, 35$    |  **C.** $27, 34$    |  **D.** $27, 35$

**1.4** *(Authentic BECE 2006 `Q_de1aa53dc404`)* Find the next term in the sequence $3, 6, 12, 24, \dots$.  
**A.** $27$    |  **B.** $30$    |  **C.** $36$    |  **D.** $48$

**1.5** *(Authentic Bank `Q_438ace50f288`)* Find the next two terms of the sequence 2, 5, 10, 17, ……, …….  
**A.** $27, 38$    |  **B.** $26, 37$    |  **C.** $26, 35$    |  **D.** $24, 35$

---

### Exercise 2 — Paper 1: Deducing Mapping Rules from Input-Output Pairs *(5 × 1 = 5 marks)*

**2.1** *(Authentic BECE 2010 `Q_9c2a3746a0cd`)* Find the rule of the mapping $x: 1, 2, 3, 4, 5 \to y: 7, 11, 15, 19, 23$.  
**A.** $x \to 4x - 3$    |  **B.** $x \to 3 - 4x$    |  **C.** $x \to 4x + 3$    |  **D.** $x \to 4x + 5$

**2.2** *(Authentic Bank `Q_23fd523d955b`)* What is the rule for the mapping $x: 1, 2, 3, 4, 5 \to y: 5, 9, 13, 17, 21$?  
**A.** $y = x + 4$    |  **B.** $y = 3x + 2$    |  **C.** $y = 4x + 1$    |  **D.** $y = 5x + 1$

**2.3** *(Authentic Bank `Q_24155bb41976`)* Find the rule for the mapping $x: 1, 2, 3, 4, 5 \to y: 4, 2, 0, -2, -4$.  
**A.** $y = -2x + 6$    |  **B.** $y = 4x$    |  **C.** $y = -2x + 2$    |  **D.** $y = 2x + 2$

**2.4** *(Authentic BECE 2011 `Q_44ae7a9f285c`)* State the rule for the mapping $x: 1, 2, 3, 4 \to y: 15, 30, 45, 60$.  
**A.** $x \to \frac{15}{x}$    |  **B.** $x \to 15 + x$    |  **C.** $x \to 15x$    |  **D.** $x \to 10 + 5x$

**2.5** *(Authentic Bank `Q_e93071b3782d`)* Find the rule for the mapping $x: 1, 2, 3, 4, 5 \to y: 1, 4, 9, 16, 25$.  
**A.** $x \to x + 2$    |  **B.** $x \to 2x$    |  **C.** $x \to x²$    |  **D.** $x \to 2x + 2$

---

### Exercise 3 — Paper 1: Finding Images, Ordered Pairs and Spiral Review *(5 × 1 = 5 marks)*

**3.1** *(Authentic BECE 1998 `Q_1f19c818b74e`)* What is the image of $3$ in the mapping $x \to 3x + 7$?  
**A.** $10$    |  **B.** $13$    |  **C.** $16$    |  **D.** $24$

**3.2** *(Authentic BECE 2001 `Q_2a32104b0777`)* A mapping is defined by $n \to 2n - 3$. What is the image of $-2$ under the mapping?  
**A.** $-1$    |  **B.** $-5$    |  **C.** $-7$    |  **D.** $7$

**3.3** *(Authentic BECE 2008 `Q_20ecd4fc506b`)* Find the image of $-3$ under the mapping $x \to 2(x + 3)$.  
**A.** $0$    |  **B.** $2$    |  **C.** $6$    |  **D.** $12$

**3.4** *(Authentic Bank `Q_b861c3b17cae`)* Which ordered pair is a solution to the equation $y = 5x - 4$?  
**A.** $(2, 5)$    |  **B.** $(5, -3)$    |  **C.** $(2, 6)$    |  **D.** $(-1, -7)$

**3.5** `[Review]` *(Authentic BECE 2012, Percentages)* A tank contains $400\text{ litres}$ of water. If $100\text{ litres}$ is used, what percentage is left?  
**A.** $25\%$    |  **B.** $30\%$    |  **C.** $40\%$    |  **D.** $75\%$

---

### Exercise 4 — Paper 2: Visual Figures, Geometric Patterns and Graph Reading *(5 Questions)*

**4.1** Study **Figure 1** showing the matchstick square sequence (Tₙ = 3n + 1).  
(a) How many matchsticks are required to build Term $5$ and Term $6$? *(2 marks)*  
(b) Calculate the number of matchsticks needed for Term $25$. *(2 marks)*  
(c) Which term number uses exactly $100$ matchsticks? *(2 marks)*

**4.2** Study **Figure 2** showing the arrow mapping $x \to 4x + 3$.  
(a) Explain clearly how the constant steps $Δx = 1$ and $Δy = 4$ in Figure 2 determine both $a = 4$ and $b = 3$. *(3 marks)*  
(b) Find (i) the image of $x = 12$, and (ii) the domain value $x$ whose image is $63$. *(3 marks)*

**4.3** Study **Figure 3** showing the straight-line graph of $y = 2x + 1$.  
(a) Verify algebraically that both $(1.5, 4)$ and $(-2.5, -4)$ lie on the line $y = 2x + 1$. *(3 marks)*  
(b) State the exact coordinates of the point where the line crosses (i) the $y$-axis, and (ii) the $x$-axis. *(2 marks)*

**4.4** A geometric pattern of joined equilateral triangles uses $3$ matchsticks for Term $1$, $5$ matchsticks for Term $2$, $7$ matchsticks for Term $3$, and $9$ matchsticks for Term $4$.  
(a) Express the pattern rule in words and write the formula Tₙ. *(3 marks)*  
(b) Calculate the number of matchsticks needed for the 30th term. *(2 marks)*

**4.5** A dot pattern forms growing L-shapes containing $5, 9, 13, 17$ dots for Terms $1, 2, 3, 4$ respectively.  
(a) Deduce the $n$th-term rule Tₙ. *(2 marks)*  
(b) Determine which term number contains exactly $85$ dots. *(2 marks)*

---

### Exercise 5 — Paper 2: Verbal Rules, Algebraic Translations and Sequences *(5 Questions)*

**5.1** Write each verbal pattern rule as an algebraic mapping $x \to ax + b$:  
(a) "Five more than three times $x$." *(1 mark)*  
(b) "Four less than twice $x$." *(1 mark)*  
(c) "Twelve minus three times $x$." *(1 mark)*

**5.2** Express each mapping rule in clear everyday English words:  
(a) $n \to 5n - 1$ *(1 mark)*  
(b) $x \to 7x + 2$ *(1 mark)*  
(c) $x \to \frac{1}{2}x + 4$ *(1 mark)*

**5.3** *(Authentic Bank `Q_a86de0750113` audited)* Consider the sequence 7, 11, 13, 17, ……, …….  
(a) Write down the next two terms of the sequence. *(2 marks)*  
(b) Explain clearly why your answer is correct (giving either the prime-number reason or the alternating-difference reason). *(1 mark)*

**5.4** For each linear sequence below, write the next three terms and deduce the formula for the $n$th term Tₙ:  
(a) $6, 11, 16, 21, \dots$ *(3 marks)*  
(b) $20, 17, 14, 11, \dots$ *(3 marks)*

**5.5** `[Review]` *(Authentic BECE 2022 `Q_44a22eb97245` & Grade 7 Fractions)*  
(a) If $\frac{n}{100} = 10.5$, find the value of $n$. *(2 marks)*  
(b) Evaluate $\frac{3}{4} + \frac{5}{8} + \frac{1}{2}$, leaving your final answer as a mixed number. *(2 marks)*

---

### Exercise 6 — Paper 2: Deducing Mapping Rules and Finding Missing Values *(5 Questions)*

**6.1** Use the Constant Difference Method to find the linear mapping rule $x \to ax + b$ for each table:  
(a) $x: 1, 2, 3, 4 \quad \text{mapping to} \quad y: 2, 7, 12, 17$. *(3 marks)*  
(b) $x: 0, 1, 2, 3 \quad \text{mapping to} \quad y: 9, 6, 3, 0$. *(3 marks)*

**6.2** *(Authentic BECE 2004 `Q_35e9349a9b58`, BECE 2002 `Q_50d7310a70b6`, Bank `Q_a15fb5415e15`)* Calculate each image clearly:  
(a) The image of $2$ under $x \to 2x + 5$. *(2 marks)*  
(b) The image of $3$ under $x \to x² - 1$. *(2 marks)*  
(c) The image of $2$ under $x \to 2x² - 1$. *(2 marks)*

**6.3** A mapping is defined by $x \to 3x + 4$.  
(a) Find the image of $-5$. *(2 marks)*  
(b) Find the domain value $x$ whose image is $40$. *(2 marks)*  
(c) Find the domain value $x$ whose image is $-8$. *(2 marks)*

**6.4** Copy and complete the table below for the mapping $x \to 4x - 5$ by finding $p, q, r$ and $s$. *(4 marks)*

| Domain ($x$) | $-2$ | $0$ | $q$ | $5$ | $s$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Codomain ($y$) | $p$ | $-5$ | $11$ | $r$ | $35$ |

**6.5** `[Review]` *(Authentic BECE 2018 `Q_5fd14b1c3496`, Ratio)* The number of girls in a mixed school is $420$. If the ratio of boys to girls in the school is $3 : 2$, calculate:  
(a) the number of boys; *(2 marks)*  
(b) the total number of students in the school. *(1 mark)*

---

### Exercise 7 — Paper 2: Tables of Values and Cartesian Coordinate Plotting *(5 Questions)*

**7.1** *(Authentic BECE 2002 `Q_37fb3367bfb2` / `Q_3ff3043737b4` style)*  
(a) Copy and complete the table of values for the relation $y = 2x + 1$ for $x$ from $-3$ to $3$. *(3 marks)*

| $x$ | $-3$ | $-2$ | $-1$ | $0$ | $1$ | $2$ | $3$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $y = 2x + 1$ | $-5$ | …… | $-1$ | …… | $3$ | …… | $7$ |

(b) List all seven ordered pairs $(x, y)$ obtained from the table. *(2 marks)*  
(c) Calculate the exact value of $x$ when $y = 15$. *(2 marks)*

**7.2** (a) Copy and complete the table of values for the relation $y = 3x - 2$ for x = −2, −1, 0, 1, 2, 3. *(3 marks)*  
(b) Name the quadrant of the Cartesian plane in which $(-2, -8)$ lies and the quadrant in which $(3, 7)$ lies. *(2 marks)*

**7.3** (a) Construct a table of values for the decreasing linear relation $y = 5 - x$ for x = −1, 0, 1, 2, 3, 4, 5. *(3 marks)*  
(b) Describe how $y$ changes whenever $x$ increases by $1$, and state the coordinates where the graph crosses the $y$-axis and the $x$-axis. *(3 marks)*

**7.4** A straight line passes through the plotted ordered pairs $(1, 5)$, $(2, 8)$, $(3, 11)$ and $(4, 14)$.  
(a) Deduce the algebraic equation linking $y$ and $x$. *(2 marks)*  
(b) Calculate the value of $y$ when $x = 0$ and when $x = -3$. *(2 marks)*  
(c) Show by substitution whether the point $(10, 32)$ lies on this line. *(2 marks)*

**7.5** `[Review]` *(Authentic BECE 2022 `Q_ac16d5605a1c`, Ratio)* The ratio of farmers to children in a village is $13 : 11$. If there were $312$ farmers in the village, how many children were there? *(3 marks)*

---

### Exercise 8 — Paper 2: Real-World Ghanaian Applications and Spiral Review *(5 Questions)*

**8.1** **Cape Coast Taxi Fare Relation:** A taxi charges a fixed boarding fee of GH₵ $12.00$ plus GH₵ $4.50$ for every kilometre travelled.  
(a) Write a relation giving the total cost $C$ (in GH₵) for a journey of $d$ kilometres. *(2 marks)*  
(b) Copy and complete a table of values for $d = 0, 2, 4, 6, 8\text{ km}$. *(3 marks)*  
(c) How many kilometres did a passenger travel if the total fare was GH₵ $57.00$? *(2 marks)*

**8.2** **School Assembly Hall Seating:** An assembly hall arranges $14$ chairs in Row $1$, $18$ chairs in Row $2$, $22$ chairs in Row $3$, adding $4$ more chairs to each subsequent row.  
(a) Write the formula for the number of chairs Tₙ in Row $n$. *(2 marks)*  
(b) Calculate the number of chairs in Row $20$. *(2 marks)*  
(c) Which row contains exactly $70$ chairs? *(2 marks)*

**8.3** **Weekly Savings Pattern:** Kofi starts his savings box with GH₵ $25.00$ and deposits GH₵ $15.00$ every Friday.  
(a) Write an algebraic rule for his total savings $S$ (in GH₵) after $w$ weeks. *(2 marks)*  
(b) How much will Kofi have saved after $12$ weeks? *(2 marks)*  
(c) After how many weeks will his total savings reach GH₵ $250.00$? *(2 marks)*

**8.4** `[Review]` *(Authentic BECE 2015 `Q_7550bcec4627`, Indirect Proportion)* If $5$ boys took $14$ days to cultivate a piece of land, how long will it take $7$ boys working at the same rate to cultivate the land? *(3 marks)*

**8.5** `[Review]` *(Authentic BECE 1997 `Q_a10ecfbaf260`, Number Operations)* A farmer has $1,853$ pineapple suckers and plants $17$ pineapples in each row.  
(a) How many full rows can he plant? *(2 marks)*  
(b) If he later plants $8$ additional full rows of $17$ pineapples each, how many pineapple suckers does he have in total? *(2 marks)*

---

<!-- pagebreak -->

## 9. Complete SymPy-Verified Solutions and Marking Scheme

### Solutions — Exercise 1 *(Paper 1)*
- **1.1 — D.** Constant difference $+4$: $12 + 4 = 16$, $16 + 4 = 20$, $20 + 4 = 24$, and $24 + 4 = 28$.
- **1.2 — D.** Constant difference $+4$ (since $-5 - (-9) = 4$ and $7 - 3 = 4$), so $m = -5 + 4 = -1$.
- **1.3 — D.** Differences grow by $+1$ each step ($+3, +4, +5, +6, +7, +8$): $20 + 7 = 27$ and $27 + 8 = 35$.
- **1.4 — D.** Each term is multiplied by $2$: $24 \times 2 = 48$.
- **1.5 — B.** Rule Tₙ = n² + 1 (or odd differences $+3, +5, +7, +9, +11$): $17 + 9 = 26$ and $26 + 11 = 37$.

### Solutions — Exercise 2 *(Paper 1)*
- **2.1 — C.** $Δy = 4$, $Δx = 1 \implies a = 4$; $b = 7 - 4(1) = 3$, giving $x \to 4x + 3$.
- **2.2 — C.** $Δy = 4$, $Δx = 1 \implies a = 4$; $b = 5 - 4(1) = 1$, giving $y = 4x + 1$.
- **2.3 — A.** $Δy = -2$, $Δx = 1 \implies a = -2$; $b = 4 - (-2)(1) = 6$, giving $y = -2x + 6$.
- **2.4 — C.** $Δy = 15$, $Δx = 1 \implies a = 15$; $b = 15 - 15(1) = 0$, giving $x \to 15x$.
- **2.5 — C.** Each output is the square of its input ($1², 2², 3², 4², 5²$), so the rule is $x \to x²$.

### Solutions — Exercise 3 *(Paper 1)*
- **3.1 — C.** Substitute $x = 3$: $3(3) + 7 = 9 + 7 = 16$.
- **3.2 — C.** Substitute $n = -2$: $2(-2) - 3 = -4 - 3 = -7$.
- **3.3 — A.** Substitute $x = -3$: $2(-3 + 3) = 2(0) = 0$.
- **3.4 — C.** Testing $(2, 6)$: $y = 5(2) - 4 = 10 - 4 = 6$ (exact match).
- **3.5 — D.** `[Review]` Water left $= 400 - 100 = 300\text{ L}$; percentage left $= \frac{300}{400} \times 100\% = 75\%$.

---

### Solutions — Exercise 4 *(Paper 2)*
- **4.1** *(6 marks)*
  - (a) T₅ = 3(5) + 1 = 16 matchsticks; T₆ = 3(6) + 1 = 19 matchsticks. *(1 mark each = 2 marks)*
  - (b) T₂₅ = 3(25) + 1 = 75 + 1 = 76 matchsticks. *(2 marks)*
  - (c) Solve $3n + 1 = 100$:
    $$3n = 99 ,\qquad n = \frac{99}{\vphantom{g}3} = 33$$
    Term $33$ uses $100$ matchsticks. *(2 marks)*
- **4.2** *(6 marks)*
  - (a) Multiplier $a = \frac{Δy}{Δx} = \frac{4}{1} = 4$ `(1 mark)`; substituting $(1, 7)$ into $y = 4x + b$ gives $7 = 4(1) + b \implies b = 3$ `(2 marks)`. *(3 marks)*
  - (b) (i) Image of $12$: $4(12) + 3 = 48 + 3 = 51$ `(1½ marks)`. (ii) Solve $4x + 3 = 63 \implies 4x = 60 \implies x = 15$ `(1½ marks)`. *(3 marks)*
- **4.3** *(5 marks)*
  - (a) For $(1.5, 4)$: $2(1.5) + 1 = 3 + 1 = 4$ (lies on line, `1½ marks`). For $(-2.5, -4)$: $2(-2.5) + 1 = -5 + 1 = -4$ (lies on line, `1½ marks`). *(3 marks)*
  - (b) (i) On the $y$-axis, $x = 0 \implies y = 2(0) + 1 = 1$, so **$(0, 1)$** `(1 mark)`. (ii) On the $x$-axis, $y = 0 \implies 2x + 1 = 0 \implies x = -0.5$, so **$(-0.5, 0)$** `(1 mark)`. *(2 marks)*
- **4.4** *(5 marks)*
  - (a) Constant difference $+2$; $b = 3 - 2(1) = 1$. Verbal rule: *"One more than twice the term number $n$."* Formula: **Tₙ = 2n + 1**. *(3 marks — verbal 1, difference/constant 1, formula 1)*
  - (b) T₃₀ = 2(30) + 1 = 60 + 1 = 61 matchsticks. *(2 marks)*
- **4.5** *(4 marks)*
  - (a) Constant difference $+4$; $b = 5 - 4(1) = 1 \implies$ **Tₙ = 4n + 1**. *(2 marks)*
  - (b) Solve $4n + 1 = 85 \implies 4n = 84 \implies n = 21$ (Term $21$). *(2 marks)*

---

### Solutions — Exercise 5 *(Paper 2)*
- **5.1** *(3 marks — 1 mark each)*
  - (a) $x \to 3x + 5$
  - (b) $x \to 2x - 4$
  - (c) $x \to 12 - 3x$ *(or $x \to -3x + 12$)*
- **5.2** *(3 marks — 1 mark each)*
  - (a) "One less than five times $n$."
  - (b) "Two more than seven times $x$."
  - (c) "Four more than half of $x$."
- **5.3** *(3 marks)*
  - (a) Next two terms: **$19, 23$**. *(2 marks; note this corrects the scraped bank key error `21, 23`.)*
  - (b) Both valid patterns agree: consecutive prime numbers after $17$ are $19$ and $23$, and alternating differences $+4, +2, +4, +2, +4$ also give $17 + 2 = 19$ and $19 + 4 = 23$. *(1 mark)*
- **5.4** *(6 marks — 3 marks each)*
  - (a) Constant difference $+5$: next three terms are **$26, 31, 36$** `(1½ marks)`. $b = 6 - 5(1) = 1 \implies$ **Tₙ = 5n + 1** `(1½ marks)`.
  - (b) Constant difference $-3$: next three terms are **$8, 5, 2$** `(1½ marks)`. $b = 20 - (-3)(1) = 23 \implies$ **Tₙ = 23 − 3n** `(1½ marks)`.
- **5.5** *(4 marks)* `[Review]`
  - (a) $\frac{n}{100} = 10.5 \implies n = 10.5 \times 100 = 1050$. *(2 marks)*
  - (b) Use common denominator $8$:
    $$\frac{3}{\vphantom{g}4} + \frac{5}{8} + \frac{1}{2} = \frac{6}{8} + \frac{5}{8} + \frac{4}{8} = \frac{15}{8} = 1\frac{7}{8}$$
    *(2 marks — LCD 1, final mixed number $1\frac{7}{8}$ 1)*

---

### Solutions — Exercise 6 *(Paper 2)*
- **6.1** *(6 marks — 3 marks each)*
  - (a) $Δy = 5$, $Δx = 1 \implies a = 5$; $b = 2 - 5(1) = -3 \implies$ **$x \to 5x - 3$**. *(Check $x=4$: $20-3=17$.)*
  - (b) $Δy = -3$, $Δx = 1 \implies a = -3$; when $x = 0$, $y = 9 \implies b = 9 \implies$ **$x \to 9 - 3x$** *(or $x \to -3x + 9$)*.
- **6.2** *(6 marks — 2 marks each)*
  - (a) $2(2) + 5 = 4 + 5 = 9$.
  - (b) $3² - 1 = 9 - 1 = 8$.
  - (c) $2(2)² - 1 = 2(4) - 1 = 8 - 1 = 7$.
- **6.3** *(6 marks — 2 marks each)*
  - (a) Image of $-5$: $3(-5) + 4 = -15 + 4 = -11$.
  - (b) $3x + 4 = 40 \implies 3x = 36 \implies x = 12$.
  - (c) $3x + 4 = -8 \implies 3x = -12 \implies x = -4$.
- **6.4** *(4 marks — 1 mark each)*
  - $p = 4(-2) - 5 = -8 - 5 = -13$
  - $4q - 5 = 11 \implies 4q = 16 \implies q = 4$
  - $r = 4(5) - 5 = 20 - 5 = 15$
  - $4s - 5 = 35 \implies 4s = 40 \implies s = 10$
- **6.5** *(3 marks)* `[Review]`
  - (a) $2\text{ parts} = 420 \implies 1\text{ part} = 210$; boys $= 3 \times 210 = 630$. *(2 marks)*
  - (b) Total students $= 630 + 420 = 1,050$. *(1 mark)*

---

### Solutions — Exercise 7 *(Paper 2)*
- **7.1** *(7 marks)*
  - (a) Missing values: when $x = -2$, $y = -3$; when $x = 0$, $y = 1$; when $x = 2$, $y = 5$. *(1 mark each = 3 marks)*
  - (b) Ordered pairs: $(-3, -5), (-2, -3), (-1, -1), (0, 1), (1, 3), (2, 5), (3, 7)$. *(2 marks)*
  - (c) $2x + 1 = 15 \implies 2x = 14 \implies x = 7$. *(2 marks)*
- **7.2** *(5 marks)*
  - (a) Table for $y = 3x - 2$: $(-2, -8), (-1, -5), (0, -2), (1, 1), (2, 4), (3, 7)$. *(½ mark each = 3 marks)*
  - (b) $(-2, -8)$ has both coordinates negative → **Third Quadrant (Quadrant III)** `(1 mark)`; $(3, 7)$ has both coordinates positive → **First Quadrant (Quadrant I)** `(1 mark)`. *(2 marks)*
- **7.3** *(6 marks)*
  - (a) Table for $y = 5 - x$: $(-1, 6), (0, 5), (1, 4), (2, 3), (3, 2), (4, 1), (5, 0)$. *(3 marks)*
  - (b) Whenever $x$ increases by $1$, $y$ **decreases by $1$** `(1 mark)`. Crosses $y$-axis at **$(0, 5)$** `(1 mark)` and $x$-axis at **$(5, 0)$** `(1 mark)`. *(3 marks)*
- **7.4** *(6 marks)*
  - (a) $Δy = 3$, $Δx = 1 \implies a = 3$; $b = 5 - 3(1) = 2 \implies$ **$y = 3x + 2$**. *(2 marks)*
  - (b) When $x = 0$: $y = 2$ `(1 mark)`; when $x = -3$: $y = 3(-3) + 2 = -9 + 2 = -7$ `(1 mark)`. *(2 marks)*
  - (c) Substitute $x = 10$: $y = 3(10) + 2 = 32$, which matches the given $y$-coordinate, so **yes, $(10, 32)$ lies on the line**. *(2 marks)*
- **7.5** *(3 marks)* `[Review]`
  $$13\text{ parts} = 312 ,\qquad 1\text{ part} = \frac{312}{\vphantom{g}13} = 24 \implies \text{children} = 11 \times 24 = 264$$
  *(3 marks — finding 1 part = 24 earns 2 marks, multiplying by 11 = 264 earns 1 mark)*

---

### Solutions — Exercise 8 *(Paper 2)*
- **8.1** *(7 marks)*
  - (a) **$C = 4.5d + 12$** (in GH₵). *(2 marks)*
  - (b) Table of values (`3 marks`):
    - $d = 0 \to \text{GH₵ }12.00$
    - $d = 2 \to 4.5(2) + 12 = \text{GH₵ }21.00$
    - $d = 4 \to 4.5(4) + 12 = \text{GH₵ }30.00$
    - $d = 6 \to 4.5(6) + 12 = \text{GH₵ }39.00$
    - $d = 8 \to 4.5(8) + 12 = \text{GH₵ }48.00$
  - (c) Solve $4.5d + 12 = 57$:
    $$4.5d = 57 - 12 = 45 ,\qquad d = \frac{45}{\vphantom{g}4.5} = 10\text{ km}$$
    *(2 marks)*
- **8.2** *(6 marks)*
  - (a) Constant difference $+4$; $b = 14 - 4(1) = 10 \implies$ **Tₙ = 4n + 10**. *(2 marks)*
  - (b) Row $20$: T₂₀ = 4(20) + 10 = 80 + 10 = 90 chairs. *(2 marks)*
  - (c) Solve $4n + 10 = 70 \implies 4n = 60 \implies n = 15$ (Row $15$). *(2 marks)*
- **8.3** *(6 marks)*
  - (a) **$S = 15w + 25$** (in GH₵). *(2 marks)*
  - (b) After $12$ weeks: $S = 15(12) + 25 = 180 + 25 = \text{GH₵ }205.00$. *(2 marks)*
  - (c) Solve $15w + 25 = 250 \implies 15w = 225 \implies w = \frac{225}{15} = 15\text{ weeks}$. *(2 marks)*
- **8.4** *(3 marks)* `[Review]`
  More boys take fewer days (indirect proportion): total work $= 5 \times 14 = 70\text{ boy-days}$.
  $$\text{Time for } 7\text{ boys} = \frac{70}{\vphantom{g}7} = 10\text{ days}$$
  *(3 marks)*
- **8.5** *(4 marks)* `[Review]`
  - (a) Number of rows $= 1,853 \div 17 = 109\text{ rows}$. *(2 marks)*
  - (b) Total rows $= 109 + 8 = 117$; total suckers $= 117 \times 17 = 1,989$ *(or $1,853 + 8 \times 17 = 1,853 + 136 = 1,989$)* suckers. *(2 marks)*
