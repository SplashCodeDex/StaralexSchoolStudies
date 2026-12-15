# Strand 2: Algebra
## Sub-strand 2: Algebraic Expressions
### Lesson 2: Change of Subject of Formulae and Quadratic Factorisation

---

## 1. Curriculum Standard, Scope, and Question Bank Coverage

- **Strand:** 2 — Algebra
- **Sub-strand:** 2 — Algebraic Expressions
- **Content Standard:** `B9.2.2.1` — Demonstrate an understanding of (i) change of subject, (ii) substituting values to evaluate expressions, and (iii) factorising expressions that have a simple binomial as a factor.
- **Indicators Covered:**
  - **B9.2.2.1.1** — Perform change of subject of a given formula and use it to solve problems (linear, fractional, reciprocal, radical, and geometry formulae).
  - **B9.2.2.1.3** — Factorise algebraic expressions completely: common monomial factors (HCF), common binomial factors, four-term grouping, difference of two squares ($a^2 - b^2$), and quadratic trinomials ($x^2 + bx + c$ and $ax^2 + bx + c$).
- **How this builds on Lesson 1:** Lesson 1 (`Lesson_01_Algebraic_Expressions_and_Modelling`) taught substitution, collecting like terms, expanding brackets, and translating word problems into algebraic expressions. This lesson completes Sub-strand 2 by teaching the **two inverse power-tools of Grade 9 Algebra**: **rearranging formulae** and **factorising expressions** — skills that also unite directly whenever a target subject appears twice in a formula!
- **Honest BECE Question Bank Coverage (`catalog.db` audit):**
  - Across Sub-strand `Algebraic Expressions` (`B7–B9.2.2.1`), `261` items are tagged (`5` under `B9.2.2.1.1` and `23` under `B9.2.2.1.3`).
  - Searching the entire `3,410`-question Mathematics bank (since several older change-of-subject and factorisation items were auto-tagged under `B7.1.4.1.3`, `B7.2.2`, and `B8.2.2.1.4`) yields **`14` non-marking-scheme Change-of-Subject items** (`9` clean, uncorrupted past questions) and **`28` non-marking-scheme Factorisation items** (heavy on HCF, common binomials, and 4-term grouping, plus `2` quadratic trinomial items `Q_1d7f8996329f` and `Q_545fc6c6c288`), alongside **`0` standalone Difference-of-Two-Squares items**.
  - Accordingly, this lesson integrates **19 authentic BECE/mock past questions** directly into the exercise battery (plus 6 more inside Worked Examples, while avoiding an OCR-corrupted 1991 item `Q_6d4ee3191139` whose sign was mis-scanned) and fills the Difference-of-Two-Squares, Quadratic Trinomial, and Geometry Formula gaps with authentic NaCCA-aligned items to reach the full **`8 × 5 = 40` exercise quota**.
- **Exercise Quota:** **8 exercise sections × 5 questions = 40 questions** (`15` Paper 1 Objective MCQs + `25` Paper 2 Structured questions with `[marks]`), including **`15%` spiral review (`6/40` questions tagged `[Review]`)** from earlier Grade 9 Strand 1 and Strand 2 lessons, plus complete step-by-step worked solutions.

---

## 2. Preamble — Rearranging Recipes and "Un-Expanding" Brackets

Think of two everyday habits that work in reverse:

1. **Change of Subject is like unwrapping a parcel:** Suppose you wrap a book in paper, tie a ribbon around it, and place it inside a box. To get the book back out, you must undo the steps in **exact reverse order**: open the box first, untie the ribbon second, remove the paper last! In algebra, a formula like $h = \frac{3x + 1}{2}$ wraps $x$ with $\times 3$, then $+ 1$, then $\div 2$. To make $x$ the subject, we unwrap it in reverse: $\times 2$, then $- 1$, then $\div 3$.
2. **Factorising is the exact opposite of expanding brackets:** Earlier you learned that multiplying out $4b(3a + 4)$ gives $12ab + 16b$, and multiplying out $(x + 2)(x + 3)$ gives $x^2 + 5x + 6$. **Factorising** simply runs that movie backwards — turning a sum or difference of terms back into a **product of factors in brackets**!

$$\text{Expanding:} \quad (x + 2)(x + 3) \;\longrightarrow\; x^2 + 5x + 6$$
$$\text{Factorising:} \quad x^2 + 5x + 6 \;\longrightarrow\; (x + 2)(x + 3)$$

### Words to Know First (Plain-English Algebra Glossary)

| Term | Plain-English Meaning | Example |
| :--- | :--- | :--- |
| **Formula** | An algebraic rule (equation) linking two or more variables. | $A = \pi r^2$, $V = \pi r^2 h$, $P = 2(l + w)$ |
| **Subject of a formula** | The single letter standing **completely alone** on one side of the $=$ sign (with coefficient $+1$ and power $1$, and NOT appearing on the other side). | In $A = \frac{1}{2}bh$, **$A$** is the subject. |
| **Change of subject** | Rearranging a formula using inverse operations so a **different** letter stands alone on one side. | Making $h$ the subject: $h = \frac{2A}{b}$. |
| **Inverse operation** | An operation that completely cancels another operation. | $+$ cancels $-$; $\times$ cancels $\div$; squaring ($x^2$) cancels square root ($\sqrt{x}$). |
| **Reciprocal** | "$1$ divided by a quantity" (flipping a fraction upside down). | The reciprocal of $\frac{a}{b}$ is $\frac{b}{a}$. |
| **Factorise** | Rewrite an expression as a **product** (multiplication) of its factors, using brackets. | $12ab + 16b = 4b(3a + 4)$ |
| **Factorise completely** | Keep pulling out common factors until **no bracket can be factorised any further**. | $-6x + 12 = -6(x - 2)$ *(NOT $-3(2x - 4)$!)* |
| **HCF (Highest Common Factor)** | The largest number and highest shared letter powers that divide evenly into every term. | HCF of $3a^2b$ and $9ab^2$ is $3ab$. |
| **Binomial** | An algebraic expression with **two** unlike terms joined by $+$ or $-$. | $(2a - b)$, $(x + 3)$, $(3r + 2t)$ |
| **Trinomial** | An algebraic expression with **three** unlike terms. | $x^2 - 5x + 6$ or $5x^2 - 18x - 8$ |
| **Quadratic expression** | A polynomial whose highest power of the variable is **$2$** ($ax^2 + bx + c$, where $a \ne 0$). | $x^2 - 9$, $x^2 - 5x + 6$, $5x^2 - 18x - 8$ |
| **Difference of two squares** | One perfect square **minus** another perfect square: $a^2 - b^2 = (a + b)(a - b)$. | $9x^2 - 16y^2 = (3x + 4y)(3x - 4y)$ |

---

## 3. Change of Subject of Formulae (`B9.2.2.1.1`)

To make a chosen letter the **subject**, you treat all other letters just like ordinary numbers and apply the **same inverse operation to both sides** of the equation until your target letter stands completely alone.

### 3.1 The "Wrap and Unwrap" Rule (Reverse BODMAS)

![Figure 1: Wrap-and-unwrap inverse-operations flowchart for making x the subject of h = (3x + 1)/2](diagrams/change_of_subject_inverse_ladder.png)

Look at **Figure 1**. To make $x$ the subject of $h = \dfrac{3x + 1}{2}$:
1. Notice the **last** operation done to $3x + 1$ was dividing by $2$ → **multiply both sides by $2$** first: $2h = 3x + 1$.
2. Undo $+ 1$ → **subtract $1$ from both sides**: $2h - 1 = 3x$.
3. Undo $\times 3$ → **divide both sides by $3$**: $x = \dfrac{2h - 1}{3}$.

### 3.2 Five BECE Change-of-Subject Patterns You Must Master

| Pattern | Example Formula | Target | Key Move (Do This First!) | Final Rearranged Formula |
| :--- | :--- | :---: | :--- | :--- |
| **1. Linear / Brackets** | $2n + 5 = 7a$ | $n$ | Isolate the term with $n$, then divide by its coefficient. | $n = \dfrac{7a - 5}{2} = \dfrac{1}{2}(7a - 5)$ |
| **2. Fractions** | $p = \dfrac{r - 4y}{3}$ | $y$ | **Clear the denominator** first (multiply both sides by $3$). | $y = \dfrac{r - 3p}{4} = \dfrac{1}{4}(r - 3p)$ |
| **3. Powers & Roots** | $\dfrac{1}{n} = \sqrt{\dfrac{k^2 + a^2}{hg}}$ | $k$ | **Square both sides** to remove $\sqrt{\phantom{x}}$, clear denominator, isolate $k^2$, then take $\sqrt{\phantom{x}}$. | $k = \pm\sqrt{\dfrac{hg}{n^2} - a^2}$ |
| **4. Reciprocals** | $\dfrac{1}{a} = \dfrac{1}{b} - \dfrac{1}{c}$ | $a$ | **Combine the right-hand side into ONE single fraction FIRST**, then invert both sides! | $a = \dfrac{bc}{c - b}$ |
| **5. Target Appears Twice!** | $y = \dfrac{r + p}{r - p}$ | $p$ | Clear denominator, expand, **collect all $p$-terms on one side**, **factorise $p$ out**, then divide! | $p = \dfrac{r(y - 1)}{y + 1}$ |

> **Critical Reciprocal Trap to Avoid Forever!**  
> Given $\dfrac{1}{a} = \dfrac{1}{b} - \dfrac{1}{c}$, students often flip each fraction individually and write $a = b - c$. **THAT IS WRONG!**  
> Test with numbers: $\frac{1}{6} = \frac{1}{2} - \frac{1}{3}$ is true, yet $6 \ne 2 - 3$!  
> **Correct rule:** Always merge the fractions into **one single fraction** ($\frac{1}{a} = \frac{c - b}{bc}$) **before** flipping both sides upside down ($a = \frac{bc}{c - b}$)!

### 3.3 Applying Change of Subject to Geometry Formulae

In BECE Paper 2, you are often given a shape's **Area** or **Volume** and asked to find a missing length, radius, or height. Always write the standard formula first, **change the subject** to the unknown letter, and *then* substitute the numbers!

![Figure 2: Triangle (Area = 54 cm^2, base = 18 cm) and cylinder (Volume = 330 cm^3, diameter = 10 cm) for finding unknown height h by change of subject](diagrams/formula_rearrangement_geometry_shapes.png)

Look at **Figure 2** (from official NaCCA `B9.2.2.1.1` E.g.2):
- For the **triangle** ($A = \frac{1}{2}bh$): Multiply by $2$ → $2A = bh$ → divide by $b$ → **$h = \dfrac{2A}{b}$**. Substituting $A = 54$ and $b = 18$ gives $h = \dfrac{2 \times 54}{18} = \mathbf{6\text{ cm}}$.
- For the **cylinder** ($V = \pi r^2 h$): Notice the figure gives **diameter $d = 10\text{ cm}$**, so first halve it to get **radius $r = 5\text{ cm}$**! Divide by $\pi r^2$ → **$h = \dfrac{V}{\pi r^2}$**. With $V = 330$, $\pi = \frac{22}{7}$, and $r = 5$:
  $$h = \frac{330}{\frac{22}{7} \times 5^2} = \frac{330 \times 7}{22 \times 25} = \frac{15 \times 7}{25} = \frac{21}{5} = \mathbf{4.2\text{ cm}}$$

---

## 4. Factorisation — Common Factors, Simple Binomials, and Grouping (`B9.2.2.1.3`)

### 4.1 Type 1 — Taking Out the Highest Common Factor (HCF)

Look at every term in the expression and pull out the **largest** number AND the **lowest shared power** of every common letter:
1. $3x + 4xy$: Common factor is $x \implies \mathbf{x(3 + 4y)}$.
2. $12ab + 16b$: HCF of $12$ and $16$ is $4$; common letter is $b \implies \mathbf{4b(3a + 4)}$.
3. $3a^2b - 9ab^2$: HCF of $3$ and $9$ is $3$; lowest power of $a$ is $a^1$; lowest power of $b$ is $b^1 \implies \mathbf{3ab(a - 3b)}$.
4. **Watch the negative-sign flip!** In $-13xy + 39x$, factoring out $-13x$ flips the second sign from $+$ to $-$:
   $$-13xy + 39x = \mathbf{-13x(y - 3)}$$
   *(Always check by expanding: $-13x \times y = -13xy$ and $-13x \times (-3) = +39x$ ✓!)*
5. **Always factorise COMPLETELY:** Writing $-6x + 12 = -3(2x - 4)$ is **incomplete** because $(2x - 4)$ still has a factor of $2$ hiding inside! Pull out the full HCF, $-6$:
   $$-6x + 12 = \mathbf{-6(x - 2)} \quad \text{(or } 6(2 - x)\text{)}$$

### 4.2 Type 2 — Common Binomial Factor

Sometimes the shared factor is not a single term, but an **entire bracket**! Treat the whole bracket like a single symbol $\Box$:

$$\text{In } (2a - b)(3r + 2t) - 2r(2a - b), \quad \text{the bracket } (2a - b) \text{ appears in BOTH terms!}$$

Pull $(2a - b)$ out to the front and put everything left over into a second bracket:

$$(2a - b)\big[(3r + 2t) - 2r\big] = (2a - b)(3r - 2r + 2t) = \mathbf{(2a - b)(r + 2t)}$$

### 4.3 Type 3 — Factorisation by Grouping (Four Terms)

When an expression has **four terms** with no single factor common to all four, split it into **two pairs**, factorise each pair separately, and pull out the matching bracket!

**Four Golden Grouping Steps** (illustrated on $3ax + 6a - x - 2$):
1. **Group into two pairs:** $(3ax + 6a) + (-x - 2)$.
2. **Factorise Pair 1:** $3a(x + 2)$.
3. **Factorise Pair 2 so the EXACT SAME bracket appears:** Pull out $-1$ from $-x - 2$ to get $-1(x + 2)$. *(Watch that sign flip: $-1 \times (+2) = -2$!)*
4. **Pull out the common binomial $(x + 2)$:**
   $$3a(x + 2) - 1(x + 2) = \mathbf{(3a - 1)(x + 2)}$$

> **Pro Tip for Grouping:** If a 4-term expression shares a numerical HCF across all 4 terms (like $2pq + 6p - 6q - 18$), **factor out the HCF ($2$) FIRST**, then group the smaller numbers inside! And if the first two terms share nothing, simply **swap the middle two terms** so partners sit next to each other.

---

## 5. Quadratic Factorisation — Difference of Two Squares & Trinomials

### 5.1 Type 4 — Difference of Two Squares: $a^2 - b^2 = (a + b)(a - b)$

Whenever you see **one perfect square MINUS another perfect square** (and no middle term!), it always splits into two conjugate brackets: one with $+$ and one with $-$.

$$a^2 - b^2 = (a + b)(a - b)$$

![Figure 3: Geometric area proof showing why a^2 - b^2 equals (a + b)(a - b)](diagrams/difference_of_squares_area_proof.png)

Look at **Figure 3**. Cutting a small $b \times b$ square from a large $a \times a$ square leaves area $a^2 - b^2$. Rotating Piece 2 and placing it next to Piece 1 forms a single rectangle of width $(a + b)$ and height $(a - b)$, proving visually that **$a^2 - b^2 = (a + b)(a - b)$**!

**How to apply it cleanly:**
1. Rewrite each term as $(\text{something})^2$:
   - $x^2 - 49 = (x)^2 - (7)^2 = \mathbf{(x + 7)(x - 7)}$.
   - $9x^2 - 16y^2 = (3x)^2 - (4y)^2 = \mathbf{(3x + 4y)(3x - 4y)}$.
2. **Check for HCF first!** At first glance $2x^2 - 18$ does not look like perfect squares ($2$ and $18$ are not square numbers), *until* you take out the HCF $2$:
   $$2x^2 - 18 = 2(x^2 - 9) = \mathbf{2(x + 3)(x - 3)}$$
3. **Mental arithmetic superpower:** $56^2 - 44^2 = (56 + 44)(56 - 44) = 100 \times 12 = \mathbf{1{,}200}$!
4. **Warning — Sum of Two Squares:** $x^2 + 9$ has a **$+$** sign, NOT a minus sign. A **sum of two squares** ($a^2 + b^2$) **cannot** be factorised using real numbers! *(Check: $(x+3)(x+3) = x^2 + 6x + 9 \ne x^2 + 9$.)*

### 5.2 Type 5 — Monic Quadratic Trinomials ($x^2 + bx + c$)

When the coefficient of $x^2$ is **$1$** (called a **monic** quadratic), look for **two numbers $p$ and $q$** such that:

$$p + q = b \quad (\text{Sum = middle coefficient}) \qquad \text{and} \qquad p \times q = c \quad (\text{Product = constant term})$$

Then immediately write:

$$x^2 + bx + c = (x + p)(x + q)$$

**Quick Sign-Selection Table (Never Guess Signs Again!):**

| Expression Form | Product $c$ | Sum $b$ | Signs of $p$ and $q$ | Example |
| :--- | :---: | :---: | :--- | :--- |
| $x^2 + bx + c$ | Positive ($+$) | Positive ($+$) | **Both positive** ($+, +$) | $x^2 + 5x + 6 = (x + 2)(x + 3)$ |
| $x^2 - bx + c$ | Positive ($+$) | Negative ($-$) | **Both negative** ($-, -$) | $x^2 - 5x + 6 = (x - 2)(x - 3)$ |
| $x^2 + bx - c$ | Negative ($-$) | Positive ($+$) | **Opposite signs**; larger magnitude is **$+$** | $x^2 + 3x - 28 = (x + 7)(x - 4)$ |
| $x^2 - bx - c$ | Negative ($-$) | Negative ($-$) | **Opposite signs**; larger magnitude is **$-$** | $x^2 - 2x - 24 = (x - 6)(x + 4)$ |

### 5.3 Type 6 — Non-Monic Quadratic Trinomials ($ax^2 + bx + c$, where $a \ne 1$)

When the coefficient of $x^2$ is NOT $1$ (such as $5x^2 - 18x - 8$), use the rock-solid **AC-Splitting & Grouping Method**:

1. **Check for a common HCF** across $a, b, c$ first (pull it out if one exists!).
2. **Multiply $a \times c$:** For $5x^2 - 18x - 8$, $a \times c = 5 \times (-8) = -40$.
3. **Find two numbers** that **multiply to $ac$** ($-40$) and **add to $b$** ($-18$): here **$-20$** and **$+2$** *(check: $-20 \times 2 = -40$ and $-20 + 2 = -18$ ✓)*.
4. **Split the middle term** $-18x$ into $-20x + 2x$ and **factorise by grouping**:
   $$5x^2 - 18x - 8 = 5x^2 - 20x + 2x - 8 = 5x(x - 4) + 2(x - 4) = \mathbf{(x - 4)(5x + 2)}$$

![Figure 4: Algebraic area box models for factorising monic x^2 + 5x + 6 and non-monic 5x^2 - 18x - 8](diagrams/quadratic_trinomial_area_box.png)

Look at **Figure 4**! In both boxes, the four inner rectangles represent the four split terms before collecting like terms along the diagonal, and the outside edges give the exact two binomial factors!

> **The 4-Step Master Factorisation Checklist (Use on EVERY Exam Question!):**
> 1. **HCF first?** Pull out the greatest common number and letter powers before doing anything else.
> 2. **Count the terms left inside:**
>    - **2 terms:** Check for **Difference of Two Squares** $a^2 - b^2 = (a + b)(a - b)$.
>    - **3 terms:** Use **Sum–Product** ($a = 1$) or **AC-Splitting** ($a \ne 1$).
>    - **4 terms:** Split into two pairs and **Factorise by Grouping**.
> 3. **Check every bracket:** Can any bracket factorise even further?
> 4. **Multiply back mentally** to guarantee $100\%$ accuracy!

---

## 6. Sixteen Fully Worked Examples

### Example 1 — Basic Change of Subject (NaCCA `B9.2.2.1.1` E.g.1(1)–(3))
Make $x$ the subject of each formula: (a) $q = x + 7$, (b) $r = x - 3$, (c) $5x = s$.

**Solution:**
- **(a)** Subtract $7$ from both sides: $\mathbf{x = q - 7}$.
- **(b)** Add $3$ to both sides: $\mathbf{x = r + 3}$.
- **(c)** Divide both sides by $5$: $\mathbf{x = \dfrac{s}{5}}$.

---

### Example 2 — Two-Step Fractional Formula (NaCCA `B9.2.2.1.1` E.g.1(4); see Figure 1)
Make $x$ the subject of $\dfrac{3x + 1}{2} = h$.

**Solution:**
1. Multiply both sides by $2$: $3x + 1 = 2h$.
2. Subtract $1$ from both sides: $3x = 2h - 1$.
3. Divide both sides by $3$:
   $$x = \mathbf{\frac{2h - 1}{3}}$$

---

### Example 3 — Change of Subject with Geometry (NaCCA `B9.2.2.1.1` E.g.2(i))
The area of a rectangle is $A = lw$. Rearrange to make $w$ the subject, and find $w$ when $A = 24\text{ cm}^2$ and $l = 8\text{ cm}$.

**Solution:**
- Divide both sides of $A = lw$ by $l$:
  $$w = \frac{A}{l}$$
- Substitute $A = 24$ and $l = 8$: $w = \frac{24}{8} = \mathbf{3\text{ cm}}$.

---

### Example 4 — Change of Subject with Square Roots (Physics Pendulum Style)
Make $L$ the subject of $T = 2\pi\sqrt{\dfrac{L}{g}}$.

**Solution:**
1. Isolate the square root by dividing both sides by $2\pi$:
   $$\frac{T}{2\pi} = \sqrt{\frac{L}{g}}$$
2. Square both sides to remove the root:
   $$\frac{T^2}{4\pi^2} = \frac{L}{g}$$
3. Multiply both sides by $g$:
   $$L = \mathbf{\frac{gT^2}{4\pi^2}}$$

---

### Example 5 — Subject Appearing Twice (Collecting & Factorising)
Make $x$ the subject of $ax + c = bx + d$.

**Solution:**
1. Collect all terms containing $x$ on the left, and all other terms on the right:
   $$ax - bx = d - c$$
2. **Factorise $x$ out** on the left:
   $$x(a - b) = d - c$$
3. Divide both sides by $(a - b)$:
   $$x = \mathbf{\frac{d - c}{a - b}}$$

---

### Example 6 — Reciprocal Formula (Lens / Resistor Formula)
Make $u$ the subject of $\dfrac{1}{f} = \dfrac{1}{u} + \dfrac{1}{v}$.

**Solution:**
1. Isolate $\dfrac{1}{u}$:
   $$\frac{1}{u} = \frac{1}{f} - \frac{1}{v}$$
2. Combine the right side into **one single fraction** (common denominator $fv$):
   $$\frac{1}{u} = \frac{v - f}{fv}$$
3. Invert (flip) both sides:
   $$u = \mathbf{\frac{fv}{v - f}}$$

---

### Example 7 — HCF Monomial Factorisation (Authentic BECE 2005 `Q_044060141dfe`)
Factorise completely: $4ab^2 - 20ba^2$.

**Solution:**
- Numerical HCF of $4$ and $20$ is $4$.
- Shared letter powers: $a^1$ and $b^1$, so total HCF $= 4ab$.
- Divide each term by $4ab$: $\frac{4ab^2}{4ab} = b$ and $\frac{-20a^2b}{4ab} = -5a$.
  $$4ab^2 - 20ba^2 = \mathbf{4ab(b - 5a)}$$

---

### Example 8 — NaCCA Common Factor with Sign Flip (`B9.2.2.1.3` E.g.(i)–(ii))
Factorise completely: (a) $3x + 4xy$, (b) $12ab + 16b$.

**Solution:**
- **(a)** HCF is $x$: $3x + 4xy = \mathbf{x(3 + 4y)}$.
- **(b)** HCF is $4b$: $12ab + 16b = \mathbf{4b(3a + 4)}$.

---

### Example 9 — Grouping (All Positive Terms — Authentic BECE 2010 `Q_5263f53e4504` & 2009 `Q_84b5176d440e`)
Factorise completely: (a) $xy + 5x + 2y + 10$, (b) $ax + 3x + a + 3$.

**Solution:**
- **(a)** Group $(xy + 5x) + (2y + 10) = x(y + 5) + 2(y + 5) = \mathbf{(x + 2)(y + 5)}$.
- **(b)** Group $(ax + 3x) + (a + 3) = x(a + 3) + 1(a + 3) = \mathbf{(a + 3)(x + 1)}$. *(Never forget the invisible coefficient **$1$** in $+1(a + 3)$!)*

---

### Example 10 — Grouping with Negative Middle Term (Authentic Bank `Q_320571246dcd` & `Q_1e30e6003169`)
Factorise completely: (a) $3ax + 6a - x - 2$, (b) $xy - xm - my + m^2$.

**Solution:**
- **(a)** Group $(3ax + 6a) + (-x - 2) = 3a(x + 2) - 1(x + 2) = \mathbf{(3a - 1)(x + 2)}$.
- **(b)** Group $(xy - xm) + (-my + m^2) = x(y - m) - m(y - m) = \mathbf{(x - m)(y - m)}$. *(Check: $-m \times (-m) = +m^2$ ✓.)*

---

### Example 11 — Grouping with Larger Coefficients (Authentic BECE 2006 `Q_19c1c56803b2`)
Factorise completely: $22ab - 11ac + 6rb - 3rc$.

**Solution:**
1. Pair 1: $22ab - 11ac = 11a(2b - c)$.
2. Pair 2: $+6rb - 3rc = +3r(2b - c)$.
3. Pull out the common binomial $(2b - c)$:
   $$11a(2b - c) + 3r(2b - c) = \mathbf{(2b - c)(11a + 3r)}$$

---

### Example 12 — Difference of Two Squares (Standard & With HCF)
Factorise completely: (a) $4x^2 - 81$, (b) $3p^2 - 48q^2$.

**Solution:**
- **(a)** Write as squares: $(2x)^2 - 9^2 = \mathbf{(2x + 9)(2x - 9)}$.
- **(b)** Pull out HCF $3$ first: $3(p^2 - 16q^2) = 3\big[(p)^2 - (4q)^2\big] = \mathbf{3(p + 4q)(p - 4q)}$.

---

### Example 13 — Fast Mental Arithmetic via Difference of Two Squares
Without using a calculator, evaluate $75^2 - 25^2$.

**Solution:**
$$75^2 - 25^2 = (75 + 25)(75 - 25) = 100 \times 50 = \mathbf{5{,}000}$$

---

### Example 14 — Monic Quadratic Trinomials (All Four Sign Patterns)
Factorise: (a) $x^2 + 7x + 12$, (b) $x^2 - 7x + 10$, (c) $x^2 + 2x - 15$, (d) $x^2 - 4x - 21$.

**Solution:**
- **(a)** Sum $= +7$, Product $= +12 \to +3, +4 \implies \mathbf{(x + 3)(x + 4)}$.
- **(b)** Sum $= -7$, Product $= +10 \to -2, -5 \implies \mathbf{(x - 2)(x - 5)}$.
- **(c)** Sum $= +2$, Product $= -15 \to +5, -3 \implies \mathbf{(x + 5)(x - 3)}$.
- **(d)** Sum $= -4$, Product $= -21 \to -7, +3 \implies \mathbf{(x - 7)(x + 3)}$.

---

### Example 15 — Non-Monic Quadratic Trinomial (AC-Splitting Method)
Factorise completely: $2x^2 - 5x - 12$.

**Solution:**
1. Compute $ac = 2 \times (-12) = -24$.
2. Find two factors of $-24$ that add to $-5$: **$-8$** and **$+3$** *(check: $-8 \times 3 = -24$, $-8 + 3 = -5$ ✓)*.
3. Split the middle term and group:
   $$2x^2 - 8x + 3x - 12 = 2x(x - 4) + 3(x - 4) = \mathbf{(2x + 3)(x - 4)}$$

---

### Example 16 — Simplifying an Algebraic Fraction by Factorising
Simplify $\dfrac{x^2 - 9}{x^2 + 5x + 6}$ *(where $x \ne -3, -2$)*.

**Solution:**
1. Factorise numerator (difference of two squares): $x^2 - 9 = (x + 3)(x - 3)$.
2. Factorise denominator (monic trinomial): $x^2 + 5x + 6 = (x + 3)(x + 2)$.
3. Cancel the common factor $(x + 3)$:
   $$\frac{(x + 3)(x - 3)}{(x + 3)(x + 2)} = \mathbf{\frac{x - 3}{x + 2}}$$

---

## 7. Comprehensive Exercise Battery (8 Sections × 5 Questions = 40 Questions)

*Sections 1–3 follow **Paper 1 Objective** format (choose A–D). Sections 4–8 follow **Paper 2 Structured** format with mark allocations. Items tagged `[Review]` revisit earlier Grade 9 lessons (`15%` spiral review).*

### Exercise 1 — Paper 1 Objective: Change of Subject (Linear, Fractions & Repeated Subject)

**1.1** *(Authentic Bank `Q_b465b3cbaef4`)* Make $h$ the subject of the relation $V = \pi r^2 h$.  
**A.** $h = (\pi r^2)^2$  |  **B.** $h = \dfrac{V}{\pi r^2}$  |  **C.** $h = \sqrt{\pi r^2}$  |  **D.** $h = \dfrac{\pi r^2}{V}$

**1.2** *(Authentic BECE 1997 `Q_006ad7788ca3`)* Make $n$ the subject of the relation $2n + 5 = 7a$.  
**A.** $n = \frac{1}{2}(7a + 5)$  |  **B.** $n = \frac{1}{2}(7a - 5)$  |  **C.** $n = 2(7a + 5)$  |  **D.** $n = 2(7a - 5)$

**1.3** *(Authentic Bank `Q_e52aaa34d72f`)* Make $y$ the subject of the relation $p = \dfrac{r - 4y}{3}$.  
**A.** $y = \frac{1}{4}(r + 3p)$  |  **B.** $y = \frac{1}{4}(r + p)$  |  **C.** $y = \frac{1}{4}(r - 3p)$  |  **D.** $y = \frac{1}{4}(3p - r)$

**1.4** *(Authentic BECE 2023 `Q_48c0fce6306d`)* Make $t$ the subject of the relation $m = \dfrac{2(b - t)}{c}$.  
**A.** $t = \frac{b}{2} - \frac{mc}{2}$  |  **B.** $t = \frac{mc}{2} + b$  |  **C.** $t = b - \frac{mc}{2}$  |  **D.** $t = b - mc$

**1.5** *(Authentic Bank `Q_a54c4ba311e4`)* Make $p$ the subject of the relation $y = \dfrac{r + p}{r - p}$.  
**A.** $p = \dfrac{2r - y}{r + y}$  |  **B.** $p = \dfrac{ry - 1}{y + 1}$  |  **C.** $p = \dfrac{r(y - 1)}{y + 1}$  |  **D.** $p = \dfrac{ry}{y + 1}$

---

### Exercise 2 — Paper 1 Objective: Reciprocal Formulae & Common-Factor Factorisation

**2.1** *(Authentic Bank `Q_4c4d89de083f`)* Make $a$ the subject of the relation $\dfrac{1}{a} = \dfrac{1}{b} - \dfrac{1}{c}$.  
**A.** $a = \dfrac{bc}{c - b}$  |  **B.** $a = \dfrac{c - b}{bc}$  |  **C.** $a = \dfrac{bc}{c + b}$  |  **D.** $a = \dfrac{c + b}{bc}$

**2.2** *(Authentic Bank `Q_dc739f258464`)* Make $Z$ the subject of the relation $\dfrac{m}{t} + g = \dfrac{1}{Z}$.  
**A.** $Z = \dfrac{t}{m - tg}$  |  **B.** $Z = \dfrac{t}{m + tg}$  |  **C.** $Z = \dfrac{t}{tg - m}$  |  **D.** $Z = \dfrac{m + tg}{t}$

**2.3** *(Authentic Bank `Q_a06633c761ce`)* Make $w$ the subject of the relation $\dfrac{1}{y} = \dfrac{a}{x} + \dfrac{b}{w}$.  
**A.** $w = \dfrac{by}{x - ay}$  |  **B.** $w = \dfrac{by}{x + ay}$  |  **C.** $w = \dfrac{bxy}{x - ay}$  |  **D.** $w = \dfrac{bxy}{x + ay}$

**2.4** *(Authentic Bank `Q_d2a1d3ff3f17`)* Factorise completely: $3a^2b - 9ab^2$.  
**A.** $3ab(b - 3a)$  |  **B.** $3ab(a - 3b)$  |  **C.** $ab(3b - a)$  |  **D.** $ab(3a - b)$

**2.5** *(Authentic BECE 2023 `Q_348ec9fbe528`)* Factorise completely: $(2a - b)(3r + 2t) - 2r(2a - b)$.  
**A.** $(2a - b)(r - 2t)$  |  **B.** $(2a + b)(r + 2t)$  |  **C.** $(4a - 2b)(5r + 2t)$  |  **D.** $(2a - b)(r + 2t)$

---

### Exercise 3 — Paper 1 Objective: Grouping, Quadratic Trinomials & Difference of Two Squares

**3.1** *(Authentic BECE 2011 `Q_75226baf1f2e`)* Factorise completely: $b^2 + fb - mb - fm$.  
**A.** $(b - f)(b - m)$  |  **B.** $(b + f)(b - m)$  |  **C.** $(b + f)(m - b)$  |  **D.** $(b + f)(m + b)$

**3.2** *(Authentic Bank `Q_6140d46bb712`)* Factorise completely: $2pq + 6p - 6q - 18$.  
**A.** $2(p + 3)(q - 3)$  |  **B.** $2(p - 3)(q - 3)$  |  **C.** $2(p + 3)(q + 3)$  |  **D.** $2(p - 3)(q + 3)$

**3.3** *(Authentic BECE 1994 `Q_1d7f8996329f`)* Factorise: $x^2 - 5x + 6$.  
**A.** $(x + 3)(x - 2)$  |  **B.** $(x - 2)(x - 3)$  |  **C.** $(x + 1)(x - 6)$  |  **D.** $(x + 2)(x + 3)$

**3.4** *(Authentic Bank `Q_545fc6c6c288`)* Factorise completely: $5x^2 - 18x - 8$.  
**A.** $(x + 4)(5x + 2)$  |  **B.** $(x + 4)(5x - 2)$  |  **C.** $(x - 4)(5x - 2)$  |  **D.** $(x - 4)(5x + 2)$

**3.5** *(Difference of Two Squares Drill)* Factorise completely: $9x^2 - 16y^2$.  
**A.** $(9x - 16y)(9x + 16y)$  |  **B.** $(3x - 4y)^2$  |  **C.** $(3x - 4y)(3x + 4y)$  |  **D.** $(3x - 8y)(3x + 2y)$

---

### Exercise 4 — Paper 2 Structured: Visual Figures & Conceptual Proofs

**4.1** Look at **Figure 1** (the Wrap-and-Unwrap flowchart for $h = \frac{3x + 1}{2}$).  
(a) Explain why dividing by $3$ **before** subtracting $1$ from $2h$ gives an incorrect rearrangement. *(1 mark)*  
(b) List the reverse steps to make $x$ the subject of $3z = \dfrac{x}{4} + 1$ *(NaCCA `B9.2.2.1.1` E.g.1(5))*, and calculate $x$ when $z = 5$. *(3 marks)*

**4.2** Look at **Figure 2** *(NaCCA `B9.2.2.1.1` E.g.2(iii)–(iv))*.  
(a) Make $h$ the subject of the triangle area formula $A = \frac{1}{2}bh$, and find the height $h$ of the triangle with area $54\text{ cm}^2$ and base $18\text{ cm}$. *(2 marks)*  
(b) Make $h$ the subject of the cylinder volume formula $V = \pi r^2 h$, and find the height $h$ of the cylinder with volume $330\text{ cm}^3$ and diameter $10\text{ cm}$ *(take $\pi = \frac{22}{7}$)*. *(3 marks)*

**4.3** Look at **Figure 3** (Geometric proof of $a^2 - b^2$).  
(a) Explain how moving Piece 2 next to Piece 1 proves that $a^2 - b^2 = (a + b)(a - b)$. *(2 marks)*  
(b) Use this identity to evaluate $67^2 - 33^2$ without squaring either number directly. *(2 marks)*

**4.4** Look at **Figure 4(b)** (the area box for $5x^2 - 18x - 8$).  
(a) Show how the four inner cells of the box combine to reproduce $5x^2 - 18x - 8$. *(2 marks)*  
(b) Using a $2 \times 2$ area box or the AC-splitting method, factorise $3x^2 + 10x + 8$ completely. *(3 marks)*

**4.5** `[Review]` *(Strand 2 Lesson 1 — Linear Gradient)* Find the gradient $m$ of the straight line passing through $A(2, -1)$ and $B(6, 11)$, and write its equation in the form $y = mx + c$. *(3 marks)*

---

### Exercise 5 — Paper 2 Structured: Change of Subject — Powers, Roots & Formulae (`B9.2.2.1.1`)

**5.1** *(NaCCA `B9.2.2.1.1` E.g.2(ii))* The area of a circle is given by $A = \pi r^2$.  
(a) Make $r$ the subject of the formula (for $r > 0$). *(2 marks)*  
(b) Find the radius of a circle whose area is $154\text{ cm}^2$ *(take $\pi = \frac{22}{7}$)*. *(2 marks)*

**5.2** *(NaCCA `B9.2.2.1.2` E.g.1(ii))* Make $k$ the subject of the formula:
$$\frac{1}{n} = \sqrt{\frac{k^2 + a^2}{hg}}$$
Hence calculate the positive value of $k$ when $n = \frac{8}{5}$, $a = 3$, $h = 2$, and $g = 32$. *(5 marks)*

**5.3** *(Authentic Bank `Q_81aa5d1a0314` adapted)* The interior angle $\theta$ of a regular $n$-sided polygon satisfies $\theta = 180 - \dfrac{360}{n}$.  
(a) Make $n$ the subject of the formula. *(2 marks)*  
(b) Find the number of sides of a regular polygon whose interior angle is $140^\circ$. *(2 marks)*

**5.4** *(Motion Formula)* Given $s = ut + \frac{1}{2}at^2$, make $a$ the subject of the formula, and find $a$ when $s = 50$, $u = 4$, and $t = 5$. *(4 marks)*

**5.5** `[Review]` *(Strand 1 Lesson 9 — Reverse VAT)* A printer was bought for $\text{GH₵}\,2{,}700.00$, VAT-inclusive at $12.5\%$. Calculate (a) the basic VAT-exclusive cost, and (b) the VAT paid. *(3 marks)*

---

### Exercise 6 — Paper 2 Structured: Common Factors, Binomials & Grouping (`B9.2.2.1.3`)

**6.1** *(NaCCA `B9.2.2.1.3` Complete Factorisation)* Factorise completely:  
(a) $-13xy + 39x$ *(1 mark)*  
(b) $8y - 2y^2$ *(1 mark)*  
(c) $-6x + 12$ *(state why $-3(2x - 4)$ is only partially factorised)*. *(2 marks)*

**6.2** *(Authentic Bank `Q_b84d271fc544`)* Factorise completely: $(x + y)(2m - n) - m(x + y)$. *(3 marks)*

**6.3** *(Authentic Bank `Q_6c71e7d7ecc2`)* Factorise completely: $12mn + 6m - 2n^2 - n$. *(3 marks)*

**6.4** *(Authentic BECE 1990 `Q_20890b90252b` part (a))* Factorise completely: $3a^2 + 2ab - 12ac - 8bc$. *(3 marks)*

**6.5** `[Review]` *(Strand 1 Lesson 6 — Surds)* Simplify $\sqrt{75} + \sqrt{12} - \sqrt{27}$ and rationalise the denominator of $\dfrac{6}{\sqrt{3}}$. *(3 marks)*

---

### Exercise 7 — Paper 2 Structured: Difference of Two Squares & Algebraic Fractions

**7.1** Factorise completely using the difference of two squares:  
(a) $x^2 - 49$ *(1 mark)*  
(b) $25p^2 - 36q^2$ *(2 marks)*  
(c) $1 - 81m^2$ *(1 mark)*

**7.2** *(HCF First, Then Difference of Two Squares)* Factorise completely:  
(a) $2x^2 - 18$ *(2 marks)*  
(b) $3a^3 - 27a$ *(2 marks)*  
(c) $5m^2 - 20n^2$ *(2 marks)*

**7.3** *(Calculator-Free Evaluation)* Use $a^2 - b^2 = (a + b)(a - b)$ to evaluate:  
(a) $56^2 - 44^2$ *(2 marks)*  
(b) $10.5^2 - 0.5^2$ *(2 marks)*

**7.4** *(Simplifying Algebraic Fractions)* Factorise and simplify completely:  
(a) $\dfrac{x^2 - 25}{x + 5}$ *(2 marks)*  
(b) $\dfrac{mn + mp + nq + pq}{n + p}$ *(Authentic Bank `Q_7c5727cb56e9` part (c))*. *(3 marks)*

**7.5** `[Review]` *(NaCCA `B9.2.2.1.2` E.g.1(i) — Substitution)* Evaluate $(x - b)^2 - 3(x - b)$ when $x = 2$ and $b = -5$. *(3 marks)*

---

### Exercise 8 — Paper 2 Structured: Quadratic Trinomials & Cumulative Review

**8.1** *(Monic Quadratics — All 4 Sign Cases)* Factorise completely:  
(a) $x^2 + 9x + 20$ *(1 mark)*  
(b) $x^2 - 8x + 15$ *(1 mark)*  
(c) $x^2 + 3x - 28$ *(2 marks)*  
(d) $x^2 - 2x - 24$ *(2 marks)*

**8.2** *(Non-Monic Quadratics — AC Splitting Method)* Factorise completely:  
(a) $2x^2 + 7x + 3$ *(2 marks)*  
(b) $3x^2 - 10x + 8$ *(2 marks)*  
(c) $6x^2 + x - 12$ *(3 marks)*

**8.3** *(HCF First, Then Quadratic Trinomial)* Factorise completely:  
(a) $2x^2 + 10x + 12$ *(2 marks)*  
(b) $3x^2 - 3x - 18$ *(2 marks)*

**8.4** `[Review]` *(Strand 2 Lesson 3 — Linear Inequalities)* Solve the inequality $4 - 3x \le 19$ and state the **smallest integer** value of $x$ that satisfies it. *(3 marks)*

**8.5** `[Review]` *(Strand 1 Lesson 9 — SSNIT Act 766)* A worker's basic monthly salary is $\text{GH₵}\,4{,}200.00$. Under Act 766, calculate (a) the employer's monthly contribution ($13.0\%$), and (b) the employee's monthly deduction ($5.5\%$). *(3 marks)*

---

## 8. Complete Worked Solutions & Marking Scheme

### Solutions — Exercise 1 (Paper 1 Objective)

#### Q1.1 Making $h$ the Subject of the Cylinder Volume Formula *(Bank `Q_b465b3cbaef4`)*
**Correct Answer: B. $h = \dfrac{V}{\pi r^2}$**
1. **Identify what is attached to $h$:** In $V = \pi r^2 h$, the letter $h$ is multiplied by the entire block $\pi r^2$.
2. **Apply the inverse operation:** Divide both sides by $\pi r^2$:
   $$\frac{V}{\pi r^2} = \frac{\pi r^2 h}{\pi r^2} \implies h = \frac{V}{\pi r^2}$$

#### Q1.2 Linear Change of Subject *(BECE 1997 `Q_006ad7788ca3`)*
**Correct Answer: B. $n = \dfrac{1}{2}(7a - 5)$**
1. **Isolate the $2n$ term:** Subtract $5$ from both sides of $2n + 5 = 7a$:
   $$2n = 7a - 5$$
2. **Solve for $n$:** Divide both sides by $2$ (which is the same as multiplying by $\frac{1}{2}$):
   $$n = \frac{7a - 5}{2} = \frac{1}{2}(7a - 5)$$

#### Q1.3 Fractional Change of Subject with Negative Target Term *(Bank `Q_e52aaa34d72f`)*
**Correct Answer: C. $y = \dfrac{1}{4}(r - 3p)$**
1. **Clear the denominator:** Multiply both sides of $p = \dfrac{r - 4y}{3}$ by $3$:
   $$3p = r - 4y$$
2. **Make the $y$-term positive:** Add $4y$ to both sides and subtract $3p$ from both sides:
   $$4y = r - 3p$$
3. **Divide by $4$:**
   $$y = \frac{r - 3p}{4} = \frac{1}{4}(r - 3p)$$

#### Q1.4 Fractional Formula with Brackets *(BECE 2023 `Q_48c0fce6306d`)*
**Correct Answer: C. $t = b - \dfrac{mc}{2}$**
1. **Clear the denominator $c$:** Multiply both sides of $m = \dfrac{2(b - t)}{c}$ by $c$:
   $$mc = 2(b - t)$$
2. **Remove the outer factor $2$:** Divide both sides by $2$:
   $$\frac{mc}{2} = b - t$$
3. **Isolate $t$:** Move $t$ to the left and $\frac{mc}{2}$ to the right:
   $$t = b - \frac{mc}{2}$$

#### Q1.5 Subject Appearing Twice — Collect and Factorise *(Bank `Q_a54c4ba311e4`)*
**Correct Answer: C. $p = \dfrac{r(y - 1)}{y + 1}$**
1. **Clear the denominator $(r - p)$:** Multiply both sides of $y = \dfrac{r + p}{r - p}$ by $(r - p)$:
   $$y(r - p) = r + p$$
2. **Expand the bracket:**
   $$ry - py = r + p$$
3. **Collect all $p$-terms on one side and non-$p$ terms on the other:**
   $$ry - r = p + py$$
4. **Factorise BOTH sides cleanly:**
   $$r(y - 1) = p(1 + y)$$
5. **Divide by $(y + 1)$ to isolate $p$:**
   $$p = \frac{r(y - 1)}{y + 1}$$

---

### Solutions — Exercise 2 (Paper 1 Objective)

#### Q2.1 Reciprocal Formula — Combining Fractions Before Inverting *(Bank `Q_4c4d89de083f`)*
**Correct Answer: A. $a = \dfrac{bc}{c - b}$**
1. **Do NOT flip individual terms!** First combine $\dfrac{1}{b} - \dfrac{1}{c}$ over the common denominator $bc$:
   $$\frac{1}{a} = \frac{c - b}{bc}$$
2. **Invert both sides upside down:**
   $$a = \frac{bc}{c - b}$$

#### Q2.2 Reciprocal Formula with a Whole Term *(Bank `Q_dc739f258464`)*
**Correct Answer: B. $Z = \dfrac{t}{m + tg}$**
1. **Combine the left-hand side into a single fraction:** Write $g = \dfrac{tg}{t}$ so both terms share denominator $t$:
   $$\frac{m + tg}{t} = \frac{1}{Z}$$
2. **Invert both sides to solve for $Z$:**
   $$Z = \frac{t}{m + tg}$$

#### Q2.3 Three-Fraction Reciprocal Formula *(Bank `Q_a06633c761ce`)*
**Correct Answer: C. $w = \dfrac{bxy}{x - ay}$**
1. **Isolate the term containing $w$:** Subtract $\dfrac{a}{x}$ from both sides:
   $$\frac{b}{w} = \frac{1}{y} - \frac{a}{x}$$
2. **Merge the right-hand side into a single fraction (common denominator $xy$):**
   $$\frac{b}{w} = \frac{x - ay}{xy}$$
3. **Invert both sides, then multiply by $b$:**
   $$\frac{w}{b} = \frac{xy}{x - ay} \implies w = \frac{bxy}{x - ay}$$

#### Q2.4 Highest Common Monomial Factor *(Bank `Q_d2a1d3ff3f17`)*
**Correct Answer: B. $3ab(a - 3b)$**
1. **Find the HCF of $3a^2b$ and $9ab^2$:** Number HCF is $3$; lowest shared letter powers are $a$ and $b$, giving HCF $= 3ab$.
2. **Divide each term by $3ab$:**
   - $3a^2b \div 3ab = a$
   - $-9ab^2 \div 3ab = -3b$
3. **Write the factored product:** $3ab(a - 3b)$.

#### Q2.5 Common Binomial Factor *(BECE 2023 `Q_348ec9fbe528`)*
**Correct Answer: D. $(2a - b)(r + 2t)$**
1. **Spot the shared bracket:** $(2a - b)$ appears in both terms of $(2a - b)(3r + 2t) - 2r(2a - b)$.
2. **Pull $(2a - b)$ to the front and group the remaining pieces:**
   $$(2a - b)\big[(3r + 2t) - 2r\big]$$
3. **Simplify inside the square bracket:** $3r - 2r + 2t = r + 2t$, giving $(2a - b)(r + 2t)$.

---

### Solutions — Exercise 3 (Paper 1 Objective)

#### Q3.1 Four-Term Factorisation by Grouping *(BECE 2011 `Q_75226baf1f2e`)*
**Correct Answer: B. $(b + f)(b - m)$**
1. **Split into two pairs:** $(b^2 + fb) + (-mb - fm)$.
2. **Factorise each pair:** Pull out $b$ from Pair 1 and $-m$ from Pair 2:
   $$b(b + f) - m(b + f)$$
3. **Pull out the common bracket $(b + f)$:**
   $$(b + f)(b - m)$$

#### Q3.2 Pulling Out HCF First, Then Grouping *(Bank `Q_6140d46bb712`)*
**Correct Answer: D. $2(p - 3)(q + 3)$**
1. **Take out the overall numerical HCF ($2$) first:**
   $$2(pq + 3p - 3q - 9)$$
2. **Group inside the brackets:**
   $$2\big[p(q + 3) - 3(q + 3)\big]$$
3. **Pull out the common binomial $(q + 3)$:**
   $$2(p - 3)(q + 3)$$
   *(Check signs: $2(p \cdot q + 3p - 3q - 9) = 2pq + 6p - 6q - 18$ ✓!)*

#### Q3.3 Monic Quadratic Trinomial (Both Factors Negative) *(BECE 1994 `Q_1d7f8996329f`)*
**Correct Answer: B. $(x - 2)(x - 3)$**
1. **Check the signs:** Product $c = +6$ (positive) and Sum $b = -5$ (negative), so **both numbers are negative**.
2. **Find the factor pair:** $(-2) \times (-3) = +6$ and $(-2) + (-3) = -5$.
3. **Write the binomial factors:** $(x - 2)(x - 3)$.

#### Q3.4 Non-Monic Quadratic Trinomial via AC-Splitting *(Bank `Q_545fc6c6c288`)*
**Correct Answer: D. $(x - 4)(5x + 2)$**
1. **Multiply $a \times c$:** $5 \times (-8) = -40$.
2. **Find two factors of $-40$ that sum to $-18$:** $-20$ and $+2$ *(check: $-20 \times 2 = -40$ and $-20 + 2 = -18$ ✓)*.
3. **Split $-18x$ and group:**
   $$5x^2 - 20x + 2x - 8 = 5x(x - 4) + 2(x - 4) = (x - 4)(5x + 2)$$

#### Q3.5 Difference of Two Squares
**Correct Answer: C. $(3x - 4y)(3x + 4y)$**
1. **Rewrite each term as a perfect square:** $9x^2 = (3x)^2$ and $16y^2 = (4y)^2$.
2. **Apply $a^2 - b^2 = (a - b)(a + b)$:**
   $$(3x)^2 - (4y)^2 = (3x - 4y)(3x + 4y)$$
3. **Rule out distractors:** Option B gives $(3x - 4y)^2 = 9x^2 - 24xy + 16y^2$ (has an unwanted middle term $-24xy$).

---

### Solutions — Exercise 4 (Paper 2 Structured)

- **4.1** *(4 marks)*
  - **(a)** In $2h = 3x + 1$, adding $1$ was applied *after* multiplying $x$ by $3$; dividing by $3$ first divides BOTH $3x$ and $1$ (giving $\frac{2h}{3} = x + \frac{1}{3}$), so writing $\frac{2h}{3} - 1$ wrongly subtracts $1$ instead of $\frac{1}{3}$. *(1 mark)*
  - **(b)** From $3z = \dfrac{x}{4} + 1$: Step 1 — Subtract $1$: $3z - 1 = \dfrac{x}{4}$; Step 2 — Multiply by $4$: **$x = 4(3z - 1) = 12z - 4$**. When $z = 5$: $x = 4(15 - 1) = 4 \times 14 = \mathbf{56}$. *(3 marks — subtracting 1 = 1, multiplying by 4 = 1, $x = 56$ = 1)*

- **4.2** *(5 marks — NaCCA `B9.2.2.1.1` E.g.2(iii)–(iv))*
  - **(a)** $A = \frac{1}{2}bh \implies 2A = bh \implies \mathbf{h = \dfrac{2A}{b}}$. Substituting $A = 54, b = 18$: $h = \frac{2 \times 54}{18} = \mathbf{6\text{ cm}}$. *(2 marks — formula 1, $6\text{ cm}$ 1)*
  - **(b)** $V = \pi r^2 h \implies \mathbf{h = \dfrac{V}{\pi r^2}}$. Since $d = 10\text{ cm}$, $r = 5\text{ cm}$:
    $$h = \frac{330}{\frac{22}{7} \times 5^2} = \frac{330 \times 7}{22 \times 25} = \frac{15 \times 7}{25} = \frac{21}{5} = \mathbf{4.2\text{ cm}}$$
    *(3 marks — formula 1, using $r = 5$ 1, exact $4.2\text{ cm}$ 1)*

- **4.3** *(4 marks)*
  - **(a)** Starting with area $a^2$ and removing the $b \times b$ corner leaves shaded area $a^2 - b^2$. Rotating Piece 2 and joining it along the $(a - b)$ edge creates a single rectangle of width $(a + b)$ and height $(a - b)$, whose area is $(a + b)(a - b)$; since no area was gained or lost, $a^2 - b^2 = (a + b)(a - b)$. *(2 marks)*
  - **(b)** $67^2 - 33^2 = (67 + 33)(67 - 33) = 100 \times 34 = \mathbf{3{,}400}$. *(2 marks — factoring 1, $3{,}400$ 1)*

- **4.4** *(5 marks)*
  - **(a)** Adding all four cells of Figure 4(b): $5x^2 + 2x - 20x - 8 = 5x^2 + (2 - 20)x - 8 = \mathbf{5x^2 - 18x - 8}$. *(2 marks)*
  - **(b)** For $3x^2 + 10x + 8$: $ac = 3 \times 8 = 24$; factors summing to $10$ are $+6$ and $+4$:
    $$3x^2 + 6x + 4x + 8 = 3x(x + 2) + 4(x + 2) = \mathbf{(3x + 4)(x + 2)}$$
    *(3 marks — split $6x+4x$ 1, grouping 1, final factors 1)*

- **4.5** *(3 marks)* `[Review]`
  - Gradient $m = \dfrac{11 - (-1)}{6 - 2} = \dfrac{12}{4} = \mathbf{3}$.
  - Substitute $(2, -1)$ into $y = 3x + c$: $-1 = 3(2) + c \implies c = -7$. Equation: **$\mathbf{y = 3x - 7}$**. *(3 marks — $m = 3$ 1, $c = -7$ 1, equation 1)*

---

### Solutions — Exercise 5 (Paper 2 Structured)

- **5.1** *(4 marks — NaCCA `B9.2.2.1.1` E.g.2(ii))*
  - **(a)** $A = \pi r^2 \implies r^2 = \dfrac{A}{\pi} \implies \mathbf{r = \sqrt{\dfrac{A}{\pi}}}$ *(since $r > 0$)*. *(2 marks)*
  - **(b)** $r = \sqrt{\dfrac{154}{\frac{22}{7}}} = \sqrt{\dfrac{154 \times 7}{22}} = \sqrt{7 \times 7} = \sqrt{49} = \mathbf{7\text{ cm}}$. *(2 marks)*

- **5.2** *(5 marks — NaCCA `B9.2.2.1.2` E.g.1(ii))*
  1. Square both sides: $\dfrac{1}{n^2} = \dfrac{k^2 + a^2}{hg}$.
  2. Multiply by $hg$: $k^2 + a^2 = \dfrac{hg}{n^2}$.
  3. Subtract $a^2$ and take square root:
     $$k = \mathbf{\pm\sqrt{\frac{hg}{n^2} - a^2}}$$
  4. Substitute $n = \frac{8}{5}$ (so $\frac{1}{n^2} = \frac{25}{64}$), $a = 3$, $h = 2$, $g = 32$:
     $$k = \sqrt{2 \times 32 \times \frac{25}{64} - 3^2} = \sqrt{64 \times \frac{25}{64} - 9} = \sqrt{25 - 9} = \sqrt{16} = \mathbf{4}$$
  *(5 marks — squaring 1, isolating $k^2$ 1, subject $k$ 1, substitution 1, $k = 4$ 1)*

- **5.3** *(4 marks — Bank `Q_81aa5d1a0314` adapted)*
  - **(a)** $\theta = 180 - \dfrac{360}{n} \implies \dfrac{360}{n} = 180 - \theta \implies \mathbf{n = \dfrac{360}{180 - \theta}}$. *(2 marks)*
  - **(b)** When $\theta = 140^\circ$: $n = \dfrac{360}{180 - 140} = \dfrac{360}{40} = \mathbf{9\text{ sides}}$ (a regular nonagon). *(2 marks)*

- **5.4** *(4 marks)*
  - Subtract $ut$: $s - ut = \frac{1}{2}at^2$; multiply by $2$: $2(s - ut) = at^2$; divide by $t^2$:
    $$a = \mathbf{\frac{2(s - ut)}{t^2}}$$
  - Substitute $s = 50, u = 4, t = 5$:
    $$a = \frac{2(50 - 4 \times 5)}{5^2} = \frac{2(30)}{25} = \frac{60}{25} = \frac{12}{5} = \mathbf{2.4}$$
  *(4 marks — rearranging to $a$ 2, substitution & $2.4$ 2)*

- **5.5** *(3 marks)* `[Review]`
  - **(a)** At $12.5\%$ VAT, $\text{GH₵}\,2{,}700.00$ represents $112.5\%$:
    $$\text{Basic Cost} = \frac{100}{112.5} \times 2{,}700 = \mathbf{GH₵\,2{,}400.00}$$
  - **(b)** $\text{VAT Paid} = 2{,}700 - 2{,}400 = \mathbf{GH₵\,300.00}$. *(3 marks — $112.5\%$ ratio 1, $\text{GH₵}\,2{,}400$ 1, VAT $\text{GH₵}\,300$ 1)*

---

### Solutions — Exercise 6 (Paper 2 Structured)

- **6.1** *(4 marks — NaCCA `B9.2.2.1.3`)*
  - **(a)** $-13xy + 39x = \mathbf{-13x(y - 3)}$ *(or $13x(3 - y)$)*. *(1 mark)*
  - **(b)** $8y - 2y^2 = \mathbf{2y(4 - y)}$. *(1 mark)*
  - **(c)** $-6x + 12 = \mathbf{-6(x - 2)}$ *(or $6(2 - x)$)*. Writing $-3(2x - 4)$ is incomplete because the terms inside $(2x - 4)$ still share a common factor of $2$. *(2 marks — complete form 1, explanation 1)*

- **6.2** *(3 marks — Bank `Q_b84d271fc544`)*
  $$(x + y)(2m - n) - m(x + y) = (x + y)\big[(2m - n) - m\big] = \mathbf{(x + y)(m - n)}$$
  *(3 marks — pulling out $(x+y)$ 1, combining $2m - m$ 1, final $(x+y)(m-n)$ 1)*

- **6.3** *(3 marks — Bank `Q_6c71e7d7ecc2`)*
  $$12mn + 6m - 2n^2 - n = 6m(2n + 1) - n(2n + 1) = \mathbf{(6m - n)(2n + 1)}$$
  *(3 marks — pair 1 = 1, pair 2 with minus sign = 1, final binomials = 1)*

- **6.4** *(3 marks — BECE 1990 `Q_20890b90252b` part (a))*
  $$3a^2 + 2ab - 12ac - 8bc = a(3a + 2b) - 4c(3a + 2b) = \mathbf{(3a + 2b)(a - 4c)}$$
  *(3 marks — pair 1 = 1, pair 2 = 1, final product = 1)*

- **6.5** *(3 marks)* `[Review]`
  - $\sqrt{75} + \sqrt{12} - \sqrt{27} = 5\sqrt{3} + 2\sqrt{3} - 3\sqrt{3} = \mathbf{4\sqrt{3}}$. *(2 marks)*
  - $\dfrac{6}{\sqrt{3}} \times \dfrac{\sqrt{3}}{\sqrt{3}} = \dfrac{6\sqrt{3}}{3} = \mathbf{2\sqrt{3}}$. *(1 mark)*

---

### Solutions — Exercise 7 (Paper 2 Structured)

- **7.1** *(4 marks)*
  - **(a)** $x^2 - 49 = x^2 - 7^2 = \mathbf{(x + 7)(x - 7)}$. *(1 mark)*
  - **(b)** $25p^2 - 36q^2 = (5p)^2 - (6q)^2 = \mathbf{(5p + 6q)(5p - 6q)}$. *(2 marks)*
  - **(c)** $1 - 81m^2 = 1^2 - (9m)^2 = \mathbf{(1 + 9m)(1 - 9m)}$. *(1 mark)*

- **7.2** *(6 marks — 2 marks each)*
  - **(a)** $2x^2 - 18 = 2(x^2 - 9) = \mathbf{2(x + 3)(x - 3)}$.
  - **(b)** $3a^3 - 27a = 3a(a^2 - 9) = \mathbf{3a(a + 3)(a - 3)}$.
  - **(c)** $5m^2 - 20n^2 = 5(m^2 - 4n^2) = \mathbf{5(m + 2n)(m - 2n)}$.

- **7.3** *(4 marks — 2 marks each)*
  - **(a)** $56^2 - 44^2 = (56 + 44)(56 - 44) = 100 \times 12 = \mathbf{1{,}200}$.
  - **(b)** $10.5^2 - 0.5^2 = (10.5 + 0.5)(10.5 - 0.5) = 11 \times 10 = \mathbf{110}$.

- **7.4** *(5 marks)*
  - **(a)** $\dfrac{x^2 - 25}{x + 5} = \dfrac{(x + 5)(x - 5)}{x + 5} = \mathbf{x - 5}$ *(for $x \ne -5$)*. *(2 marks)*
  - **(b)** *(Bank `Q_7c5727cb56e9` part (c))* Factorise the numerator by grouping:
    $$\frac{m(n + p) + q(n + p)}{n + p} = \frac{(m + q)(n + p)}{n + p} = \mathbf{m + q}$$
    *(3 marks — grouping 2, cancelling $(n+p)$ 1)*

- **7.5** *(3 marks)* `[Review]`
  - First compute $(x - b) = 2 - (-5) = 2 + 5 = 7$.
  - Substitute $7$ into $(x - b)^2 - 3(x - b) = 7^2 - 3(7) = 49 - 21 = \mathbf{28}$. *(3 marks — $x-b = 7$ 1, squaring/multiplying 1, $28$ 1)*

---

### Solutions — Exercise 8 (Paper 2 Structured)

- **8.1** *(6 marks)*
  - **(a)** $x^2 + 9x + 20 = \mathbf{(x + 4)(x + 5)}$ *(sum $+9$, product $+20$)*. *(1 mark)*
  - **(b)** $x^2 - 8x + 15 = \mathbf{(x - 3)(x - 5)}$ *(sum $-8$, product $+15$)*. *(1 mark)*
  - **(c)** $x^2 + 3x - 28 = \mathbf{(x + 7)(x - 4)}$ *(sum $+3$, product $-28$)*. *(2 marks)*
  - **(d)** $x^2 - 2x - 24 = \mathbf{(x - 6)(x + 4)}$ *(sum $-2$, product $-24$)*. *(2 marks)*

- **8.2** *(7 marks)*
  - **(a)** $ac = 6$ ($+6, +1$): $2x^2 + 6x + x + 3 = 2x(x + 3) + 1(x + 3) = \mathbf{(2x + 1)(x + 3)}$. *(2 marks)*
  - **(b)** $ac = 24$ ($-6, -4$): $3x^2 - 6x - 4x + 8 = 3x(x - 2) - 4(x - 2) = \mathbf{(3x - 4)(x - 2)}$. *(2 marks)*
  - **(c)** $ac = -72$ ($+9, -8$): $6x^2 + 9x - 8x - 12 = 3x(2x + 3) - 4(2x + 3) = \mathbf{(2x + 3)(3x - 4)}$. *(3 marks)*

- **8.3** *(4 marks — 2 marks each)*
  - **(a)** $2x^2 + 10x + 12 = 2(x^2 + 5x + 6) = \mathbf{2(x + 2)(x + 3)}$.
  - **(b)** $3x^2 - 3x - 18 = 3(x^2 - x - 6) = \mathbf{3(x - 3)(x + 2)}$.

- **8.4** *(3 marks)* `[Review]`
  - Subtract $4$: $-3x \le 15$.
  - Divide by $-3$ (**reverse the inequality sign!**): $\mathbf{x \ge -5}$.
  - The smallest integer satisfying $x \ge -5$ is **$\mathbf{-5}$**. *(3 marks — $-3x \le 15$ 1, sign flip $x \ge -5$ 1, smallest integer $-5$ 1)*

- **8.5** *(3 marks)* `[Review]`
  - **(a)** Employer ($13.0\%$): $0.13 \times 4{,}200 = \mathbf{GH₵\,546.00}$. *(1.5 marks)*
  - **(b)** Employee ($5.5\%$): $0.055 \times 4{,}200 = \mathbf{GH₵\,231.00}$. *(1.5 marks)*
