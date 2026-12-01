# Strand 3: Geometry and Measurement
## Sub-strand 2: Measurement and Vectors
### Lesson 6 (Grade 9 Lesson 26): 3D Nets & Surface Area (Cuboids & Triangular Prisms), Parallel/Perpendicular Vectors & Parallelogram Law

---

## 1. Curriculum Standard and Overview

- **Strand**: 3 — Geometry and Measurement
- **Sub-strand**: 2 — Measurement and Vectors
- **Content Standards**:
  - `B9.3.2.1` — Identify cuboids and triangular prisms, draw their nets to construct the 3D shapes, and use the nets to determine total surface area.
  - `B9.3.2.2` — Solve problems involving bearings and addition/subtraction of vectors, parallel and perpendicular vectors, and vector resolution.
- **Indicators**:
  - **B9.3.2.1.1** — Identify cuboids and triangular prisms; draw their nets to construct the 3D shapes and use them to determine surface area.
  - **B9.3.2.1.2** — Use the net of a cuboid to determine its total surface area (closed, open-top, and real-life painting/cardboard costing in `GH₵`).
  - **B9.3.2.1.3** — Use the net of a right triangular prism to determine its total surface area (including using Pythagoras' theorem when a slant edge or height is unknown).
  - **B9.3.2.2.1** — Show an understanding of parallel vectors and perpendicular (orthogonal) vectors.
  - **B9.3.2.2.2** — Apply the triangular and parallelogram laws of vector addition to resolve vectors.
- **Scope of this lesson**:
  1. Words to know first — plain-English glossary for 3D solids, nets, surface area, and vector geometry.
  2. Identifying cuboids and right triangular prisms (faces, edges, vertices, Euler's formula check) and unfolding valid 2D nets (**Figures 1 and 2**).
  3. Total surface area of closed cuboids, cubes, and open-top rectangular containers, plus reverse-height and `GH₵` costing problems.
  4. Total surface area of right triangular prisms (right-angled and isosceles triangular ends, Pythagoras' theorem for missing slant edges, open-floor tents, and unknown prism length).
  5. Parallel vectors (scalar multiple, zero cross-product test, same vs opposite direction) and perpendicular/orthogonal vectors (zero dot product, negative-reciprocal gradients, finding unknown $k$ or $m$) (**Figure 3**).
  6. Triangle Law (head-to-tail) and Parallelogram Law (common-tail diagonal) of vector addition, midpoints, and bearing-displacement resolution (**Figure 4**).
- **Authentic BECE and Mock Bank links covered** (23 authentic items):
  - **3D Solids, Nets & Cuboids**: `Q_149efc6d76c0` (BECE 2009), `Q_9cecae668c4d` (BECE 2013), `Q_d6bb37e60ec6` (BECE 2015), `Q_4a2d104da613` (BECE 2018), `Q_9a10ad6074df` (Mock 2023), `Q_0c408fcf74c9` (BECE 1992), `Q_3eadb9a5d081` (BECE 2004 Paper 2), `Q_c37f09c054fd` (BECE 2005).
  - **Vectors (Parallel, Triangle/Parallelogram Laws & Magnitude)**: `Q_32f0eca26176`, `Q_71a1610e7d6b`, `Q_9b0ecad74147` (Mock 2026), `Q_edbeccdabe88` (Mock 2026 Paper 2), `Q_0170e5348eae`, `Q_8373e57199e2` (BECE 2015 Paper 2), `Q_bd1e1cd16f2a`, `Q_614d6d2bc705`, `Q_3f0701926f91`.
  - **Spiral Review (`[Review]`, Strands 1–3)**: `Q_575b1181ae67` (BECE 2015), `Q_4c4a7e36718f` (BECE 2012), `Q_9156577c430f` (Mock 2026), `Q_4ca189ef1e50` (BECE 2002), `Q_968dc8156237` (BECE 2015 Paper 2), `Q_6177b14870f3` (BECE 2023 Paper 2).
- **Exercise quota**: **8 exercise sections × 5 questions = 40 questions** (Sections 1–3 Paper 1 Objective MCQs A–D; Sections 4–8 Paper 2 Structured with mark allocations), including **15% spiral review (`6/40` questions tagged `[Review]`)** from Grade 9 Strands 1–3, plus complete step-by-step worked solutions and marking scheme.

---

## 2. Preamble — From Flat Cardboard to 3D Packaging, and From Maps to Forces

Walk into any supermarket or print shop in Accra, Kumasi, or Takoradi and look at a Milo carton, a toothpaste box, or a triangular Toblerone chocolate pack. Before any box is glued into a 3D shape, a factory cuts it out of a **single flat sheet of cardboard**. That flat pattern is called a **net**. Knowing how to unfold a 3D solid into its flat net lets a manufacturer calculate the exact **total surface area (TSA)** of cardboard, paint, waterproof canvas, or ceramic tiles required — and work out the exact cost in Ghana cedis (`GH₵`) without wasting material.

In the second half of this lesson, we level up the **column vectors** you met earlier in Sub-strand 2. Engineers, pilots, surveyors, and boat captains constantly ask three practical questions about movement and forces:
1. Are two roads, girders, or paths pointing along the exact same line (**parallel vectors**)?
2. Do two walls, beams, or forces meet at a sharp $90^\circ$ right angle (**perpendicular / orthogonal vectors**)?
3. When two displacements happen one after the other (**Triangle Law**) or two tugboats pull a ship at the same time from one hook (**Parallelogram Law**), what is the single **resultant** motion?

Both halves of this lesson turn visual geometry into quick, rock-solid arithmetic.

### Words to know first

| Term | Plain-English meaning | Quick check / formula |
| :--- | :--- | :--- |
| **3D solid** | A solid object with three dimensions: length, breadth (width), and height. | Cuboid, cube, triangular prism |
| **Face** | A flat 2D surface on the outside of a 3D solid. | A cuboid has `6` rectangular faces |
| **Edge** | A straight line segment where two faces meet. | A cuboid has `12` edges |
| **Vertex (pl. vertices)** | A corner point where three or more edges meet. | A cuboid has `8` vertices |
| **Net** | A flat 2D pattern of connected faces that folds along dashed lines to form a 3D solid with no overlaps or gaps. | Cut a cardboard box along its edges and lay it flat |
| **Cuboid** | A box-shaped 3D solid with `6` rectangular faces (`3` identical opposite pairs), `12` edges, and `8` vertices. | Matchbox, textbook, water tank |
| **Cube** | A special cuboid whose `6` faces are all identical squares of side $s$. | Sugar cube, standard die |
| **Right triangular prism** | A solid with `2` congruent parallel triangular ends joined at $90^\circ$ by `3` rectangular side faces. | Tent, Toblerone box, roof truss |
| **Cross-section** | The flat 2D shape you see when you slice a prism straight across parallel to its ends. | Uniform triangle along the whole length $L$ |
| **Total Surface Area (TSA)** | The sum of the areas of **all** outer faces of a 3D solid, measured in square units ($\text{cm}²$ or $\text{m}²$). | Sum of every face area in the net |
| **Open-top solid** | A box, tank, or pool that has **no lid** (so you omit the top face area when computing surface area). | Open crate, tiled swimming pool |
| **Vector** | A quantity that has **both magnitude (size) and direction**. | Displacement, velocity, force |
| **Scalar** | A plain number with size only and no direction. | Mass, length, area, scale factor $k$ |
| **Column vector** | A 2D vector written vertically with horizontal step $x$ on top and vertical step $y$ underneath. | Right/up = positive; left/down = negative |
| **Magnitude** | The exact length (size) of a vector, found by Pythagoras' theorem. | $\sqrt{x² + y²}$ |
| **Parallel vectors** | Non-zero vectors pointing in the **exact same** or **exact opposite** direction (one is a scalar multiple of the other). | **u** = $k$**v**, or $x₁ y₂ - x₂ y₁ = 0$ |
| **Perpendicular (orthogonal) vectors** | Two non-zero vectors that meet at a $90^\circ$ right angle. | Dot product $x₁ x₂ + y₁ y₂ = 0$ |
| **Dot product** | Multiply top numbers together, multiply bottom numbers together, and add the two products. | $x₁ x₂ + y₁ y₂$ |
| **Resultant vector** | The single vector that has the exact same combined effect as two or more vectors acting together. | Sum of the component vectors |
| **Triangle Law** | Place the tail of the second vector at the head of the first; the resultant closes the triangle from first tail to last head. | **AB** + **BC** = **AC** |
| **Parallelogram Law** | Place both vectors starting from the **same tail** $O$ and complete the parallelogram; the resultant is the diagonal from $O$. | **OA** + **OB** = **OC** |

---

## 3. Identifying Cuboids, Right Triangular Prisms & Their 2D Nets (`B9.3.2.1.1`)

Every polyhedron (flat-faced 3D solid) obeys **Euler's formula**, which is an instant exam error-checker:

$$F + V - E = 2$$

where $F$ = number of faces, $V$ = number of vertices, and $E$ = number of edges.

| 3D Solid | Faces ($F$) | Shape of Faces | Edges ($E$) | Vertices ($V$) | Euler Check ($F + V - E$) |
| :--- | :---: | :--- | :---: | :---: | :---: |
| **Cuboid** (rectangular prism) | `6` | `3` pairs of congruent rectangles | `12` | `8` | $6 + 8 - 12 = 2$ |
| **Cube** (special cuboid) | `6` | `6` congruent squares | `12` | `8` | $6 + 8 - 12 = 2$ |
| **Right triangular prism** | `5` | `2` congruent triangles + `3` rectangles | `9` | `6` | $5 + 6 - 9 = 2$ |

### 3.1 Unfolding a Cuboid into Its 2D Net

Imagine cutting a closed cardboard cuboid of length $l = 8\text{ cm}$, breadth $b = 5\text{ cm}$, and height $h = 4\text{ cm}$ along selected edges and flattening it onto a desk. You get **6 rectangles** arranged in **3 opposite matching pairs**:
- **Base and Top**: two identical $l \times b$ rectangles ($8\text{ cm} \times 5\text{ cm}$).
- **Front and Back**: two identical $l \times h$ rectangles ($8\text{ cm} \times 4\text{ cm}$).
- **Left and Right**: two identical $b \times h$ rectangles ($5\text{ cm} \times 4\text{ cm}$).

![Figure 1: 3D cuboid of dimensions 8 cm by 5 cm by 4 cm alongside its unfolded 2D cross net](diagrams/figure_01_cuboid_and_net.png)

> **Figure 1:** A closed cuboid ($l = 8\text{ cm}, b = 5\text{ cm}, h = 4\text{ cm}$) unfolded into a valid 2D net. Dashed lines show fold creases; matching tints highlight the three opposite face pairs.

**How to check if a cuboid net is valid (exam test):**
1. Count the rectangles — there must be **6** (or **5** for an open-top box).
2. Every edge that folds to meet another edge must have the **exact same length**. In **Figure 1**, the Left face ($4 \times 5$) folds up along the $5\text{ cm}$ edge of the Base, and its $4\text{ cm}$ vertical edges meet the $4\text{ cm}$ side edges of the Front and Back flaps cleanly.
3. No two faces may land on top of each other when folded (for instance, putting both the Front and Back flaps on the same side of the central strip causes an overlap and leaves an open gap on the opposite side).

### 3.2 Unfolding a Right Triangular Prism into Its 2D Net

A **right triangular prism** has two identical triangular bases joined by three rectangular side faces whose shared length is the **prism length** $L$. Look at **Figure 2**: the cross-section is a right-angled triangle with legs $6\text{ cm}$ and $8\text{ cm}$ and hypotenuse $10\text{ cm}$, and the prism length is $L = 12\text{ cm}$.

![Figure 2: 3D right triangular prism with 6 cm, 8 cm, 10 cm triangular cross-section and length 12 cm alongside its unfolded 2D net](diagrams/figure_02_triangular_prism_and_net.png)

> **Figure 2:** A right triangular prism ($6\text{ cm}, 8\text{ cm}, 10\text{ cm}$ right-angled triangular ends; length $L = 12\text{ cm}$) unfolded into its 2D net showing 2 congruent right triangles ($T₁, T₂$) and 3 rectangular lateral faces.

Study how the edges lock together in **Figure 2**:
- The three rectangles sit side-by-side to form one wide strip of height $L = 12\text{ cm}$ and total width equal to the **perimeter of the triangle**: $6 + 8 + 10 = 24\text{ cm}$.
- The two congruent triangles $T₁$ and $T₂$ hinge on opposite ends of the middle $8\text{ cm}$ rectangle, with their $90^\circ$ corners on the left so the $6\text{ cm}$ leg folds directly onto the top of the $6 \times 12$ Side rectangle and the $10\text{ cm}$ hypotenuse folds cleanly onto the $10 \times 12$ Slant rectangle!

---

## 4. Total Surface Area of Cuboids and Cubes from Nets (`B9.3.2.1.2`)

Add the areas of all 6 faces in **Figure 1**:

$$\text{TSA}_{\text{closed cuboid}} = 2(lb) + 2(lh) + 2(bh) = 2(lb + lh + bh)$$

Special cases you must recognise immediately in BECE Paper 1 and Paper 2:
- **Closed cube** (where $l = b = h = s$):

$$\text{TSA}_{\text{cube}} = 6s^2$$

- **Open-top cuboid** (a box, tank, or swimming pool with **no lid** — keep 1 base + 4 vertical walls):

$$\text{Area}_{\text{open cuboid}} = lb + 2(lh + bh) = lb + 2h(l + b)$$

- **Four walls only** (e.g. painting room walls, no floor and no ceiling):

$$\text{Area}_{\text{walls}} = 2h(l + b) = \text{Perimeter of base} \times \text{height}$$

- **Unit conversion warning (huge BECE trap!)**: Since $1\text{ m} = 100\text{ cm}$,

$$1\text{ m}^2 = 100\text{ cm} \times 100\text{ cm} = 10{,}000\text{ cm}^2$$

Never divide $\text{cm}²$ by $100$ to get $\text{m}²$ — always divide by **`10,000`** (or convert all dimensions to metres *before* multiplying)!

---

## 5. Total Surface Area of Right Triangular Prisms from Nets (`B9.3.2.1.3`)

Look back at the unfolded net in **Figure 2**. The five faces split neatly into two parts:
1. **Two congruent triangular ends**: $2 \times \text{Area of one triangle} = 2 \times (\frac{1}{2} \times b \times h) = b \times h$.
2. **Three rectangular lateral faces**: together they form one big rectangle whose width is the **perimeter of the triangle** ($a + b + c$) and whose height is the **prism length** ($L$).

Therefore:

$$\text{TSA}_{\text{triangular prism}} = 2 \times \text{Area}_{\triangle} + (a + b + c) \times L$$

**Two critical BECE checks before substituting numbers:**
1. **Is a side of the triangle missing?**
   - If the base is a **right-angled triangle** with known legs $a$ and $b$, find the slant hypotenuse $c$ first using **Pythagoras' theorem**:

$$c = \sqrt{a^2 + b^2}$$

   - If the base is an **isosceles triangle** with base $b$ and equal slanted sides $s$, drop a perpendicular line from the apex to the midpoint of the base (cutting the base in half to $\frac{b}{2}$) to form two right-angled triangles, then find the perpendicular height:

$$h_{\triangle} = \sqrt{s^2 - \left(\frac{b}{2}\right)^2}$$

2. **Is one face missing?** For example, a camping tent with **no groundsheet/floor** removes the bottom $b \times L$ rectangle, leaving only the 2 triangular ends plus the 2 slanted roof rectangles!

---

## 6. Parallel and Perpendicular (Orthogonal) Vectors (`B9.3.2.2.1`)

Suppose we have two non-zero 2D column vectors:

$$\mathbf{u} = \begin{pmatrix} x_1 \\ y_1 \end{pmatrix} \qquad \text{and} \qquad \mathbf{v} = \begin{pmatrix} x_2 \\ y_2 \end{pmatrix}$$

![Figure 3: Cartesian axes showing parallel vectors u and v with identical slope 1/2, and perpendicular vectors a and b meeting at a 90 degree right angle](diagrams/figure_03_parallel_perpendicular_vectors.png)

> **Figure 3:** Left — Parallel vectors **u** and **v** share the exact same slope ($m = \frac{1}{2}$) and satisfy $\mathbf{v} = 2\mathbf{u}$. Right — Perpendicular (orthogonal) vectors **a** and **b** meet at $90^\circ$ at the origin $O$ and satisfy $\mathbf{a} \cdot \mathbf{b} = 0$.

### 6.1 Parallel Vectors (Same or Opposite Direction)

Two non-zero vectors are **parallel** if they lie along the same line or along parallel lines. There are **three equivalent tests** — use whichever is fastest for the question:

1. **Scalar multiple test:** There exists a non-zero constant $k$ such that

$$\mathbf{v} = k\mathbf{u} \iff \begin{pmatrix} x_2 \\ y_2 \end{pmatrix} = \begin{pmatrix} k x_1 \\ k y_1 \end{pmatrix}$$

   - If $k > 0$, **u** and **v** point in the **same direction** (like **u** and **v** = $2$**u** in **Figure 3 Left**).
   - If $k < 0$, **u** and **v** point in **opposite directions** (**anti-parallel**, e.g. $(5, 2)$ and $(-15, -6)$ where $k = -3$).
2. **Cross-product zero test** (fastest when finding an unknown variable $m$ or $k$, and works even when a component is $0$!):

$$x_1 y_2 - x_2 y_1 = 0$$

3. **Equal gradient test** (when $x₁ \ne 0$ and $x₂ \ne 0$):

$$\frac{y_1}{x_1} = \frac{y_2}{x_2}$$

### 6.2 Perpendicular / Orthogonal Vectors (90° Angle)

Two non-zero vectors meet at $90^\circ$ (**perpendicular** or **orthogonal**) if and only if their **dot product (scalar product)** is zero:

$$\mathbf{a} \cdot \mathbf{b} = x_1 x_2 + y_1 y_2 = 0$$

Let's verify this on **Figure 3 Right** where **a** = $(3, 2)$ and **b** = $(-2, 3)$:
- **Dot product check**: $3(-2) + 2(3) = -6 + 6 = 0$, so **a** ⊥ **b**.
- **Gradient check** (when neither vector is vertical): $m₁ = \frac{2}{3}$ and $m₂ = \frac{3}{-2} = -\frac{3}{2}$, so

$$m_1 \times m_2 = \frac{2}{3} \times \left(-\frac{3}{2}\right) = -1$$

**Instant 90° trick:** Given ANY vector $(x, y)$, **swap the two numbers and flip the sign of ONE of them** to produce a perpendicular vector immediately:
- $90^\circ$ anticlockwise: $(x, y) \to (-y, x)$ — e.g. $(3, 2) \to (-2, 3)$.
- $90^\circ$ clockwise: $(x, y) \to (y, -x)$ — e.g. $(3, 2) \to (2, -3)$.

Both satisfy $x(-y) + y(x) = 0$!

---

## 7. Triangle Law, Parallelogram Law & Vector Resolution (`B9.3.2.2.2`)

To add two column vectors algebraically, add their horizontal ($x$) components and add their vertical ($y$) components:

$$\begin{pmatrix} x_1 \\ y_1 \end{pmatrix} + \begin{pmatrix} x_2 \\ y_2 \end{pmatrix} = \begin{pmatrix} x_1 + x_2 \\ y_1 + y_2 \end{pmatrix}$$

Geometrically, two classic laws explain what this addition means on a diagram (**Figure 4**):

![Figure 4: Side-by-side comparison of the Triangle Law (head-to-tail) and Parallelogram Law (common tail O) of vector addition](diagrams/figure_04_triangle_parallelogram_laws.png)

> **Figure 4:** Left — The **Triangle Law** joins vectors head-to-tail (**AB** + **BC** = **AC**). Right — The **Parallelogram Law** places both vectors at a common origin tail $O$; the resultant **OC** is the diagonal through $O$.

### 7.1 The Triangle Law (Head-to-Tail)

Walk from $A$ to $B$ (vector **a**), then from $B$ to $C$ (vector **b**). Your net displacement is directly from $A$ to $C$:

$$\overrightarrow{AB} + \overrightarrow{BC} = \overrightarrow{AC}$$

Notice how the middle letter $B$ links together and cancels out! Rearranging gives the two essential subtraction forms:

$$\overrightarrow{BC} = \overrightarrow{AC} - \overrightarrow{AB} \qquad \text{and} \qquad \overrightarrow{AB} = \overrightarrow{OB} - \overrightarrow{OA}$$

### 7.2 The Parallelogram Law (Common Tail)

When two forces or velocities pull on the **same point** $O$ at the same time along **OA** = **a** and **OB** = **b** (**Figure 4 Right**), complete the parallelogram $OACB$ (so **AC** = **b** and **BC** = **a**). Then:

$$\overrightarrow{OA} + \overrightarrow{OB} = \overrightarrow{OC}$$

**Two bonus consequences of the Parallelogram Law:**
1. **Same result as the Triangle Law:** Because **AC** = **OB** = **b**, walking $O \to A \to C$ gives **OA** + **AC** = **OC**. Both laws always give the exact same resultant vector!
2. **Midpoint of diagonals:** The diagonals $OC$ and $AB$ bisect each other at midpoint $M$:

$$\overrightarrow{OM} = \frac{1}{2}\overrightarrow{OC} = \frac{1}{2}(\mathbf{a} + \mathbf{b}) = \begin{pmatrix} \frac{x_1 + x_2}{2} \\ \frac{y_1 + y_2}{2} \end{pmatrix}$$

### 7.3 Vector Resolution & Cardinal Bearings

Resolving a displacement or force means breaking it into **East–West ($x$)** and **North–South ($y$)** components:
- **North** (bearing `000°`): $(0, +d)$
- **East** (bearing `090°`): $(+d, 0)$
- **South** (bearing `180°`): $(0, -d)$
- **West** (bearing `270°`): $(-d, 0)$

Add all leg column vectors to get the resultant vector **R** = $(x, y)$, then compute the straight-line distance from the start using Pythagoras:

$$|\mathbf{R}| = \sqrt{R_x^2 + R_y^2}$$

---

## 8. Twenty Step-by-Step Worked Examples

### Example 1 — Faces, Edges & Vertices of a Cuboid (`Q_149efc6d76c0` BECE 2009; `Q_9cecae668c4d` BECE 2013; `Q_d6bb37e60ec6` BECE 2015)
State the number of (a) faces, (b) edges, and (c) vertices of a cuboid, and verify Euler's formula.

**Solution:**
- (a) A cuboid has **6 faces** (`3` opposite pairs of rectangles: top/bottom, front/back, left/right).
- (b) A cuboid has **12 edges** (`4` lengths, `4` breadths, `4` heights).
- (c) A cuboid has **8 vertices** (`4` corners on the top face and `4` corners on the bottom face).
- Euler's formula check: $F + V - E = 6 + 8 - 12 = 2$. Confirmed.

---

### Example 2 — Faces, Edges & Vertices of a Right Triangular Prism (`Q_4a2d104da613` BECE 2018; `Q_9a10ad6074df` Mock 2023)
Which 3D solid has `5` faces, `6` vertices, and `9` edges? List the shapes of all 5 faces and check Euler's formula.

**Solution:**
- Count the faces of a **right triangular prism** (**Figure 2**):
  - `2` congruent triangular ends + `3` rectangular lateral faces = **5 faces**.
  - `3` corners at the front triangle + `3` corners at the back triangle = **6 vertices**.
  - `3` edges on front triangle + `3` edges on back triangle + `3` connecting length edges = **9 edges**.
- Euler's formula check: $F + V - E = 5 + 6 - 9 = 2$.
- **Answer:** **Triangular prism**.

---

### Example 3 — Checking Whether a Net Is Valid (Ref. Figures 1 & 2)
A student draws a net for a closed cuboid made of `6` rectangles: `4` rectangles in a straight horizontal row (`Left 4×5`, `Base 8×5`, `Right 4×5`, `Top 8×5`), and attaches **both** `8×4` flaps (`Front` and `Back`) to the **top** edge of `Base` and `Top` respectively. Explain why this works or fails, and compare with **Figure 1**.

**Solution:**
- Check **Figure 1**: `Front (8×4)` is on the **bottom** edge of `Base`, and `Back (8×4)` is on the **top** edge of `Base`, so when folded up they close the front and back openings cleanly with zero overlap.
- In the student's modified net: when `Top (8×5)` folds over the lid, a flap attached to the **top** edge of `Top` folds down onto the **back** face — right on top of the `Back` flap attached to `Base`! That creates a **double-layered back** and leaves the **front open**.
- **Rule:** For a valid cuboid net, the two side flaps (`Front` and `Back`) must sit on **opposite sides** of the central 4-face strip.

---

### Example 4 — Closed Cuboid TSA from Its Net (Matches Figure 1)
Using **Figure 1**, find the total surface area of the closed cuboid with length $l = 8\text{ cm}$, breadth $b = 5\text{ cm}$, and height $h = 4\text{ cm}$.

**Solution:**
From the 6 rectangles in the unfolded net (**Figure 1**):
- Base + Top: $2 \times (8 \times 5) = 2 \times 40 = 80\text{ cm}²$
- Front + Back: $2 \times (8 \times 4) = 2 \times 32 = 64\text{ cm}²$
- Left + Right: $2 \times (5 \times 4) = 2 \times 20 = 40\text{ cm}²$

$$\text{TSA} = 2(lb + lh + bh) = 2(40 + 32 + 20) = 2(92) = 184\text{ cm}^2$$

---

### Example 5 — Closed Rectangular Water Tank (`Q_3eadb9a5d081`, BECE 2004 Paper 2)
A rectangular water tank has length `60 cm`, width `45 cm`, and height `50 cm`. Find:
(i) the total surface area of the tank when closed;
(ii) the volume of the tank;
(iii) the height of the water in the tank if it contains `81,000 cm³` of water.

**Solution:**
- **(i) Total Surface Area:**

$$\text{TSA} = 2(lb + lh + bh) = 2(60 \times 45 + 60 \times 50 + 45 \times 50)$$

$$\text{TSA} = 2(2{,}700 + 3{,}000 + 2{,}250) = 2(7{,}950) = 15{,}900\text{ cm}^2$$

- **(ii) Volume of the tank:**

$$V = l \times b \times h = 60 \times 45 \times 50 = 2{,}700 \times 50 = 135{,}000\text{ cm}^3$$

- **(iii) Height of `81,000 cm³` of water:** Since $\text{Volume} = \text{Base Area} \times \text{water height}$,

$$81{,}000 = 2{,}700 \times h_{\text{water}} \implies h_{\text{water}} = \frac{81{,}000}{2{,}700} = 30\text{ cm}$$

---

### Example 6 — Cube Surface Area from Volume (`Q_0c408fcf74c9`, BECE 1992)
The volume of a cube is `27 cm³`. Find (a) the area of one of its faces, and (b) the total surface area of the closed cube.

**Solution:**
- Let the edge length of the cube be $s\text{ cm}$. Then:

$$s^3 = 27 \implies s = \sqrt[3]{27} = 3\text{ cm}$$
- (a) Area of one square face $= s² = 3² = 9\text{ cm}²$.
- (b) Total surface area $= 6s² = 6 \times 9 = 54\text{ cm}²$.

---

### Example 7 — Open-Top Cuboid Crate & Painting Cost in `GH₵`
An open-top wooden storage crate measures `1.2 m` long, `0.8 m` wide, and `0.5 m` high. Calculate (a) its outer surface area, and (b) the cost of painting its entire outer surface at `GH₵ 25.00` per $\text{m}²$.

**Solution:**
- (a) Because the crate has **no lid**, we count `1` base + `2` front/back walls + `2` left/right walls:

$$A_{\text{open}} = lb + 2(lh + bh) = (1.2 \times 0.8) + 2(1.2 \times 0.5 + 0.8 \times 0.5)$$

$$A_{\text{open}} = 0.96 + 2(0.60 + 0.40) = 0.96 + 2(1.00) = 2.96\text{ m}^2$$

- (b) Painting cost $= 2.96 \times 25.00 = 74.00$, so the total cost is **`GH₵ 74.00`**.

---

### Example 8 — Finding an Unknown Cuboid Height Given TSA
A closed cuboid has length `10 cm`, breadth `6 cm`, and total surface area `280 cm²`. Find its height $h$.

**Solution:**
Substitute $l = 10$, $b = 6$, and $\text{TSA} = 280$ into $\text{TSA} = 2(lb + lh + bh)$:

$$280 = 2\big((10)(6) + 10h + 6h\big) \implies 140 = 60 + 16h$$

$$16h = 140 - 60 = 80 \implies h = \frac{80}{16} = 5\text{ cm}$$

---

### Example 9 — Right Triangular Prism TSA from Its Net (Matches Figure 2)
Using **Figure 2**, calculate the total surface area of the right triangular prism whose right-angled triangular ends have sides `6 cm`, `8 cm`, and `10 cm`, and whose length is $L = 12\text{ cm}$.

**Solution:**
- Area of one right-angled triangle ($T₁$):

$$A_{\triangle} = \frac{1}{2} \times 8 \times 6 = 24\text{ cm}^2 \implies 2 A_{\triangle} = 48\text{ cm}^2$$

- Perimeter of the triangular cross-section $= 6 + 8 + 10 = 24\text{ cm}$.
- Combined area of the `3` rectangular lateral faces $= 24 \times 12 = 288\text{ cm}²$ *(check individually: $6\times 12 + 8\times 12 + 10\times 12 = 72 + 96 + 120 = 288\text{ cm}²$)*.

$$\text{TSA} = 48 + 288 = 336\text{ cm}^2$$

---

### Example 10 — Triangular Prism TSA Using Pythagoras' Theorem First
A right triangular prism is `20 cm` long. Its cross-section is a right-angled triangle with perpendicular legs `5 cm` and `12 cm`. Find its total surface area.

**Solution:**
1. Find the unknown hypotenuse $c$ of the right-angled triangle:

$$c = \sqrt{5^2 + 12^2} = \sqrt{25 + 144} = \sqrt{169} = 13\text{ cm}$$

2. Area of the `2` triangular ends:

$$2 \times \left(\frac{1}{2} \times 5 \times 12\right) = 60\text{ cm}^2$$

3. Area of the `3` rectangular faces:

$$(5 + 12 + 13) \times 20 = 30 \times 20 = 600\text{ cm}^2$$

4. Total surface area $= 60 + 600 =$ **`660 cm²`**.

---

### Example 11 — Isosceles Triangular Prism (A-Frame Tent Canvas Costing in `GH₵`)
An A-frame scout tent is shaped like a right triangular prism `8 m` long. Its isosceles triangular front has base `6 m` and two equal slanted roof sides of `5 m` each.
(a) Calculate the vertical height of the tent ridge.
(b) Find the total surface area **including** a groundsheet, and the canvas area **without** a groundsheet.
(c) If waterproof canvas costs `GH₵ 18.00` per $\text{m}²$, find the cost of making the tent without a groundsheet.

**Solution:**
- **(a)** Dropping a vertical line from the ridge splits the `6 m` base into two halves of `3 m`:

$$h_{\triangle} = \sqrt{5^2 - 3^2} = \sqrt{25 - 9} = \sqrt{16} = 4\text{ m}$$

- **(b)** Area of one triangular end $= \frac{1}{2} \times 6 \times 4 = 12\text{ m}² \implies 2\text{ ends} = 24\text{ m}²$.
  - **With groundsheet (all 5 faces):** $\text{TSA} = 24 + (6 + 5 + 5) \times 8 = 24 + 128 =$ **`152 m²`**.
  - **Without groundsheet (2 ends + 2 roof slopes):** Area $= 24 + (5 + 5) \times 8 = 24 + 80 =$ **`104 m²`**.
- **(c)** Canvas cost $= 104 \times 18.00 = 1,872.00$, so the total cost is **`GH₵ 1,872.00`**.

---

### Example 12 — Finding Unknown Prism Length $L$ Given TSA
A closed right triangular prism has right-angled triangular ends of sides `3 cm`, `4 cm`, and `5 cm`. If its total surface area is `132 cm²`, calculate its length $L$.

**Solution:**
- Area of `2` triangular ends $= 2 \times (\frac{1}{2} \times 3 \times 4) = 12\text{ cm}²$.
- Perimeter of triangle $= 3 + 4 + 5 = 12\text{ cm}$.

$$132 = 12 + 12L \implies 12L = 120 \implies L = \frac{120}{12} = 10\text{ cm}$$

---

### Example 13 — Identifying Parallel Vectors: Same vs Opposite Direction (`Q_32f0eca26176`, Ref. Figure 3 Left)
Which of the vectors $(-10, -25)$, $(-15, -6)$, $(-2, 5)$, and $(2, 5)$ is parallel to $(5, 2)$? Also identify which option is perpendicular to $(5, 2)$.

**Solution:**
Test each candidate against **u** = $(5, 2)$ using $x₁ y₂ - x₂ y₁ = 0$:
- $(-10, -25)$: $5(-25) - (-10)(2) = -125 + 20 = -105 \ne 0$ (not parallel).
- $(-15, -6)$: $5(-6) - (-15)(2) = -30 + 30 = 0$! Indeed:

$$\begin{pmatrix} -15 \\ -6 \end{pmatrix} = -3\begin{pmatrix} 5 \\ 2 \end{pmatrix}$$

  So **$(-15, -6)$ is parallel to $(5, 2)$** in the **opposite direction** ($k = -3 < 0$).
- Bonus check on $(-2, 5)$: dot product $= 5(-2) + 2(5) = -10 + 10 = 0$, so **$(-2, 5)$ is perpendicular** to $(5, 2)$ (swap and negate one sign!).

---

### Example 14 — Finding an Unknown Variable in Parallel Vectors (`Q_71a1610e7d6b`)
The vectors **d** = $(4, 1)$ and **e** = $(2m, 3)$ are parallel. Find the value of $m$.

**Solution:**
Apply the parallel cross-product zero condition $x₁ y₂ - x₂ y₁ = 0$:

$$4(3) - (2m)(1) = 0 \implies 12 - 2m = 0 \implies 2m = 12 \implies m = 6$$

*(Quick ratio check: the bottom component scaled from $1$ to $3$ — i.e., $k = 3$ — so the top component must also multiply by $3$: $2m = 3 \times 4 = 12 \implies m = 6$.)*

---

### Example 15 — Testing Perpendicular (Orthogonal) Vectors (Matches Figure 3 Right)
Show in two independent ways that the vectors in **Figure 3 Right**, **a** = $(3, 2)$ and **b** = $(-2, 3)$, are perpendicular.

**Solution:**
- **Method 1 (Dot product test):**

$$\mathbf{a} \cdot \mathbf{b} = \begin{pmatrix} 3 \\ 2 \end{pmatrix} \cdot \begin{pmatrix} -2 \\ 3 \end{pmatrix} = (3)(-2) + (2)(3) = -6 + 6 = 0 \implies \mathbf{a} \perp \mathbf{b}$$

- **Method 2 (Gradient test):** $m₁ = \frac{2}{3}$ and $m₂ = \frac{3}{-2} = -\frac{3}{2}$.

$$m_a \times m_b = \frac{2}{3} \times \left(-\frac{3}{2}\right) = -1 \implies \mathbf{a} \perp \mathbf{b}$$

---

### Example 16 — Finding Unknown $k$ for Perpendicular Vectors
(a) Find $k$ if **p** = $(4, -6)$ and **q** = $(3, k)$ are perpendicular.
(b) Find $k$ if **r** = $(k - 1, 4)$ is perpendicular to **s** = $(2, -3)$.

**Solution:**
- **(a)** Set $\mathbf{p} \cdot \mathbf{q} = 0$:

$$4(3) + (-6)(k) = 0 \implies 12 - 6k = 0 \implies 6k = 12 \implies k = 2$$

- **(b)** Set $\mathbf{r} \cdot \mathbf{s} = 0$:

$$2(k - 1) + 4(-3) = 0 \implies 2k - 2 - 12 = 0 \implies 2k = 14 \implies k = 7$$

---

### Example 17 — Triangle Law of Vector Addition (`Q_9b0ecad74147`, Mock 2026; Ref. Figure 4 Left)
If **AB** = $(3, 5)$ and **AC** = $(-4, 5)$, find the column vector **BC**.

**Solution:**
By the Triangle Law (**Figure 4 Left**), **AB** + **BC** = **AC**. Rearranging gives:

$$\overrightarrow{BC} = \overrightarrow{AC} - \overrightarrow{AB} = \begin{pmatrix} -4 \\ 5 \end{pmatrix} - \begin{pmatrix} 3 \\ 5 \end{pmatrix} = \begin{pmatrix} -4 - 3 \\ 5 - 5 \end{pmatrix} = \begin{pmatrix} -7 \\ 0 \end{pmatrix}$$

---

### Example 18 — Vector Component Equations & Magnitude (`Q_edbeccdabe88` Mock 2026; `Q_8373e57199e2` BECE 2015)
- **(a)** Given **a** = $(-4, p)$, **b** = $(q, 1)$, and **a** + **b** = $(-1, -8)$, find $p$ and $q$.
- **(b)** Given **p** = $(2, 2)$ and **q** − **p** = $(12, 9)$, find (i) vector **q** and (ii) the magnitude of **q** − **p**.

**Solution:**
- **(a)** Equate top and bottom components separately:

$$\begin{pmatrix} -4 \\ p \end{pmatrix} + \begin{pmatrix} q \\ 1 \end{pmatrix} = \begin{pmatrix} -1 \\ -8 \end{pmatrix}$$

  - Top: $-4 + q = -1 \implies q = -1 + 4 = \mathbf{3}$.
  - Bottom: $p + 1 = -8 \implies p = -8 - 1 = \mathbf{-9}$.
- **(b)**
  - (i) Add **p** to both sides:

$$\mathbf{q} = \begin{pmatrix} 12 \\ 9 \end{pmatrix} + \begin{pmatrix} 2 \\ 2 \end{pmatrix} = \begin{pmatrix} 14 \\ 11 \end{pmatrix}$$

  - (ii) Magnitude:

$$|\mathbf{q} - \mathbf{p}| = \sqrt{12^2 + 9^2} = \sqrt{144 + 81} = \sqrt{225} = 15\text{ units}$$

---

### Example 19 — Parallelogram Law: Fourth Vertex and Diagonal Midpoint (Ref. Figure 4 Right)
In **Figure 4 Right**, $OACB$ is a parallelogram with $O(0, 0)$, $A(5, 1)$, and $B(2, 4)$.
(a) Use the Parallelogram Law to find the position vector **OC** and the coordinates of $C$.
(b) Show that the diagonals $OC$ and $AB$ share the exact same midpoint $M$.

**Solution:**
- **(a)** By the Parallelogram Law:

$$\overrightarrow{OC} = \overrightarrow{OA} + \overrightarrow{OB} = \begin{pmatrix} 5 \\ 1 \end{pmatrix} + \begin{pmatrix} 2 \\ 4 \end{pmatrix} = \begin{pmatrix} 7 \\ 5 \end{pmatrix} \implies C = (7, 5)$$

- **(b)**
  - Midpoint of $OC$: $((0 + 7)/2,\; (0 + 5)/2) = (3.5, 2.5)$.
  - Midpoint of $AB$: $((5 + 2)/2,\; (1 + 4)/2) = (3.5, 2.5)$.
  - Both diagonals bisect each other at **$M(3.5, 2.5)$**.

---

### Example 20 — Bearing-Displacement Resolution in Multiple Legs
A fishing canoe leaves Tema Harbour ($O$) and sails `9 km` due East (`090°`), then `12 km` due North (`000°`) to point $P$. From $P$, a current pushes it `3 km` due West (`270°`) and `4 km` due South (`180°`) to point $Q$.
(a) Find the resultant displacement **OP** and its straight-line distance from $O$.
(b) Find the final displacement **OQ** and its straight-line distance from $O$.

**Solution:**
- **(a)** East is $(+9, 0)$ and North is $(0, +12)$:

$$\overrightarrow{OP} = \begin{pmatrix} 9 \\ 0 \end{pmatrix} + \begin{pmatrix} 0 \\ 12 \end{pmatrix} = \begin{pmatrix} 9 \\ 12 \end{pmatrix}, \qquad |\overrightarrow{OP}| = \sqrt{9^2 + 12^2} = \sqrt{225} = 15\text{ km}$$

- **(b)** Drift vector **PQ** = $(-3, -4)$. By the Triangle Law:

$$\overrightarrow{OQ} = \overrightarrow{OP} + \overrightarrow{PQ} = \begin{pmatrix} 9 \\ 12 \end{pmatrix} + \begin{pmatrix} -3 \\ -4 \end{pmatrix} = \begin{pmatrix} 6 \\ 8 \end{pmatrix}, \qquad |\overrightarrow{OQ}| = \sqrt{6^2 + 8^2} = \sqrt{100} = 10\text{ km}$$

---

## 9. BECE-Shaped Exercises (8 Sections × 5 Questions = 40 Questions)

### Section 1 — Paper 1 Objective: 3D Solids, Nets & Faces/Edges/Vertices (`B9.3.2.1.1`)
*Choose the correct option A–D.*

1. *(Bank `Q_149efc6d76c0`, BECE 2009)* How many faces has a cuboid?
   A. `12`
   B. `8`
   C. `6`
   D. `4`
2. *(Bank `Q_9cecae668c4d`, BECE 2013)* How many edges has a cuboid?
   A. `16`
   B. `12`
   C. `8`
   D. `4`
3. *(Bank `Q_d6bb37e60ec6`, BECE 2015)* How many vertices has a cuboid?
   A. `6`
   B. `7`
   C. `8`
   D. `14`
4. *(Bank `Q_4a2d104da613`, BECE 2018)* How many edges has a triangular prism?
   A. `3`
   B. `5`
   C. `6`
   D. `9`
5. *(Bank `Q_9a10ad6074df`, Mock 2023)* Which of the solid shapes below has `5` faces, `6` vertices, and `9` edges?
   A. Triangular pyramid
   B. Triangular prism
   C. Square pyramid
   D. Rectangular prism

### Section 2 — Paper 1 Objective: Surface Area of Cuboids, Cubes & Triangular Prisms (`B9.3.2.1.2`, `B9.3.2.1.3`)

6. *(Bank `Q_0c408fcf74c9`, BECE 1992)* The volume of a cube is `27 cm³`. Find the area of one of its faces.
   A. `3 cm²`
   B. `6 cm²`
   C. `9 cm²`
   D. `18 cm²`
7. Calculate the total surface area of a closed cube of side length `5 cm`.
   A. `125 cm²`
   B. `150 cm²`
   C. `100 cm²`
   D. `25 cm²`
8. Calculate the total surface area of a closed cuboid measuring `6 cm` by `4 cm` by `3 cm`.
   A. `72 cm²`
   B. `54 cm²`
   C. `108 cm²`
   D. `96 cm²`
9. An open-top rectangular box (no lid) has length `10 cm`, breadth `5 cm`, and height `4 cm`. What is its outer surface area?
   A. `220 cm²`
   B. `170 cm²`
   C. `120 cm²`
   D. `200 cm²`
10. A closed right triangular prism has right-angled triangular ends of sides `3 cm`, `4 cm`, and `5 cm`, and prism length `10 cm`. Find its total surface area.
    A. `120 cm²`
    B. `126 cm²`
    C. `144 cm²`
    D. `132 cm²`

### Section 3 — Paper 1 Objective: Vectors & Spiral Review (`B9.3.2.2.1`, `B9.3.2.2.2`, `[Review]`)

11. *(Bank `Q_32f0eca26176`)* Which of the following vectors is parallel to $(5, 2)$?
    A. $(-10, -25)$
    B. $(-15, -6)$
    C. $(-2, 5)$
    D. $(2, 5)$
12. *(Bank `Q_71a1610e7d6b`)* The vectors **d** = $(4, 1)$ and **e** = $(2m, 3)$ are parallel. Find the value of $m$.
    A. `4`
    B. `5`
    C. `6`
    D. `7`
13. *(Bank `Q_9b0ecad74147`, Mock 2026)* If **AB** = $(3, 5)$ and **AC** = $(-4, 5)$, find **BC**.
    A. $(7, 10)$
    B. $(-7, -10)$
    C. $(7, -10)$
    D. $(-7, 0)$
14. **[Review — Bank `Q_575b1181ae67`, BECE 2015]** The hypotenuse and a side of a right-angled triangle are `13 cm` and `5 cm` respectively. Find the length of the third side.
    A. `8 cm`
    B. `9 cm`
    C. `12 cm`
    D. `17 cm`
15. **[Review — Bank `Q_4c4a7e36718f`, BECE 2012]** The bearing of Atoru from Busase is `275°`. What is the bearing of Busase from Atoru?
    A. `180°`
    B. `175°`
    C. `095°`
    D. `075°`

### Section 4 — Paper 2 Structured: Visual Net & Vector Analysis (Figures 1–4 & Spiral Review)

16. Refer to **Figure 1** (Cuboid and Unfolded Net: $l = 8\text{ cm}, b = 5\text{ cm}, h = 4\text{ cm}$).
    (a) Verify Euler's formula $F + V - E = 2$ using the properties shown on the figure. `(1 mark)`
    (b) List the area of each of the `6` faces on the net and show that $\text{TSA} = 184\text{ cm}²$. `(2 marks)`
    (c) If the Top face is removed to turn the box into an open storage tray, calculate the new outer surface area. `(2 marks)`
17. Refer to **Figure 2** (Right Triangular Prism and Net: triangle sides `6 cm`, `8 cm`, `10 cm`; length $L = 12\text{ cm}$).
    (a) Explain in one sentence why the top edge of the Slant rectangle (`10 cm`) must equal the hypotenuse of triangle $T₁$. `(1 mark)`
    (b) Calculate the area of the `2` triangular ends and the `3` rectangular faces separately to verify $\text{TSA} = 336\text{ cm}²$. `(3 marks)`
    (c) Find the total length of wire required to construct a hollow wireframe model of all `9` edges of this prism. `(2 marks)`
18. Refer to **Figure 3** (Parallel and Perpendicular Vectors).
    (a) Using the left grid, verify via the cross-product test ($x₁ y₂ - x₂ y₁ = 0$) that **u** = $(2, 1)$ and **v** = $(4, 2)$ are parallel, and write a third vector **w** parallel to **u** in the **opposite direction** with magnitude $3$ times that of **u**. `(2 marks)`
    (b) Using the right grid, show using **both** the dot product and the gradient test that **a** = $(3, 2)$ and **b** = $(-2, 3)$ are perpendicular. `(2 marks)`
    (c) Find the vector **a** + **b** and calculate its exact magnitude (leave your answer in surd form). `(2 marks)`
19. Refer to **Figure 4** (Triangle Law and Parallelogram Law). Suppose **a** = $(4, 1)$ and **b** = $(2, 5)$.
    (a) Use the Triangle Law (left panel) to find the resultant vector **AC** = **a** + **b**. `(2 marks)`
    (b) In the Parallelogram Law (right panel), if $O$ is the origin $(0, 0)$, write the coordinates of $A$, $B$, $C$, and the midpoint $M$ where the two diagonals intersect. `(3 marks)`
20. **[Review — Bank `Q_9156577c430f` Mock 2026 & `Q_4ca189ef1e50` BECE 2002]**
    (a) A hall which is `20 m` long is represented on a scale diagram as `10 cm` long. Find the scale of the diagram in the form $1 : n$. `(2 marks)`
    (b) Arrange the fractions $\frac{1}{2}$, $\frac{17}{20}$, and $\frac{3}{4}$ in descending order of magnitude. `(2 marks)`

### Section 5 — Paper 2 Structured: Surface Area of Cuboids, Cubes & Costing (`B9.3.2.1.2`)

21. *(Bank `Q_3eadb9a5d081`, BECE 2004 Paper 2)* A rectangular water tank has length `60 cm`, width `45 cm`, and height `50 cm`. Find:
    (a) the total surface area of the tank when closed; `(2 marks)`
    (b) the volume of the tank; `(2 marks)`
    (c) the height of the water in the tank if the tank contains `81,000 cm³` of water. `(2 marks)`
22. A carpenter builds a closed wooden toolbox measuring `50 cm` long, `30 cm` wide, and `20 cm` high.
    (a) Calculate its total surface area in $\text{cm}²$, and convert your answer to $\text{m}²$. `(3 marks)`
    (b) If wood varnish costs `GH₵ 45.00` per $\text{m}²$, calculate the cost of giving the entire outside of the toolbox **two coats** of varnish. `(2 marks)`
23. An open-top rectangular swimming pool is `12 m` long, `6 m` wide, and `2.5 m` deep.
    (a) Calculate the total inner area (floor + `4` vertical walls) to be tiled. `(3 marks)`
    (b) If waterproof ceramic tiles cost `GH₵ 65.00` per $\text{m}²$, find the total cost of tiling the pool. `(2 marks)`
24. A closed cuboid has length `14 cm`, breadth `8 cm`, and total surface area `488 cm²`. Calculate its height $h$. `(3 marks)`
25. *(Adapted from Bank `Q_c37f09c054fd`, BECE 2005)* A shipping container is a closed cuboid measuring `15 m` by `12 m` by `3 m`. Calculate:
    (a) its volume; `(1 mark)`
    (b) its total surface area; `(2 marks)`
    (c) the cost of painting all `6` exterior faces at `GH₵ 12.50` per $\text{m}²$. `(2 marks)`

### Section 6 — Paper 2 Structured: Surface Area of Right Triangular Prisms (`B9.3.2.1.3` & Spiral Review)

26. A closed right triangular prism is `15 cm` long. Its cross-section is a right-angled triangle with perpendicular legs `5 cm` and `12 cm`.
    (a) Use Pythagoras' theorem to calculate the hypotenuse of the triangular base. `(2 marks)`
    (b) Calculate the total surface area of the prism. `(3 marks)`
27. A chocolate gift box is a closed right triangular prism of length `25 cm`. Its cross-section is an isosceles triangle with base `10 cm` and two equal slanted sides of `13 cm` each.
    (a) Find the perpendicular height of the triangular cross-section. `(2 marks)`
    (b) Calculate the total area of cardboard needed to manufacture one box (ignore glue tabs). `(3 marks)`
28. A canvas camping tent is shaped like a right triangular prism of length `4 m`. Its isosceles triangular front has base `6 m` and vertical ridge height `4 m`.
    (a) Calculate the slant length of each roof slope. `(2 marks)`
    (b) Find the total area of canvas needed if the tent has **no floor** (`2` triangular ends + `2` roof slopes). `(3 marks)`
    (c) If canvas costs `GH₵ 32.00` per $\text{m}²$, calculate the cost of the canvas. `(1 mark)`
29. A closed right triangular prism has right-angled triangular ends of sides `9 cm`, `12 cm`, and `15 cm` (right angle between `9 cm` and `12 cm`). If its total surface area is `648 cm²`, find the length $L$ of the prism. `(4 marks)`
30. **[Review — Bank `Q_968dc8156237`, BECE 2015 Paper 2]** A cylinder which has a height of `90 cm` and diameter `14 cm` is closed at both ends. Taking $\pi = \frac{22}{7}$, find:
    (a) its total surface area; `(3 marks)`
    (b) its volume. `(2 marks)`

### Section 7 — Paper 2 Structured: Parallel & Perpendicular Vectors (`B9.3.2.2.1` & Spiral Review)

31. Determine whether each pair of vectors is **parallel**, **perpendicular**, or **neither**, showing your dot-product and cross-product checks clearly:
    (a) **u** = $(6, -9)$ and **v** = $(-4, 6)$; `(2 marks)`
    (b) **p** = $(5, -2)$ and **q** = $(4, 10)$; `(2 marks)`
    (c) **r** = $(3, 4)$ and **s** = $(4, 3)$. `(2 marks)`
32. Given the vectors **a** = $(2, -3)$ and **b** = $(k, 6)$, calculate the exact value of $k$ if:
    (a) **a** is parallel to **b**; `(2 marks)`
    (b) **a** is perpendicular to **b**. `(2 marks)`
33. *(Bank `Q_0170e5348eae` + Extension)* Vectors **e** = $(4, 4)$ and **g** = $(8, 2a)$ satisfy $\frac{1}{2}\mathbf{g} = \mathbf{e}$.
    (a) Find the value of $a$. `(2 marks)`
    (b) Verify that **e** and **g** are parallel and state the scalar $k$ such that **g** = $k$**e**. `(2 marks)`
    (c) Write down one non-zero vector **h** perpendicular to **e**. `(1 mark)`
34. A quadrilateral $PQRS$ has vertices $P(1, 2)$, $Q(5, 4)$, $R(3, 8)$, and $S(-1, 6)$.
    (a) Find the displacement vectors **PQ**, **SR**, and **PS**. `(3 marks)`
    (b) Show that **PQ** ∥ **SR** (with equal lengths) and that **PQ** ⊥ **PS**. `(2 marks)`
    (c) Calculate the exact lengths $|\text{PQ}|$ and $|\text{PS}|$, and hence state the exact geometric name of quadrilateral $PQRS$. `(2 marks)`
35. **[Review — Strand 2 Change of Subject, `B9.2.2.1.1`]** The total surface area of a closed cuboid is $A = 2(lb + lh + bh)$.
    (a) Make $h$ the subject of the formula. `(3 marks)`
    (b) Use your formula to find $h$ when $A = 236\text{ cm}²$, $l = 8\text{ cm}$, and $b = 6\text{ cm}$. `(2 marks)`

### Section 8 — Paper 2 Structured: Triangle & Parallelogram Laws, Resolution & Spiral Review (`B9.3.2.2.2`, `[Review]`)

36. *(Bank `Q_edbeccdabe88`, Mock 2026 Paper 2)* Given **a** = $(-4, p)$ and **b** = $(q, 1)$ such that **a** + **b** = $(-1, -8)$:
    (a) find the values of $p$ and $q$; `(2 marks)`
    (b) hence evaluate the vector $2\mathbf{b} - \mathbf{a}$. `(2 marks)`
37. *(Bank `Q_8373e57199e2`, BECE 2015 Paper 2)* Given that **p** = $(2, 2)$ and **q** − **p** = $(12, 9)$:
    (a) find the vector **q**; `(2 marks)`
    (b) calculate the magnitude of **q** − **p**. `(2 marks)`
38. *(Includes Bank `Q_bd1e1cd16f2a`, `Q_614d6d2bc705`, `Q_3f0701926f91`)*
    (a) Calculate the exact magnitude of each vector: (i) **AB** = $(-3, 4)$; (ii) **CD** = $(-5, 12)$; (iii) **PQ** = $(-4, -3)$. `(3 marks)`
    (b) A surveyor walks `5 km` due West and `12 km` due North, then walks `8 km` due East and `8 km` due South. Use the Triangle Law to find her resultant displacement vector and her straight-line distance from her starting point. `(3 marks)`
39. Two tugboats pull a cargo barge at the origin $O(0, 0)$ with forces **F**₁ = $(7, 2)\text{ kN}$ and **F**₂ = $(5, 7)\text{ kN}$.
    (a) Apply the Parallelogram Law to find the resultant force vector **R** = **F**₁ + **F**₂. `(2 marks)`
    (b) Calculate the magnitude of the resultant force **R** in kilonewtons (`kN`). `(2 marks)`
    (c) If $OACB$ is the force parallelogram with **OA** = **F**₁ and **OB** = **F**₂, find the coordinates of the midpoint $M$ where the diagonals $OC$ and $AB$ bisect each other. `(2 marks)`
40. **[Review — Bank `Q_6177b14870f3` part (b), BECE 2023 Paper 2 — Strand 1 VAT]** The price of a DSTV decoder at Mr Brew's shop including Value Added Tax (VAT) is `GH₵ 690.00`. If the VAT rate is `15%`, calculate:
    (a) the price of the DSTV decoder excluding VAT; `(3 marks)`
    (b) the VAT charged. `(1 mark)`

---

## 10. Complete Worked Solutions & Marking Scheme

### Sections 1–3 — Paper 1 Objective Keys (with One-Line Reasons)

1. **C (`6`)** — A cuboid has `6` rectangular faces (`3` opposite pairs).
2. **B (`12`)** — A cuboid has `4` length + `4` breadth + `4` height = `12` edges.
3. **C (`8`)** — A cuboid has `4` top corners + `4` bottom corners = `8` vertices.
4. **D (`9`)** — A triangular prism has `3` front + `3` back + `3` lateral = `9` edges.
5. **B (`Triangular prism`)** — $F = 5$ (`2` triangles + `3` rectangles), $V = 6$, $E = 9$ ($5 + 6 - 9 = 2$).
6. **C (`9 cm²`)** — $s³ = 27 \implies s = 3\text{ cm}$; area of one face $= 3² = 9\text{ cm}²$.
7. **B (`150 cm²`)** — $\text{TSA} = 6s² = 6 \times 5² = 6 \times 25 = 150\text{ cm}²$.
8. **C (`108 cm²`)** — $\text{TSA} = 2(6\times 4 + 6\times 3 + 4\times 3) = 2(24 + 18 + 12) = 2(54) = 108\text{ cm}²$.
9. **B (`170 cm²`)** — Open top: $lb + 2(lh + bh) = (10\times 5) + 2(10\times 4 + 5\times 4) = 50 + 2(60) = 170\text{ cm}²$.
10. **D (`132 cm²`)** — $2(\frac{1}{2}\times 3\times 4) + (3+4+5)\times 10 = 12 + 120 = 132\text{ cm}²$.
11. **B (`(−15, −6)`)** — $(-15, -6) = -3(5, 2)$, so $k = -3$ (parallel in opposite direction; note C is perpendicular).
12. **C (`6`)** — Parallel check: $4(3) - 1(2m) = 0 \implies 2m = 12 \implies m = 6$.
13. **D (`(−7, 0)`)** — Triangle Law: $\text{BC} = \text{AC} - \text{AB} = (-4 - 3,\; 5 - 5) = (-7, 0)$.
14. **C (`12 cm`)** — `[Review]` Third side $= \sqrt{13² - 5²} = \sqrt{169 - 25} = \sqrt{144} = 12\text{ cm}$.
15. **C (`095°`)** — `[Review]` Back bearing $= 275^\circ - 180^\circ = 095^\circ$.

---

### Section 4 — Solutions (Figures 1–4 & Spiral Review)

16. (a) From **Figure 1**, $F = 6$, $V = 8$, $E = 12 \implies F + V - E = 6 + 8 - 12 = 2$ `(1 mark)`.
    (b) Base $= 8\times 5 = 40$; Top $= 8\times 5 = 40$; Front $= 8\times 4 = 32$; Back $= 8\times 4 = 32$; Left $= 4\times 5 = 20$; Right $= 4\times 5 = 20$. Sum $= 40 + 40 + 32 + 32 + 20 + 20 = 184\text{ cm}²$ `(2 marks)`.
    (c) Removing Top (`40 cm²`): $184 - 40 = 144\text{ cm}²$ `(2 marks)`.
17. (a) When the net folds into the 3D prism, the top edge of the Slant rectangle joins directly along the hypotenuse of triangle $T₁$, so they must be the exact same length (`10 cm`) `(1 mark)`.
    (b) Two triangles: $2 \times (\frac{1}{2} \times 8 \times 6) = 48\text{ cm}²$ `(1.5 marks)`. Three rectangles: $(6\times 12) + (8\times 12) + (10\times 12) = 72 + 96 + 120 = 288\text{ cm}²$ `(1 mark)`. Total $= 48 + 288 = 336\text{ cm}²$ `(0.5 mark)`.
    (c) Total wireframe edge length $= 2(6 + 8 + 10) + 3(12) = 48 + 36 = 84\text{ cm}$ `(2 marks)`.
18. (a) Cross product: $2(2) - 4(1) = 4 - 4 = 0 \implies \mathbf{u} \parallel \mathbf{v}$ `(1 mark)`. Opposite direction with magnitude $3$ times **u** uses $k = -3$:

$$\mathbf{w} = -3\begin{pmatrix} 2 \\ 1 \end{pmatrix} = \begin{pmatrix} -6 \\ -3 \end{pmatrix}$$

    `(1 mark)`.
    (b) Dot product: $3(-2) + 2(3) = -6 + 6 = 0$, so **a** ⊥ **b** `(1 mark)`. Gradients: $m₁ = \frac{2}{3}$, $m₂ = -\frac{3}{2}$, and $\frac{2}{3} \times (-\frac{3}{2}) = -1$ `(1 mark)`.
    (c) Sum and magnitude:

$$\mathbf{a} + \mathbf{b} = \begin{pmatrix} 3 \\ 2 \end{pmatrix} + \begin{pmatrix} -2 \\ 3 \end{pmatrix} = \begin{pmatrix} 1 \\ 5 \end{pmatrix}, \qquad |\mathbf{a} + \mathbf{b}| = \sqrt{1^2 + 5^2} = \sqrt{26}\text{ units}$$

    `(2 marks)`.
19. (a) By the Triangle Law:

$$\overrightarrow{AC} = \mathbf{a} + \mathbf{b} = \begin{pmatrix} 4 \\ 1 \end{pmatrix} + \begin{pmatrix} 2 \\ 5 \end{pmatrix} = \begin{pmatrix} 6 \\ 6 \end{pmatrix}$$

    `(2 marks)`.
    (b) $A = (4, 1)$, $B = (2, 5)$, $C = (6, 6)$ `(2 marks)`; midpoint $M = ((0 + 6)/2,\; (0 + 6)/2) = (3, 3)$ `(1 mark)`.
20. `[Review]`
    (a) Convert `20 m` $= 2,000\text{ cm}$; Scale $= 10 : 2,000 = 1 : 200$ `(2 marks)`.
    (b) Common denominator `20`: $\frac{1}{2} = \frac{10}{20}$, $\frac{17}{20} = \frac{17}{20}$, $\frac{3}{4} = \frac{15}{20}$. Descending order: $\frac{17}{20},\; \frac{3}{4},\; \frac{1}{2}$ `(2 marks)`.

---

### Section 5 — Solutions (Cuboids, Cubes & Costing)

21. (a) $\text{TSA} = 2(60\times 45 + 60\times 50 + 45\times 50) = 2(2,700 + 3,000 + 2,250) = 2(7,950) = 15,900\text{ cm}²$ `(2 marks)`.
    (b) $V = 60 \times 45 \times 50 = 135,000\text{ cm}³$ `(2 marks)`.
    (c) Base area $= 60 \times 45 = 2,700\text{ cm}²$; water height $= \frac{81,000}{2,700} = 30\text{ cm}$ `(2 marks)`.
22. (a) $\text{TSA} = 2(50\times 30 + 50\times 20 + 30\times 20) = 2(1,500 + 1,000 + 600) = 2(3,100) = 6,200\text{ cm}²$ `(2 marks)`. In square metres: $\frac{6,200}{10,000} = 0.62\text{ m}²$ `(1 mark)`.
    (b) Two coats area $= 2 \times 0.62 = 1.24\text{ m}²$; Cost $= 1.24 \times 45.00 =$ **`GH₵ 55.80`** `(2 marks)`.
23. (a) Open-top pool area $= lb + 2(lh + bh) = (12\times 6) + 2(12\times 2.5 + 6\times 2.5) = 72 + 2(30 + 15) = 72 + 90 = 162\text{ m}²$ `(3 marks)`.
    (b) Tiling cost $= 162 \times 65.00 =$ **`GH₵ 10,530.00`** `(2 marks)`.
24. $488 = 2(14\times 8 + 14h + 8h) \implies 244 = 112 + 22h \implies 22h = 132 \implies h = \frac{132}{22} = 6\text{ cm}$ `(3 marks)`.
25. (a) $V = 15 \times 12 \times 3 = 540\text{ m}³$ `(1 mark)`.
    (b) $\text{TSA} = 2(15\times 12 + 15\times 3 + 12\times 3) = 2(180 + 45 + 36) = 2(261) = 522\text{ m}²$ `(2 marks)`.
    (c) Painting cost $= 522 \times 12.50 =$ **`GH₵ 6,525.00`** `(2 marks)`.

---

### Section 6 — Solutions (Right Triangular Prisms & Spiral Review)

26. (a) Hypotenuse $= \sqrt{5² + 12²} = \sqrt{25 + 144} = \sqrt{169} = 13\text{ cm}$ `(2 marks)`.
    (b) Two triangles $= 2(\frac{1}{2}\times 5\times 12) = 60\text{ cm}²$; Lateral faces $= (5 + 12 + 13)\times 15 = 30 \times 15 = 450\text{ cm}²$; $\text{TSA} = 60 + 450 = 510\text{ cm}²$ `(3 marks)`.
27. (a) Half-base $= 10 \div 2 = 5\text{ cm}$; Perpendicular height $h = \sqrt{13² - 5²} = \sqrt{169 - 25} = \sqrt{144} = 12\text{ cm}$ `(2 marks)`.
    (b) Two triangles $= 2(\frac{1}{2}\times 10\times 12) = 120\text{ cm}²$; Lateral faces $= (10 + 13 + 13)\times 25 = 36 \times 25 = 900\text{ cm}²$; $\text{TSA} = 120 + 900 = 1,020\text{ cm}²$ `(3 marks)`.
28. (a) Half-base $= 6 \div 2 = 3\text{ m}$; Roof slant length $= \sqrt{3² + 4²} = \sqrt{9 + 16} = \sqrt{25} = 5\text{ m}$ `(2 marks)`.
    (b) Two ends $= 2(\frac{1}{2}\times 6\times 4) = 24\text{ m}²$; Two roof slopes $= 2(5\times 4) = 40\text{ m}²$; Total canvas $= 24 + 40 = 64\text{ m}²$ `(3 marks)`.
    (c) Cost $= 64 \times 32.00 =$ **`GH₵ 2,048.00`** `(1 mark)`.
29. Two triangles $= 2(\frac{1}{2}\times 9\times 12) = 108\text{ cm}²$ `(1.5 marks)`. Perimeter $= 9 + 12 + 15 = 36\text{ cm}$ `(0.5 mark)`. Equation: $108 + 36L = 648 \implies 36L = 540 \implies L = \frac{540}{36} = 15\text{ cm}$ `(2 marks)`.
30. `[Review]` Radius $r = 14 \div 2 = 7\text{ cm}$, height $h = 90\text{ cm}$.
    (a) Closed cylinder TSA:

$$\text{TSA} = 2\pi r^2 + 2\pi rh = 2\left(\frac{22}{7}\right)(7^2) + 2\left(\frac{22}{7}\right)(7)(90) = 308 + 3{,}960 = 4{,}268\text{ cm}^2$$

    `(3 marks)`.
    (b) Volume:

$$V = \pi r^2 h = \frac{22}{7} \times 49 \times 90 = 154 \times 90 = 13{,}860\text{ cm}^3$$

    `(2 marks)`.

---

### Section 7 — Solutions (Parallel & Perpendicular Vectors & Spiral Review)

31. (a) Cross product: $6(6) - (-4)(-9) = 36 - 36 = 0$ (and $\mathbf{v} = -\frac{2}{3}\mathbf{u}$). **Parallel (opposite directions)** `(2 marks)`.
    (b) Dot product: $5(4) + (-2)(10) = 20 - 20 = 0$. **Perpendicular (orthogonal)** `(2 marks)`.
    (c) Dot product $= 3(4) + 4(3) = 24 \ne 0$; Cross product $= 3(3) - 4(4) = -7 \ne 0$. **Neither** `(2 marks)`.
32. (a) Parallel: $2(6) - (-3)(k) = 0 \implies 12 + 3k = 0 \implies 3k = -12 \implies k = -4$ `(2 marks)`.
    (b) Perpendicular: $2(k) + (-3)(6) = 0 \implies 2k - 18 = 0 \implies 2k = 18 \implies k = 9$ `(2 marks)`.
33. (a) $\frac{1}{2}(2a) = 4 \implies a = 4$ `(2 marks)`.
    (b) With $a = 4$, **g** = $(8, 8) = 2(4, 4) = 2$**e**, so **e** ∥ **g** with scalar $k = 2$ `(2 marks)`.
    (c) Swap and negate one component of $(4, 4)$: **h** = $(-4, 4)$ (or $(4, -4)$, or any non-zero multiple such as $(1, -1)$) `(1 mark)`.
34. (a) Subtract position vectors (**XY** = **OY** − **OX**):

$$\overrightarrow{PQ} = \begin{pmatrix} 5 - 1 \\ 4 - 2 \end{pmatrix} = \begin{pmatrix} 4 \\ 2 \end{pmatrix}, \qquad \overrightarrow{SR} = \begin{pmatrix} 3 - (-1) \\ 8 - 6 \end{pmatrix} = \begin{pmatrix} 4 \\ 2 \end{pmatrix}, \qquad \overrightarrow{PS} = \begin{pmatrix} -1 - 1 \\ 6 - 2 \end{pmatrix} = \begin{pmatrix} -2 \\ 4 \end{pmatrix}$$

    `(3 marks)`.
    (b) Since **PQ** = **SR** = $(4, 2)$, opposite sides $PQ$ and $SR$ are parallel and equal in length `(1 mark)`. Dot product: **PQ** · **PS** $= 4(-2) + 2(4) = -8 + 8 = 0$, so **PQ** ⊥ **PS** `(1 mark)`.
    (c) $|\text{PQ}| = \sqrt{4² + 2²} = \sqrt{20} = 2\sqrt{5}$ and $|\text{PS}| = \sqrt{(-2)² + 4²} = \sqrt{20} = 2\sqrt{5}$. A parallelogram with equal adjacent sides and a $90^\circ$ corner is a **square** `(2 marks)`.
35. `[Review]`
    (a) Expand and isolate $h$:

$$A = 2lb + 2lh + 2bh \implies A - 2lb = 2h(l + b) \implies h = \frac{A - 2lb}{2(l + b)}$$

    `(3 marks)`.
    (b) Substitute $A = 236$, $l = 8$, $b = 6$:

$$h = \frac{236 - 2(8)(6)}{2(8 + 6)} = \frac{236 - 96}{28} = \frac{140}{28} = 5\text{ cm}$$

    `(2 marks)`.

---

### Section 8 — Solutions (Triangle & Parallelogram Laws, Resolution & Spiral Review)

36. (a) Top: $-4 + q = -1 \implies q = 3$; Bottom: $p + 1 = -8 \implies p = -9$ `(2 marks)`.
    (b) Evaluate $2\mathbf{b} - \mathbf{a}$:

$$2\mathbf{b} - \mathbf{a} = 2\begin{pmatrix} 3 \\ 1 \end{pmatrix} - \begin{pmatrix} -4 \\ -9 \end{pmatrix} = \begin{pmatrix} 6 \\ 2 \end{pmatrix} - \begin{pmatrix} -4 \\ -9 \end{pmatrix} = \begin{pmatrix} 10 \\ 11 \end{pmatrix}$$

    `(2 marks)`.
37. (a) Add **p** to both sides:

$$\mathbf{q} = \begin{pmatrix} 12 \\ 9 \end{pmatrix} + \begin{pmatrix} 2 \\ 2 \end{pmatrix} = \begin{pmatrix} 14 \\ 11 \end{pmatrix}$$

    `(2 marks)`.
    (b) $|\mathbf{q} - \mathbf{p}| = \sqrt{12² + 9²} = \sqrt{144 + 81} = \sqrt{225} = 15\text{ units}$ `(2 marks)`.
38. (a) (i) $|\text{AB}| = \sqrt{(-3)² + 4²} = \sqrt{25} = 5\text{ units}$ `(1 mark)`; (ii) $|\text{CD}| = \sqrt{(-5)² + 12²} = \sqrt{169} = 13\text{ units}$ `(1 mark)`; (iii) $|\text{PQ}| = \sqrt{(-4)² + (-3)²} = \sqrt{25} = 5\text{ units}$ `(1 mark)`.
    (b) Leg 1 $= (-5, 12)$, Leg 2 $= (8, -8)$. By the Triangle Law:

$$\mathbf{R} = \begin{pmatrix} -5 \\ 12 \end{pmatrix} + \begin{pmatrix} 8 \\ -8 \end{pmatrix} = \begin{pmatrix} 3 \\ 4 \end{pmatrix}, \qquad |\mathbf{R}| = \sqrt{3^2 + 4^2} = \sqrt{25} = 5\text{ km}$$

    `(3 marks)`.
39. (a) By the Parallelogram Law:

$$\mathbf{R} = \mathbf{F}_1 + \mathbf{F}_2 = \begin{pmatrix} 7 \\ 2 \end{pmatrix} + \begin{pmatrix} 5 \\ 7 \end{pmatrix} = \begin{pmatrix} 12 \\ 9 \end{pmatrix}\text{ kN}$$

    `(2 marks)`.
    (b) Magnitude $|\mathbf{R}| = \sqrt{12² + 9²} = \sqrt{144 + 81} = \sqrt{225} = 15\text{ kN}$ `(2 marks)`.
    (c) $C = (12, 9)$, so midpoint of diagonal $OC$ (and $AB$) is $M = ((0 + 12)/2,\; (0 + 9)/2) = (6,\; 4.5)$ `(2 marks)`.
40. `[Review]`
    (a) `GH₵ 690.00` represents $100\% + 15\% = 115\%$ of the VAT-exclusive price:

$$\text{Exclusive Price} = \frac{100}{115} \times 690 = 100 \times 6 = 600$$

    So the price excluding VAT is **`GH₵ 600.00`** `(3 marks)`.
    (b) VAT charged $= 690.00 - 600.00 =$ **`GH₵ 90.00`** `(1 mark)`.

---

*Lesson prepared under `Mathematics/Rules.md` — plain international British English, LaTeX-typeset equations, 300 DPI TikZ figures, and all workings verified computationally.*
