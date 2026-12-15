# Strand 3: Geometry and Measurement
## Sub-strand 3: Position and Transformation
### Lesson 1 (Grade 9 Lesson 27): Geometric Enlargement, Scale Factors ($k > 0,\; 0 < k < 1,\; k < 0$), Area Scale ($k²$) & Similarity

---

## 1. Curriculum Standard and Overview

- **Strand**: 3 — Geometry and Measurement
- **Sub-strand**: 3 — Position and Transformation
- **Content Standard**:
  - `B9.3.3.1` — Demonstrate understanding of how to perform an enlargement on a geometrical shape given a scale factor and describe the properties of the image under the transformation (i.e. congruence, similarity, etc.).
- **Indicators**:
  - **B9.3.3.1.1** — Know examples of situations in everyday life that depict enlargement situations in everyday life.
  - **B9.3.3.1.2** — Understand enlargement and identify real-life situations involving enlargement (centre of enlargement, positive, fractional, and negative scale factors, origin and arbitrary-centre coordinate rules, ray construction, and reverse centre/scale finding).
  - **B9.3.3.1.3** — Investigate the concept of congruent and similar shapes under enlargement (area scale factor $k²$, volume scale factor $|k|³$ extension, congruence when $|k| = 1$, and similarity when $|k| \neq 1$).
- **Scope of this lesson**:
  1. Words to know first — plain-English glossary unpacking every transformation, scaling, and similarity term before use.
  2. Real-life enlargements and reductions (photocopier zoom, classroom projectors, camera lenses, architectural house plans, scale models, magnifying glasses, and microscopes).
  3. Defining an enlargement by its two fixed parameters (**centre of enlargement** and **scale factor $k$**) and mastering all four scale-factor regimes: $k > 1$ (enlargement), $0 < k < 1$ (reduction), $k = 1$ (identity), and $k < 0$ (inverted image on the opposite side of the centre, including $k = -1$ as a $180^\circ$ half-turn) (**Figures 1 and 2**).
  4. Performing coordinate enlargements from the origin $O(0, 0)$ using $(x, y) \to (kx, ky)$ and from any arbitrary centre $C(a, b)$ using $(x', y') = (a + k(x - a),\; b + k(y - b))$, plus finding an unknown centre by extending rays $AA', BB', CC'$ to their common intersection and computing $k = (\text{Image length}) \div (\text{Object length}) = |OA'| \div |OA|$.
  5. Area scale factor ($k²$), volume scale factor ($|k|³$) extension, and investigating **congruent** ($|k| = 1$) vs **similar** ($|k| \neq 1$) images (**Figure 3**).
- **Authentic BECE and Mock Bank links covered** (24 authentic items):
  - **Enlargement, Scale Factor & Similarity**: `Q_8a5d62d879c4`, `Q_329abb0f0923` (BECE 2001), `Q_16658d94e09a` (BECE 2000), `Q_056351ad8a6c`, `Q_61f1392e01c3` (BECE 2012), `Q_802b049e0c60` (BECE 1998), `Q_139c266e2c3b` (BECE 1995), `Q_7a361bc4c302` (BECE 2002), `Q_829bb3d83a54` (BECE 1994), `Q_46472215fece` (BECE 2010), `Q_29c1462655e4` (BECE 1993), `Q_5faf2ccbaba7` (BECE 1992), `Q_f94f1a495c56`, `Q_e407f9d2808f` (BECE 2013), `Q_6daa3d73b0d0` (BECE 1996 Paper 2), `Q_56b6f9921f80` (BECE 1994 Paper 2), `Q_e737397633e5` (BECE 1995 Paper 2).
  - **Spiral Review (`[Review]`, Strands 1–3)**: `Q_d40b6408ae0e` (Mock 2026), `Q_f1c51b48a488` (Mock 2026), `Q_d51950acdb7f` (Mock 2026), `Q_f31894666295` (Mock 2026 Paper 2), `Q_8dddc16655c0` (Mock 2026 Paper 2), `Q_bcd5f9644525` (Mock 2026 Paper 2), `Q_6a8af516c0d3` (Mock 2026 Paper 2).
- **Exercise quota**: **8 exercise sections × 5 questions = 40 questions** (Sections 1–3 Paper 1 Objective MCQs A–D; Sections 4–8 Paper 2 Structured with mark allocations), including **17.5% spiral review (`7/40` questions tagged `[Review]`)** from Grade 9 Strands 1–3, plus complete step-by-step worked solutions and marking scheme.

---

## 2. Preamble — Zooming In, Shrinking Down & Seeing Enlargement Everywhere

Think about the last time you stood at a photocopy shop near your school in Accra, Kumasi, Tamale, or Cape Coast and asked the attendant to print your passport photo larger for a poster, or shrink a wide worksheet so two pages fit onto one sheet of A4 paper. Or think about pinching your fingers outward on a smartphone screen to zoom into a map of Ghana. Notice something remarkable: **every corner angle stays the exact same sharpness, every circle stays a true circle (never squashed into an oval), and every straight line stays parallel to its original direction.** Only the **size** changes!

Earlier in Geometry, you met three **rigid transformations** — **translation** (sliding), **reflection** (flipping), and **rotation** (turning). Those three never change a shape's size; they always keep the object and its image **congruent**. Today we meet the fourth grand geometric transformation: **Enlargement**. In everyday English, "enlarge" only means "make bigger", **but in Mathematics, enlargement covers BOTH making a shape bigger AND making a shape smaller (reduction), AND even turning it upside down through a point (negative scale factor)!**

By the end of this lesson, you will be able to enlarge or reduce any polygon on a coordinate grid from any centre, spot negative-scale inversions instantly, predict how fast areas ($k²$) and volumes ($|k|³$) grow, and prove cleanly whether an image is **congruent** or **similar** to its object.

### Words to know first

| Term | Plain-English meaning | Quick check / formula |
| :--- | :--- | :--- |
| **Transformation** | A clear geometric rule that moves, flips, turns, or resizes every point of a shape to a new position. | Translation, reflection, rotation, enlargement |
| **Object** | The **original** starting shape before the transformation is applied. | Usually labelled △ABC or PQRS |
| **Image** | The **new** resulting shape formed after applying the transformation. | Usually labelled △A′B′C′ or △A₁B₁C₁ |
| **Enlargement** | A transformation that stretches or shrinks a shape evenly from one fixed point so that its **shape stays identical** while its lengths multiply by a constant number. | Defined by a **centre** and a **scale factor $k$** |
| **Centre of enlargement** | The single fixed point (anchor) from which all stretching or shrinking rays radiate outward (or pass through). | Origin $O(0, 0)$ or arbitrary point $C(a, b)$ |
| **Scale factor ($k$)** | The multiplier that tells you **how many times larger or smaller** every length becomes, and **which side** of the centre the image lies on. | $k = \text{Image length} \div \text{Object length}$ |
| **Reduction (contraction)** | An enlargement whose scale factor is a fraction strictly between `0` and `1` (or between `−1` and `0`), making the image **smaller** than the object. | Example: $k = \frac{1}{2}$ halves every length |
| **Negative scale factor ($k < 0$)** | A scale factor with a minus sign that sends the image to the **opposite side** of the centre of enlargement and turns it **upside down** ($180^\circ$ inverted). | Centre lies *between* object and image |
| **Ray (projection line)** | A straight line drawn from the centre of enlargement through a vertex of the object and its matching image vertex. | Rays $AA'$, $BB'$, $CC'$ all meet at the centre |
| **Corresponding vertices / sides** | Matching corners or edges on the object and image that play the exact same role (e.g. $A \to A'$, side $AB \to A'B'$). | Corresponding sides are always parallel |
| **Invariant point** | A point that stays in the **exact same spot** after the transformation. | The centre of enlargement never moves |
| **Area scale factor ($k²$)** | The multiplier connecting the area of the object to the area of its image — always the **square** of the linear scale factor (always positive!). | $\text{Area of image} = k² \times \text{Area of object}$ |
| **Volume scale factor ($k³$ magnitude)** | The multiplier connecting the volume of a 3D solid to a similar enlarged 3D solid — the **cube** of the size of $k$. | $\text{Volume of image} = (\text{size of } k)³ \times \text{Volume of object}$ |
| **Congruent shapes** (≅) | Two shapes that have the **exact same shape AND exact same size** (one fits perfectly on top of the other). | Happens under enlargement when $k = +1$ or $k = -1$ |
| **Similar shapes** (∼) | Two shapes that have the **exact same shape** (equal corresponding angles and proportional sides) but **different sizes**. | Happens under enlargement when $k \neq +1$ and $k \neq -1$ |

---

## 3. Everyday Real-Life Applications of Enlargement & Reduction (`B9.3.3.1.1`)

Enlargement is not just a graph-sheet exercise — it powers cameras, printers, classrooms, building sites, and science laboratories every single day. Notice how **every real-life example has a centre (like a lens or lamp) and a scale factor $k$**:

| Everyday situation | Enlargement or Reduction? | Typical scale factor ($k$) | What acts as the "centre" / how it works |
| :--- | :--- | :--- | :--- |
| **Photocopier zoom (`150%` or `200%`)** | Enlargement ($k > 1$) | $k = 1.5$ or $k = 2$ | Scanner optics scale every letter and diagram evenly so proportions stay readable. |
| **Photocopier shrink (`50%` or `75%`)** | Reduction ($0 < k < 1$) | $k = 0.5$ or $k = 0.75$ | Shrinks two full A4 notes onto a single revision sheet without distorting diagrams. |
| **Classroom / cinema projector** | Huge enlargement ($k > 1$) | $k = 20$ to $k = 100$ | Light rays pass from the projector **lens** (the centre!) to project a tiny slide onto a giant wall screen. |
| **Camera / human eye lens** | Inverted reduction ($-1 < k < 0$) | Negative tiny fraction | Light rays cross through the **lens pinhole** (the centre!), forming an **upside-down** reduced image on the camera sensor or retina! |
| **Magnifying glass / microscope** | Enlargement ($k > 1$) | $k = 5$ to $k = 1,000$ | Lets biology students inspect leaf cells or tiny insect parts accurately. |
| **Architectural house plan / Ghana map** | Reduction ($0 < k < 1$) | e.g. `1 : 100` ($k = 0.01$) | A `12 m` classroom is drawn as `12 cm` on paper; real angles (like `90°` room corners) remain exact! |
| **Scale model of a bridge, car, or stadium** | Reduction ($0 < k < 1$) | e.g. `1 : 50` ($k = 0.02$) | Engineers test aerodynamics and layout cheaply before spending millions of `GH₵` on construction. |
| **Printing passport photos vs billboards** | Reduction or enlargement | $k = 0.25$ up to $k = 50$ | The same digital photograph prints cleanly on an ID card or a highway hoarding because every side scales by the same $k$. |

> **Real-life insight on negative scale factors:** Have you ever wondered why an old pinhole camera or a simple magnifying lens projects an **upside-down** image onto a screen? Because light travels in straight lines **through the centre of the lens**, crossing over to the opposite side — the exact physical picture of a **negative scale factor ($k < 0$)**!

---

## 4. Defining Enlargement: Centre, Scale Factor & Four Scale-Factor Regimes (`B9.3.3.1.2`)

### 4.1 The Two Parameters Needed to Fully Describe Any Enlargement

If a WAEC examiner asks you to *"describe fully the single transformation that maps triangle $ABC$ onto triangle $A'B'C'$,"* writing just `"Enlargement"` will lose half the marks! To fully define **any** enlargement, you must state **three things** (its name plus its **two parameters**):
1. **Transformation name**: Enlargement.
2. **Centre of enlargement**: The fixed point $O(0, 0)$ or $C(a, b)$ where all straight lines joining matching vertices ($AA'$, $BB'$, $CC'$) intersect.
3. **Scale factor ($k$)**: The exact multiplier (positive, fractional, or negative):

$$k = \frac{\text{Length of image side}}{\text{Length of corresponding object side}} = \frac{|A'B'|}{|AB|}$$

Equivalently, using directed distances from the centre of enlargement $O$ (or $C$):

$$k = \pm \frac{\text{Distance from centre to image vertex}}{\text{Distance from centre to object vertex}} = \pm \frac{|OA'|}{|OA|}$$

where we choose **$+$** when the object and image lie on the **same side** of the centre, and **$-$** when the object and image lie on **opposite sides** of the centre (with the centre sitting *between* them).

### 4.2 The Four Scale-Factor Regimes

Every non-zero scale factor $k$ falls into one of **four distinct regimes** you must recognise on sight:

| Regime | Value of $k$ | Size of image vs object | Position & orientation | Congruent or Similar? |
| :--- | :---: | :--- | :--- | :--- |
| **1. Positive enlargement** | $k > 1$ | **Larger** than object | Same side of centre; **upright** (same orientation) | **Similar** (∼) |
| **2. Fractional reduction** | $0 < k < 1$ | **Smaller** than object | Same side of centre (closer to centre); **upright** | **Similar** (∼) |
| **3. Identity** | $k = 1$ | **Exact same size** | Lies directly on top of the object; **upright** | **Congruent** (≅) |
| **4. Negative scale factor** | $k < 0$ | Smaller if $-1 < k < 0$; **exact same size if $k = -1$**; larger if $k < -1$ | **Opposite side** of centre (centre is between them); **inverted ($180^\circ$ half-turn)** | **Congruent** if $k = -1$; **Similar** if $k \neq -1$ |

> **Special exam jewel ($k = -1$):** Enlarging any shape by scale factor **$k = -1$** from centre $O(0, 0)$ multiplies every coordinate by $-1$: $(x, y) \to (-x, -y)$. That is **100% identical to a $180^\circ$ rotation (half-turn) about the origin $O$** — and because $|k| = |-1| = 1$, the image is **congruent** to the object!

### 4.3 Positive Enlargement ($k > 1$) and Fractional Reduction ($0 < k < 1$)

Study **Figure 1** carefully. Object triangle △ABC has vertices $A(2, 2)$, $B(4, 2)$, and $C(2, 4)$, with centre of enlargement at the origin $O(0, 0)$.

![Figure 1: Positive enlargement (k = 2) and fractional reduction (k = 1/2) of triangle ABC from the origin O(0,0) with dashed projection rays](diagrams/figure_01_enlargement_positive_and_fractional.png)

> **Figure 1:** Object triangle ABC enlarged by $k = 2$ to triangle A′B′C′ (blue) and reduced by $k = \frac{1}{2}$ to triangle A″B″C″ (green) from centre $O(0, 0)$. Notice all three dashed rays radiate straight from $O$, every corresponding side stays parallel (sides AB, A′B′, and A″B″ remain parallel), and every corner keeps its exact angle ($90^\circ, 45^\circ, 45^\circ$).

Look at how the lengths and distances behave in **Figure 1**:
- Under **$k = 2$**: every coordinate doubles — $A(2, 2) \to A'(4, 4)$, $B(4, 2) \to B'(8, 4)$, $C(2, 4) \to C'(4, 8)$. Notice $|OA'| = 2|OA|$ and $|A'B'| = 4 = 2 \times 2 = 2|AB|$.
- Under **$k = \frac{1}{2}$**: every coordinate halves — $A(2, 2) \to A''(1, 1)$, $B(4, 2) \to B''(2, 1)$, $C(2, 4) \to C''(1, 2)$. Notice △A″B″C″ sits halfway between the centre $O$ and the object △ABC, with $|A''B''| = 1 = \frac{1}{2} \times 2$.

### 4.4 Negative Scale Factors ($k < 0$) and Inverted Images

Now study **Figure 2**. Object triangle △PQR has vertices $P(1, 1)$, $Q(3, 1)$, and $R(1, 2)$ in Quadrant I, enlarged from origin $O(0, 0)$ with **negative scale factor $k = -2$**.

![Figure 2: Enlargement of triangle PQR with negative scale factor k = -2 from origin O(0,0) producing inverted image P'Q'R' in Quadrant III](diagrams/figure_02_enlargement_negative_scale_factor.png)

> **Figure 2:** Object triangle PQR (blue, Quadrant I) enlarged by $k = -2$ from centre $O(0, 0)$ to inverted image triangle P′Q′R′ (red, Quadrant III). Every dashed ray passes straight *through* $O(0, 0)$ to the opposite side at twice the distance, turning the triangle $180^\circ$ upside down.

Notice four essential visual facts in **Figure 2**:
1. **Crossing the centre**: Every straight ray $PP'$, $QQ'$, $RR'$ passes directly through $O(0, 0)$, so the centre $O$ sits **between** the object and the image.
2. **Distance doubles on the opposite side**: $|OP'| = 2|OP|$, $|OQ'| = 2|OQ|$, $|OR'| = 2|OR|$, but moving in the **opposite direction** from $O$.
3. **Orientation flips $180^\circ$ (inverted)**: In △PQR, the right angle at $P$ sits at the bottom-left corner; in △P′Q′R′, the right angle at $P'$ sits at the **top-right** corner!
4. **Lengths and areas remain positive**: Even though $k = -2$ is negative, side lengths multiply by $|k| = |-2| = 2$ (so $|P'Q'| = 2 \times 2 = 4$ units, never "$-4$ units"), and the area multiplies by $k² = (-2)² = +4$ (so Area $= 4 \times 1 = 4$ sq. units)!

---

## 5. Coordinate Rules (Origin & Arbitrary Centre $C(a, b)$) & Finding the Centre (`B9.3.3.1.2`)

### 5.1 Enlargement from the Origin $O(0, 0)$

When the centre of enlargement is the origin $O(0, 0)$, every coordinate simply multiplies directly by $k$:

$$(x, y) \mapsto (kx,\; ky) \qquad \text{or in column-vector form:} \qquad \begin{pmatrix} x' \\ y' \end{pmatrix} = k\begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} kx \\ ky \end{pmatrix}$$

This single rule works smoothly for **every** regime:
- $k = 3 \implies (x, y) \to (3x, 3y)$
- $k = \frac{1}{2} \implies (x, y) \to (\frac{1}{2}x, \frac{1}{2}y)$
- $k = -1 \implies (x, y) \to (-x, -y)$ (half-turn about $O$)
- $k = -2 \implies (x, y) \to (-2x, -2y)$

### 5.2 Enlargement from Any Arbitrary Centre $C(a, b)$

What if the centre of enlargement is **not** at $(0, 0)$, say at $C(a, b)$? You cannot just multiply $(x, y)$ by $k$ directly — because distances must be measured **from $C(a, b)$, not from $O(0, 0)$**!

Use the easy **3-step Shift – Scale – Shift Back** method:
1. **Step 1 (Step from $C$ to $P$)**: Find the displacement vector from the centre $C(a, b)$ to the object point $P(x, y)$: $(x - a,\; y - b)$.
2. **Step 2 (Scale the step by $k$)**: Multiply that displacement by the scale factor $k$: $(k(x - a),\; k(y - b))$.
3. **Step 3 (Start back at $C$)**: Add the scaled displacement onto the centre $C(a, b)$:

$$(x',\; y') = \bigl(a + k(x - a),\; b + k(y - b)\bigr)$$

Or in clean column-vector form:

$$\overrightarrow{OP'} = \overrightarrow{OC} + k\overrightarrow{CP} \implies \begin{pmatrix} x' \\ y' \end{pmatrix} = \begin{pmatrix} a \\ b \end{pmatrix} + k\begin{pmatrix} x - a \\ y - b \end{pmatrix}$$

> **Quick sanity check:** Plug $C(a, b) = (0, 0)$ into $(a + k(x - a),\; b + k(y - b))$. You get $(0 + kx,\; 0 + ky) = (kx, ky)$ — it immediately gives back the origin rule! And if you plug the centre itself $P = C(a, b)$, you get $(a + k(0),\; b + k(0)) = (a, b)$, proving the centre is an **invariant point**!

### 5.3 Finding the Centre of Enlargement and Scale Factor $k$

When a question gives you both the object and its image and asks you to **find the centre of enlargement and scale factor**:

- **Method 1 — Graphical Ray Construction (Graph Sheet)**:
  1. Use a ruler to draw a long straight line through matching vertex $A$ and its image $A'$, extending in both directions.
  2. Draw a second straight line through $B$ and $B'$.
  3. Draw a third straight line through $C$ and $C'$ as a **verification check**.
  4. The single point where all three rays cross is the **centre of enlargement $C(a, b)$**!
- **Method 2 — Exact Algebraic Calculation (Zero Drawing Error!)**:
  1. First find the signed scale factor $k$ by comparing matching coordinate differences of any two points $A(x₁, y₁) \to A'(x₁', y₁')$ and $B(x₂, y₂) \to B'(x₂', y₂')$:

$$k = \frac{x_2' - x_1'}{x_2 - x_1} = \frac{y_2' - y_1'}{y_2 - y_1}$$

  *(Because subtracting image coordinates in the same order automatically gives the correct $+$ or $-$ sign for $k$!)*
  2. Next substitute one object–image pair $(x, y) \to (x', y')$ and your value of $k$ into $x' = a + k(x - a)$ and $y' = b + k(y - b)$ and solve for $a$ and $b$:

$$a = \frac{x' - kx}{1 - k}, \qquad b = \frac{y' - ky}{1 - k} \qquad (k \neq 1)$$

---

## 6. Area Scale Factor ($k²$), Volume Scale ($|k|³$) & Congruence vs Similarity (`B9.3.3.1.3`)

### 6.1 Why Area Multiplies by $k²$ (and Volume by $|k|³$)

Here is the single biggest BECE trap in this entire topic: **if you triple every side of a shape ($k = 3$), its area does NOT triple — it becomes $3² = 9$ times larger!**

Look at **Figure 3** to see why this is geometrically undeniable. Start with a `2 cm × 1 cm` rectangle (Area $= 2\text{ cm}²$). When you enlarge it by $k = 3$:
- The **width** triples: $3 \times 2\text{ cm} = 6\text{ cm}$ (`3` copies across).
- The **height** ALSO triples: $3 \times 1\text{ cm} = 3\text{ cm}$ (`3` copies tall).
- Together they form a $3 \times 3 = 9$ grid of congruent `2 cm × 1 cm` copies! So the new area is $9 \times 2\text{ cm}² = 18\text{ cm}² = 3² \times 2\text{ cm}²$.

![Figure 3: Area scale factor dissection showing a 2 cm by 1 cm rectangle enlarged by k = 3 into 9 congruent copies, paired with a Congruence vs Similarity summary strip](diagrams/figure_03_area_scale_k_squared_and_similarity.png)

> **Figure 3:** Top — Enlarging a `2 cm × 1 cm` rectangle by $k = 3$ stretches *both* dimensions by `3`, packing $3 \times 3 = k² = 9$ congruent unit copies into the image (`18 cm²`). Bottom — Side-by-side summary contrasting **Congruent** ($|k| = 1$) and **Similar** ($|k| \neq 1$) enlargements.

This scaling law holds for **every 2D shape** (triangles, rectangles, trapezia, circles, irregular polygons) and extends naturally into 3D solids (cubes, cuboids, spheres, bottles, tanks):

$$\text{Linear Scale Factor (lengths, perimeters, radii)} = |k|$$

$$\text{Area Scale Factor (2D areas, surface areas)} = k^2 \implies \text{Area}_{\text{image}} = k^2 \times \text{Area}_{\text{object}}$$

$$\text{Volume Scale Factor (3D capacities, masses of same material)} = |k|^3 \implies \text{Volume}_{\text{image}} = |k|^3 \times \text{Volume}_{\text{object}}$$

And when working **backwards** from areas or volumes to find the linear scale factor:

$$|k| = \sqrt{\frac{\text{Area}_{\text{image}}}{\text{Area}_{\text{object}}}}, \qquad |k| = \sqrt[3]{\frac{\text{Volume}_{\text{image}}}{\text{Volume}_{\text{object}}}}$$

> **Sign reminder:** Because $k²$ is always positive (e.g. $(-2)² = +4$ and $(+2)² = +4$), finding $|k|$ from areas gives the **magnitude** of $k$. Always check the diagram or wording (same side vs opposite side of centre) to decide whether $k$ is positive or negative!

### 6.2 Investigating Congruent ($|k| = 1$) vs Similar ($|k| \neq 1$) Shapes Under Enlargement

In every enlargement (for any $k \neq 0$), **four properties NEVER change** — they are called **invariants of enlargement**:
1. **Shape stays identical** (a square stays a square; a right-angled triangle stays a right-angled triangle).
2. **Every interior angle stays strictly equal** ($∠A' = ∠A$, $∠B' = ∠B$, $∠C' = ∠C$).
3. **Every image side is parallel to its corresponding object side** ($A'B' \parallel AB$, $B'C' \parallel BC$, $A'C' \parallel AC$).
4. **All corresponding side lengths stay in the exact same constant ratio** $1 : |k|$:

$$\frac{|A'B'|}{|AB|} = \frac{|B'C'|}{|BC|} = \frac{|A'C'|}{|AC|} = |k|$$

What **does** change? **Size** — and whether size changes or stays fixed splits all enlargements into two exact categories (see the bottom cards of **Figure 3**):

| Property | Congruent Image | Similar Image |
| :--- | :--- | :--- |
| **Scale factor condition** | $k = +1$ or $k = -1$ (size of $k$ equals `1`) | $k \neq +1$ and $k \neq -1$ (enlargement or reduction) |
| **Symbol** | Congruent (≅) | Similar (∼) |
| **Shape & Angles** | Identical shape; all corresponding angles equal | Identical shape; all corresponding angles equal |
| **Corresponding Sides** | Parallel AND **equal in length** (ratio $1 : 1$) | Parallel and **proportional in length** (multiplied by size of $k$) |
| **Perimeter & Area** | Same perimeter, **exact same area** ($k² = 1$) | Perimeter scaled by size of $k$; area scaled by $k² \neq 1$ |
| **Orientation** | Upright if $k = +1$; inverted ($180^\circ$) if $k = -1$ | Upright if $k > 0$; inverted ($180^\circ$) if $k < 0$ |

> **Remember from Lesson 2 (Sub-strand 1):** Every congruent pair of shapes is technically a special case of similarity with $k = 1$, because all angles are equal and all side ratios equal `1`. In BECE questions, however, when $|k| = 1$ we specifically call them **congruent** (same shape *and* same size), and when $|k| \neq 1$ we call them **similar** (same shape, *different* size).

---

## 7. Twenty Step-by-Step Worked Examples

### Example 1 — Real-Life Enlargements & Reductions (`B9.3.3.1.1`)
Classify each everyday situation as an **enlargement** ($k > 1$) or a **reduction** ($0 < k < 1$) and find its linear scale factor $k$:
(a) A photocopy machine zooms a worksheet to `150%`.
(b) A classroom projector throws a `4 cm × 3 cm` slide onto a `160 cm × 120 cm` wall screen.
(c) An architect draws a house plan to a scale of `1 : 100`.

**Solution:**
- (a) `150%` means multiplying every length by $\frac{150}{100} = 1.5$. Since $1.5 > 1$, it is an **enlargement** with $k = 1.5$ (or $\frac{3}{2}$).
- (b) Compare matching image and object widths:

$$k = \frac{160\text{ cm}}{4\text{ cm}} = 40 \qquad \text{(check heights: } \frac{120}{3} = 40\text{)}$$

  Since $40 > 1$, it is an **enlargement** with $k = 40$.
- (c) A `1 : 100` drawing represents `100` real units as `1` drawn unit, so from real building to paper plan:

$$k = \frac{1}{100} = 0.01$$

  Since $0 < 0.01 < 1$, the paper plan is a **reduction** with $k = 0.01$ (and going from plan back to the real building enlarges by $k = 100$).

---

### Example 2 — Calculating Positive Scale Factor from Side Lengths (`Q_16658d94e09a`, BECE 2000; `Q_61f1392e01c3`, BECE 2012)
(a) In an enlargement, $PQ \to P'Q'$. If $|PQ| = 3\text{ cm}$ and $|P'Q'| = 15\text{ cm}$, calculate the scale factor.
(b) Triangle $A₁B₁C₁$ (with sides `6 cm` and `8 cm`) is an enlargement of triangle $ABC$ (with corresponding sides `3 cm` and `4 cm`). Determine the scale factor.

**Solution:**
- (a) Always put the **image length on top** and the **object length on the bottom**:

$$k = \frac{|P'Q'|}{|PQ|} = \frac{15\text{ cm}}{3\text{ cm}} = 5$$

- (b) Check both pairs of corresponding sides to verify consistency:

$$k = \frac{6\text{ cm}}{3\text{ cm}} = 2.00 \qquad \text{and} \qquad k = \frac{8\text{ cm}}{4\text{ cm}} = 2.00$$

- **Answer:** (a) $k = 5$; (b) $k = 2.00$.

---

### Example 3 — Fractional Scale Factor / Reduction (`Q_056351ad8a6c`, BECE)
One of the sides of a trapezium is `15 mm`. After an enlargement by a scale factor, the side reduces to `10 mm`.
(a) Find the scale factor $k$.
(b) If another side of the original trapezium is `24 mm`, find the length of its image side.

**Solution:**
- (a) Image length $= 10\text{ mm}$, object length $= 15\text{ mm}$:

$$k = \frac{\text{Image length}}{\text{Object length}} = \frac{10}{15} = \frac{2}{3}$$

  *(Check: because the side became smaller, $k$ must be strictly between `0` and `1` — $\frac{2}{3}$ is confirmed!)*
- (b) Multiply the second object side by the exact same scale factor $k = \frac{2}{3}$:

$$\text{New side} = \frac{2}{3} \times 24\text{ mm} = 2 \times 8 = 16\text{ mm}$$

---

### Example 4 — Properties of an Enlargement: What Stays Fixed vs What Changes (`Q_8a5d62d879c4`; `Q_329abb0f0923`, BECE 2001)
In an enlargement with scale factor $k = 2$, which of the following statements is **NOT** true?
- **A.** The shape of the figure does not change
- **B.** The size of the figure does not change
- **C.** Each angle remains the same
- **D.** Each length is multiplied by `2`

**Solution:**
- Check each option against the invariants of enlargement:
  - **A is TRUE**: Enlargement always preserves shape.
  - **C is TRUE**: Corresponding angles never change.
  - **D is TRUE**: Every length multiplies by $|k| = 2$.
  - **B is FALSE**: Because $k = 2 \neq \pm 1$, every length doubles and the area quadruples — so the **size definitely changes**!
- **Answer:** **B** (*The size of the figure does not change*).

---

### Example 5 — Origin Enlargement ($k = 2$ and $k = \frac{1}{2}$) & Ray Check (Matches Figure 1)
Using **Figure 1**, object triangle △ABC has vertices $A(2, 2)$, $B(4, 2)$, and $C(2, 4)$.
(a) Calculate the image coordinates for $k = 2$ (△A′B′C′) and $k = \frac{1}{2}$ (△A″B″C″) from centre $O(0, 0)$.
(b) Verify that the area of each image obeys $\text{Area of image} = k² \times \text{Area of object}$.

**Solution:**
- (a) Apply $(x, y) \to (kx, ky)$:
  - For **$k = 2$**: $A'(2\times 2,\; 2\times 2) = (4, 4)$; $B'(2\times 4,\; 2\times 2) = (8, 4)$; $C'(2\times 2,\; 2\times 4) = (4, 8)$.
  - For **$k = \frac{1}{2}$**: $A''(\frac{1}{2}\times 2,\; \frac{1}{2}\times 2) = (1, 1)$; $B''(\frac{1}{2}\times 4,\; \frac{1}{2}\times 2) = (2, 1)$; $C''(\frac{1}{2}\times 2,\; \frac{1}{2}\times 4) = (1, 2)$.
- (b) All three triangles are right-angled at $A$, $A'$, and $A''$ respectively:
  - Object △ABC: base $= 4 - 2 = 2$, height $= 4 - 2 = 2 \implies \text{Area} = \frac{1}{2}(2)(2) = 2\text{ sq. units}$.
  - Image △A′B′C′ ($k = 2$): base $= 8 - 4 = 4$, height $= 8 - 4 = 4 \implies \text{Area} = \frac{1}{2}(4)(4) = 8 = 2² \times 2\text{ sq. units}$ `(verified)`.
  - Image △A″B″C″ ($k = \frac{1}{2}$): base $= 2 - 1 = 1$, height $= 2 - 1 = 1 \implies \text{Area} = \frac{1}{2}(1)(1) = 0.5 = (\frac{1}{2})² \times 2\text{ sq. units}$ `(verified)`.

---

### Example 6 — Complete BECE Coordinate Enlargement & Reflection (`Q_6daa3d73b0d0`, BECE 1996 Paper 2)
Triangle $ABC$ has vertices $A(2, 1)$, $B(3, 4)$, and $C(4, 2)$.
(a) Find the coordinates of its enlargement △A₁B₁C₁ with scale factor $k = 2$ from the origin $O(0, 0)$.
(b) Find the coordinates of △A₂B₂C₂, the reflection of △ABC in the $x$-axis.

**Solution:**
- (a) Rule for enlargement from $O(0, 0)$ with $k = 2$: $(x, y) \to (2x, 2y)$:

$$A(2, 1) \mapsto A_1(4, 2), \qquad B(3, 4) \mapsto B_1(6, 8), \qquad C(4, 2) \mapsto C_1(8, 4)$$

  *(On graph paper, draw dashed construction lines from $O(0, 0)$ through $A$ to $A₁$, through $B$ to $B₁$, and through $C$ to $C₁$ to show all lines of enlargement.)*
- (b) Rule for reflection in the $x$-axis: keep $x$ unchanged and negate $y$, i.e. $(x, y) \to (x, -y)$:

$$A(2, 1) \mapsto A_2(2, -1), \qquad B(3, 4) \mapsto B_2(3, -4), \qquad C(4, 2) \mapsto C_2(4, -2)$$

---

### Example 7 — Negative Scale Factor $k = -2$ from the Origin (Matches Figure 2)
Using **Figure 2**, triangle △PQR has vertices $P(1, 1)$, $Q(3, 1)$, and $R(1, 2)$.
(a) Find the coordinates of image △P′Q′R′ under enlargement from $O(0, 0)$ with scale factor $k = -2$.
(b) Verify that $|P'Q'| = 2|PQ|$, that $O$ lies between $P$ and $P'$, and that $\text{Area}(△P'Q'R') = (-2)² \times \text{Area}(△PQR)$.

**Solution:**
- (a) Apply $(x, y) \to (-2x, -2y)$:
  - $P(1, 1) \to P'(-2\times 1,\; -2\times 1) = (-2, -2)$
  - $Q(3, 1) \to Q'(-2\times 3,\; -2\times 1) = (-6, -2)$
  - $R(1, 2) \to R'(-2\times 1,\; -2\times 2) = (-2, -4)$
- (b) Verification:
  - Lengths: $|PQ| = 3 - 1 = 2$ units; $|P'Q'| = |-2 - (-6)| = 4$ units $= 2|PQ|$ `(verified)`.
  - Collinearity through $O$: Slope of $OP = \frac{1 - 0}{1 - 0} = 1$, and slope of $OP' = \frac{-2 - 0}{-2 - 0} = 1$, with $P$ in Quadrant I ($+$, $+$) and $P'$ in Quadrant III ($-$, $-$), proving $O(0, 0)$ sits directly between them `(verified)`.
  - Areas: $\text{Area}(△PQR) = \frac{1}{2}(2)(1) = 1\text{ sq. unit}$; $\text{Area}(△P'Q'R') = \frac{1}{2}(4)(2) = 4 = (-2)² \times 1\text{ sq. units}$ `(verified)`.

---

### Example 8 — Negative Scale Factor $k = -1$ (Half-Turn Congruence) (`Q_56b6f9921f80`, BECE 1994 Paper 2)
Square $ABCD$ has vertices $A(1, 2)$, $B(4, 2)$, $C(4, 5)$, and $D(1, 5)$.
(a) Find the vertices of $A₁B₁C₁D₁$ under reflection in the $y$-axis.
(b) Find the vertices of $A₂B₂C₂D₂$ under enlargement with scale factor $k = -1$ from $O(0, 0)$.
(c) State the single transformation that maps $A₂B₂C₂D₂$ onto $A₁B₁C₁D₁$.

**Solution:**
- (a) Reflection in the $y$-axis uses $(x, y) \to (-x, y)$:
  - $A₁(-1, 2)$, $B₁(-4, 2)$, $C₁(-4, 5)$, $D₁(-1, 5)$.
- (b) Enlargement from $O(0, 0)$ with $k = -1$ uses $(x, y) \to (-x, -y)$:
  - $A₂(-1, -2)$, $B₂(-4, -2)$, $C₂(-4, -5)$, $D₂(-1, -5)$.
  - *(Notice every side length is still `3` units! So $A₂B₂C₂D₂ ≅ ABCD$ — it is a $180^\circ$ half-turn about $O$.)*
- (c) Compare $A₂(-1, -2) \to A₁(-1, 2)$, $B₂(-4, -2) \to B₁(-4, 2)$, $C₂(-4, -5) \to C₁(-4, 5)$, $D₂(-1, -5) \to D₁(-1, 5)$: every $x$-coordinate stays the **same** while every $y$-coordinate changes **sign**!
- **Answer:** **Reflection in the $x$-axis** (the line $y = 0$).

---

### Example 9 — Negative Scale Factor When Centre $O$ Lies Between Object and Image (`Q_829bb3d83a54`, BECE 1994)
In an inverted enlargement through centre $O$, triangle $G'OH'$ is the image of triangle $GOH$ with scale factor $k$ (so $O$ lies on the straight segment $GG'$ between $G$ and $G'$). Given $|GG'| = 5\text{ cm}$, $|GO| = 2\text{ cm}$, and $|G'H'| = 1\text{ cm}$:
(a) Find the exact value of $k$.
(b) Find the length of object side $|GH|$.

**Solution:**
- (a) Since $O$ lies **between** $G$ and $G'$ on one straight line:

$$|OG'| = |GG'| - |GO| = 5\text{ cm} - 2\text{ cm} = 3\text{ cm}$$

  Because the image vertex $G'$ sits on the **opposite side** of centre $O$ from object vertex $G$, the scale factor is **negative**:

$$k = -\frac{|OG'|}{|OG|} = -\frac{3}{2}$$

- (b) Lengths scale by $|k| = \frac{3}{2}$:

$$|G'H'| = |k| \times |GH| \implies 1 = \frac{3}{2} |GH| \implies |GH| = \frac{2}{3}\text{ cm}$$

---

### Example 10 — Enlargement from an Arbitrary Centre $C(a, b)$ with Positive $k$
Enlarge triangle $DEF$ with vertices $D(3, 2)$, $E(5, 2)$, and $F(3, 5)$ from centre $C(1, 1)$ by scale factor $k = 3$.

**Solution:**
Use the arbitrary-centre formula $(x', y') = (a + k(x - a),\; b + k(y - b))$ with $a = 1$, $b = 1$, and $k = 3$:

$$x' = 1 + 3(x - 1), \qquad y' = 1 + 3(y - 1)$$

- For **$D(3, 2)$**: $x' = 1 + 3(3 - 1) = 1 + 6 = 7$; $y' = 1 + 3(2 - 1) = 1 + 3 = 4 \implies D'(7, 4)$.
- For **$E(5, 2)$**: $x' = 1 + 3(5 - 1) = 1 + 12 = 13$; $y' = 1 + 3(2 - 1) = 1 + 3 = 4 \implies E'(13, 4)$.
- For **$F(3, 5)$**: $x' = 1 + 3(3 - 1) = 1 + 6 = 7$; $y' = 1 + 3(5 - 1) = 1 + 12 = 13 \implies F'(7, 13)$.
- **Quick check**: Object base $|DE| = 5 - 3 = 2$; image base $|D'E'| = 13 - 7 = 6 = 3 \times 2$ `(verified)`. Object height $|DF| = 5 - 2 = 3$; image height $|D'F'| = 13 - 4 = 9 = 3 \times 3$ `(verified)`.

---

### Example 11 — Arbitrary Centre $C(a, b)$ with Fractional and Negative Scale Factors
(a) Reduce point $M(10, 8)$ from centre $C(2, 4)$ by scale factor $k = \frac{1}{4}$.
(b) Enlarge point $N(5, 1)$ from centre $C(2, 3)$ by negative scale factor $k = -2$.

**Solution:**
- (a) Displacement **CM** $= (10 - 2,\; 8 - 4) = (8, 4)$. Multiply by $k = \frac{1}{4}$ to get $(2, 1)$, then add back to $C(2, 4)$:

$$M' = \left(2 + \frac{1}{4}(10 - 2),\;\; 4 + \frac{1}{4}(8 - 4)\right) = (2 + 2,\; 4 + 1) = (4, 5)$$

- (b) Displacement **CN** $= (5 - 2,\; 1 - 3) = (3, -2)$. Multiply by $k = -2$ to get $(-6, 4)$, then add back to $C(2, 3)$:

$$N' = \bigl(2 + (-2)(5 - 2),\;\; 3 + (-2)(1 - 3)\bigr) = (2 - 6,\; 3 + 4) = (-4, 7)$$

  *(Notice $C(2, 3)$ lies cleanly on the line between $N(5, 1)$ and $N'(-4, 7)$, twice as far from $N'$ as from $N$!)*

---

### Example 12 — Finding the Centre of Enlargement $C(a, b)$ and Scale Factor $k$
Under an enlargement, triangle $ABD$ with vertices $A(2, 3)$, $B(4, 3)$, and $D(2, 5)$ maps to $A'(4, 5)$, $B'(10, 5)$, and $D'(4, 11)$. Find:
(a) the scale factor $k$;
(b) the coordinates of the centre of enlargement $C(a, b)$ using both ray equations and the algebraic formula.

**Solution:**
- (a) Compare the horizontal base $AB$ to $A'B'$ (and check vertical side $AD$ to $A'D'$):

$$k = \frac{x_{B'} - x_{A'}}{x_B - x_A} = \frac{10 - 4}{4 - 2} = \frac{6}{2} = 3 \qquad \left(\text{check vertical: } \frac{11 - 5}{5 - 3} = \frac{6}{2} = 3\right)$$

- (b) **Method 1 (Algebraic formula)** using $A(2, 3) \to A'(4, 5)$ and $k = 3$:

$$a = \frac{x' - kx}{1 - k} = \frac{4 - 3(2)}{1 - 3} = \frac{-2}{-2} = 1, \qquad b = \frac{y' - ky}{1 - k} = \frac{5 - 3(3)}{1 - 3} = \frac{-4}{-2} = 2$$

- **Method 2 (Ray intersection check)**:
  - Ray $AA'$ joins $(2, 3)$ and $(4, 5)$: gradient $= \frac{5 - 3}{4 - 2} = 1$, equation $y = x + 1$.
  - Ray $BB'$ joins $(4, 3)$ and $(10, 5)$: gradient $= \frac{5 - 3}{10 - 4} = \frac{1}{3}$, equation $y - 3 = \frac{1}{3}(x - 4) \implies 3y = x + 5$.
  - Substitute $y = x + 1$: $3(x + 1) = x + 5 \implies 2x = 2 \implies x = 1$, so $y = 2$.
- **Answer:** Scale factor $k = 3$, centre of enlargement **$C(1, 2)$**.

---

### Example 13 — Nested Similar Triangles via Parallel Intercept (`Q_139c266e2c3b`, BECE 1995; `Q_7a361bc4c302`, BECE 2002)
(a) Triangle $ABC$ is an enlargement of triangle $ADE$ from vertex $A$, where $DE \parallel BC$ and $E$ lies on $AC$. If $|AE| = 20\text{ cm}$ and $|EC| = 10\text{ cm}$, find the scale factor $k$.
(b) Triangle $STR$ is an enlargement of triangle $PQR$ from vertex $R$, where $PQ \parallel ST$ and $Q$ lies on $TR$ between $T$ and $R$. If $|TQ| = 8\text{ cm}$, $|QR| = 4\text{ cm}$, and $|PQ| = 2.4\text{ cm}$, find $|ST|$.

**Solution:**
- (a) **Watch the BECE trap!** $|EC| = 10\text{ cm}$ is only the *extension piece*, NOT the whole side of △ABC! First add to get the full corresponding image side $|AC|$:

$$|AC| = |AE| + |EC| = 20 + 10 = 30\text{ cm} \implies k = \frac{|AC|}{|AE|} = \frac{30}{20} = \frac{3}{2}$$

- (b) Again find the **full** image side $|TR|$ from the centre $R$:

$$|TR| = |TQ| + |QR| = 8 + 4 = 12\text{ cm} \implies k = \frac{|TR|}{|QR|} = \frac{12}{4} = 3$$

  Now multiply the corresponding object side $|PQ| = 2.4\text{ cm}$ by $k = 3$:

$$|ST| = 3 \times 2.4\text{ cm} = 7.2\text{ cm}$$

---

### Example 14 — Reverse Scaling & Similar Polygons (`Q_46472215fece`, BECE 2010; `Q_e407f9d2808f`, BECE 2013)
(a) Quadrilateral Fig. I ($E'F'G'H'$), with $|E'F'| = 12\text{ cm}$ and $|F'H'| = 20\text{ cm}$, is an enlargement of Fig. II ($EFGH$), where $|FH| = 5\text{ cm}$. Find $|EF|$.
(b) Trapezia $ABCD$ ($AD = 6\text{ cm}, AB = 9\text{ cm}, DC = 12\text{ cm}, BC = 18\text{ cm}$) and $PQRS$ ($PS = 10\text{ cm}, PQ = 15\text{ cm}, SR = 20\text{ cm}, QR = b$) are similar. Find $b$.

**Solution:**
- (a) Find the scale factor from Fig. II (object) to Fig. I (image) using the known matching pair $FH \to F'H'$:

$$k = \frac{|F'H'|}{|FH|} = \frac{20}{5} = 4$$

  To go **backwards** from image side $|E'F'| = 12\text{ cm}$ to object side $|EF|$, **divide** by $k = 4$:

$$|EF| = \frac{|E'F'|}{k} = \frac{12}{4} = 3\text{ cm}$$

- (b) Confirm the common scale factor $k$ from $ABCD$ to $PQRS$:

$$k = \frac{PS}{AD} = \frac{10}{6} = \frac{5}{3} \qquad \left(\text{check: } \frac{15}{9} = \frac{5}{3},\; \frac{20}{12} = \frac{5}{3}\right)$$

  Now find base $b = QR$ corresponding to $BC = 18\text{ cm}$:

$$b = \frac{5}{3} \times 18 = 5 \times 6 = 30\text{ cm}$$

---

### Example 15 — Area Scale Factor $k²$ (Matches Figure 3)
(a) Use **Figure 3** to explain why enlarging a `2 cm × 1 cm` rectangle by $k = 3$ produces an area of `18 cm²`.
(b) A triangle has area `14 cm²`. Find the area of its image when enlarged by (i) $k = 4$, and (ii) $k = -\frac{1}{2}$.

**Solution:**
- (a) Original area $= 2 \times 1 = 2\text{ cm}²$. Enlarging by $k = 3$ triples *both* width (`6 cm`) and height (`3 cm`), packing $3 \times 3 = 3² = 9$ congruent unit copies inside the image:

$$\text{Area}_{\text{image}} = 3^2 \times 2 = 9 \times 2 = 18\text{ cm}^2$$

- (b) Apply $\text{Area of image} = k² \times \text{Area of object}$:
  - (i) For $k = 4$: $\text{Area} = 4² \times 14 = 16 \times 14 = 224\text{ cm}²$.
  - (ii) For $k = -\frac{1}{2}$: square carefully — a negative squared is **positive**!

$$\text{Area}_{\text{image}} = \left(-\frac{1}{2}\right)^2 \times 14 = \frac{1}{4} \times 14 = 3.5\text{ cm}^2$$

---

### Example 16 — Finding Linear Scale Factor $k$ from Areas (`Q_29c1462655e4`, BECE 1993; `Q_5faf2ccbaba7`, BECE 1992)
(a) In an enlargement, the area of the object was multiplied by `144` to get the area of the image. Find the positive scale factor of the enlargement.
(b) Square $P'Q'R'S'$ is an enlargement of square $PQRS$ on the same side of centre $O$. The area of $PQRS$ is `4 cm²` and the area of $P'Q'R'S'$ is `9 cm²`. Find the scale factor of the enlargement.

**Solution:**
- (a) The area multiplier equals $k²$:

$$k^2 = 144 \implies k = \sqrt{144} = 12$$

- (b) Form the ratio of image area to object area, then take the positive square root (same side of $O$ means $k > 0$):

$$k^2 = \frac{\text{Area}(P'Q'R'S')}{\text{Area}(PQRS)} = \frac{9}{4} \implies k = \sqrt{\frac{9}{4}} = \frac{3}{2} = 1\frac{1}{2}$$

---

### Example 17 — Enlarging a Circle & Vinyl Banner Costing in `GH₵` (`Q_f94f1a495c56`, BECE)
(a) A circle whose radius is `7 cm` is enlarged by a scale factor of `2`. Find the area of the enlarged circle (take $\pi = \frac{22}{7}$).
(b) A school club prints a circular logo banner of area `1.5 m²` and enlarges it by linear scale factor $k = 3$ for Speech and Prize-Giving Day. If vinyl printing costs `GH₵ 40.00` per $\text{m}²$, calculate the printing cost of the enlarged banner.

**Solution:**
- (a) **Method 1 (via area scale factor $k²$)**:
  - Area of original circle $= \pi r² = \frac{22}{7} \times 7 \times 7 = 154\text{ cm}²$.
  - Area of enlarged circle $= k² \times 154 = 2² \times 154 = 4 \times 154 = 616\text{ cm}²$.
  - *(Method 2 check: enlarged radius $r' = 2 \times 7 = 14\text{ cm}$, so $\text{Area} = \frac{22}{7} \times 14 \times 14 = 22 \times 28 = 616\text{ cm}²$ — identical!)*
- (b) Enlarged banner area $= k² \times 1.5 = 3² \times 1.5 = 9 \times 1.5 = 13.5\text{ m}²$.
  - Printing cost $= 13.5 \times 40.00 = 540.00$, so the total cost is **`GH₵ 540.00`**.

---

### Example 18 — Perimeter and Area of Similar Polygons
Two similar pentagons have corresponding sides of length `6 cm` and `15 cm`. The smaller pentagon has perimeter `34 cm` and area `48 cm²`. Find:
(a) the linear scale factor $k$ from smaller to larger;
(b) the perimeter of the larger pentagon;
(c) the area of the larger pentagon.

**Solution:**
- (a) Linear scale factor:

$$k = \frac{15}{6} = \frac{5}{2} = 2.5$$

- (b) **Perimeter is a length**, so it scales by **$k$** (NOT $k²$!):

$$\text{Perimeter}_{\text{larger}} = 2.5 \times 34\text{ cm} = 85\text{ cm}$$

- (c) **Area** scales by **$k²$**:

$$\text{Area}_{\text{larger}} = \left(\frac{5}{2}\right)^2 \times 48 = \frac{25}{4} \times 48 = 25 \times 12 = 300\text{ cm}^2$$

---

### Example 19 — Extension to 3D Similar Solids: Surface Area ($k²$) & Volume ($|k|³$)
A scale model of a water storage tank is built to a linear scale of `1 : 5` (so the real tank is an enlargement of the model with $k = 5$). The model has surface area `120 cm²` and holds `80 cm³` of water. Find:
(a) the surface area of the real tank in $\text{cm}²$ and in $\text{m}²$;
(b) the capacity of the real tank in $\text{cm}³$ and in `litres` (`1 litre = 1,000 cm³`).

**Solution:**
- (a) Surface area scales by $k² = 5² = 25$:

$$\text{Surface Area}_{\text{real}} = 25 \times 120 = 3{,}000\text{ cm}^2 = \frac{3{,}000}{10{,}000}\text{ m}^2 = 0.3\text{ m}^2$$

- (b) Volume scales by $k³ = 5³ = 125$:

$$\text{Volume}_{\text{real}} = 125 \times 80 = 10{,}000\text{ cm}^3 = \frac{10{,}000}{1{,}000}\text{ litres} = 10\text{ litres}$$

---

### Example 20 — Investigating Congruence ($|k| = 1$) vs Similarity ($|k| \neq 1$) (`B9.3.3.1.3`)
Triangle $XYZ$ (with angles `35°`, `65°`, `80°` and area `20 cm²`) is enlarged from origin $O(0, 0)$ under four different scale factors:
(i) $k = +1$, (ii) $k = -1$, (iii) $k = \frac{3}{4}$, and (iv) $k = -3$.
For each image, state whether it is **congruent** or **similar** to △XYZ, its orientation (upright or inverted), its interior angles, and its exact area.

**Solution:**

| Case | Scale factor $k$ | Size of $k$ | Congruent or Similar? | Orientation | Angles | Image Area ($k² \times 20$) |
| :---: | :---: | :---: | :--- | :--- | :--- | :--- |
| **(i)** | $+1$ | `1` | **Congruent** (≅) | Upright (exact copy) | `35°, 65°, 80°` | $1² \times 20 = 20\text{ cm}²$ |
| **(ii)** | $-1$ | `1` | **Congruent** (≅) | Inverted ($180^\circ$ turn) | `35°, 65°, 80°` | $(-1)² \times 20 = 20\text{ cm}²$ |
| **(iii)** | $\frac{3}{4}$ | `0.75` | **Similar** (∼, reduced) | Upright (same side) | `35°, 65°, 80°` | $(\frac{3}{4})² \times 20 = \frac{9}{16}\times 20 = 11.25\text{ cm}²$ |
| **(iv)** | $-3$ | `3` | **Similar** (∼, enlarged) | Inverted ($180^\circ$, opposite side) | `35°, 65°, 80°` | $(-3)² \times 20 = 9 \times 20 = 180\text{ cm}²$ |

- **Takeaway rule:** Under **every** scale factor $k \neq 0$, angles stay `35°, 65°, 80°` and sides stay parallel. Whenever $|k| = 1$ (cases i and ii), the image is **congruent**; whenever $|k| \neq 1$ (cases iii and iv), the image is **similar** (non-congruent).

---

## 8. BECE-Shaped Exercises (8 Sections × 5 Questions = 40 Questions)

### Section 1 — Paper 1 Objective: Real-Life Enlargements, Scale Factor & Properties (`B9.3.3.1.1`, `B9.3.3.1.2`)
*Choose the correct option A–D.*

1. Which of the following everyday situations is an example of a **reduction** ($0 < k < 1$)?
   A. Projecting a film slide onto a classroom wall screen
   B. Observing an onion cell through a laboratory microscope
   C. Drawing a school football pitch on a `1 : 500` architectural site plan
   D. Photocopying a timetable at `150%` zoom
2. *(Bank `Q_8a5d62d879c4`)* In an enlargement with scale factor `2`, which of the following statements is **not** true?
   A. The shape of the figure does not change
   B. The size of the figure does not change
   C. Each angle remains the same
   D. Each length is multiplied by `2`
3. *(Bank `Q_16658d94e09a`, BECE 2000)* In an enlargement, $PQ \to P'Q'$. If $|PQ| = 3\text{ cm}$ and $|P'Q'| = 15\text{ cm}$, calculate the scale factor of the enlargement.
   A. $\frac{1}{5}$
   B. $\frac{2}{3}$
   C. `5`
   D. `10`
4. *(Bank `Q_056351ad8a6c`)* One of the sides of a trapezium is `15 mm`. After an enlargement by a scale factor, the side reduced to `10 mm`. Find the scale factor.
   A. $\frac{2}{3}$
   B. $\frac{1}{3}$
   C. $\frac{1}{5}$
   D. $\frac{2}{5}$
5. *(Bank `Q_61f1392e01c3`, BECE 2012)* Triangle $A₁B₁C₁$ (with corresponding sides `6 cm` and `8 cm`) is an enlargement of triangle $ABC$ (with sides `3 cm` and `4 cm`). Determine the scale factor.
   A. `0.50`
   B. `0.75`
   C. `2.00`
   D. `4.00`

### Section 2 — Paper 1 Objective: Similar Shapes, Nested Triangles & Negative Scale Factors (`B9.3.3.1.2`, `B9.3.3.1.3`)

6. *(Bank `Q_802b049e0c60`, BECE 1998)* Rectangle $AEFG$ is an enlargement of rectangle $ABCD$ from vertex $A$. If $|AB| = 5\text{ cm}$ and $|AE| = 15\text{ cm}$, what is the scale factor of the enlargement?
   A. $\frac{1}{3}$
   B. $\frac{1}{2}$
   C. `2`
   D. `3`
7. *(Bank `Q_139c266e2c3b`, BECE 1995)* Triangle $ABC$ is an enlargement of triangle $ADE$ from vertex $A$, with $DE \parallel BC$ and $E$ lying on $AC$. If $|AE| = 20\text{ cm}$ and $|EC| = 10\text{ cm}$, what is the scale factor of the enlargement?
   A. $\frac{1}{2}$
   B. $\frac{3}{2}$
   C. `2`
   D. $\frac{5}{2}$
8. *(Bank `Q_7a361bc4c302`, BECE 2002)* Triangle $STR$ is an enlargement of triangle $PQR$ from vertex $R$, with $PQ \parallel ST$ and $Q$ lying on $TR$ between $T$ and $R$. If $|TQ| = 8\text{ cm}$, $|QR| = 4\text{ cm}$, and $|PQ| = 2.4\text{ cm}$, find $|ST|$.
   A. `4.8 cm`
   B. `7.2 cm`
   C. `8.4 cm`
   D. `9.6 cm`
9. *(Bank `Q_829bb3d83a54`, BECE 1994)* Triangle $G'OH'$ is an inverted enlargement of triangle $GOH$ with scale factor $k$ through centre $O$ lying between $G$ and $G'$. If $|GG'| = 5\text{ cm}$, $|GO| = 2\text{ cm}$, and $|G'H'| = 1\text{ cm}$, what is the value of $k$?
   A. $-\frac{5}{2}$
   B. $-\frac{3}{2}$
   C. $-\frac{2}{5}$
   D. $\frac{2}{3}$
10. *(Bank `Q_e407f9d2808f`, BECE 2013)* Two trapezia $ABCD$ ($AD = 6\text{ cm}, AB = 9\text{ cm}, DC = 12\text{ cm}, BC = 18\text{ cm}$) and $PQRS$ ($PS = 10\text{ cm}, PQ = 15\text{ cm}, SR = 20\text{ cm}, QR = b$) are similar. Find the value of $b$.
    A. `60 cm`
    B. `40 cm`
    C. `33 cm`
    D. `30 cm`

### Section 3 — Paper 1 Objective: Area Scale ($k²$), Congruence & Spiral Review (`B9.3.3.1.2`, `B9.3.3.1.3`, `[Review]`)

11. *(Bank `Q_29c1462655e4`, BECE 1993)* In an enlargement, the area of the object was multiplied by `144` to get the area of the image. Find the positive scale factor of the enlargement.
    A. `12`
    B. `36`
    C. `48`
    D. `72`
12. *(Bank `Q_5faf2ccbaba7`, BECE 1992)* Square $P'Q'R'S'$ is an enlargement of square $PQRS$ on the same side of centre $O$. The area of $PQRS$ is `4 cm²` and the area of $P'Q'R'S'$ is `9 cm²`. Find the scale factor of the enlargement.
    A. $\frac{2}{3}$
    B. $\frac{4}{9}$
    C. $1\frac{1}{2}$
    D. $-\frac{2}{3}$
13. *(Bank `Q_f94f1a495c56`)* A circle whose radius is `7 cm` is enlarged by a scale factor of `2`. Find the area of the enlarged circle (take $\pi = \frac{22}{7}$).
    A. `308 cm²`
    B. `154 cm²`
    C. `616 cm²`
    D. `504 cm²`
14. **[Review — Bank `Q_d40b6408ae0e`, Mock 2026]** Kofi paid rent of `GH₵ 1,800.00` each year. If the rent is `0.3` of his annual income, find his annual income.
    A. `GH₵ 600.00`
    B. `GH₵ 5,400.00`
    C. `GH₵ 6,000.00`
    D. `GH₵ 18,000.00`
15. **[Review — Bank `Q_f1c51b48a488`, Mock 2026]** Kojo's age in the next `10` years will be `4` times his age `5` years ago. How old is Kojo now?
    A. `5`
    B. `6`
    C. `10`
    D. `15`

### Section 4 — Paper 2 Structured: Visual Enlargement & Similarity Analysis (Figures 1–3 & Spiral Review)

16. Refer to **Figure 1** (Object △ABC with $A(2, 2), B(4, 2), C(2, 4)$, enlarged image △A′B′C′ with $k = 2$, and reduced image △A″B″C″ with $k = \frac{1}{2}$ from origin $O(0, 0)$).
    (a) Verify by calculation the coordinates of $A', B', C'$ and $A'', B'', C''$. `(2 marks)`
    (b) Find the ratio $|A'B'| : |A''B''|$, and state the single scale factor that enlarges △A″B″C″ directly onto △A′B′C′ from $O(0, 0)$. `(2 marks)`
    (c) Compute the exact areas of all three triangles and confirm that $\text{Area}(△A'B'C') \div \text{Area}(△A''B''C'') = 16$. `(2 marks)`
17. Refer to **Figure 2** (Object △PQR with $P(1, 1), Q(3, 1), R(1, 2)$ enlarged by $k = -2$ from $O(0, 0)$ to △P′Q′R′).
    (a) Using Pythagoras' theorem from the origin $O(0, 0)$, verify that $|OP'| = 2|OP|$, and explain why the scale factor carries a negative sign. `(2 marks)`
    (b) Write the coordinates of △P″Q″R″ if △PQR were instead enlarged from $O(0, 0)$ by $k = -1$, and state whether △P″Q″R″ is **congruent** or **similar** to △PQR. `(2 marks)`
    (c) Compute the areas of △PQR and △P′Q′R′ and explain why a negative scale factor still gives a positive area scale factor. `(2 marks)`
18. Refer to **Figure 3** (`2 cm × 1 cm` rectangle enlarged by $k = 3$ into `9` congruent copies, and the Congruent vs Similar comparison strip).
    (a) Explain in two clear sentences, referring to the `9` numbered copies in **Figure 3**, why multiplying every side length by `3` multiplies the area by `9` and not `3`. `(2 marks)`
    (b) If the same `2 cm × 1 cm` object rectangle is enlarged by $k = 5$, how many congruent `2 cm × 1 cm` copies fit inside the image, and what are the image's new perimeter and area? `(2 marks)`
    (c) From the bottom cards of **Figure 3**, state **two** geometric properties shared by both congruent and similar enlargements, and **one** property that separates them. `(2 marks)`
19. *(Bank `Q_46472215fece`, BECE 2010 & `Q_329abb0f0923`, BECE 2001)*
    (a) Quadrilateral Fig. I ($E'F'G'H'$, with $|E'F'| = 12\text{ cm}$ and $|F'H'| = 20\text{ cm}$) is an enlargement of Fig. II ($EFGH$, with corresponding side $|FH| = 5\text{ cm}$). Calculate the scale factor $k$ and find $|EF|$. `(3 marks)`
    (b) If the area of Fig. II is `15 cm²`, calculate the exact area of Fig. I. `(2 marks)`
20. **[Review — Bank `Q_d51950acdb7f` & `Q_f31894666295`, Mock 2026]**
    (a) State (i) the locus of points in a plane that are at a fixed distance from a single given point $O$, and (ii) the locus of points equidistant from two fixed points $A$ and $B$. `(2 marks)`
    (b) Find the area of a semicircle whose radius is `7 cm` (take $\pi = \frac{22}{7}$), and hence find the area of its image after an enlargement of scale factor $k = 3$. `(3 marks)`

### Section 5 — Paper 2 Structured: Coordinate Enlargements from the Origin $O(0, 0)$ (`B9.3.3.1.2`)

21. *(Bank `Q_6daa3d73b0d0`, BECE August 1996 Paper 2)* Triangle $ABC$ has vertices $A(2, 1)$, $B(3, 4)$, and $C(4, 2)$.
    (a) Find the coordinates of image △A₁B₁C₁ under an enlargement with scale factor $k = 2$ from the origin $O(0, 0)$. `(3 marks)`
    (b) Find the coordinates of image △A₂B₂C₂ of △ABC under a reflection in the $x$-axis. `(2 marks)`
    (c) State whether △A₁B₁C₁ is congruent or similar to △ABC, and whether △A₂B₂C₂ is congruent or similar to △ABC. `(1 mark)`
22. *(Bank `Q_56b6f9921f80`, BECE 1994 Paper 2)* Square $ABCD$ has vertices $A(1, 2)$, $B(4, 2)$, $C(4, 5)$, and $D(1, 5)$.
    (a) Find the coordinates of $A₁B₁C₁D₁$, the image of $ABCD$ under a reflection in the $y$-axis. `(2 marks)`
    (b) Find the coordinates of $A₂B₂C₂D₂$, the image of $ABCD$ under an enlargement with scale factor $k = -1$ from the origin $O(0, 0)$. `(2 marks)`
    (c) What single transformation maps $A₂B₂C₂D₂$ onto $A₁B₁C₁D₁$? `(2 marks)`
23. *(Bank `Q_e737397633e5`, BECE 1995 Paper 2)* The points $A(1, 1.5)$, $B(4, 1.5)$, and $C(1, 4)$ are joined to form triangle $ABC$.
    (a) What type of triangle is △ABC? Give a clear reason from the coordinates. `(2 marks)`
    (b) Find the coordinates of (i) △A₁B₁C₁ under reflection in the $y$-axis, and (ii) △A₂B₂C₂ under enlargement with scale factor $k = -1$ from the origin $O(0, 0)$. `(3 marks)`
    (c) State the single transformation that maps △A₁B₁C₁ onto △A₂B₂C₂. `(1 mark)`
24. Rectangle $JKLM$ has vertices $J(-4, 2)$, $K(4, 2)$, $L(4, 6)$, and $M(-4, 6)$.
    (a) Find the coordinates of its image $J'K'L'M'$ under enlargement from $O(0, 0)$ with scale factor $k = \frac{1}{2}$. `(2 marks)`
    (b) Find the coordinates of its image $J''K''L''M''$ under enlargement from $O(0, 0)$ with scale factor $k = -\frac{1}{4}$. `(2 marks)`
    (c) Calculate the exact areas of $JKLM$, $J'K'L'M'$, and $J''K''L''M''$, and verify the $k²$ area rule for both images. `(2 marks)`
25. **[Review — Bank `Q_8dddc16655c0`, Mock 2026 Paper 2]** A straight line has a gradient of `7` and passes through the point $P(-2, -3)$. Find:
    (a) the equation of the line in the form $y = mx + c$; `(3 marks)`
    (b) the value of $k$ if the point $R(k, 4)$ lies on the line. `(2 marks)`

### Section 6 — Paper 2 Structured: Arbitrary Centre $C(a, b)$ & Finding the Centre of Enlargement (`B9.3.3.1.2`)

26. Triangle $UVW$ has vertices $U(4, 3)$, $V(6, 3)$, and $W(4, 6)$. Enlarge △UVW from centre $C(2, 1)$ by scale factor $k = 2$.
    (a) Calculate the coordinates of $U'$, $V'$, and $W'$. `(3 marks)`
    (b) Verify that $|U'V'| = 2|UV|$. `(1 mark)`
27. Square $PQRS$ has vertices $P(5, 7)$, $Q(11, 7)$, $R(11, 13)$, and $S(5, 13)$. Reduce $PQRS$ from centre $C(2, 4)$ by scale factor $k = \frac{1}{3}$.
    (a) Calculate the coordinates of $P'$, $Q'$, $R'$, and $S'$. `(3 marks)`
    (b) Compare the area of $PQRS$ and the area of $P'Q'R'S'$ using the area scale factor $k²$. `(2 marks)`
28. Triangle $XYZ$ has vertices $X(3, 4)$, $Y(5, 4)$, and $Z(3, 6)$. Enlarge △XYZ from centre $C(1, 2)$ by **negative** scale factor $k = -2$.
    (a) Calculate the coordinates of $X'$, $Y'$, and $Z'$. `(3 marks)`
    (b) Show using displacement vectors **CX** and **CX′** that $C(1, 2)$ lies between $X$ and $X'$ with $|CX'| = 2|CX|$. `(2 marks)`
29. Under a positive enlargement, $A(3, 2) \to A'(7, 5)$ and $B(5, 2) \to B'(11, 5)$.
    (a) Find the scale factor $k$ of the enlargement. `(2 marks)`
    (b) Find the exact coordinates of the centre of enlargement $C(a, b)$. `(3 marks)`
30. Under an inverted enlargement, $M(4, 3) \to M'(-2, -3)$ and $N(6, 3) \to N'(-6, -3)$.
    (a) Calculate the negative scale factor $k$. `(2 marks)`
    (b) Determine the exact coordinates of the centre of enlargement $C(a, b)$. `(3 marks)`

### Section 7 — Paper 2 Structured: Area Scale ($k²$), Volume Scale ($|k|³$) & Real-Life Applications (`B9.3.3.1.1`, `B9.3.3.1.3`)

31. An architectural house plan of a rectangular living room is drawn to a linear scale of `1 : 50`. On the plan, the room measures `12 cm` by `8 cm`.
    (a) Find the actual length and width of the room in metres. `(2 marks)`
    (b) Find the area of the room on the plan in $\text{cm}²$, and verify the actual floor area in $\text{m}²$ using the area scale factor $k²$. `(3 marks)`
    (c) If ceramic floor tiles cost `GH₵ 85.00` per $\text{m}²$, calculate the total cost of tiling the living room. `(2 marks)`
32. Two mathematically similar triangular road-safety signs have base lengths `40 cm` and `100 cm`.
    (a) Find the linear scale factor $k$ from the smaller sign to the larger sign. `(1 mark)`
    (b) If the smaller sign requires `0.12 m²` of reflective paint, how many square metres of reflective paint does the larger sign need? `(2 marks)`
    (c) If `1 m²` of reflective paint costs `GH₵ 120.00`, find the difference in paint cost between the two signs. `(2 marks)`
33. A photocopy machine reduces a rectangular concert poster of area `720 cm²` to a flyer of area `80 cm²`.
    (a) Find the area scale factor and deduce the linear scale factor $k$ as a simplified fraction. `(2 marks)`
    (b) If the title banner on the original poster is `27 cm` wide, find its width on the reduced flyer. `(2 marks)`
34. A Ghanaian juice company sells two mathematically similar bottles of heights `12 cm` (regular) and `18 cm` (family).
    (a) Find the linear scale factor $k$ from the regular bottle to the family bottle as a simplified fraction. `(1 mark)`
    (b) If the regular bottle has a label surface area of `160 cm²`, find the label surface area of the family bottle. `(2 marks)`
    (c) If the regular bottle holds `320 ml` of pineapple juice, calculate the volume of the family bottle in `ml` and in `litres` using $k³$. `(3 marks)`
35. **[Review — Bank `Q_bcd5f9644525`, Mock 2026 Paper 2]** Convert the following and express your answers in standard form:
    (a) `31 days` into minutes; `(2 marks)`
    (b) `6 hours` into seconds. `(2 marks)`

### Section 8 — Paper 2 Structured: Congruence vs Similarity Proofs, Multi-Step Enlargement & Spiral Review (`B9.3.3.1.3`, `[Review]`)

36. Explain clearly why every enlargement with $|k| = 1$ produces a **congruent** image, whereas every enlargement with $|k| \neq 1$ produces a **similar** (non-congruent) image. Support your explanation with specific numerical facts for $k = +1$, $k = -1$, $k = 3$, and $k = -\frac{1}{2}$ (mentioning shape, angles, orientation, side ratio, and area ratio). `(5 marks)`
37. In triangle $ABC$, a straight line $DE$ is drawn parallel to $BC$ with $D$ on $AB$ and $E$ on $AC$, such that $|AD| = 6\text{ cm}$, $|DB| = 9\text{ cm}$, and $|DE| = 8\text{ cm}$.
    (a) Explain why △ABC is an enlargement of △ADE from centre $A$, and calculate the scale factor $k$. `(2 marks)`
    (b) Calculate the length $|BC|$. `(2 marks)`
    (c) If the area of △ADE is `24 cm²`, calculate (i) the area of △ABC, and (ii) the area of the trapezium $DBCE$. `(3 marks)`
38. A rectangular photograph measures `10 cm` by `15 cm`. It is enlarged by a positive scale factor $k$ so that its new perimeter becomes `125 cm`.
    (a) Calculate the value of $k$. `(2 marks)`
    (b) Find the dimensions and exact area of the enlarged photograph. `(3 marks)`
39. A square ceramic tile of side `20 cm` is enlarged by scale factor $k = 1.5$ to make a decorative wall plaque, and reduced by scale factor $k = 0.5$ to make a drinks coaster.
    (a) Find the side length and area of (i) the wall plaque, and (ii) the coaster. `(3 marks)`
    (b) How many coasters fit exactly inside one wall plaque with no gaps? Show how this equals the relative linear scale factor squared. `(2 marks)`
40. **[Review — Bank `Q_6a8af516c0d3`, Mock 2026 Paper 2]** Triangle $QPR$ is a right-angled triangle with the right angle at $R$. Given $|QR| = 6\text{ cm}$, $|PR| = 8\text{ cm}$, and $∠Q = θ$:
    (a) Calculate $|PQ|$ using Pythagoras' theorem. `(2 marks)`
    (b) Find $\tan θ$ as a simplified fraction. `(2 marks)`
    (c) If △QPR is enlarged by scale factor $k = 2.5$ to △Q′P′R′, state the new lengths $|Q'R'|$, $|P'R'|$, and $|Q'P'|$, and explain why $\tan(∠Q')$ stays **identical** to $\tan θ$. `(2 marks)`

---

## 9. Complete Worked Solutions & Marking Scheme

### Sections 1–3 — Paper 1 Objective Keys (with One-Line Reasons)

1. **C (`1 : 500` site plan)** — Drawing a large football pitch on paper uses $k = \frac{1}{500} = 0.002$, which satisfies $0 < k < 1$ (a reduction); options A, B, and D all make objects larger ($k > 1$).
2. **B (`The size of the figure does not change`)** — With $k = 2$, every length doubles and area quadruples, so the size *does* change (shape and angles remain unchanged).
3. **C (`5`)** — $k = \frac{|P'Q'|}{|PQ|} = \frac{15}{3} = 5$.
4. **A (`⅔`)** — $k = \frac{\text{Image}}{\text{Object}} = \frac{10}{15} = \frac{2}{3}$.
5. **C (`2.00`)** — $k = \frac{6}{3} = \frac{8}{4} = 2.00$.
6. **D (`3`)** — $k = \frac{|AE|}{|AB|} = \frac{15}{5} = 3$.
7. **B (`3/2`)** — $|AC| = |AE| + |EC| = 20 + 10 = 30\text{ cm}$, so $k = \frac{30}{20} = \frac{3}{2}$.
8. **B (`7.2 cm`)** — $|TR| = |TQ| + |QR| = 8 + 4 = 12\text{ cm} \implies k = \frac{12}{4} = 3 \implies |ST| = 3 \times 2.4 = 7.2\text{ cm}$.
9. **B (`−3/2`)** — Since $O$ lies between $G$ and $G'$, $|OG'| = 5 - 2 = 3\text{ cm}$ on the opposite side of $O$, so $k = -\frac{3}{2}$.
10. **D (`30 cm`)** — $k = \frac{10}{6} = \frac{15}{9} = \frac{20}{12} = \frac{5}{3} \implies b = \frac{5}{3} \times 18 = 30\text{ cm}$.
11. **A (`12`)** — Area factor $k² = 144 \implies k = \sqrt{144} = 12$.
12. **C (`1½`)** — Same side of $O$ so $k > 0$: $k² = \frac{9}{4} \implies k = \frac{3}{2} = 1\frac{1}{2}$.
13. **C (`616 cm²`)** — Original area $= \frac{22}{7} \times 7² = 154\text{ cm}²$; enlarged area $= 2² \times 154 = 616\text{ cm}²$.
14. **C (`GH₵ 6,000.00`)** — `[Review]` $0.3 \times \text{Income} = 1,800 \implies \text{Income} = \frac{1,800}{0.3} = 6,000$, i.e. `GH₵ 6,000.00`.
15. **C (`10`)** — `[Review]` Let Kojo's age be $x$: $x + 10 = 4(x - 5) \implies x + 10 = 4x - 20 \implies 3x = 30 \implies x = 10$.

---

### Section 4 — Solutions (Figures 1–3 & Spiral Review)

16. (a) From $O(0, 0)$ using $(x, y) \to (kx, ky)$:
    - $k = 2$: $A'(4, 4)$, $B'(8, 4)$, $C'(4, 8)$ `(1 mark)`.
    - $k = \frac{1}{2}$: $A''(1, 1)$, $B''(2, 1)$, $C''(1, 2)$ `(1 mark)`.
    (b) $|A'B'| = 8 - 4 = 4$, $|A''B''| = 2 - 1 = 1$, so $|A'B'| : |A''B''| = 4 : 1$ `(1 mark)`. Direct scale factor from △A″B″C″ to △A′B′C′ is $k = \frac{2}{1/2} = 4$ `(1 mark)`.
    (c) $\text{Area}(△A''B''C'') = \frac{1}{2}(1)(1) = 0.5$; $\text{Area}(△ABC) = \frac{1}{2}(2)(2) = 2$; $\text{Area}(△A'B'C') = \frac{1}{2}(4)(4) = 8$ `(1 mark)`. Ratio $= \frac{8}{0.5} = 16 = 4²$ `(1 mark)`.
17. (a) Distances from $O(0, 0)$:

$$|OP| = \sqrt{1^2 + 1^2} = \sqrt{2}, \qquad |OP'| = \sqrt{(-2)^2 + (-2)^2} = \sqrt{8} = 2\sqrt{2} = 2|OP|$$

    `(1 mark)`. The scale factor is negative because $P'$ lies on the **opposite side** of centre $O$ from $P$, producing an inverted ($180^\circ$) image `(1 mark)`.
    (b) For $k = -1$: $P''(-1, -1)$, $Q''(-3, -1)$, $R''(-1, -2)$ `(1 mark)`. Because $|k| = |-1| = 1$, △P″Q″R″ is **congruent** (≅) to △PQR (same shape and exact same size, turned $180^\circ$) `(1 mark)`.
    (c) $\text{Area}(△PQR) = \frac{1}{2}(2)(1) = 1\text{ sq. unit}$; $\text{Area}(△P'Q'R') = \frac{1}{2}(4)(2) = 4\text{ sq. units}$ `(1 mark)`. Area multiplies by $k² = (-2)² = +4$, which is always positive because squaring any negative real number gives a positive number `(1 mark)`.
18. (a) Enlarging by $k = 3$ stretches the horizontal width by a factor of `3` (`3` copies across) AND stretches the vertical height by a factor of `3` (`3` copies tall) `(1 mark)`. Because area is $\text{width} \times \text{height}$, the image holds $3 \times 3 = 3² = 9$ congruent unit copies `(1 mark)`.
    (b) For $k = 5$: number of congruent `2 cm × 1 cm` copies $= 5² = 25$ copies `(1 mark)`. New dimensions $= 10\text{ cm} \times 5\text{ cm}$, so $\text{Perimeter} = 2(10 + 5) = 30\text{ cm}$ and $\text{Area} = 25 \times 2 = 50\text{ cm}²$ `(1 mark)`.
    (c) Shared properties (any two): same shape, equal corresponding angles, parallel corresponding sides `(1 mark)`. Separating property: congruent enlargements preserve exact **size** ($|k| = 1$, same lengths and area), whereas similar enlargements change **size** ($|k| \neq 1$) `(1 mark)`.
19. (a) Scale factor from Fig. II to Fig. I:

$$k = \frac{|F'H'|}{|FH|} = \frac{20}{5} = 4$$

    `(1.5 marks)`. Then $|EF| = \frac{|E'F'|}{k} = \frac{12}{4} = 3\text{ cm}$ `(1.5 marks)`.
    (b) $\text{Area}(\text{Fig. I}) = k² \times \text{Area}(\text{Fig. II}) = 4² \times 15 = 16 \times 15 = 240\text{ cm}²$ `(2 marks)`.
20. `[Review]`
    (a) (i) A **circle** with centre $O$ and radius equal to the fixed distance `(1 mark)`. (ii) The **perpendicular bisector** of the line segment $AB$ `(1 mark)`.
    (b) Semicircle area:

$$A_{\text{semi}} = \frac{1}{2}\pi r^2 = \frac{1}{2} \times \frac{22}{7} \times 7 \times 7 = 11 \times 7 = 77\text{ cm}^2$$

    `(1.5 marks)`. Enlarged area ($k = 3$): $A' = 3² \times 77 = 9 \times 77 = 693\text{ cm}²$ `(1.5 marks)`.

---

### Section 5 — Solutions (Coordinate Enlargements from the Origin)

21. (a) Using $(x, y) \to (2x, 2y)$: $A₁(4, 2)$, $B₁(6, 8)$, $C₁(8, 4)$ `(1 mark each = 3 marks)`.
    (b) Reflection in $x$-axis uses $(x, y) \to (x, -y)$: $A₂(2, -1)$, $B₂(3, -4)$, $C₂(4, -2)$ `(2 marks)`.
    (c) △A₁B₁C₁ is **similar** to △ABC ($|k| = 2 \neq 1$); △A₂B₂C₂ is **congruent** to △ABC (reflection preserves size) `(1 mark)`.
22. (a) Reflection in $y$-axis uses $(x, y) \to (-x, y)$: $A₁(-1, 2)$, $B₁(-4, 2)$, $C₁(-4, 5)$, $D₁(-1, 5)$ `(2 marks)`.
    (b) Enlargement $k = -1$ from $O(0, 0)$ uses $(x, y) \to (-x, -y)$: $A₂(-1, -2)$, $B₂(-4, -2)$, $C₂(-4, -5)$, $D₂(-1, -5)$ `(2 marks)`.
    (c) Since $(-x, -y) \to (-x, y)$ keeps $x$ fixed and flips the sign of $y$, the single transformation is **reflection in the $x$-axis** (`y = 0`) `(2 marks)`.
23. (a) **Right-angled triangle** `(1 mark)`: $AB$ is horizontal ($y = 1.5$, length $4 - 1 = 3$) and $AC$ is vertical ($x = 1$, length $4 - 1.5 = 2.5$), so they meet at $∠BAC = 90^\circ$ `(1 mark)`.
    (b) (i) Reflection in $y$-axis: $A₁(-1, 1.5)$, $B₁(-4, 1.5)$, $C₁(-1, 4)$ `(1.5 marks)`. (ii) Enlargement $k = -1$ from $O$: $A₂(-1, -1.5)$, $B₂(-4, -1.5)$, $C₂(-1, -4)$ `(1.5 marks)`.
    (c) **Reflection in the $x$-axis** (`y = 0`) `(1 mark)`.
24. (a) For $k = \frac{1}{2}$: $J'(-2, 1)$, $K'(2, 1)$, $L'(2, 3)$, $M'(-2, 3)$ `(2 marks)`.
    (b) For $k = -\frac{1}{4}$: $J''(1, -0.5)$, $K''(-1, -0.5)$, $L''(-1, -1.5)$, $M''(1, -1.5)$ `(2 marks)`.
    (c) Object $JKLM$: width $= 4 - (-4) = 8$, height $= 6 - 2 = 4 \implies \text{Area} = 32\text{ sq. units}$.
    - $J'K'L'M'$: width $= 4$, height $= 2 \implies \text{Area} = 8 = (\frac{1}{2})² \times 32$ `(1 mark)`.
    - $J''K''L''M''$: width $= 2$, height $= 1 \implies \text{Area} = 2 = (-\frac{1}{4})² \times 32$ `(1 mark)`.
25. `[Review]`
    (a) Gradient $m = 7$, passes through $P(-2, -3)$:

$$y - (-3) = 7\bigl(x - (-2)\bigr) \implies y + 3 = 7(x + 2) = 7x + 14 \implies y = 7x + 11$$

    `(3 marks)`.
    (b) Substitute $R(k, 4)$: $4 = 7k + 11 \implies 7k = -7 \implies k = -1$ `(2 marks)`.

---

### Section 6 — Solutions (Arbitrary Centre $C(a, b)$ & Finding the Centre)

26. (a) Formula $(x', y') = (2 + 2(x - 2),\; 1 + 2(y - 1))$:
    - $U' = (2 + 2(4 - 2),\; 1 + 2(3 - 1)) = (2 + 4,\; 1 + 4) = (6, 5)$ `(1 mark)`.
    - $V' = (2 + 2(6 - 2),\; 1 + 2(3 - 1)) = (2 + 8,\; 1 + 4) = (10, 5)$ `(1 mark)`.
    - $W' = (2 + 2(4 - 2),\; 1 + 2(6 - 1)) = (2 + 4,\; 1 + 10) = (6, 11)$ `(1 mark)`.
    (b) $|UV| = 6 - 4 = 2$ and $|U'V'| = 10 - 6 = 4 = 2|UV|$ `(1 mark)`.
27. (a) Formula $(x', y') = (2 + \frac{1}{3}(x - 2),\; 4 + \frac{1}{3}(y - 4))$:
    - $P' = (2 + \frac{1}{3}(3),\; 4 + \frac{1}{3}(3)) = (3, 5)$
    - $Q' = (2 + \frac{1}{3}(9),\; 4 + \frac{1}{3}(3)) = (5, 5)$
    - $R' = (2 + \frac{1}{3}(9),\; 4 + \frac{1}{3}(9)) = (5, 7)$
    - $S' = (2 + \frac{1}{3}(3),\; 4 + \frac{1}{3}(9)) = (3, 7)$ `(3 marks)`.
    (b) Object side $= 11 - 5 = 6 \implies \text{Area}(PQRS) = 36\text{ sq. units}$. Image side $= 5 - 3 = 2 \implies \text{Area}(P'Q'R'S') = 4\text{ sq. units}$. Ratio $= \frac{4}{36} = \frac{1}{9} = (\frac{1}{3})² = k²$ `(2 marks)`.
28. (a) Formula $(x', y') = (1 - 2(x - 1),\; 2 - 2(y - 2))$:
    - $X' = (1 - 2(2),\; 2 - 2(2)) = (-3, -2)$ `(1 mark)`.
    - $Y' = (1 - 2(4),\; 2 - 2(2)) = (-7, -2)$ `(1 mark)`.
    - $Z' = (1 - 2(2),\; 2 - 2(4)) = (-3, -6)$ `(1 mark)`.
    (b) Compute displacement vectors from $C(1, 2)$:

$$\overrightarrow{CX} = \begin{pmatrix} 3 - 1 \\ 4 - 2 \end{pmatrix} = \begin{pmatrix} 2 \\ 2 \end{pmatrix}, \qquad \overrightarrow{CX'} = \begin{pmatrix} -3 - 1 \\ -2 - 2 \end{pmatrix} = \begin{pmatrix} -4 \\ -4 \end{pmatrix} = -2\overrightarrow{CX}$$

    Since **CX′** $= -2$**CX**, $X'$ lies in the exact opposite direction from $C$ at twice the distance, so $C$ sits between $X$ and $X'$ with $|CX'| = 2|CX|$ `(2 marks)`.
29. (a) Signed scale factor:

$$k = \frac{x_{B'} - x_{A'}}{x_B - x_A} = \frac{11 - 7}{5 - 3} = \frac{4}{2} = 2$$

    `(2 marks)`.
    (b) Solve $7 = a + 2(3 - a)$ and $5 = b + 2(2 - b)$:

$$7 = 6 - a \implies a = -1, \qquad 5 = 4 - b \implies b = -1$$

    Centre of enlargement **$C(-1, -1)$** `(3 marks)`.
30. (a) Signed scale factor:

$$k = \frac{x_{N'} - x_{M'}}{x_N - x_M} = \frac{-6 - (-2)}{6 - 4} = \frac{-4}{2} = -2$$

    `(2 marks)`.
    (b) Solve $-2 = a - 2(4 - a)$ and $-3 = b - 2(3 - b)$:

$$-2 = 3a - 8 \implies 3a = 6 \implies a = 2, \qquad -3 = 3b - 6 \implies 3b = 3 \implies b = 1$$

    Centre of enlargement **$C(2, 1)$** `(3 marks)`.

---

### Section 7 — Solutions (Area Scale, Volume Scale & Real-Life Applications)

31. (a) Scale `1 : 50` means multiply plan dimensions by $k = 50$:
    - Actual length $= 12 \times 50 = 600\text{ cm} = 6\text{ m}$ `(1 mark)`.
    - Actual width $= 8 \times 50 = 400\text{ cm} = 4\text{ m}$ `(1 mark)`.
    (b) Plan area $= 12 \times 8 = 96\text{ cm}²$ `(1 mark)`. Using $k² = 50² = 2,500$:

$$\text{Actual Area} = 2{,}500 \times 96 = 240{,}000\text{ cm}^2 = \frac{240{,}000}{10{,}000}\text{ m}^2 = 24\text{ m}^2$$

    *(Check: $6\text{ m} \times 4\text{ m} = 24\text{ m}²$!)* `(2 marks)`.
    (c) Tiling cost $= 24 \times 85.00 = 2,040.00$, so total cost is **`GH₵ 2,040.00`** `(2 marks)`.
32. (a) Linear scale factor $k = \frac{100}{40} = \frac{5}{2} = 2.5$ `(1 mark)`.
    (b) Area scale factor $k² = 2.5² = 6.25$; paint for larger sign $= 6.25 \times 0.12 = 0.75\text{ m}²$ `(2 marks)`.
    (c) Difference in paint area $= 0.75 - 0.12 = 0.63\text{ m}²$; cost difference $= 0.63 \times 120.00 =$ **`GH₵ 75.60`** `(2 marks)`.
33. (a) Area scale factor:

$$k^2 = \frac{80}{720} = \frac{1}{9} \implies k = \sqrt{\frac{1}{9}} = \frac{1}{3}$$

    `(2 marks)`.
    (b) Reduced banner width $= \frac{1}{3} \times 27\text{ cm} = 9\text{ cm}$ `(2 marks)`.
34. (a) Linear scale factor $k = \frac{18}{12} = \frac{3}{2}$ `(1 mark)`.
    (b) Label surface area scales by $k² = (\frac{3}{2})² = \frac{9}{4}$:

$$\text{Area}_{\text{family}} = \frac{9}{4} \times 160 = 9 \times 40 = 360\text{ cm}^2$$

    `(2 marks)`.
    (c) Volume scales by $k³ = (\frac{3}{2})³ = \frac{27}{8}$:

$$\text{Volume}_{\text{family}} = \frac{27}{8} \times 320 = 27 \times 40 = 1{,}080\text{ ml} = 1.08\text{ litres}$$

    `(3 marks)`.
35. `[Review]`
    (a) $31\text{ days} = 31 \times 24 \times 60 = 44,640\text{ min} = 4.464 \times 10⁴\text{ minutes}$ `(2 marks)`.
    (b) $6\text{ hours} = 6 \times 60 \times 60 = 21,600\text{ s} = 2.16 \times 10⁴\text{ seconds}$ `(2 marks)`.

---

### Section 8 — Solutions (Congruence vs Similarity Proofs, Multi-Step Enlargement & Spiral Review)

36. Under any enlargement ($k \neq 0$), shape, interior angles, and parallelism of corresponding sides are always preserved, while every side multiplies by $|k|$ and every area multiplies by $k²$ `(1 mark)`.
    - **Congruence ($|k| = 1$)**: When $|k| = 1$, side ratio is $1 : 1$ and area ratio is $1² = 1$, so the image keeps both the **exact same shape and exact same size** `(1 mark)`. Specifically: $k = +1$ maps every point to itself (upright identical copy), while $k = -1$ produces an inverted $180^\circ$ half-turn of identical dimensions `(1 mark)`.
    - **Similarity ($|k| \neq 1$)**: When $|k| \neq 1$, angles stay equal and sides stay parallel, but lengths and areas change — producing a **similar** (non-congruent) figure `(1 mark)`. Specifically: $k = 3$ gives an upright image with sides $\times 3$ and area $\times 9$, while $k = -\frac{1}{2}$ gives an inverted image with sides halved ($\times \frac{1}{2}$) and area quartered ($\times \frac{1}{4}$) `(1 mark)`.
37. (a) Because $DE \parallel BC$, corresponding angles are equal ($∠ADE = ∠ABC$ and $∠AED = ∠ACB$) and both triangles share $∠A$, so △ABC is a positive enlargement of △ADE from centre $A$ `(1 mark)`. Full side $|AB| = |AD| + |DB| = 6 + 9 = 15\text{ cm}$, giving:

$$k = \frac{|AB|}{|AD|} = \frac{15}{6} = \frac{5}{2} = 2.5$$

    `(1 mark)`.
    (b) $|BC| = k \times |DE| = 2.5 \times 8 = 20\text{ cm}$ `(2 marks)`.
    (c) (i) $\text{Area}(△ABC) = k² \times \text{Area}(△ADE) = (\frac{5}{2})² \times 24 = \frac{25}{4} \times 24 = 25 \times 6 = 150\text{ cm}²$ `(2 marks)`.
    (ii) $\text{Area}(\text{trapezium } DBCE) = \text{Area}(△ABC) - \text{Area}(△ADE) = 150 - 24 = 126\text{ cm}²$ `(1 mark)`.
38. (a) Original perimeter $= 2(10 + 15) = 50\text{ cm}$. Since perimeter scales linearly by $k$:

$$k = \frac{125}{50} = \frac{5}{2} = 2.5$$

    `(2 marks)`.
    (b) Enlarged dimensions: $2.5 \times 10 = 25\text{ cm}$ by $2.5 \times 15 = 37.5\text{ cm}$ `(1.5 marks)`. Area $= 25 \times 37.5 = 937.5\text{ cm}²$ (check: $2.5² \times 150 = 6.25 \times 150 = 937.5\text{ cm}²$) `(1.5 marks)`.
39. (a) (i) Wall plaque ($k = 1.5$): side $= 1.5 \times 20 = 30\text{ cm}$, area $= 30² = 900\text{ cm}²$ `(1.5 marks)`.
    (ii) Coaster ($k = 0.5$): side $= 0.5 \times 20 = 10\text{ cm}$, area $= 10² = 100\text{ cm}²$ `(1.5 marks)`.
    (b) Number of coasters $= \frac{900}{100} = 9$ coasters `(1 mark)`. Relative linear scale factor from coaster to wall plaque $= \frac{30}{10} = \frac{1.5}{0.5} = 3$, and $3² = 9$ `(1 mark)`.
40. `[Review + Similarity Bridge]`
    (a) Right angle at $R$, so $PQ$ is the hypotenuse:

$$|PQ| = \sqrt{|QR|^2 + |PR|^2} = \sqrt{6^2 + 8^2} = \sqrt{36 + 64} = \sqrt{100} = 10\text{ cm}$$

    `(2 marks)`.
    (b) Opposite to $∠Q$ is $PR = 8\text{ cm}$ and adjacent is $QR = 6\text{ cm}$:

$$\tan \theta = \frac{|PR|}{|QR|} = \frac{8}{6} = \frac{4}{3}$$

    `(2 marks)`.
    (c) Under $k = 2.5$: $|Q'R'| = 2.5 \times 6 = 15\text{ cm}$, $|P'R'| = 2.5 \times 8 = 20\text{ cm}$, $|Q'P'| = 2.5 \times 10 = 25\text{ cm}$ `(1 mark)`. Therefore $\tan(∠Q') = \frac{20}{15} = \frac{4}{3} = \tan θ$ — enlargement preserves corresponding angles and scales both sides by the exact same factor $k$, which cancels out in the ratio `(1 mark)`.
