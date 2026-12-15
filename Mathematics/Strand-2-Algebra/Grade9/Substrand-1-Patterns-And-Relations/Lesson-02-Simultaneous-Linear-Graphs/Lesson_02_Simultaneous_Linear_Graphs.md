# Strand 2: Algebra
## Sub-strand 1: Patterns and Relations
### Lesson 2: Simultaneous Linear Relations & Graphical Solution by Intersection *(Grade 9 Lesson 11)*

---

## 1. Curriculum Standard and Overview

- **Strand**: 2 — Algebra
- **Sub-strand**: 1 — Patterns and Relations
- **Content Standard**: `B9.2.1.1` — Demonstrate the ability to construct tables of values for pairs of linear relations, graph the relations in a number plane and determine the intersection of the lines to solve simultaneous linear equations.
- **Indicators**:
  - **B9.2.1.1.2** — Use graphs of two linear relations to determine subsequent missing elements in ordered pairs of the relation.
  - **B9.2.1.1.3** — Use graphs to solve equations involving two linear relations.
- **Scope of this lesson**:
  1. Words to know first: linear relation, ordered pair, table of values, Cartesian plane, scale (`2 cm to 1 unit` / `2 cm to 2 units`), interpolation, extrapolation, simultaneous linear equations, point of intersection, unique solution, parallel lines (no solution), coincident lines (infinitely many solutions), standard form (`ax + by = c`), gradient–intercept form (`y = mx + c`), and break-even point.
  2. Rewriting standard-form equations (`ax + by = c`) into `y = mx + c`, building complete tables of values with the 3-point check, plotting accurately on BECE graph scales, and using drawn graphs of two linear relations to read off missing `x` or `y` elements in ordered pairs (`B9.2.1.1.2`).
  3. Solving simultaneous linear equations graphically by reading the exact point of intersection `(x, y)` of two straight lines, verifying every graphical solution algebraically by substitution and elimination, and diagnosing all three geometric outcomes (`m₁ ≠ m₂` unique solution; `m₁ = m₂, c₁ ≠ c₂` parallel / no solution; `m₁ = m₂, c₁ = c₂` coincident / infinitely many solutions) (`B9.2.1.1.3`).
  4. Solving real-life Ghanaian break-even, cost-versus-revenue, two-tariff comparison, and distance–time intersection problems in `GH₵` and kilometres.
- **Authentic BECE and Mock Bank links integrated (honest coverage note)**:
  - The BECE question bank currently holds **1 clean high-confidence direct `B9.2.1.1.2` item** (`Q_0913f4c16df3`, confidence `0.99`) and **0 direct `B9.2.1.1.3` items** (1 low-confidence marking-scheme fragment `Q_28152a6b2ae1` at confidence `0.45` was intentionally excluded).
  - **Direct & Prerequisite Linear-Graph Items Integrated**: `Q_0913f4c16df3` (`B9.2.1.1.2`), `Q_0bccef7fee59` (`B9.2.1.1.1`), `Q_8dddc16655c0` (`B9.2.1.1.1`, 2026 Mock), `Q_f03c6c635cff` (`B8.2.1.1.2`, BECE 2006), `Q_b861c3b17cae` (`B8.2.1.1.2`), `Q_f39a960d7e65` (`B8.2.1.1.1`, BECE 1997), `Q_39a8ec868a05` (`B8.2.1.1.1`), `Q_c10fc111feb9` (`B8.2.1.1.1`), `Q_d20be44baeb7` (`B8.2.1.1.1`), `Q_d062aca7df8c` (`B9.1.4.1.4`, 2026 Mock), and `Q_b5f47e1fb3ae` (`B8.3.1.2.3`, BECE 1999 — parallel lines on a graph sheet).
  - **Spiral Review (`[Review]`) Items Integrated**: `Q_c1057742cd23` (`B9.1.2.1.1`, 2026 Mock), `Q_a9dd53a6cb1e` (`B9.1.4.1.1`, 2026 Mock), `Q_30963e53cf02` (`B9.1.3.1.2`, 2026 Mock), `Q_34549ffb9382` (`B9.1.4.1.2`, 2026 Mock), `Q_b84d271fc544` & `Q_5263f53e4504` (`B9.2.2.1.3`), `Q_2dc18cfca6c0` (`B9.2.3.1.1`, 2026 Mock), and `Q_70f8933e0ee7` (`B9.2.3.1.1`, 2026 Mock).
  - Freshly crafted BECE-style simultaneous-graph and Ghanaian break-even questions top up the remaining quota.
- **Exercise quota**: **8 exercise sections × 5 questions = 40 questions** (Paper 1 Objective Sections 1–3 and Paper 2 Structured Theory Sections 4–8 with `[marks]`), including **17.5% spiral review (`7/40` questions tagged `[Review]`)** from Grade 9 Strand 1 and `B9.2.2` / `B9.2.3`, plus complete step-by-step worked solutions verified with SymPy.

---

## 2. Preamble — Where Two Straight Lines Meet

In Lesson 1 of this sub-strand, you learned how a single straight line such as `y = 2x − 1` displays every `(x, y)` pair that obeys that one rule. Now imagine you are a JHS 3 prefect in Kumasi organising revision booklets for your class, and two printing shops offer different pricing plans:

- **Plan A (Pay-as-you-go):** No joining fee, `GH₵ 10` for every booklet (`y = 10x`).
- **Plan B (School Club Card):** A `GH₵ 20` setup fee, then only `GH₵ 6` for every booklet (`y = 6x + 20`).

For a small order (`2` booklets), Plan A costs `GH₵ 20` while Plan B costs `GH₵ 32` — so Plan A wins. For a big order (`8` booklets), Plan A jumps to `GH₵ 80` while Plan B is only `GH₵ 68` — so Plan B wins. **Where do the two plans cost the exact same amount?** If you draw **both** straight lines on the **same** Cartesian axes, the single spot where the two lines cross — `(5, 50)` — gives you the exact answer immediately: at **`5` booklets**, **both** plans cost **`GH₵ 50`**!

That crossing point is the heart of **simultaneous linear equations**. Every point on Line 1 obeys Equation 1, and every point on Line 2 obeys Equation 2. Therefore, the **point of intersection** where both lines meet is the special ordered pair `(x, y)` that obeys **both equations at the very same time**.

### Words to know first

| Term | Plain-English meaning | Quick example |
| :--- | :--- | :--- |
| **Linear relation** | A rule linking `x` and `y` whose highest power of each letter is `1`, so its graph is always a **straight line**. | `y = 2x − 1` or `x + y = 5` |
| **Ordered pair** | Two numbers written inside brackets in strict `(x, y)` order: **horizontal first**, **vertical second**. | `(2, 3)` means `x = 2`, `y = 3` (not `(3, 2)`!) |
| **Table of values** | An organised grid listing chosen `x`-inputs and their calculated `y`-outputs before plotting points. | `x = 0, 1, 2` gives `y = −1, 1, 3` |
| **Cartesian plane** | The flat grid formed by the horizontal `x`-axis (`Ox`) and vertical `y`-axis (`Oy`) meeting at the origin `O(0, 0)`. | Standard BECE centimetre graph sheet |
| **Scale** | The rule telling you how many number units fit into `2 cm` (one big BECE square of `10` small `2 mm` squares). | `2 cm to 1 unit` means `1` small square `= 0.1` unit |
| **Interpolation** | Reading a missing `x` or `y` value from the graph **between** points you already plotted. | Reading `y = 8.2` at `x = 1.6` between `x = 1` and `x = 2` |
| **Extrapolation** | Extending a drawn straight line with a ruler to read a missing value **beyond** your plotted table points. | Extending a line from `x = 4` to read `y` at `x = 5` |
| **Simultaneous linear equations** | A pair of two linear equations in `x` and `y` that must be satisfied **at the same time** (simultaneously). | `y = 2x − 1` and `x + y = 5` |
| **Point of intersection** | The exact point `P(x, y)` where two graphed straight lines cross each other; its coordinates are the graphical solution. | `y = 2x − 1` and `x + y = 5` meet at `P(2, 3)` |
| **Gradient–intercept form** | A straight-line equation written with `y` alone on the left: `y = mx + c`, where `m` is gradient and `c` is `y`-intercept. | `y = −3x + 4` has `m = −3` and `c = 4` |
| **Standard form** | A straight-line equation written with `x` and `y` on the same side: `ax + by = c`. | `2x + y = 7` (rearrange to `y = −2x + 7`) |
| **Unique solution** | Exactly **one** crossing point `(x, y)` — happens whenever the two lines have **different gradients** (`m₁ ≠ m₂`). | `y = x + 1` and `y = −x + 3` cross at `(1, 2)` |
| **Parallel lines (no solution)** | Two distinct lines with the **same gradient** (`m₁ = m₂`) but **different `y`-intercepts** (`c₁ ≠ c₂`); they never meet. | `y = x + 2` and `y = x − 1` (`0` solutions) |
| **Coincident lines** | Two equations that simplify to the **exact same line** (`m₁ = m₂` and `c₁ = c₂`); every point on the line is a solution. | `y = x + 1` and `2y − 2x = 2` (infinitely many) |
| **Break-even point** | In business or tariff graphs, the intersection where **Total Cost = Total Revenue** (zero profit, zero loss) or where two plans cost the exact same amount. | At `5` booklets, Plan A `=` Plan B `= GH₵ 50` |

---

## 3. Tables of Values, BECE Graph Scales & Reading Missing Ordered Pairs (`B9.2.1.1.2`)

Before two lines can cross cleanly on your graph sheet, each line must be plotted with ruler-sharp accuracy. In BECE Paper 2, you earn marks separately for **(i)** completing the table of values, **(ii)** labelling axes to the exact scale, **(iii)** plotting points and drawing neat straight lines, and **(iv)** reading off missing values accurately.

### 3.1 Rewriting Standard Form (`ax + by = c`) into `y = mx + c`

Many BECE questions hand you an equation in **standard form**, such as `4y + 12x = 16` or `3x + 2y = 12`, rather than `y = mx + c`. Trying to guess pairs in your head leads to sign errors. Always **make `y` the subject first** (using the change-of-subject moves from Sub-strand 2!):

1. Move the `x`-term (and any constant on the left) across the equals sign by applying the inverse operation.
2. Divide **every single term** on the right-hand side by the coefficient of `y`.

For `4y + 12x = 16`:

$$4y = -12x + 16 \implies y = \frac{-12x}{4} + \frac{16}{4} \implies y = -3x + 4\rule[-2.2em]{0pt}{0pt}$$

Instantly you know **three** things without even picking up a pencil: the gradient is `m = −3` (steep downhill), the `y`-intercept is `(0, 4)`, and plugging any `x` into `−3x + 4` gives `y` in two seconds!

### 3.2 Building Complete Tables of Values — The 3-Point Safety Rule

Any two distinct points fix a straight line — **so why should you always calculate at least 3 to 5 points?** Because if you only plot two points and make one arithmetic slip, your ruler will still join them into a straight line and you will never notice the mistake! With **three or more points**, an arithmetic mistake immediately sticks out **off the straight line** like a sore thumb, forcing you to re-check before drawing.

- **Tip for fractional coefficients:** If an equation is `y = ½x + 3` or `y = −(3/2)x + 6`, choose **even** `x`-values (`−2, 0, 2, 4`) so every `y`-value is a clean whole number that lands right on a major grid intersection!
- **Constant-step check:** When `x` increases by `+1` each column, `y` must change by the **exact same gradient `m`** every single step! If `y = 2x + 5` jumps by `+2` each time (`−1, 1, 3, 5, 7, 9, 11, 13`), you know immediately your table has zero mistakes.

### 3.3 Mastering BECE Graph Scales

Standard WAEC / BECE graph paper divides every **`2 cm` major square** into **`10` tiny `2 mm` subdivisions** along both the horizontal and vertical directions. Knowing the value of **one small square** prevents 90% of reading errors:

$$\text{Value of } 1 \text{ small square} = \frac{\text{Units represented by } 2\text{ cm}}{10}\rule[-2.2em]{0pt}{0pt}$$

| BECE Axis Scale | Value of `1` small (`2 mm`) square | How many small squares make `1` unit? | Example reading |
| :--- | :---: | :---: | :--- |
| **`2 cm to 1 unit`** | `1 ÷ 10 = 0.1` unit | `10` small squares | `x = 1.6` is `6` small squares past `1` |
| **`2 cm to 2 units`** | `2 ÷ 10 = 0.2` unit | `5` small squares | `y = 8.2` is `1` small square past `8` |
| **`2 cm to 5 units`** | `5 ÷ 10 = 0.5` unit | `2` small squares | `y = 12.5` is `5` small squares past `10` |
| **`2 cm to 10 units`** | `10 ÷ 10 = 1` unit | `1` small square | `y = 36` is `6` small squares past `30` |
| **`2 cm to 20 units`** | `20 ÷ 10 = 2` units | `0.5` small square | `y = 70` is `5` small squares past `60` |

> **Mixed-Scale Check:** BECE questions often use **different scales** on the two axes (for example, `2 cm to 1 unit` on the `x`-axis and `2 cm to 2 units` on the `y`-axis, or `2 cm to 1 booklet` on the `x`-axis and `2 cm to GH₵ 10` on the `y`-axis). Always check the scale of **each** axis separately before plotting or reading off coordinates!

### 3.4 Reading Missing Elements in Ordered Pairs (Interpolation & Extrapolation)

Indicator **`B9.2.1.1.2`** requires you to draw **two linear relations** on the same axes and use those graphs to fill in missing `x` or `y` values in ordered pairs `(x, ?)` or `(?, y)`:

1. **To find a missing `y` for a given `x` — ordered pair `(x₀, ?)`:**
   - Locate `x₀` on the horizontal `x`-axis.
   - Use a ruler to trace **straight up or straight down** (parallel to the `y`-axis) until you hit the target line (or hit **both** lines if the question asks for both `y`-values at `x₀`, as in authentic BECE question `Q_0913f4c16df3`!).
   - From that hit point, turn `90°` and trace **horizontally** across to the `y`-axis to read off `y`.
2. **To find a missing `x` for a given `y` — ordered pair `(?, y₀)`:**
   - Locate `y₀` on the vertical `y`-axis.
   - Trace **horizontally** (left or right) until you hit the line, then turn `90°` and trace **vertically** down/up to the `x`-axis to read off `x`.
3. **Interpolation vs Extrapolation:**
   - Reading **inside** the span of your plotted points is **interpolation** (very accurate).
   - Extending your straight line cleanly with a ruler **past** the plotted points to read a further pair is **extrapolation** (works reliably for exact straight lines because the gradient never bends!).
4. **BECE Tolerance & Quiet Sanity Check:** WAEC marking schemes normally allow `± 0.1` unit tolerance on graph readings, **provided** your dashed guide-lines are visible on the graph sheet. Silently substitute your read-off value into the equation as a 5-second mental check so you never misread a negative sign or grid square!

---

## 4. Solving Simultaneous Linear Equations Graphically (`B9.2.1.1.3`)

### 4.1 What Does the Point of Intersection Mean?

Consider the pair of simultaneous equations shown in **Figure 1**:

$$\text{Line 1: } y = 2x - 1 \qquad \text{and} \qquad \text{Line 2: } x + y = 5 \; (y = -x + 5)$$

Look closely at the plotted tables for both lines:

| `x` | `−1` | `0` | `1` | **`2`** | `3` | `4` | `5` |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `y = 2x − 1` | `−3` | `−1` | `1` | **`3`** | `5` | `7` | `9` |
| `y = −x + 5` | `6` | `5` | `4` | **`3`** | `2` | `1` | `0` |

Notice what happens at **`x = 2`**: **both** equations output **`y = 3`**! On the Cartesian plane in **Figure 1**, the blue line (`y = 2x − 1`) and the red line (`x + y = 5`) cross at the single green point **`P(2, 3)`**. Dropping dashed perpendiculars to both axes reads **`x = 2`** on the `x`-axis and **`y = 3`** on the `y`-axis.

![Figure 1: Graphical solution of simultaneous linear equations y = 2x - 1 and x + y = 5 intersecting at P(2, 3)](diagrams/figure_01_simultaneous_intersection_graph.png)

*Figure 1: Plotting `y = 2x − 1` (blue) and `x + y = 5` (red) on the same Cartesian plane. Their exact crossing point `P(2, 3)` is highlighted with green dashed drop-lines showing `x = 2` and `y = 3`.*

### 4.2 The 5-Step BECE Graphical Method

Whenever a BECE question says *"Use a graph sheet to solve the simultaneous equations..."*, follow this exact 5-step drill:

1. **Rearrange** each equation into `y = mx + c` (if not already in that form).
2. **Build** a neat table of values for **each** equation across the requested `x`-range (minimum 3–5 points per line, checked by constant step `m`).
3. **Prepare** perpendicular axes `Ox` and `Oy` using the **exact given scale**, mark the origin `O`, number every `2 cm` tick evenly, and label both axes (`x` and `y`).
4. **Plot** every point with a tiny crisp dot or `×`, join each set with a sharp HB pencil and a **single long ruler stroke** spanning the whole grid, and **write each equation neatly beside its line**.
5. **Locate and read the intersection `P(x, y)`**: draw dashed perpendicular drop-lines to both axes, write the final answer clearly as `x = ..., y = ...` (or `(x, y)`), and verify algebraically!

### 4.3 Algebraic Verification Cross-Check (Substitution & Elimination)

Even when a question is strictly graphical, a **15-second algebraic check** guarantees you never lose marks to a shaky pencil line:

- **Method A — Quick Substitution Check:** Plug your read-off `(x, y)` into **both** original equations. For `(2, 3)` in Figure 1:
  - Equation 1: `y = 2(2) − 1 = 4 − 1 = 3` (verified).
  - Equation 2: `x + y = 2 + 3 = 5` (verified).
- **Method B — Equating `y = y` (when both are in `y = mx + c` form):**
  $$2x - 1 = -x + 5 \implies 3x = 6 \implies x = 2 \implies y = 2(2) - 1 = 3$$
- **Method C — Elimination Check (when both are in `ax + by = c` form):** Add or subtract multiples of the two equations to cancel one variable. For `2x − y = 1` and `x + y = 5`, adding the two equations directly cancels `−y` and `+y`:
  $$(2x - y) + (x + y) = 1 + 5 \implies 3x = 6 \implies x = 2 \implies y = 5 - 2 = 3$$

### 4.4 The Three Geometric Outcomes of a Simultaneous Linear System

Do two straight lines **always** cross at one point? **No!** On a flat plane, two straight lines can relate to each other in exactly **three** ways, illustrated side-by-side in **Figure 2**.

![Figure 2: Three geometric outcomes of a simultaneous linear system — unique solution, no solution (parallel), and infinitely many solutions (coincident)](diagrams/figure_02_three_solution_cases.png)

*Figure 2: Comparing the three geometric outcomes of two straight lines `y = m₁x + c₁` and `y = m₂x + c₂`: (a) intersecting lines (`m₁ ≠ m₂`, 1 unique solution), (b) parallel lines (`m₁ = m₂, c₁ ≠ c₂`, 0 solutions), and (c) coincident lines (`m₁ = m₂, c₁ = c₂`, infinitely many solutions).*

| Outcome | Gradient & Intercept Test | Visual Appearance | Algebraic Clue (when solving) | Number of Solutions |
| :--- | :---: | :--- | :--- | :---: |
| **(a) Unique Solution** *(consistent, independent)* | `m₁ ≠ m₂` | Two lines cross at **one** sharp point `P(x, y)`. | Gives one exact answer, e.g. `x = 1, y = 2`. | **Exactly `1`** |
| **(b) No Solution** *(inconsistent)* | `m₁ = m₂` **and** `c₁ ≠ c₂` | Two **parallel** lines separated by a constant gap — they never meet. | Variables cancel to a **false** statement like `0 = 3`. | **`0` (none)** |
| **(c) Infinitely Many Solutions** *(consistent, dependent)* | `m₁ = m₂` **and** `c₁ = c₂` | **Coincident** lines — one line lies completely on top of the other! | Variables cancel to a **true** identity like `0 = 0`. | **Infinitely many** |

> **Exam Shortcut:** To diagnose ANY system before touching a graph sheet, rewrite both lines into `y = mx + c` and compare `m₁` vs `m₂` first. Different gradients? Guaranteed **one** intersection! Same gradient? Check `c₁` vs `c₂` — different `c` means **parallel (no solution)**; identical `c` means **coincident (infinitely many solutions)**!

### 4.5 Real-Life Ghanaian Intersection Problems (Break-Even, Tariffs & Motion)

Simultaneous linear graphs shine brightest in everyday decision-making across Ghana:

1. **Two-Tariff / Plan Comparison (Figure 3):** Comparing two mobile data bundles, printing shops, water-tanker deliveries, or dispatch riders where one plan has a low/zero fixed fee with a higher per-unit rate, and the other has an upfront fixed fee with a cheaper per-unit rate. The intersection is the **break-even usage** where both plans cost the exact same amount in `GH₵`. Below that `x`-value, the lower line is cheaper; above that `x`-value, the lines swap places and the other plan becomes cheaper!
2. **Cost vs Revenue Break-Even (Small Business):** A vendor's total daily cost `C = vx + F` (variable cost `v` per item plus fixed overhead `F`) versus total sales revenue `R = px` (selling price `p` per item). At the intersection (`C = R`), **profit = `GH₵ 0`** (break-even). To the **left** of the intersection, `C > R` (**loss**); to the **right**, `R > C` (**profit = `R − C`**)!
3. **Distance–Time Meetings:** Two cyclists, trotros, or walkers moving at constant speeds along the same road. The intersection `(t, d)` gives the exact **time `t`** and **distance `d`** where the faster traveller overtakes or meets the other!

Look at **Figure 3**, which models our Kumasi booklet-printing comparison (`Plan A: y = 10x` vs `Plan B: y = 6x + 20`):

![Figure 3: Real-life Ghanaian booklet printing break-even graph comparing Plan A (y = 10x) and Plan B (y = 6x + 20) in GHS](diagrams/figure_03_ghana_breakeven_tariff_graph.png)

*Figure 3: Printing cost comparison in `GH₵` across `0` to `8` booklets. Plan A (`y = 10x`, blue) starts at `(0, 0)` with steeper gradient `10`; Plan B (`y = 6x + 20`, red) starts at the `GH₵ 20` fixed fee with gentler gradient `6`. They break even at `(5, 50)`: Plan A is cheaper for fewer than `5` booklets, and Plan B is cheaper for more than `5` booklets.*

### 4.6 Classic BECE Graph Traps & How to Dodge Them

| Common BECE Mistake | Why It Loses Marks | How to Avoid It |
| :--- | :--- | :--- |
| Swapping `(x, y)` order | Plotting `(3, 2)` instead of `(2, 3)` shifts the entire line! | Remember: **"Along the corridor (`x`), then up/down the stairs (`y`)."** |
| Uneven tick spacing | Skipping `0` or cramming `−1` closer to `0` than `+1` bends straight lines. | Measure every `2 cm` consistently from `O(0, 0)` outward in all four directions. |
| Stopping the line too short | Lines stop before reaching their crossing point! | Always draw every line across the **entire** marked grid domain using a long ruler. |
| Misreading negative values | Reading `−2.4` as `−1.6` when moving left of `−2`. | Negative numbers grow **more negative** going left or down (`−2` → `−2.2` → `−2.4`). |
| Forgetting labels | Leaving two unlabelled lines so the examiner cannot tell which is which. | Label `Ox`, `Oy`, `O`, scale, and each line's equation cleanly in empty grid space. |

---

## 5. Step-by-Step Worked Examples

### Example 1 — Checking Ordered Pairs & Building a Table (`B9.2.1.1.2`, Bank `Q_b861c3b17cae`)

**Problem:** (a) Which of the ordered pairs `(2, 5)`, `(5, −3)`, `(2, 6)`, and `(−1, −7)` is a solution to the linear relation `y = 5x − 4`? (b) Construct a table of values for `y = 5x − 4` for `x = −1, 0, 1, 2, 3`.

**Solution:**
- (a) Test each `(x, y)` pair by substituting `x` into `5x − 4` and checking whether the result equals `y`:
  - `(2, 5)`: `5(2) − 4 = 10 − 4 = 6 ≠ 5` (no).
  - `(5, −3)`: `5(5) − 4 = 25 − 4 = 21 ≠ −3` (no).
  - `(2, 6)`: `5(2) − 4 = 10 − 4 = 6` — exact match! **(verified)**
  - `(−1, −7)`: `5(−1) − 4 = −5 − 4 = −9 ≠ −7` (no).
  - Therefore, **`(2, 6)`** is the solution.
- (b) Table of values (notice `y` rises by `+5` every time `x` rises by `+1`):

| `x` | `−1` | `0` | `1` | `2` | `3` |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `y = 5x − 4` | `−9` | `−4` | `1` | `6` | `11` |

---

### Example 2 — Rewriting Standard Form into `y = mx + c` (Banks `Q_39a8ec868a05` & `Q_c10fc111feb9`)

**Problem:** Rewrite each equation in gradient–intercept form `y = mx + c`, then state its gradient `m` and `y`-intercept `c`:
(a) `4y + 12x = 16`
(b) `3y − 9x − 1 = 0`

**Solution:**
- (a) Subtract `12x` from both sides, then divide every term by `4`:
  $$4y = -12x + 16 \implies y = \frac{-12x}{4} + \frac{16}{4} = -3x + 4\rule[-2.2em]{0pt}{0pt}$$
  Hence gradient **`m = −3`** and `y`-intercept **`c = 4`** (crosses `Oy` at `(0, 4)`).
- (b) Add `9x + 1` to both sides, then divide every term by `3`:
  $$3y = 9x + 1 \implies y = \frac{9x}{3} + \frac{1}{3} = 3x + \frac{1}{3}\rule[-2.2em]{0pt}{0pt}$$
  Hence gradient **`m = 3`** and `y`-intercept **`c = 1/3`** (crosses `Oy` at `(0, 1/3)`).

---

### Example 3 — Calculating BECE Small-Square Values (`B9.2.1.1.2`)

**Problem:** On standard WAEC graph paper (`2 cm = 10` small squares), find the value of `1` small square and the number of small squares needed to plot `x = 1.6` or `y = 26` under:
(a) `2 cm to 1 unit` (plot `x = 1.6`);
(b) `2 cm to 2 units` (plot `y = 8.2`);
(c) `2 cm to 10 units` (plot `y = 26`).

**Solution:**
- (a) `1` small square `= 1 ÷ 10 = 0.1` unit. To plot `x = 1.6`, go to `1` and count `0.6 ÷ 0.1 =` **`6` small squares** right.
- (b) `1` small square `= 2 ÷ 10 = 0.2` unit. To plot `y = 8.2`, go to `8` and count `0.2 ÷ 0.2 =` **`1` small square** up.
- (c) `1` small square `= 10 ÷ 10 = 1` unit. To plot `y = 26`, go to `20` and count `6 ÷ 1 =` **`6` small squares** up.

---

### Example 4 — Completing a BECE Table & Interpolating Missing Pairs (Bank `Q_0bccef7fee59`)

**Problem:** For the relation `y = 2x + 5`:
(a) Complete the missing `y`-values for `x = −3, −2, −1, 0, 1, 2, 3, 4`.
(b) State how to read off from the graph `(i)` `y` when `x = 1.6`, and `(ii)` `x` when `y = 10`, and find the exact values.

**Solution:**
- (a) Substitute each missing `x` into `y = 2x + 5`:
  - `x = −1`: `2(−1) + 5 = 3`
  - `x = 1`: `2(1) + 5 = 7`
  - `x = 2`: `2(2) + 5 = 9`
  - `x = 3`: `2(3) + 5 = 11`

| `x` | `−3` | `−2` | `−1` | `0` | `1` | `2` | `3` | `4` |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `y` | `−1` | `1` | **`3`** | `5` | **`7`** | **`9`** | **`11`** | `13` |

  *(Constant-step check: each step adds `+2`, verified.)*
- (b) On a scale of `2 cm to 2 units` (`1` small square `= 0.2` unit):
  - `(i)` Locate `x = 1.6` (`8` small squares right of `0`), trace vertically up to the line, then horizontally to `Oy`:
    $$y = 2(1.6) + 5 = 3.2 + 5 = 8.2$$
    So the missing ordered pair is **`(1.6, 8.2)`**.
  - `(ii)` Locate `y = 10` on `Oy`, trace horizontally right to the line, then vertically down to `Ox`:
    $$2x + 5 = 10 \implies 2x = 5 \implies x = \frac{5}{2} = 2.5\rule[-2.2em]{0pt}{0pt}$$
    So the missing ordered pair is **`(2.5, 10)`**.

---

### Example 5 — Mapping Rule to Graph & Reading Ordered Pairs (Bank `Q_f03c6c635cff`, BECE 2006)

**Problem:** A mapping has the rule `y = 2x + 3` for `x = 0, 1, 2, 3, 4, 5`.
(a) Complete all six ordered pairs `(x, y)`.
(b) From the straight-line graph (scale `2 cm to 1 unit` on both axes), determine `(i)` `y` when `x = 3.5`, `(ii)` `x` when `y = 8`, and `(iii)` the gradient of the line.

**Solution:**
- (a) Substitute `x = 0, 1, 2, 3, 4, 5` into `y = 2x + 3`:
  `(0, 3)`, `(1, 5)`, `(2, 7)`, `(3, 9)`, `(4, 11)`, `(5, 13)`.
- (b) Trace perpendiculars on the graph and confirm algebraically:
  - `(i)` When `x = 3.5`: `y = 2(3.5) + 3 = 7 + 3 =` **`10`**, giving ordered pair `(3.5, 10)`.
  - `(ii)` When `y = 8`: `2x + 3 = 8 → 2x = 5 → x =` **`2.5`**, giving ordered pair `(2.5, 8)`.
  - `(iii)` Comparing `y = 2x + 3` with `y = mx + c` (or taking `(1, 5)` and `(4, 11)`):
    $$m = \frac{11 - 5}{4 - 1} = \frac{6}{3} = 2\rule[-2.2em]{0pt}{0pt}$$

---

### Example 6 — Reading Two Lines on One Graph Sheet (`B9.2.1.1.2`, Authentic Bank `Q_0913f4c16df3`)

**Problem:** On a graph sheet (`2 cm to 1 unit` on both axes for `−5 ≤ x ≤ 5` and `−5 ≤ y ≤ 5`), straight line `AB` passes through `A(2, 3)` and `B(−3, 4)`, and straight line `CD` passes through `C(4, 2)` and `D(−2, −3)`.
(a) Find the equation of each line.
(b) Read off the **two values of `y`** (one on `AB` and one on `CD`) when `x = −2`.
(c) Find the exact coordinates where `AB` and `CD` intersect (to `1` decimal place).

**Solution:**
- (a) Find the gradient and equation of each line:
  - For line `AB` through `A(2, 3)` and `B(−3, 4)`:
    $$m_{AB} = \frac{4 - 3}{-3 - 2} = \frac{1}{-5} = -0.2\rule[-2.2em]{0pt}{0pt}$$
    Using `y = −0.2x + c` with `(2, 3)`: `3 = −0.4 + c → c = 3.4`, so **`y = −0.2x + 3.4`** (or `x + 5y = 17`).
  - For line `CD` through `C(4, 2)` and `D(−2, −3)`:
    $$m_{CD} = \frac{-3 - 2}{-2 - 4} = \frac{-5}{-6} = \frac{5}{6}\rule[-2.2em]{0pt}{0pt}$$
    Using `y = (5/6)x + c` with `(4, 2)`: `2 = 20/6 + c = 10/3 + c → c = −4/3`, so **`y = (5/6)x − 4/3`** (or `5x − 6y = 8`).
- (b) Tracing vertically along `x = −2` hits **both** lines:
  - On line `CD`, `D(−2, −3)` is already a plotted point, so **`y = −3`**.
  - On line `AB`, `y = −0.2(−2) + 3.4 = 0.4 + 3.4 =` **`3.8`** (matching the WAEC scheme `3.8 ± 0.1`!).
- (c) Equate `x + 5y = 17` (`x = 17 − 5y`) into `5x − 6y = 8`:
  $$5(17 - 5y) - 6y = 8 \implies 85 - 31y = 8 \implies 31y = 77 \implies y = \frac{77}{31} \approx 2.5\rule[-2.2em]{0pt}{0pt}$$
  $$x = 17 - 5\left(\frac{77}{31}\right) = \frac{527 - 385}{31} = \frac{142}{31} \approx 4.6\rule[-2.2em]{0pt}{0pt}$$
  The two lines meet at approximately **`(4.6, 2.5)`** (exact: `(142/31, 77/31)`).

---

### Example 7 — Graphical Solution by Intersection (Matches Figure 1, `B9.2.1.1.3`)

**Problem:** Solve the simultaneous equations graphically: `y = 2x − 1` and `x + y = 5`.

**Solution:**
1. **Rearrange Equation 2:** `x + y = 5 → y = −x + 5`.
2. **Build tables of values** for `x = 0, 1, 2, 3, 4`:

| `x` | `0` | `1` | **`2`** | `3` | `4` |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `y = 2x − 1` | `−1` | `1` | **`3`** | `5` | `7` |
| `y = −x + 5` | `5` | `4` | **`3`** | `2` | `1` |

3. **Plot and read intersection (see Figure 1):** Both straight lines cross at **`P(2, 3)`**, so **`x = 2, y = 3`**.
4. **Algebraic verification:**
   - Equation 1: `2(2) − 1 = 3` (verified).
   - Equation 2: `2 + 3 = 5` (verified).

---

### Example 8 — Two Lines in Gradient–Intercept Form with Opposite Slopes (`B9.2.1.1.3`)

**Problem:** Solve graphically `y = 3x − 4` and `y = −x + 4` for `0 ≤ x ≤ 4`, and verify by equating `y = y`.

**Solution:**
- **Tables of values:**

| `x` | `0` | `1` | **`2`** | `3` | `4` |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `y = 3x − 4` | `−4` | `−1` | **`2`** | `5` | `8` |
| `y = −x + 4` | `4` | `3` | **`2`** | `1` | `0` |

- **Graphical intersection:** The lines meet at **`(2, 2)`**, giving **`x = 2, y = 2`**.
- **Algebraic check:**
  $$3x - 4 = -x + 4 \implies 4x = 8 \implies x = 2 \implies y = 3(2) - 4 = 2$$
  Both equations give `y = 2` (verified).

---

### Example 9 — Both Equations in Standard Form `ax + by = c` (`B9.2.1.1.3`)

**Problem:** Solve graphically `2x + y = 7` and `x − y = 2`, then verify using elimination.

**Solution:**
1. **Rewrite into `y = mx + c`:**
   - `2x + y = 7 → y = −2x + 7`
   - `x − y = 2 → y = x − 2`
2. **Tables of values** for `x = 0, 1, 2, 3, 4`:

| `x` | `0` | `1` | `2` | **`3`** | `4` |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `y = −2x + 7` | `7` | `5` | `3` | **`1`** | `−1` |
| `y = x − 2` | `−2` | `−1` | `0` | **`1`** | `2` |

3. **Intersection:** Plotting both lines gives exact intersection **`(3, 1)`**, so **`x = 3, y = 1`**.
4. **Elimination check:** Add the two standard-form equations to eliminate `y`:
   $$(2x + y) + (x - y) = 7 + 2 \implies 3x = 9 \implies x = 3$$
   Substitute `x = 3` into `x − y = 2`: `3 − y = 2 → y = 1` (verified).

---

### Example 10 — Solution with a Negative Coordinate (`B9.2.1.1.3`)

**Problem:** Solve graphically `y = x + 3` and `2x + y = −3` for `−4 ≤ x ≤ 1`, and verify algebraically.

**Solution:**
1. **Rewrite Equation 2:** `2x + y = −3 → y = −2x − 3`.
2. **Tables of values** for `x = −4, −3, −2, −1, 0, 1`:

| `x` | `−4` | `−3` | **`−2`** | `−1` | `0` | `1` |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `y = x + 3` | `−1` | `0` | **`1`** | `2` | `3` | `4` |
| `y = −2x − 3` | `5` | `3` | **`1`** | `−1` | `−3` | `−5` |

3. **Intersection:** The lines cross in the second quadrant at **`(−2, 1)`**, so **`x = −2, y = 1`**.
4. **Verification:** `x + 3 = −2 + 3 = 1` (verified); `2(−2) + 1 = −4 + 1 = −3` (verified).

---

### Example 11 — Non-Integer (Half-Unit) Point of Intersection (`B9.2.1.1.3`)

**Problem:** Solve graphically `y = 2x + 1` and `y = −2x + 7` for `0 ≤ x ≤ 3` using a scale of `2 cm to 1 unit`.

**Solution:**
1. **Tables of values:**

| `x` | `0` | `1` | `2` | `3` |
| :---: | :---: | :---: | :---: | :---: |
| `y = 2x + 1` | `1` | `3` | `5` | `7` |
| `y = −2x + 7` | `7` | `5` | `3` | `1` |

   *(Notice! No whole-number `x` column matches — at `x = 1`, `y₁ < y₂` (`3 < 5`), and at `x = 2`, `y₁ > y₂` (`5 > 3`)! That proves the crossing point sits **between `x = 1` and `x = 2`**!)*
2. **Reading from the graph:** On `2 cm to 1 unit`, the dashed vertical drop-line lands exactly `5` small squares past `1`, giving **`x = 1.5`**, and the horizontal drop-line hits **`y = 4`**.
3. **Algebraic check:**
   $$2x + 1 = -2x + 7 \implies 4x = 6 \implies x = \frac{6}{4} = 1.5, \qquad y = 2(1.5) + 1 = 4\rule[-2.2em]{0pt}{0pt}$$
   Therefore, the exact intersection is **`(1.5, 4)`** (verified).

---

### Example 12 — Horizontal and Vertical Lines Intersecting Slanted Lines (`B9.2.1.1.3`)

**Problem:** Find the point of intersection of:
(a) the horizontal line `y = 4` and the line `2x − y = 2`;
(b) the vertical line `x = −2` and the line `y = 3x + 5`.

**Solution:**
- (a) Every point on the horizontal line `y = 4` has `y`-coordinate `4`. Where it crosses `2x − y = 2`:
  $$2x - 4 = 2 \implies 2x = 6 \implies x = 3$$
  Intersection: **`(3, 4)`** (check: `2(3) − 4 = 2`, verified).
- (b) Every point on the vertical line `x = −2` has `x`-coordinate `−2`. Where it crosses `y = 3x + 5`:
  $$y = 3(-2) + 5 = -6 + 5 = -1$$
  Intersection: **`(−2, −1)`** (verified).

---

### Example 13 — Finding Equations from Point Pairs, Then Solving Simultaneously (`B9.2.1.1.3`)

**Problem:** Line `L₁` passes through `(0, 1)` and `(3, 4)`. Line `L₂` passes through `(0, 7)` and `(2, 3)`. Find the equation of each line and determine their point of intersection.

**Solution:**
- **Line `L₁`:** `y`-intercept `c₁ = 1`; gradient:
  $$m_1 = \frac{4 - 1}{3 - 0} = \frac{3}{3} = 1 \implies y = x + 1\rule[-2.2em]{0pt}{0pt}$$
- **Line `L₂`:** `y`-intercept `c₂ = 7`; gradient:
  $$m_2 = \frac{3 - 7}{2 - 0} = \frac{-4}{2} = -2 \implies y = -2x + 7\rule[-2.2em]{0pt}{0pt}$$
- **Intersection:** Set `x + 1 = −2x + 7`:
  $$3x = 6 \implies x = 2 \implies y = 2 + 1 = 3$$
  Check in `L₂`: `−2(2) + 7 = 3` (verified). The lines intersect at **`(2, 3)`**.

---

### Example 14 — Case 2: Parallel Lines / No Solution (Matches Figure 2b & Bank `Q_b5f47e1fb3ae`)

**Problem:** Investigate the simultaneous system `2x − y = 1` and `4x − 2y = 6` graphically and algebraically.

**Solution:**
1. **Rewrite both equations into `y = mx + c`:**
   - Equation 1: `y = 2x − 1` (`m₁ = 2`, `c₁ = −1`).
   - Equation 2: `2y = 4x − 6 → y = 2x − 3` (`m₂ = 2`, `c₂ = −3`).
2. **Compare gradients and intercepts:** `m₁ = m₂ = 2`, but `c₁ = −1 ≠ c₂ = −3`.
3. **Graphical meaning (like Figure 2b):** Both lines rise with the exact same steepness (`2` units up for every `1` unit right), staying a constant `2` vertical units apart forever — they are **parallel lines** and **never intersect**.
4. **Algebraic check:** Equating `2x − 1 = 2x − 3` gives `−1 = −3` (**false**!).
5. **Conclusion:** The system has **no solution** (inconsistent).

---

### Example 15 — Case 3: Coincident Lines / Infinitely Many Solutions (Matches Figure 2c)

**Problem:** Investigate the system `3x + 6y = 12` and `x + 2y = 4`.

**Solution:**
1. **Rewrite both equations into `y = mx + c`:**
   - Equation 1: `6y = −3x + 12 → y = −½x + 2` (`m₁ = −½`, `c₁ = 2`).
   - Equation 2: `2y = −x + 4 → y = −½x + 2` (`m₂ = −½`, `c₂ = 2`).
2. **Compare:** Both gradients AND both `y`-intercepts are identical (`m₁ = m₂ = −½` and `c₁ = c₂ = 2`). Notice Equation 1 is simply `3 ×` (Equation 2)!
3. **Graphical meaning (like Figure 2c):** Every single point plotted for Equation 1 lands right on top of Equation 2 — they are **coincident lines** (the exact same straight line).
4. **Conclusion:** The system has **infinitely many solutions** (every point `(x, −½x + 2)` on the line solves both equations).

---

### Example 16 — Instant Classification Without Plotting (`B9.2.1.1.3`)

**Problem:** Without drawing a graph, classify each pair as **unique solution**, **no solution (parallel)**, or **infinitely many solutions (coincident)**:
(a) `y = 4x − 1` and `8x − 2y = 6`
(b) `2x + 3y = 6` and `4x + 6y = 12`
(c) `y = 2x + 1` and `y = −3x + 6`

**Solution:**
- (a) Rearrange second equation: `2y = 8x − 6 → y = 4x − 3`. Here `m₁ = m₂ = 4`, `c₁ = −1 ≠ c₂ = −3` → **No solution (parallel lines)**.
- (b) Divide second equation by `2`: `2x + 3y = 6` — identical to Equation 1 (`m₁ = m₂ = −2/3`, `c₁ = c₂ = 2`) → **Infinitely many solutions (coincident lines)**.
- (c) Here `m₁ = 2 ≠ m₂ = −3` → **Unique solution** (`2x + 1 = −3x + 6 → 5x = 5 → x = 1, y = 3`, i.e. `(1, 3)`).

---

### Example 17 — Ghanaian Two-Tariff Printing Comparison (Matches Figure 3)

**Problem:** Refer to **Figure 3** comparing two booklet-printing plans in Kumasi: **Plan A** (`y = 10x`) and **Plan B** (`y = 6x + 20`), where `x` is the number of booklets and `y` is the total cost in `GH₵`.
(a) Read off the missing ordered pairs `(3, ?)` on Plan A and `(?, 60)` on Plan A, and find the cost of `8` booklets under each plan.
(b) Determine the break-even point `(x, y)` and advise the prefect which plan to choose for `8` booklets.

**Solution:**
- (a) Reading from **Figure 3** and checking with the rules:
  - At `x = 3` on Plan A: `y = 10(3) = GH₵ 30` → ordered pair **`(3, 30)`**.
  - At `y = 60` on Plan A: `10x = 60 → x = 6` booklets → ordered pair **`(6, 60)`**.
  - At `x = 8` booklets: Plan A `= 10(8) = GH₵ 80`; Plan B `= 6(8) + 20 = 48 + 20 = GH₵ 68`.
- (b) **Break-even intersection:** Both lines cross at **`(5, 50)`** (`10x = 6x + 20 → 4x = 20 → x = 5`, `y = 50`).
  - Meaning: For `5` booklets, both plans cost `GH₵ 50`.
  - For **`8` booklets** (`8 > 5`), **Plan B is cheaper** (`GH₵ 68` vs `GH₵ 80`), saving the class **`GH₵ 12.00`**.

---

### Example 18 — Ghanaian Small-Business Cost vs Revenue Break-Even (`B9.2.1.1.3`)

**Problem:** Kofi sells chilled sobolo bottles in Cape Coast. His daily fixed cost for ice, gas, and stall space is `GH₵ 40`, and each bottle costs `GH₵ 3` in ingredients (`C = 3x + 40`). He sells each bottle for `GH₵ 8` (`R = 8x`).
(a) Find the break-even point `(x, y)` where the cost and revenue graphs intersect.
(b) Calculate Kofi's profit if he sells `15` bottles in a day.

**Solution:**
- (a) At break-even, `R = C`:
  $$8x = 3x + 40 \implies 5x = 40 \implies x = 8\text{ bottles}$$
  $$R = C = 8(8) = \text{GHS } 64$$
  The two lines intersect at **`(8, 64)`** — Kofi must sell **`8` bottles** (bringing in **`GH₵ 64.00`**) to cover all costs.
- (b) When `x = 15` bottles:
  - Revenue `R = 8(15) = GH₵ 120.00`.
  - Total Cost `C = 3(15) + 40 = 45 + 40 = GH₵ 85.00`.
  - Profit `= R − C = 120 − 85 =` **`GH₵ 35.00`**.

---

### Example 19 — Ghanaian Dispatch-Rider Delivery Tariffs (`B9.2.1.1.3`)

**Problem:** Two parcel-delivery riders in Accra charge based on distance `x` (in km): **Company P** charges a `GH₵ 15` pickup fee plus `GH₵ 4` per km (`y = 4x + 15`), while **Company Q** charges no pickup fee and `GH₵ 7` per km (`y = 7x`). At what distance do both companies charge the same fare, and what is that fare?

**Solution:**
- Set the two tariff equations equal to locate the intersection:
  $$7x = 4x + 15 \implies 3x = 15 \implies x = 5\text{ km}$$
  $$y = 7(5) = \text{GHS } 35$$
- Check in Company P: `4(5) + 15 = 20 + 15 = GH₵ 35` (verified).
- Both companies charge **`GH₵ 35.00`** at a distance of **`5 km`** (intersection `(5, 35)`). Company Q is cheaper under `5 km`; Company P is cheaper beyond `5 km`.

---

### Example 20 — Distance–Time Meeting Problem (`B9.2.1.1.3`)

**Problem:** Ama leaves Tamale on a bicycle at steady speed `12 km/h` (`d = 12t`, where `t` is hours). At the exact same moment, Yaw starts `15 km` ahead along the same straight road cycling in the same direction at `7 km/h` (`d = 7t + 15`). Find the point of intersection `(t, d)` of their distance–time graphs and interpret it.

**Solution:**
- **Table check** for `t = 0, 1, 2, 3, 4` hours:

| `t` (hours) | `0` | `1` | `2` | **`3`** | `4` |
| :---: | :---: | :---: | :---: | :---: | :---: |
| Ama: `d = 12t` (km) | `0` | `12` | `24` | **`36`** | `48` |
| Yaw: `d = 7t + 15` (km) | `15` | `22` | `29` | **`36`** | `43` |

- **Algebraic check:**
  $$12t = 7t + 15 \implies 5t = 15 \implies t = 3\text{ hours}, \qquad d = 12(3) = 36\text{ km}$$
- **Interpretation:** The two distance–time graphs intersect at **`(3, 36)`**, meaning Ama catches up with Yaw after **`3` hours**, at a distance of **`36 km`** from Tamale!

---

## 6. BECE-Shaped Exercises (8 Sections × 5 Questions = 40 Questions)

### Section 1 — Paper 1 Objective: Tables of Values, Ordered Pairs & Rewriting Relations (`B9.2.1.1.2`)
*Choose the correct option A–D.*

1. *(Bank `Q_b861c3b17cae`)* Which ordered pair is a solution to the equation `y = 5x − 4`?
   A. `(2, 5)`
   B. `(5, −3)`
   C. `(2, 6)`
   D. `(−1, −7)`
2. *(Bank `Q_39a8ec868a05`)* The equation of a straight line is given as `4y + 12x = 16`. Find the gradient of the line.
   A. `3`
   B. `−3`
   C. `12`
   D. `−12`
3. *(Bank `Q_c10fc111feb9`)* Find the `y`-intercept from the equation of the line `3y − 9x − 1 = 0`.
   A. `1/3`
   B. `1`
   C. `3`
   D. `6`
4. *(Bank `Q_d20be44baeb7`)* If the gradient of a straight line is zero, then the line
   A. is vertical
   B. rises to the right
   C. is horizontal
   D. falls to the right
5. On a standard BECE graph sheet (`2 cm = 10` small squares), the scale on the `y`-axis is `2 cm to 2 units`. What value does `1` small square represent?
   A. `0.1` unit
   B. `0.2` unit
   C. `0.5` unit
   D. `2.0` units

### Section 2 — Paper 1 Objective: Intersections, Solutions & Three Geometric Outcomes (`B9.2.1.1.3`)

6. What is the point of intersection of the straight lines `y = 2x + 1` and `y = −x + 7`?
   A. `(1, 3)`
   B. `(2, 5)`
   C. `(3, 4)`
   D. `(5, 2)`
7. Which ordered pair satisfies **both** simultaneous equations `x + y = 9` and `x − y = 3`?
   A. `(6, 3)`
   B. `(3, 6)`
   C. `(5, 4)`
   D. `(7, 2)`
8. Without plotting, how many solutions does the simultaneous system `y = 3x + 2` and `6x − 2y = 8` have?
   A. Exactly one solution
   B. Two solutions
   C. No solution (parallel lines)
   D. Infinitely many solutions
9. When the graphs of `2x + y = 6` and `4x + 2y = 12` are drawn on the same Cartesian axes, the two lines are
   A. perpendicular lines meeting at `(0, 6)`
   B. distinct parallel lines that never meet
   C. intersecting lines with exactly one solution
   D. coincident lines with infinitely many solutions
10. *(Bank `Q_d062aca7df8c`, 2026 Mock)* A line passes through `(1, 2)` and `(4, y)`. What is the value of `y` if the gradient is `−2`?
    A. `4`
    B. `−2`
    C. `0`
    D. `−4`

### Section 3 — Paper 1 Objective: Applications & Spiral Review (`B9.2.1.1.3` + `[Review]`)

11. The vertical line `x = 3` and the slanted line `y = 4x − 5` intersect at the point
    A. `(3, 7)`
    B. `(7, 3)`
    C. `(3, 17)`
    D. `(2, 3)`
12. A tailor's weekly cost in `GH₵` is `C = 15x + 60` and revenue is `R = 25x` for `x` shirts sewn and sold. At how many shirts does the tailor break even?
    A. `4` shirts
    B. `6` shirts
    C. `10` shirts
    D. `15` shirts
13. **[Review — Bank `Q_c1057742cd23`, 2026 Mock]** The population growth of a given town is given by `2^(2m)` where `m` is in years. Find the time needed for the population to be `4¹⁴`.
    A. `7`
    B. `21`
    C. `14`
    D. `28`
14. **[Review — Bank `Q_a9dd53a6cb1e`, 2026 Mock]** A line passes through points `(2, 6)` and `(4, 12)`. Find the constant of proportionality.
    A. `1`
    B. `2`
    C. `3`
    D. `6`
15. **[Review — Bank `Q_2dc18cfca6c0`, 2026 Mock]** Find the solution set of the inequality `5 − 5(3 − y) ≤ 65`, if `y` is one of the first `6` multiples of `5`.
    A. `{y: y = 5, 10, 15}`
    B. `{y: y = 5, 10}`
    C. `{y: y = 5, 10, 15, 20}`
    D. `{y: y = 5, 10, 15, 20, 25, 30}`

### Section 4 — Paper 2 Structured: Visual Graph Reading & Interpretation (Figures 1, 2 & 3)

16. Refer to **Figure 1** (`y = 2x − 1` and `x + y = 5`).
    (a) Use the graph to determine the missing element in each ordered pair: `(i)` `(2.5, ?)` on `y = 2x − 1`; `(ii)` `(?, 1)` on `x + y = 5`; `(iii)` `(−1, ?)` on `y = 2x − 1`. `[3 marks]`
    (b) Read off the coordinates of the intersection point `P` and verify algebraically that `P` satisfies both equations. `[2 marks]`
17. Refer to **Figure 1**.
    (a) Write down the `y`-intercept of `y = 2x − 1`, the `y`-intercept of `x + y = 5`, and the `x`-intercept of `x + y = 5` directly from the graph. `[3 marks]`
    (b) Calculate the area of the triangle enclosed by the two lines `y = 2x − 1`, `x + y = 5`, and the vertical `y`-axis. `[2 marks]`
18. Refer to **Figure 2** (Panels a, b, and c).
    (a) State the gradient (`m₁, m₂`) and `y`-intercept (`c₁, c₂`) condition for `(i)` a unique solution, `(ii)` no solution, and `(iii)` infinitely many solutions. `[3 marks]`
    (b) Rewrite each pair below into `y = mx + c` and match it to Panel **(a)**, **(b)**, or **(c)** of **Figure 2**: `(i)` `y = 2x + 3` and `2y − 4x = 6`; `(ii)` `y = −2x + 5` and `4x + 2y = 2`. `[2 marks]`
19. Refer to **Figure 3** (Booklet Printing Cost: Plan A `y = 10x` vs Plan B `y = 6x + 20`).
    (a) Read off from the graph: `(i)` the cost of `3` booklets under Plan A; `(ii)` the number of booklets that cost `GH₵ 44` under Plan B; `(iii)` the upfront setup fee charged by Plan B before any booklets are printed. `[3 marks]`
    (b) State the coordinates of the break-even point and explain what it means in plain English. `[2 marks]`
20. Refer to **Figure 3**.
    (a) A school club needs `8` revision booklets. Read off the cost under each plan, state which plan is cheaper, and calculate the saving in `GH₵`. `[3 marks]`
    (b) A teacher prints only `2` booklets. State the cost under each plan, identify the cheaper plan, and calculate the difference in cost. `[2 marks]`

### Section 5 — Paper 2 Structured: Tables of Values, Scales & Reading Missing Ordered Pairs (`B9.2.1.1.2`)

21. *(Bank `Q_0bccef7fee59`, Paper 2 Theory)*
    (a) Copy and complete the table for the relation `y = 2x + 5`:

    | `x` | `−3` | `−2` | `−1` | `0` | `1` | `2` | `3` | `4` |
    | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
    | `y` | `−1` | `1` | | `5` | | | | `13` |

    `[2 marks]`
    (b) Using a scale of `2 cm to 2 units` on both axes (`−6 ≤ x ≤ 10` and `−6 ≤ y ≤ 14`), state the value of `1` small square and how many centimetres wide the marked `x`-axis spans. `[2 marks]`
    (c) Use the relation/graph to find: `(i)` `y` when `x = 1.6`; `(ii)` `x` when `y = 10`. `[2 marks]`
22. *(Bank `Q_f03c6c635cff`, BECE 2006 Paper 2)* A linear mapping has the rule `y = 2x + 3` for `x = 0, 1, 2, 3, 4, 5`.
    (a) Copy and complete the ordered pairs `(x, y)` for all six integer inputs. `[2 marks]`
    (b) If plotted on a graph sheet using `2 cm to 1 unit` on both axes (`0 ≤ x ≤ 5`, `0 ≤ y ≤ 12`), find from the graph: `(i)` `y` when `x = 3.5`; `(ii)` `x` when `y = 8`. `[2 marks]`
    (c) Determine the gradient of the line `y = 2x + 3`. `[2 marks]`
23. *(Bank `Q_0913f4c16df3`, Authentic `B9.2.1.1.2` Paper 2)* On a graph sheet (`2 cm to 1 unit` on both axes for `−5 ≤ x ≤ 5` and `−5 ≤ y ≤ 5`), straight line `AB` passes through `A(2, 3)` and `B(−3, 4)`, and straight line `CD` passes through `C(4, 2)` and `D(−2, −3)`.
    (a) Find the equation of line `AB` and the equation of line `CD`. `[2 marks]`
    (b) Using both lines, find the two values of `y` when `x = −2`. `[2 marks]`
    (c) Determine the point of intersection of lines `AB` and `CD` correct to `1` decimal place, and state the acute and obtuse angles between the lines to the nearest degree. `[2 marks]`
24. *(Bank `Q_f39a960d7e65`, BECE 1997 Paper 2)* Given the linear relation `2y − 5x + 10 = 0`:
    (a) Rearrange into `y = mx + c`, then find `(i)` `y` when `x = 2` and `(ii)` `x` when `y = 5`. `[2 marks]`
    (b) Construct a table of values for `x = −1, 0, 2, 4` and verify that `A(0, −5)` and `B(4, 5)` lie on the line. `[2 marks]`
    (c) State the gradient of `AB` and use interpolation to determine the missing coordinate in `(3, ?)`. `[2 marks]`
25. *(Bank `Q_8dddc16655c0`, 2026 Mock Paper 2 — extended)* A straight line `L₁` has gradient `7` and passes through the point `P(−2, −3)`.
    (a) Find the equation of line `L₁`. `[2 marks]`
    (b) Find the value of `k` if the point `R(k, 4)` lies on line `L₁`. `[2 marks]`
    (c) A second line `L₂` has equation `y = x + 5`. Find the exact coordinates of the point of intersection of `L₁` and `L₂`. `[2 marks]`

### Section 6 — Paper 2 Structured: Solving Simultaneous Linear Equations Graphically (`B9.2.1.1.3`)

26. Consider the simultaneous linear equations `y = x + 2` and `y = −2x + 8` over `0 ≤ x ≤ 4`.
    (a) Construct complete tables of values for both equations for `x = 0, 1, 2, 3, 4`. `[2 marks]`
    (b) Identify the coordinates of the point of intersection from your tables/graph and verify algebraically. `[3 marks]`
27. Solve the simultaneous equations `x + y = 6` and `2x − y = 3` by rewriting both in `y = mx + c` form, constructing tables of values for `x = 0, 1, 2, 3, 4`, stating the point of intersection, and verifying by elimination. `[5 marks]`
28. Consider the standard-form system `3x + 2y = 12` and `x − 2y = −4`.
    (a) Make `y` the subject of each equation and build tables of values for `x = −2, 0, 2, 4`. `[3 marks]`
    (b) State the exact coordinates of the point of intersection and verify by substituting back into both original equations. `[3 marks]`
29. Solve the simultaneous system `y = 2x + 5` and `x + y = −1` by completing tables of values for `x = −4, −3, −2, −1, 0`, stating the point of intersection, and checking algebraically. `[5 marks]`
30. Solve the simultaneous system `y = 2x − 1` and `y = −2x + 5` over `0 ≤ x ≤ 3` by building tables of values for `x = 0, 1, 2, 3`, explaining why the intersection is not an integer, and finding its exact coordinates `(x, y)`. `[5 marks]`

### Section 7 — Paper 2 Structured: Three Geometric Cases & Ghanaian Real-Life Problems (`B9.2.1.1.3`)

31. *(Bank `Q_b5f47e1fb3ae`, BECE 1999 Paper 2)* On a graph sheet (`2 cm to 2 units` on both axes), line `AB` joins `A(0, 10)` and `B(−6, −2)`, and line `CD` joins `C(4, 3)` and `D(−3, −11)`.
    (a) Find the gradient and equation of line `AB` and line `CD`. `[3 marks]`
    (b) State the geometric relationship between lines `AB` and `CD`, and explain how many solutions the simultaneous system formed by `AB` and `CD` has. `[2 marks]`
    (c) The vertical line `x = −2` meets `AB` at `P` and `CD` at `Q`. Find the coordinates of `P` and `Q`. `[2 marks]`
32. Rewrite each simultaneous system into `y = mx + c` form and classify it as having a **unique solution**, **no solution (parallel)**, or **infinitely many solutions (coincident)**. Where a unique solution exists, find it.
    (a) `2x + y = 5` and `6x + 3y = 15` `[2 marks]`
    (b) `3x − y = 4` and `6x − 2y = 10` `[2 marks]`
    (c) `x + 2y = 7` and `3x − y = 7` `[2 marks]`
33. Akua bakes and sells meat pies near Makola Market. Her daily fixed stall and gas cost is `GH₵ 45.00`, and ingredients cost `GH₵ 5.00` per pie (`C = 5x + 45`). She sells each meat pie for `GH₵ 10.00` (`R = 10x`).
    (a) Complete a table showing both `C` and `R` for `x = 0, 3, 6, 9, 12, 15` pies. `[2 marks]`
    (b) State the break-even point `(x, y)` where the graphs of `C` and `R` intersect. `[2 marks]`
    (c) Calculate Akua's profit if she sells `15` meat pies, and her loss if she sells only `6` meat pies. `[2 marks]`
34. Two water-tanker services in Kasoa charge as follows for delivering `x` thousand-litre tanks: **Service X** charges `GH₵ 50` per tank with no call-out fee (`y = 50x`); **Service Y** charges a `GH₵ 120` call-out fee plus `GH₵ 30` per tank (`y = 30x + 120`).
    (a) Find the exact number of tanks and cost in `GH₵` at which both services charge the same amount. `[3 marks]`
    (b) A boarding school orders `9` tanks. Which service is cheaper, and by how much? `[2 marks]`
35. Kwame leaves Cape Coast on a bicycle at `8:00 a.m.` travelling steadily at `10 km/h` (`d = 10t`, where `t` is hours after `8:00 a.m.`). At `8:00 a.m.`, Esi starts `12 km` ahead of Kwame on the same road walking in the same direction at `4 km/h` (`d = 4t + 12`).
    (a) Complete tables of `(t, d)` for `t = 0, 1, 2, 3` hours for both travellers. `[2 marks]`
    (b) Find the point of intersection `(t, d)` and state the exact clock time and distance from Cape Coast where Kwame overtakes Esi. `[3 marks]`

### Section 8 — Paper 2 Structured: Integrated Applications & Spiral Review (`[Review]`)

36. The two straight lines `ax + y = 11` and `2x − by = 4` intersect at the point `(3, 2)`.
    (a) Find the values of the constants `a` and `b`. `[3 marks]`
    (b) Write both equations in `y = mx + c` form and confirm that `m₁ ≠ m₂`. `[2 marks]`
37. **[Review — Bank `Q_30963e53cf02`, 2026 Mock]** Evaluate `2/3 × 1¼ + 2/5 ÷ 14/15`, leaving your answer as a mixed number in lowest terms. `[4 marks]`
38. **[Review — Bank `Q_34549ffb9382`, 2026 Mock]** In a day, Mark earns `GH₵ 8.25` per hour working for `8` hours. He also earns overtime pay, which is `1½` times his regular rate of `GH₵ 8.25` for `4` hours. How much pay does he earn altogether in a day? `[4 marks]`
39. **[Review — Banks `Q_b84d271fc544` & `Q_5263f53e4504`]** Factorise each expression completely:
    (a) `(x + y)(2m − n) − m(x + y)` `[2 marks]`
    (b) `xy + 5x + 2y + 10` `[2 marks]`
40. **[Review — Bank `Q_70f8933e0ee7`, 2026 Mock]** Solve the fractional equation `4/(3x) = 7 − 3/x`, leaving your answer as an exact fraction in lowest terms. `[4 marks]`

---

## 7. Complete Worked Solutions & Marking Scheme

### Sections 1–3 — Paper 1 Objective Keys (with Reasons)

1. **C (`(2, 6)`)** — Substitute `x = 2`: `y = 5(2) − 4 = 10 − 4 = 6` (verified).
2. **B (`−3`)** — `4y = −12x + 16 → y = −3x + 4`, so gradient `m = −3`.
3. **A (`1/3`)** — `3y = 9x + 1 → y = 3x + 1/3`, so `y`-intercept `c = 1/3`.
4. **C (`is horizontal`)** — Zero gradient (`m = 0`) means zero vertical rise (`y = c`), a flat horizontal line.
5. **B (`0.2` unit)** — `2 units ÷ 10 small squares = 0.2` unit per small square.
6. **B (`(2, 5)`)** — `2x + 1 = −x + 7 → 3x = 6 → x = 2`, then `y = 2(2) + 1 = 5`.
7. **A (`(6, 3)`)** — Add equations: `2x = 12 → x = 6`, then `y = 9 − 6 = 3`.
8. **C (`No solution (parallel lines)`)** — Second equation becomes `2y = 6x − 8 → y = 3x − 4`; same gradient `m = 3`, different intercepts (`2 ≠ −4`).
9. **D (`coincident lines with infinitely many solutions`)** — Dividing `4x + 2y = 12` by `2` gives `2x + y = 6`, the exact same line.
10. **D (`−4`)** — `(y − 2)/(4 − 1) = −2 → y − 2 = −6 → y = −4`.
11. **A (`(3, 7)`)** — Substitute `x = 3` into `y = 4x − 5`: `y = 4(3) − 5 = 7`.
12. **B (`6` shirts)** — `25x = 15x + 60 → 10x = 60 → x = 6`.
13. **C (`14`)** — `[Review]` `4¹⁴ = (2²)¹⁴ = 2²⁸`, so `2m = 28 → m = 14`.
14. **C (`3`)** — `[Review]` `k = y/x = 6/2 = 12/4 = 3`.
15. **A (`{y: y = 5, 10, 15}`)** — `[Review]` `5 − 15 + 5y ≤ 65 → 5y − 10 ≤ 65 → 5y ≤ 75 → y ≤ 15`; among `{5, 10, 15, 20, 25, 30}`, valid values are `{5, 10, 15}`.

### Section 4 — Solutions (Visual Graph Reading & Interpretation)

16. (a) From **Figure 1** (and confirmed by the equations):
    - `(i)` At `x = 2.5` on `y = 2x − 1`: `y = 2(2.5) − 1 = 4` → **`(2.5, 4)`** `[1 mark]`.
    - `(ii)` At `y = 1` on `x + y = 5`: `x = 5 − 1 = 4` → **`(4, 1)`** `[1 mark]`.
    - `(iii)` At `x = −1` on `y = 2x − 1`: `y = 2(−1) − 1 = −3` → **`(−1, −3)`** `[1 mark]`.
    (b) Point of intersection is **`P(2, 3)`** `[1 mark]`. Check: `2(2) − 1 = 3` (verified) and `2 + 3 = 5` (verified) `[1 mark]`.
17. (a) Directly from **Figure 1**:
    - `y`-intercept of `y = 2x − 1` is **`(0, −1)`** (i.e. `−1`) `[1 mark]`.
    - `y`-intercept of `x + y = 5` is **`(0, 5)`** (i.e. `5`) `[1 mark]`.
    - `x`-intercept of `x + y = 5` is **`(5, 0)`** (i.e. `5`) `[1 mark]`.
    (b) The triangle vertices are `(0, −1)`, `(0, 5)`, and `P(2, 3)`. Base along `y`-axis `= 5 − (−1) = 6` units; perpendicular height from `y`-axis to `P(2, 3)` `= 2` units `[1 mark]`:
    $$\text{Area} = \frac{1}{2} \times \text{base} \times \text{height} = \frac{1}{2} \times 6 \times 2 = 6\text{ square units}\rule[-2.2em]{0pt}{0pt}$$
    `[1 mark]`.
18. (a) From **Figure 2**:
    - `(i)` Unique solution: `m₁ ≠ m₂` `[1 mark]`.
    - `(ii)` No solution (parallel): `m₁ = m₂` and `c₁ ≠ c₂` `[1 mark]`.
    - `(iii)` Infinitely many solutions (coincident): `m₁ = m₂` and `c₁ = c₂` `[1 mark]`.
    (b) `(i)` `2y − 4x = 6 → y = 2x + 3`, identical to `y = 2x + 3` (`m₁ = m₂ = 2, c₁ = c₂ = 3`) → **Panel (c), Infinitely many solutions** `[1 mark]`.
    `(ii)` `4x + 2y = 2 → y = −2x + 1`; compare with `y = −2x + 5` (`m₁ = m₂ = −2, c₁ = 5 ≠ c₂ = 1`) → **Panel (b), No solution (parallel)** `[1 mark]`.
19. (a) From **Figure 3**:
    - `(i)` `3` booklets under Plan A cost **`GH₵ 30.00`** (`10 × 3 = 30`) `[1 mark]`.
    - `(ii)` `GH₵ 44` under Plan B corresponds to **`4` booklets** (`6 × 4 + 20 = 44`) `[1 mark]`.
    - `(iii)` At `x = 0`, Plan B starts at **`GH₵ 20.00`** (its `y`-intercept / fixed setup fee) `[1 mark]`.
    (b) Break-even point is **`(5, 50)`** `[1 mark]`. Meaning: When printing **`5` booklets**, **both Plan A and Plan B cost the exact same amount, `GH₵ 50.00`** `[1 mark]`.
20. (a) From **Figure 3** at `x = 8`: Plan A `= GH₵ 80.00`, Plan B `= GH₵ 68.00` `[1 mark]`. **Plan B** is cheaper `[1 mark]`; saving `= 80 − 68 =` **`GH₵ 12.00`** `[1 mark]`.
    (b) At `x = 2`: Plan A `= GH₵ 20.00`, Plan B `= GH₵ 32.00` `[1 mark]`. **Plan A** is cheaper by `32 − 20 =` **`GH₵ 12.00`** `[1 mark]`.

### Section 5 — Solutions (Tables of Values, Scales & Reading Missing Ordered Pairs)

21. (a) Complete table for `y = 2x + 5` (`[2 marks]` — `0.5` mark each missing value):

    | `x` | `−3` | `−2` | `−1` | `0` | `1` | `2` | `3` | `4` |
    | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
    | `y` | `−1` | `1` | **`3`** | `5` | **`7`** | **`9`** | **`11`** | `13` |

    (b) `1` small square `= 2 ÷ 10 =` **`0.2` unit** `[1 mark]`. Span of `x`-axis from `−6` to `10` is `16` units; at `2 cm` per `2` units (`1 cm` per unit), width `= 16 cm` `[1 mark]`.
    (c) `(i)` When `x = 1.6`: `y = 2(1.6) + 5 =` **`8.2`** `[1 mark]`. `(ii)` When `y = 10`: `2x + 5 = 10 → 2x = 5 → x =` **`2.5`** `[1 mark]`.
22. (a) Ordered pairs for `y = 2x + 3`: **`(0, 3), (1, 5), (2, 7), (3, 9), (4, 11), (5, 13)`** `[2 marks]`.
    (b) `(i)` When `x = 3.5`: `y = 2(3.5) + 3 =` **`10`** `[1 mark]`. `(ii)` When `y = 8`: `2x + 3 = 8 → x =` **`2.5`** `[1 mark]`.
    (c) Gradient `m = (11 − 5)/(4 − 1) = 6/3 =` **`2`** (also read directly as coefficient of `x` in `y = 2x + 3`) `[2 marks]`.
23. (a) Line `AB` through `(2, 3)` and `(−3, 4)`: `m = (4 − 3)/(−3 − 2) = −1/5 = −0.2`; `3 = −0.4 + c → c = 3.4` → **`y = −0.2x + 3.4`** (or `x + 5y = 17`) `[1 mark]`. Line `CD` through `(4, 2)` and `(−2, −3)`: `m = (−3 − 2)/(−2 − 4) = 5/6`; `2 = 10/3 + c → c = −4/3` → **`y = (5/6)x − 4/3`** (or `5x − 6y = 8`) `[1 mark]`.
    (b) When `x = −2`: on `AB`, `y = −0.2(−2) + 3.4 =` **`3.8`** `[1 mark]`; on `CD`, `y = (5/6)(−2) − 4/3 = −9/3 =` **`−3`** `[1 mark]`.
    (c) Solve `x + 5y = 17` and `5x − 6y = 8`: `5(17 − 5y) − 6y = 8 → 31y = 77 → y = 77/31 ≈ 2.5`; `x = 142/31 ≈ 4.6` → intersection **`(4.6, 2.5)`** `[1 mark]`. Acute angle between lines `≈ 51°` (obtuse angle `≈ 129°`, verified via `tan θ = |(5/6 + 1/5)/(1 − 1/6)| = 31/25 = 1.24 → 51.1°`) `[1 mark]`.
24. (a) `2y = 5x − 10 →` **`y = 2.5x − 5`** `[1 mark]`. `(i)` `x = 2 → y = 2.5(2) − 5 =` **`0`**; `(ii)` `y = 5 → 2.5x = 10 → x =` **`4`** `[1 mark]`.
    (b) Table: `x = −1 → y = −7.5`; `x = 0 → y = −5` (matches `A(0, −5)`); `x = 2 → y = 0`; `x = 4 → y = 5` (matches `B(4, 5)`) `[2 marks]`.
    (c) Gradient `m = (5 − (−5))/(4 − 0) = 10/4 =` **`2.5`** (or `5/2`) `[1 mark]`. At `x = 3`: `y = 2.5(3) − 5 =` **`2.5`**, giving `(3, 2.5)` `[1 mark]`.
25. (a) `y = 7x + c`; substitute `P(−2, −3)`: `−3 = 7(−2) + c → −3 = −14 + c → c = 11` → **`y = 7x + 11`** `[2 marks]`.
    (b) Substitute `R(k, 4)`: `4 = 7k + 11 → 7k = −7 →` **`k = −1`** `[2 marks]`.
    (c) Equate `L₁` and `L₂`: `7x + 11 = x + 5 → 6x = −6 → x = −1`, `y = −1 + 5 = 4`. Intersection: **`(−1, 4)`** *(which is the exact point `R` from part (b)!)* `[2 marks]`.

### Section 6 — Solutions (Solving Simultaneous Linear Equations Graphically)

26. (a) Tables (`[2 marks]`):

    | `x` | `0` | `1` | **`2`** | `3` | `4` |
    | :---: | :---: | :---: | :---: | :---: | :---: |
    | `y = x + 2` | `2` | `3` | **`4`** | `5` | `6` |
    | `y = −2x + 8` | `8` | `6` | **`4`** | `2` | `0` |

    (b) Common ordered pair (intersection): **`(2, 4)`**, so `x = 2, y = 4` `[1 mark]`. Algebraic check: `x + 2 = −2x + 8 → 3x = 6 → x = 2`, `y = 2 + 2 = 4` (verified) `[2 marks]`.
27. Rearrange: `y = −x + 6` and `y = 2x − 3` `[1 mark]`. Tables for `x = 0..4`: `y₁ = 6, 5, 4, 3, 2` and `y₂ = −3, −1, 1, 3, 5` `[2 marks]`. Intersection: **`(3, 3)`** (`x = 3, y = 3`) `[1 mark]`. Elimination check: `(x + y) + (2x − y) = 6 + 3 → 3x = 9 → x = 3`, `y = 6 − 3 = 3` (verified) `[1 mark]`.
28. (a) Rearrange: `2y = −3x + 12 →` **`y = −1.5x + 6`** and `2y = x + 4 →` **`y = 0.5x + 2`** `[1 mark]`. Tables (`[2 marks]`):

    | `x` | `−2` | `0` | **`2`** | `4` |
    | :---: | :---: | :---: | :---: | :---: |
    | `y = −1.5x + 6` | `9` | `6` | **`3`** | `0` |
    | `y = 0.5x + 2` | `1` | `2` | **`3`** | `4` |

    (b) Intersection: **`(2, 3)`** (`x = 2, y = 3`) `[1 mark]`. Substitution check: `3(2) + 2(3) = 6 + 6 = 12` (verified) and `2 − 2(3) = 2 − 6 = −4` (verified) `[2 marks]`.
29. Rewrite second equation: `y = −x − 1` `[1 mark]`. Tables (`[2 marks]`):

    | `x` | `−4` | `−3` | **`−2`** | `−1` | `0` |
    | :---: | :---: | :---: | :---: | :---: | :---: |
    | `y = 2x + 5` | `−3` | `−1` | **`1`** | `3` | `5` |
    | `y = −x − 1` | `3` | `2` | **`1`** | `0` | `−1` |

    Intersection: **`(−2, 1)`** (`x = −2, y = 1`) `[1 mark]`. Check: `2x + 5 = −x − 1 → 3x = −6 → x = −2, y = 1` (verified) `[1 mark]`.
30. Tables for `x = 0, 1, 2, 3`: `y = 2x − 1` gives `−1, 1, 3, 5`; `y = −2x + 5` gives `5, 3, 1, −1` `[2 marks]`. At `x = 1`, `1 < 3`, while at `x = 2`, `3 > 1` — the lines swap vertical order between `x = 1` and `x = 2`, so the crossing lies between them (not at an integer) `[1 mark]`. Solve:
    $$2x - 1 = -2x + 5 \implies 4x = 6 \implies x = \frac{6}{4} = 1.5, \qquad y = 2(1.5) - 1 = 2\rule[-2.2em]{0pt}{0pt}$$
    Intersection: **`(1.5, 2)`** (check: `−2(1.5) + 5 = 2`, verified) `[2 marks]`.

### Section 7 — Solutions (Three Geometric Cases & Ghanaian Real-Life Problems)

31. (a) Line `AB`: `m = (−2 − 10)/(−6 − 0) = −12/(−6) = 2`; `y`-intercept `10` → **`y = 2x + 10`** `[1.5 marks]`.
    Line `CD`: `m = (−11 − 3)/(−3 − 4) = −14/(−7) = 2`; `3 = 2(4) + c → c = −5` → **`y = 2x − 5`** `[1.5 marks]`.
    (b) Lines `AB` and `CD` are **parallel lines** (`m₁ = m₂ = 2`, `c₁ = 10 ≠ c₂ = −5`) `[1 mark]`. Because parallel lines never meet, their simultaneous system has **no solution (`0` solutions)** `[1 mark]`.
    (c) Substitute `x = −2`: on `AB`, `y = 2(−2) + 10 = 6` → **`P(−2, 6)`** `[1 mark]`; on `CD`, `y = 2(−2) − 5 = −9` → **`Q(−2, −9)`** `[1 mark]`.
32. (a) `2x + y = 5 → y = −2x + 5`; `6x + 3y = 15 → y = −2x + 5`. Same gradient (`−2`) and same intercept (`5`) → **Infinitely many solutions (coincident lines)** `[2 marks]`.
    (b) `3x − y = 4 → y = 3x − 4`; `6x − 2y = 10 → y = 3x − 5`. Same gradient (`3`), different intercepts (`−4 ≠ −5`) → **No solution (parallel lines)** `[2 marks]`.
    (c) `x + 2y = 7 → y = −0.5x + 3.5` (`m₁ = −0.5`); `3x − y = 7 → y = 3x − 7` (`m₂ = 3`). Since `m₁ ≠ m₂` → **Unique solution** `[1 mark]`: substitute `y = 3x − 7` into `x + 2y = 7`: `x + 2(3x − 7) = 7 → 7x − 14 = 7 → 7x = 21 → x = 3`, `y = 3(3) − 7 = 2` → **`(3, 2)`** `[1 mark]`.
33. (a) Table (`[2 marks]`):

    | `x` (meat pies) | `0` | `3` | `6` | **`9`** | `12` | `15` |
    | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
    | Cost `C = 5x + 45` (`GH₵`) | `45` | `60` | `75` | **`90`** | `105` | `120` |
    | Revenue `R = 10x` (`GH₵`) | `0` | `30` | `60` | **`90`** | `120` | `150` |

    (b) Break-even point: **`(9, 90)`** (`10x = 5x + 45 → 5x = 45 → x = 9` pies, `GH₵ 90.00`) `[2 marks]`.
    (c) At `x = 15`: Profit `= 150 − 120 =` **`GH₵ 30.00`** `[1 mark]`. At `x = 6`: Loss `= 75 − 60 =` **`GH₵ 15.00`** `[1 mark]`.
34. (a) Equate `50x = 30x + 120 → 20x = 120 →` **`x = 6` tanks** `[2 marks]`; cost `y = 50(6) =` **`GH₵ 300.00`** (check: `30(6) + 120 = 300`, verified) `[1 mark]`.
    (b) For `9` tanks: Service X `= 50(9) = GH₵ 450.00`; Service Y `= 30(9) + 120 = 270 + 120 = GH₵ 390.00` `[1 mark]`. **Service Y** is cheaper by `450 − 390 =` **`GH₵ 60.00`** `[1 mark]`.
35. (a) Tables (`[2 marks]`):

    | `t` (hours after `8:00 a.m.`) | `0` | `1` | **`2`** | `3` |
    | :---: | :---: | :---: | :---: | :---: |
    | Kwame: `d = 10t` (km) | `0` | `10` | **`20`** | `30` |
    | Esi: `d = 4t + 12` (km) | `12` | `16` | **`20`** | `24` |

    (b) Equate `10t = 4t + 12 → 6t = 12 → t = 2` hours, `d = 10(2) = 20 km` → intersection **`(2, 20)`** `[2 marks]`. Clock time: `8:00 a.m. + 2 hours =` **`10:00 a.m.`**, at **`20 km`** from Cape Coast `[1 mark]`.

### Section 8 — Solutions (Integrated Applications & Spiral Review)

36. (a) Substitute `(3, 2)` into both equations:
    - `a(3) + 2 = 11 → 3a = 9 →` **`a = 3`** `[1.5 marks]`.
    - `2(3) − b(2) = 4 → 6 − 2b = 4 → 2b = 2 →` **`b = 1`** `[1.5 marks]`.
    (b) Line 1: `3x + y = 11 →` **`y = −3x + 11`** (`m₁ = −3`); Line 2: `2x − y = 4 →` **`y = 2x − 4`** (`m₂ = 2`) `[1 mark]`. Since `−3 ≠ 2` (`m₁ ≠ m₂`), the intersection `(3, 2)` is unique (verified) `[1 mark]`.
37. `[Review]` Convert `1¼ = 5/4` and invert the divisor `14/15` to `15/14` `[1 mark]`:
    $$\frac{2}{3} \times \frac{5}{4} + \frac{2}{5} \times \frac{15}{14} = \frac{5}{6} + \frac{3}{7} = \frac{35 + 18}{42} = \frac{53}{42} = 1\frac{11}{42}\rule[-2.2em]{0pt}{0pt}$$
    `[3 marks — products 5/6 & 3/7 = 1, common denominator 42 = 1, final mixed number 1 11/42 = 1]`.
38. `[Review]` Regular pay `= 8 × GH₵ 8.25 = GH₵ 66.00` `[1 mark]`. Overtime rate `= 1.5 × GH₵ 8.25 = GH₵ 12.375/h`; overtime pay for `4` hours `= 4 × 12.375 = GH₵ 49.50` `[2 marks]`. Total daily pay `= 66.00 + 49.50 =` **`GH₵ 115.50`** `[1 mark]`.
39. `[Review]`
    (a) Common binomial factor `(x + y)`: `(x + y)[(2m − n) − m] =` **`(x + y)(m − n)`** `[2 marks]`.
    (b) Factorise by grouping: `(xy + 5x) + (2y + 10) = x(y + 5) + 2(y + 5) =` **`(x + 2)(y + 5)`** `[2 marks]`.
40. `[Review]` Multiply every term by `3x` (note `x ≠ 0`) to clear denominators `[1 mark]`:
    $$4 = 21x - 9 \implies 21x = 4 + 9 = 13 \implies x = \frac{13}{21}\rule[-2.2em]{0pt}{0pt}$$
    `[3 marks — clearing denominators = 1, collecting 21x = 13 = 1, exact lowest-terms fraction 13/21 = 1]`. Quick check: `4/(3 × 13/21) = 4/(13/7) = 28/13`, and `7 − 3/(13/21) = 7 − 63/13 = (91 − 63)/13 = 28/13` (verified).

---

*Lesson prepared under `Mathematics/Rules.md` — plain British English, LaTeX-typeset equations, 300 DPI TikZ figures, authentic BECE/Mock bank coverage, and full workings verified computationally with SymPy.*
