# Strand 3: Geometry and Measurement
## Sub-strand 2: Measurement and Vectors
### Lesson 6: 3D Nets, Surface Area of Prisms, Parallel & Perpendicular Vectors, and Vector Addition Laws

---

## 1. Curriculum Standard, Scope, and Question Bank Coverage

- **Strand:** 3 — Geometry and Measurement
- **Sub-strand:** 2 — Measurement and Vectors
- **Content Standards:**
  - **`B9.3.2.1`** — Derive the formulas for determining the surface area of prisms (cuboid and triangular prism) and use them to solve problems.
  - **`B9.3.2.2`** — Solve problems involving bearings and addition/subtraction of vectors.
- **Indicators Covered:**
  - **B9.3.2.1.1** — Identify cuboids and triangular prisms; draw their nets to construct the 3-D shapes and use them to determine surface area.
  - **B9.3.2.1.2** — Use the net of a cuboid to derive and apply its total surface area formula $SA = 2(lw + lh + wh)$.
  - **B9.3.2.1.3** — Use the net of a triangular prism to derive and apply its total surface area formula $SA = bh + (a + b + c)L$.
  - **B9.3.2.2.1** — Show an understanding of parallel vectors ($\mathbf{a} = k\mathbf{b}$ or $x_1 y_2 = x_2 y_1$) and perpendicular vectors ($x_1 x_2 + y_1 y_2 = 0$).
  - **B9.3.2.2.2** — Apply the Triangle Law ($\overrightarrow{AB} + \overrightarrow{BC} = \overrightarrow{AC}$) and Parallelogram Law ($\overrightarrow{OA} + \overrightarrow{OC} = \overrightarrow{OB}$ and $\overrightarrow{PQ} = \overrightarrow{SR}$) to resolve vectors and find missing polygon vertices.
- **How this completes Sub-strand 2:** Lesson 1 (`Lesson_01_Measurement_Circles_and_Scale`) introduced circle measures and scale drawings; Lesson 2 (`Lesson_02_Vectors`) introduced position vectors and basic column-vector arithmetic; and Lessons 3–5 (`[Bridge A/C/D]`) consolidated perimeter, polygon area, and circle mensuration. This lesson completes Grade 9 Sub-strand 2 by moving from **2-D flat areas into 3-D prisms via unfolded nets** and advancing from **basic vector arithmetic into parallel/perpendicular tests and geometric vector laws**.
- **Honest BECE Question Bank Coverage (`catalog.db` audit):**
  - Across `B9.3.2.1.1–3` and `B9.3.2.2.1–2`, `143` candidate records exist in `catalog.db` (`100+` under `B9.3.2.1.2` mostly covering 2-D rectangles, squares, and cylinders already taught in Lessons 1 and 3–5, plus scraped marking-scheme fragments).
  - Filtering for genuinely unsolved, on-topic items across `B9.3.2.1.1–3`, `B9.3.2.2.1–2`, and cross-tagged `B8.3.2.2.1` / `B9.3.1.2.2` / harvested BECE Mock papers yields **21+ authentic BECE and Mock past questions** covering cuboid faces/edges/vertices, cube & pyramid nets, BECE 2002 cuboid face area (`Q_f1f3dd2a90d3`), BECE 2004 closed water-tank surface area & depth (`Q_3eadb9a5d081`), chop-box net & TSA, parallel vectors (`Q_32f0eca26176`, `Q_71a1610e7d6b`), perpendicular dot-product problems, triangle vector arithmetic (`Q_7bb3bf0076ea`, `Q_01fac6464021`, `Q_623538ae6349`, `Q_8373e57199e2`), and parallelogram vertex problems (`PQRS` / `ABCD`), all integrated directly into our Worked Examples and Exercises (with recreated TikZ diagrams wherever an authentic prompt refers to a figure).
  - Standalone **triangular prism surface area** calculation items and **perpendicular vector** MCQs are thin in pre-2023 BECE papers (newly emphasised in the NaCCA B9 CCP curriculum), so NaCCA-aligned items fill those exact gaps cleanly.
- **Exercise Quota:** **8 exercise sections × 5 questions = 40 questions** (`15` Paper 1 Objective MCQs + `25` Paper 2 Structured questions with `[marks]`), including **`15%` spiral review (`6/40` questions tagged `[Review]`)** revisiting Grade 9 Surds, Standard Form, Asset Depreciation, Bearings, and Change of Subject, plus complete step-by-step worked solutions.

---

## 2. Preamble — Unfolding Cardboard Boxes and Testing Arrow Directions

Imagine you buy a box of biscuits or open up a wooden **chop box** at school and carefully cut along the glued edges until the entire 3-D box lies completely **flat** on your table. That flat cardboard pattern is called a **net**.

Why is unfolding a 3-D solid into a flat net such a superpower in Mathematics?
1. **Surface Area becomes ordinary 2-D area:** You do not need to memorise mysterious 3-D spells! Once a cuboid or a triangular prism is flattened into its net, every single face is just a **rectangle** or a **triangle** — shapes whose areas ($l \times w$ and $\frac{1}{2}bh$) you already know how to calculate! Adding up the areas of all the pieces in the net gives the **total surface area** of the 3-D solid.
2. **Spotting fake nets saves easy marks:** Every net must have the **exact number of faces** of the solid, in the **exact shapes**, positioned so that none of them bump into or overlap each other when folded back up.

Now picture a completely different everyday scene: **walking or driving along straight paths on a flat grid**.
- If Kwame walks $2\text{ km}$ East and $1\text{ km}$ North $\binom{2}{1}$, and Ama walks $4\text{ km}$ East and $2\text{ km}$ North $\binom{4}{2}$, both follow the exact same slope and travel in **parallel** directions (even if one walks backwards $\binom{-2}{-1}$!).
- If a second road turns cleanly through a **$90^\circ$ corner** ($\text{right angle}$), the two paths are **perpendicular** — and there is a two-second arithmetic test ($x_1 x_2 + y_1 y_2 = 0$) that spots a $90^\circ$ angle instantly without needing a protractor!
- Finally, if you walk from $A$ to $B$ and then from $B$ to $C$, your overall displacement is simply the shortcut from $A$ directly to $C$ (**Triangle Law**), and on a four-sided **parallelogram**, opposite sides carry the **exact same vector** (**Parallelogram Law**), letting you track down missing corner coordinates in seconds.

### Words to Know First (Plain-English Geometry & Vector Glossary)

| Term | Plain-English Meaning | Example |
| :--- | :--- | :--- |
| **Prism** | A solid 3-D shape with **two identical, parallel flat ends** (bases) joined by **flat rectangular sides**, giving the exact same cross-section all along its length. | A cuboid (rectangular box), a cube, or a triangular prism (Toblerone box / pitched roof). |
| **Cuboid** | A box-shaped prism whose **6 faces are all rectangles** meeting at right angles ($90^\circ$). | A matchbox, chalk box, brick, or rectangular water tank ($l \times w \times h$). |
| **Triangular prism** | A prism with **2 identical triangular ends** connected by **3 rectangular side faces**. | A camping tent, glass optical prism, or chocolate bar box. |
| **Face** | Any flat outer surface of a 3-D solid. | A cuboid has **$6$** faces; a triangular prism has **$5$** faces. |
| **Edge** | A straight line where two flat faces meet and fold together. | A cuboid has **$12$** edges; a triangular prism has **$9$** edges. |
| **Vertex (plural: vertices)** | A sharp corner point where three or more edges meet. | A cuboid has **$8$** vertices; a triangular prism has **$6$** vertices. |
| **Net** | A flat **2-D pattern** that folds cleanly along its dashed edges to form a hollow **3-D solid** without gaps or overlaps. | Cross-shaped 6-square net of a cube; 3 rectangles + 2 triangles for a triangular prism. |
| **Total Surface Area (TSA)** | The **combined area of all outer faces** of a 3-D solid (measured in square units: $\text{cm}^2$, $\text{m}^2$). | Area of paper needed to wrap a closed gift box completely. |
| **Parallel vectors** | Vectors pointing in the **exact same or exact opposite** direction; one is a scalar multiple of the other ($\mathbf{a} = k\mathbf{b}$). | $\binom{2}{1}$, $\binom{4}{2}$, and $\binom{-2}{-1}$ are all parallel. |
| **Perpendicular (orthogonal) vectors** | Vectors that meet at an exact **$90^\circ$ right angle**; their dot product equals **$0$** ($x_1 x_2 + y_1 y_2 = 0$). | $\binom{3}{4}$ and $\binom{-4}{3}$ because $3(-4) + 4(3) = 0$. |
| **Dot product ($\mathbf{a} \cdot \mathbf{b}$)** | Multiply the top components together, multiply the bottom components together, then add: $x_1 x_2 + y_1 y_2$. | $\binom{4}{3} \cdot \binom{5}{-4} = 20 - 12 = 8$. |
| **Resultant vector** | The single overall vector formed by adding two or more vectors together. | $\overrightarrow{AB} + \overrightarrow{BC} = \overrightarrow{AC}$. |

---

## 3. 3-D Solids, Nets, and Euler's Counting Check (`B9.3.2.1.1`)

### 3.1 Comparing Cuboids, Cubes, Triangular Prisms, and Pyramids

Before drawing nets or calculating surface area, make sure you can instantly distinguish **prisms** from **pyramids** and **cones**:

- A **prism** has **two** identical parallel bases (top & bottom, or front & back) connected by **rectangles** — so its cross-section never shrinks to a point.
- A **pyramid** has **one** polygonal base, and triangular sides that slant upward to meet at a single sharp point (**apex**).
- Note on BECE Objective convention (`Q_0b383f5ab2b1` / `Q_e258ffe0a40b`): Because a **cylinder** has two congruent circular parallel ends and a uniform cross-section along its length (unlike a pyramid, cone, or sphere), WAEC/BECE multiple-choice papers sometimes treat a cylinder as a "circular prism" when contrasting it against pyramids, cones, and spheres. Strictly in formal geometry, however, a **true prism** has **polygonal** bases and **flat** faces.

| 3-D Solid | Faces ($F$) | Vertices ($V$) | Edges ($E$) | Shape of Faces | Euler Check ($F + V - E$) |
| :--- | :---: | :---: | :---: | :--- | :---: |
| **Cube** | $6$ | $8$ | $12$ | $6$ congruent squares | $6 + 8 - 12 = 2$ |
| **Cuboid** | $6$ | $8$ | $12$ | $3$ pairs of opposite rectangles | $6 + 8 - 12 = 2$ |
| **Triangular prism** | $5$ | $6$ | $9$ | $2$ congruent triangles + $3$ rectangles | $5 + 6 - 9 = 2$ |
| **Square pyramid** | $5$ | $5$ | $8$ | $1$ square base + $4$ triangles | $5 + 5 - 8 = 2$ |
| **Triangular pyramid** *(tetrahedron)* | $4$ | $4$ | $6$ | $4$ triangles | $4 + 4 - 6 = 2$ |

> **Euler's Checking Rule ($F + V - E = 2$):** For every flat-faced solid (polyhedron), adding **Faces + Vertices** and subtracting **Edges** always equals **$2$**. If you ever blank on the number of edges of a triangular prism during an exam, just count $5$ faces and $6$ vertices, then solve $5 + 6 - E = 2 \implies E = \mathbf{9}$!

### 3.2 Identifying Solids from Their Nets (and Spotting Invalid Cube Nets)

![Figure 1: Four classic BECE and NaCCA nets — (i) Square pyramid, (ii) Triangular pyramid, (iii) Cone sector, and (iv) Triangular prism](diagrams/g9_l26_bece_nets_identification.png)

Look closely at **Figure 1** above:
- **Net (i)** (`BECE 2008 Q9` & `2011 Q37`): $1$ central square surrounded by $4$ triangles. Folding the $4$ triangles upward joins their tips at a single apex $\implies$ **Square pyramid**.
- **Net (ii)** (`BECE 1997 Q6`): $1$ central triangle surrounded by $3$ triangles (making $4$ equilateral triangles total) $\implies$ **Triangular pyramid (tetrahedron)**.
- **Net (iii)** (`BECE 1996 Q39`): A circular sector. Rolling the two straight radii together forms a curved surface meeting at a point $\implies$ **Cone** (curved surface only; add a circle for a closed cone).
- **Net (iv)** (`NaCCA B9.3.2.1.1 E.g.2`): $3$ side-by-side rectangles with $2$ matching triangles attached on opposite sides $\implies$ **Triangular prism**.

What about a **cube net**? A cube has **$6$ congruent squares**, so **any net with $5$ squares or $7$ squares is immediately wrong!** Look at **Figure 2** (from BECE 1994 Q35 `Q_daacae836cef`):
- **A** has only $5$ squares (missing a lid!).
- **B** is the classic **$1\text{-}4\text{-}1$ cross net** ($4$ squares in a central band forming the 4 side walls, plus $1$ square above and $1$ square below to close the top and bottom). **Valid cube net!**
- **C** has $7$ squares ($5$ in a row + $2$ flaps — too many faces!).
- **D** has only $5$ squares (and folds with overlapping flaps!).

![Figure 2: Four candidate square nets A, B, C, and D for BECE 1994 Q35 cube-net identification](diagrams/g9_l26_bece_cube_nets_mcq.png)

---

## 4. Deriving Surface Area from Flattened Nets (`B9.3.2.1.2–3`)

### 4.1 Surface Area of a Cuboid (`B9.3.2.1.2`)

![Figure 3: 3D cuboid of dimensions 6 cm by 4 cm by 3 cm unfolded into its flattened 6-face net](diagrams/g9_l26_cuboid_net_surface.png)

Look at **Figure 3**. Take a cuboid of length $l$, width $w$, and height $h$ (here $l = 6\text{ cm}$, $w = 4\text{ cm}$, $h = 3\text{ cm}$). When we cut along the edges and unfold it completely flat into its **2-D net**, we see **exactly $6$ rectangles** arranged in **$3$ matching opposite pairs**:

1. **Top & Bottom** (two rectangles each measuring $l \times w$):
   $$\text{Area of Top} + \text{Area of Bottom} = lw + lw = 2lw \qquad (= 24 + 24 = 48\text{ cm}^2)$$
2. **Front & Back** (two rectangles each measuring $l \times h$):
   $$\text{Area of Front} + \text{Area of Back} = lh + lh = 2lh \qquad (= 18 + 18 = 36\text{ cm}^2)$$
3. **Left & Right** (two rectangles each measuring $w \times h$):
   $$\text{Area of Left} + \text{Area of Right} = wh + wh = 2wh \qquad (= 12 + 12 = 24\text{ cm}^2)$$

Adding all six faces together and factoring out the common factor $2$ gives the famous **Cuboid Total Surface Area Formula**:

$$SA_{\text{cuboid}} = 2lw + 2lh + 2wh = \mathbf{2(lw + lh + wh)}$$

For our $6\text{ cm} \times 4\text{ cm} \times 3\text{ cm}$ cuboid:
$$SA = 2(6 \times 4 + 6 \times 3 + 4 \times 3) = 2(24 + 18 + 12) = 2(54) = \mathbf{108\text{ cm}^2}$$

**Two Crucial Special Cases (Always Read the Question Carefully!):**
- **Closed Cube** (all edges equal: $l = w = h = s$): All $6$ faces are identical squares of area $s^2$, so:
  $$SA_{\text{cube}} = 2(s^2 + s^2 + s^2) = \mathbf{6s^2}$$
- **Open-Top Cuboid** (an open box, swimming pool, or water tank with **no lid**): You have **$1$ bottom** ($lw$) and **$4$ side walls** ($2lh + 2wh$), making **$5$ faces** instead of $6$:
  $$SA_{\text{open-top}} = \mathbf{lw + 2lh + 2wh}$$

### 4.2 Surface Area of a Triangular Prism (`B9.3.2.1.3`)

![Figure 4: 3D right triangular prism (3-4-5 triangle, length L = 10 cm) unfolded into its 5-face net](diagrams/g9_l26_triangular_prism_net.png)

Now look at **Figure 4**. Unfold any triangular prism of length $L$ whose triangular cross-section has three side lengths $a, b, c$ (where $b$ is the triangle base and $h$ is the **perpendicular height** of the triangle). Its net always splits cleanly into **$5$ flat faces**:

1. **Two congruent triangular ends** (front triangle + back triangle):
   $$\text{Area of both triangles} = 2 \times \left(\frac{1}{2}bh\right) = \mathbf{bh}$$
   *(Notice how the $2$ and the $\frac{1}{2}$ cancel out cleanly! Never forget: **one** triangle is $\frac{1}{2}bh$, so **two** matching triangles together equal $bh$.)*
2. **Three rectangular side faces** (one attached to each edge $a, b, c$ of the triangle, all sharing the prism's length $L$):
   $$\text{Lateral Surface Area} = aL + bL + cL = \mathbf{(a + b + c)L} = (\text{Perimeter of triangle}) \times L$$
   Look at the flattened net in **Figure 4**: the three rectangles actually unroll into **one giant continuous strip** of total width $a + b + c$ and length $L$!

Combining the two triangular ends and the three rectangular sides gives the **Triangular Prism Total Surface Area Formula**:

$$SA_{\text{triangular prism}} = \mathbf{bh + (a + b + c)L}$$

For our $3\text{-}4\text{-}5\text{ cm}$ right triangular prism of length $L = 10\text{ cm}$ (where base $b = 4\text{ cm}$ and perpendicular height $h = 3\text{ cm}$):
- Two triangular ends: $bh = 4 \times 3 = 12\text{ cm}^2$ *(each triangle is $\frac{1}{2} \times 4 \times 3 = 6\text{ cm}^2$)*.
- Lateral strip: $(3 + 4 + 5) \times 10 = 12 \times 10 = 120\text{ cm}^2$.
- Total Surface Area: $12 + 120 = \mathbf{132\text{ cm}^2}$.

> **Beware the Slant-Edge vs Height Trap!**  
> In an isosceles or scalene triangular prism, the **perpendicular height $h$** of the triangle is **different** from the slant side lengths $a$ and $c$! Always use **base $\times$ perpendicular height** ($bh$) for the two triangles, and **perimeter $(a + b + c) \times L$** for the three rectangles. Never plug $h$ into the rectangle perimeter by mistake!

---

## 5. Parallel Vectors, Perpendicular Vectors & Vector Laws (`B9.3.2.2.1–2`)

### 5.1 Parallel Vectors and Perpendicular Vectors (`B9.3.2.2.1`)

![Figure 5: Cartesian comparison of (a) parallel vectors (a = kb) and (b) perpendicular vectors meeting at 90 degrees](diagrams/g9_l26_parallel_perp_vectors.png)

Let $\mathbf{a} = \begin{pmatrix} x_1 \\ y_1 \end{pmatrix}$ and $\mathbf{b} = \begin{pmatrix} x_2 \\ y_2 \end{pmatrix}$ be two non-zero 2-D vectors. Look at **Figure 5** to see both geometric conditions side by side:

#### Condition 1 — Parallel Vectors ($\mathbf{a} \parallel \mathbf{b}$)
Two vectors are **parallel** if they point along the **same line of action** — either in the **same direction** ($k > 0$) or in the **exact opposite direction** ($k < 0$, called *anti-parallel*). Algebraically, one is a **scalar multiple** of the other:

$$\mathbf{a} = k\mathbf{b} \quad \Longleftrightarrow \quad \frac{x_1}{x_2} = \frac{y_1}{y_2} = k \quad \Longleftrightarrow \quad \mathbf{x_1 y_2 = x_2 y_1}$$

Look at **Figure 5(a)**:
- $\mathbf{u} = \begin{pmatrix} 2 \\ 1 \end{pmatrix}$ and $2\mathbf{u} = \begin{pmatrix} 4 \\ 2 \end{pmatrix}$ are parallel because $2(2) = 1(4) = 4$ ($k = 2$).
- $\mathbf{u} = \begin{pmatrix} 2 \\ 1 \end{pmatrix}$ and $-\mathbf{u} = \begin{pmatrix} -2 \\ -1 \end{pmatrix}$ are **also parallel** (pointing opposite ways!) because $2(-1) = 1(-2) = -2$ ($k = -1$).

> **Don't Drop the Negative Root!**  
> When an unknown $x$ appears in **both** vectors (e.g. $\binom{3x}{2} \parallel \binom{6}{x}$), cross-multiplying gives $3x^2 = 12 \implies x^2 = 4 \implies x = \mathbf{\pm 2}$. Both $+2$ (same direction) and $-2$ (opposite direction) make the vectors parallel!

#### Condition 2 — Perpendicular Vectors ($\mathbf{a} \perp \mathbf{b}$)
Two non-zero vectors meet at **$90^\circ$ (perpendicular)** if and only if their **dot product (scalar product)** equals **$0$**:

$$\mathbf{a} \cdot \mathbf{b} = \mathbf{x_1 x_2 + y_1 y_2 = 0}$$

*(Why does this work? Remember from Coordinate Geometry that two lines with gradients $m_1 = \frac{y_1}{x_1}$ and $m_2 = \frac{y_2}{x_2}$ are perpendicular when $m_1 m_2 = -1 \implies \frac{y_1 y_2}{x_1 x_2} = -1 \implies x_1 x_2 + y_1 y_2 = 0$! And the dot-product formula works even when one vector is purely vertical or horizontal, where dividing by $0$ would fail!)*

**The Instant "Swap-and-Negate-One" Trick:**
Need to write a vector perpendicular to $\begin{pmatrix} a \\ b \end{pmatrix}$ in 2 seconds? **Swap the two numbers and flip the sign of just ONE of them!**
- Starting from $\mathbf{p} = \begin{pmatrix} 3 \\ 4 \end{pmatrix}$ (**Figure 5(b)**): swap $3$ and $4$ and negate one $\implies \mathbf{q} = \begin{pmatrix} -4 \\ 3 \end{pmatrix}$ or $\begin{pmatrix} 4 \\ -3 \end{pmatrix}$.
- Check: $3(-4) + 4(3) = -12 + 12 = 0$ (perpendicular!).
- *(Warning: negating **both** components gives $\binom{-3}{-4}$, which is **parallel** in the opposite direction, NOT perpendicular!)*

### 5.2 Triangle Law & Parallelogram Law of Vector Addition (`B9.3.2.2.2`)

![Figure 6: (a) Triangle Law and Parallelogram Law of vector addition, and (b) Parallelogram PQRS opposite-sides rule](diagrams/g9_l26_parallelogram_vector_law.png)

Look at **Figure 6(a)**. There are two equivalent ways to add two vectors $\mathbf{a}$ and $\mathbf{b}$:

1. **Triangle Law (Head-to-Tail Route):**
   Put the **tail** of the second vector $\mathbf{b} = \overrightarrow{AB}$ onto the **head** (tip) of the first vector $\mathbf{a} = \overrightarrow{OA}$. The resultant $\mathbf{a} + \mathbf{b}$ runs straight from the very start $O$ to the very end $B$:
   $$\overrightarrow{OA} + \overrightarrow{AB} = \overrightarrow{OB} \qquad \text{(or in general: } \overrightarrow{AB} + \overrightarrow{BC} = \overrightarrow{AC}\text{)}$$
   *(Look at the middle letters: in $\overrightarrow{AB} + \overrightarrow{BC}$, the matching **$B$** links the two paths and cancels out, leaving $\overrightarrow{AC}$!)*

2. **Parallelogram Law (Tail-to-Tail Route):**
   When two vectors $\overrightarrow{OA} = \mathbf{a}$ and $\overrightarrow{OC} = \mathbf{b}$ start from the **same point $O$**, complete the parallelogram $OABC$ with dashed parallel sides $\overrightarrow{AB} = \mathbf{b}$ and $\overrightarrow{CB} = \mathbf{a}$. The **diagonal $\overrightarrow{OB}$ starting from $O$** represents their sum:
   $$\overrightarrow{OA} + \overrightarrow{OC} = \overrightarrow{OB}$$

3. **Parallelogram Opposite-Sides Vector Rule (Finding Missing Vertices — NaCCA `B9.3.2.2.2` E.g. 4):**
   Look at **Figure 6(b)**. In any parallelogram $PQRS$ (vertices labelled in cyclic order $P \to Q \to R \to S$ around the perimeter), opposite sides have the **same length and same direction**, so they represent **equal column vectors**:
   $$\overrightarrow{PQ} = \overrightarrow{SR} \qquad \text{and} \qquad \overrightarrow{PS} = \overrightarrow{QR}$$
   Notice the direction order carefully! Going from $P$ to $Q$ along the top edge matches going from $S$ to $R$ along the bottom edge ($\overrightarrow{PQ} = \overrightarrow{SR}$, NOT $\overrightarrow{RS}$!). Setting $\overrightarrow{OQ} - \overrightarrow{OP} = \overrightarrow{OR} - \overrightarrow{OS}$ immediately solves for any missing vertex $(x, y)$!

### Summary Reference Table — Grade 9 Nets, Surface Area & Vector Rules

| Pattern | Formula / Condition | Key Rule to Remember | Example |
| :--- | :--- | :--- | :--- |
| **1. Cuboid Surface Area** | $SA = 2(lw + lh + wh)$ | $3$ pairs of opposite rectangles; drop one $lw$ for open-top ($lw + 2lh + 2wh$). | $6 \times 4 \times 3 \implies 108\text{ cm}^2$ |
| **2. Triangular Prism SA** | $SA = bh + (a + b + c)L$ | $2$ congruent triangles ($bh$) + perimeter strip $(a+b+c)L$. | $3\text{-}4\text{-}5$, $L=10 \implies 132\text{ cm}^2$ |
| **3. Parallel Vectors** | $\mathbf{a} = k\mathbf{b}$ or $x_1 y_2 = x_2 y_1$ | Same or opposite direction ($k$ can be negative!). | $\binom{5}{2} \parallel \binom{-15}{-6}$ ($k = -3$) |
| **4. Perpendicular Vectors** | $x_1 x_2 + y_1 y_2 = 0$ | Dot product $= 0$; swap components and negate **one**. | $\binom{3}{4} \perp \binom{-4}{3}$ |
| **5. Triangle / Parallelogram** | $\overrightarrow{AB} + \overrightarrow{BC} = \overrightarrow{AC}$ | For parallelogram $PQRS$, use $\overrightarrow{PQ} = \overrightarrow{SR}$ (same direction!). | $Q-P = R-S$ |

---

## 6. Sixteen Fully Worked Examples

### Example 1 — Counting Faces, Edges, and Vertices of Prisms (Authentic BECE `Q_9f05b5fbdd94` & `Q_e866c32893a9`)
State the number of faces, edges, and vertices for (a) a cube (`BECE 2002` / `BECE 1995`), and (b) a triangular prism, and verify Euler's rule $F + V - E = 2$.

**Solution:**
- **(a) Cube:** $F = \mathbf{6}$ faces (all squares), $E = \mathbf{12}$ edges, $V = \mathbf{8}$ vertices. Check: $6 + 8 - 12 = 2$.
- **(b) Triangular prism:** $F = \mathbf{5}$ faces ($2$ triangles + $3$ rectangles), $E = \mathbf{9}$ edges ($3$ front + $3$ back + $3$ joining), $V = \mathbf{6}$ vertices ($3$ at each triangular end). Check: $5 + 6 - 9 = 2$.

---

### Example 2 — Identifying 3-D Solids from Nets (Authentic BECE 2011 `Q_7b88176b6c0b` & 1996 `Q_9e64acdc397e`)
Look at **Figure 1**. Identify the 3-D solid formed by folding (a) Net **(i)** (`BECE 2011 Q37`), and (b) Net **(iii)** (`BECE 1996 Q39`).

**Solution:**
- **(a) Net (i):** Has $1$ square base at the centre and $4$ triangles around its edges. Folding the $4$ triangles upward joins them at a single apex $\implies$ **Square pyramid** (option `pyramid` in BECE 2011).
- **(b) Net (iii):** Is a sector of a circle. Joining its two straight radii rolls the curved arc into a circular rim $\implies$ **Cone**.

---

### Example 3 — Cuboid Total Surface Area via Its Net (See Figure 3)
Find the total surface area of a closed cuboid measuring $6\text{ cm}$ long, $4\text{ cm}$ wide, and $3\text{ cm}$ high by summing its net faces and by using the formula.

**Solution:**
1. From the flattened net in **Figure 3**:
   - Top & Bottom: $2 \times (6 \times 4) = 2 \times 24 = 48\text{ cm}^2$.
   - Front & Back: $2 \times (6 \times 3) = 2 \times 18 = 36\text{ cm}^2$.
   - Left & Right: $2 \times (4 \times 3) = 2 \times 12 = 24\text{ cm}^2$.
   - Sum of all $6$ faces $= 48 + 36 + 24 = \mathbf{108\text{ cm}^2}$.
2. Formula check:
   $$SA = 2(lw + lh + wh) = 2(24 + 18 + 12) = 2(54) = \mathbf{108\text{ cm}^2}$$

---

### Example 4 — Cuboid Surface Area vs Volume (Authentic BECE 2003 `Q_65774333c9f1` & 2005 `Q_c37f09c054fd`)
(a) Calculate the total surface area of a closed rectangular box measuring $10\text{ cm}$ by $5\text{ cm}$ by $4\text{ cm}$.  
(b) *(BECE 2003)* The dimensions of a cuboid are $2\text{ cm}$, $P\text{ cm}$, and $5\text{ cm}$. Write an expression for its volume.  
(c) *(BECE 2005)* Find the volume of a cuboid of sides $15\text{ m}$ by $12\text{ m}$ by $3\text{ m}$.

**Solution:**
- **(a)** $SA = 2(lw + lh + wh) = 2(10 \times 5 + 10 \times 4 + 5 \times 4) = 2(50 + 40 + 20) = 2(110) = \mathbf{220\text{ cm}^2}$.
- **(b)** $V = l \times w \times h = 2 \times P \times 5 = \mathbf{10P\text{ cm}^3}$.
- **(c)** $V = 15 \times 12 \times 3 = 180 \times 3 = \mathbf{540\text{ m}^3}$.

---

### Example 5 — Open-Top Cuboid Pool and Water Depth (Incl. Authentic BECE 1998 `Q_1bade6369a04`)
(a) An open-top rectangular swimming pool is $12\text{ m}$ long, $8\text{ m}$ wide, and $2.5\text{ m}$ deep. Find the total area of the inside floor and four walls to be tiled.  
(b) *(BECE 1998)* The volume of water in a cuboid tank is $9\text{ m}^3$. If the tank is $3\text{ m}$ long and $2\text{ m}$ wide, calculate the depth of water in the tank.

**Solution:**
- **(a)** Since there is **no top lid** ($5$ faces only):
  $$\text{Area} = lw + 2lh + 2wh = (12 \times 8) + 2(12 \times 2.5) + 2(8 \times 2.5) = 96 + 60 + 40 = \mathbf{196\text{ m}^2}$$
- **(b)** Volume $= l \times w \times d \implies 9 = 3 \times 2 \times d \implies 6d = 9 \implies d = \frac{9}{6} = \mathbf{1.5\text{ m}}$.

---

### Example 6 — Finding Cube Surface Area from Volume
The volume of a closed cube is $64\text{ cm}^3$. Find its total surface area.

**Solution:**
1. Let the edge length of the cube be $s$: $s^3 = 64 \implies s = \sqrt[3]{64} = 4\text{ cm}$.
2. Area of one square face $= s^2 = 4^2 = 16\text{ cm}^2$.
3. Total surface area of all $6$ congruent faces $= 6 \times 16 = \mathbf{96\text{ cm}^2}$.

---

### Example 7 — Right Triangular Prism Surface Area via Net (See Figure 4)
Using **Figure 4**, calculate the total surface area of a right triangular prism of length $L = 10\text{ cm}$ whose cross-section is a $3\text{ cm}\text{-}4\text{ cm}\text{-}5\text{ cm}$ right-angled triangle.

**Solution:**
1. **Two triangular ends:** Base $b = 4\text{ cm}$, perpendicular height $h = 3\text{ cm}$:
   $$\text{Area of 2 triangles} = bh = 4 \times 3 = 12\text{ cm}^2$$
2. **Three rectangular sides:**
   $$\text{Lateral Area} = (a + b + c)L = (3 + 4 + 5) \times 10 = 12 \times 10 = 120\text{ cm}^2$$
3. **Total Surface Area:** $12 + 120 = \mathbf{132\text{ cm}^2}$.

---

### Example 8 — Isosceles Triangular Prism (Chocolate Bar / Roof Shape)
A solid triangular prism is $20\text{ cm}$ long. Its uniform cross-section is an isosceles triangle with base $8\text{ cm}$, two equal slant sides of $5\text{ cm}$ each, and perpendicular height $3\text{ cm}$. Find its total surface area.

**Solution:**
1. **Two triangular ends:** $bh = 8 \times 3 = 24\text{ cm}^2$. *(Do NOT multiply by $5$ for triangle area — use perpendicular height $3\text{ cm}$!)*
2. **Three rectangular sides:** Perimeter of triangle $= 8 + 5 + 5 = 18\text{ cm}$, so:
   $$\text{Lateral Area} = 18 \times 20 = 360\text{ cm}^2$$
3. **Total Surface Area:** $24 + 360 = \mathbf{384\text{ cm}^2}$.

---

### Example 9 — Triangular Prism Requiring Pythagoras' Theorem First
A right-angled triangular prism of length $8\text{ cm}$ has a triangular end with one perpendicular leg of $5\text{ cm}$ and hypotenuse $13\text{ cm}$. Find its total surface area.

**Solution:**
1. **Find the missing perpendicular leg $h$** using Pythagoras' theorem:
   $$h^2 + 5^2 = 13^2 \implies h^2 = 169 - 25 = 144 \implies h = 12\text{ cm}$$
2. **Two triangular ends:** $bh = 5 \times 12 = 60\text{ cm}^2$.
3. **Three rectangular faces:** $(5 + 12 + 13) \times 8 = 30 \times 8 = 240\text{ cm}^2$.
4. **Total Surface Area:** $60 + 240 = \mathbf{300\text{ cm}^2}$.

---

### Example 10 — Checking Parallel and Anti-Parallel Vectors
Determine whether $\mathbf{a} = \begin{pmatrix} 6 \\ -9 \end{pmatrix}$ is parallel to (a) $\mathbf{b} = \begin{pmatrix} -2 \\ 3 \end{pmatrix}$, and (b) $\mathbf{c} = \begin{pmatrix} 4 \\ 6 \end{pmatrix}$.

**Solution:**
- **(a)** Compare ratios: $\frac{6}{-2} = -3$ and $\frac{-9}{3} = -3$. Since $\mathbf{a} = -3\mathbf{b}$ (and $6(3) = (-9)(-2) = 18$), **yes, $\mathbf{a}$ and $\mathbf{b}$ are parallel** (pointing in opposite directions).
- **(b)** Cross-multiply: $x_1 y_2 = 6 \times 6 = 36$, while $x_2 y_1 = 4 \times (-9) = -36$. Since $36 \ne -36$, **no, $\mathbf{a}$ and $\mathbf{c}$ are not parallel**.

---

### Example 11 — Finding Unknowns in Parallel Vectors (Both Positive and Negative Roots)
Find **both** values of $x$ if $\mathbf{u} = \begin{pmatrix} 2x \\ 3 \end{pmatrix}$ and $\mathbf{v} = \begin{pmatrix} 8 \\ 3x \end{pmatrix}$ are parallel.

**Solution:**
1. Apply the parallel cross-product condition $x_1 y_2 = x_2 y_1$:
   $$(2x)(3x) = 3 \times 8 \implies 6x^2 = 24 \implies x^2 = 4$$
2. Take both square roots:
   $$x = \mathbf{2} \quad \text{or} \quad x = \mathbf{-2}$$
   *(Check: when $x = 2$, $\binom{4}{3} = \frac{1}{2}\binom{8}{6}$; when $x = -2$, $\binom{-4}{3} = -\frac{1}{2}\binom{8}{-6}$. Both pairs are parallel!)*

---

### Example 12 — Testing Perpendicular Vectors via the Dot Product
Test which pair of vectors is perpendicular: (a) $\mathbf{p} = \begin{pmatrix} 3 \\ 4 \end{pmatrix}$ and $\mathbf{q} = \begin{pmatrix} -4 \\ 3 \end{pmatrix}$, or (b) $\mathbf{p} = \begin{pmatrix} 3 \\ 4 \end{pmatrix}$ and $\mathbf{r} = \begin{pmatrix} -3 \\ 4 \end{pmatrix}$.

**Solution:**
- **(a)** $\mathbf{p} \cdot \mathbf{q} = 3(-4) + 4(3) = -12 + 12 = \mathbf{0} \implies$ **Perpendicular ($90^\circ$)**!
- **(b)** $\mathbf{p} \cdot \mathbf{r} = 3(-3) + 4(4) = -9 + 16 = 7 \ne 0 \implies$ **Not perpendicular**.

---

### Example 13 — Finding an Unknown Component for Perpendicular Vectors
Given that $\mathbf{m} = \begin{pmatrix} t + 2 \\ 4 \end{pmatrix}$ and $\mathbf{n} = \begin{pmatrix} 3 \\ -6 \end{pmatrix}$ are perpendicular, find the value of $t$.

**Solution:**
1. Set the dot product equal to $0$:
   $$(t + 2)(3) + (4)(-6) = 0$$
2. Expand and solve for $t$:
   $$3t + 6 - 24 = 0 \implies 3t - 18 = 0 \implies 3t = 18 \implies \mathbf{t = 6}$$
   *(Check: $\mathbf{m} = \binom{8}{4}$, and $8(3) + 4(-6) = 24 - 24 = 0$.)*

---

### Example 14 — Triangle Law & Vector Averages (Incl. Authentic BECE 2008 P2 Q4(d) `Q_713983974c65`)
(a) *(BECE 2008)* Given $\mathbf{p} = \begin{pmatrix} 2 \\ 3 \end{pmatrix}$, $\mathbf{q} = \begin{pmatrix} 2 \\ 5 \end{pmatrix}$, and $\mathbf{r} = \frac{1}{2}(\mathbf{q} + \mathbf{p})$, find the vector $\mathbf{r}$.  
(b) In $\triangle ABC$, $\overrightarrow{AB} = \begin{pmatrix} 4 \\ -1 \end{pmatrix}$ and $\overrightarrow{AC} = \begin{pmatrix} 7 \\ 5 \end{pmatrix}$. Find $\overrightarrow{BC}$.

**Solution:**
- **(a)** $\mathbf{r} = \frac{1}{2}\left[\begin{pmatrix} 2 \\ 5 \end{pmatrix} + \begin{pmatrix} 2 \\ 3 \end{pmatrix}\right] = \frac{1}{2}\begin{pmatrix} 4 \\ 8 \end{pmatrix} = \mathbf{\begin{pmatrix} 2 \\ 4 \end{pmatrix}}$.
- **(b)** By the Triangle Law, $\overrightarrow{AB} + \overrightarrow{BC} = \overrightarrow{AC}$, so:
  $$\overrightarrow{BC} = \overrightarrow{AC} - \overrightarrow{AB} = \begin{pmatrix} 7 - 4 \\ 5 - (-1) \end{pmatrix} = \mathbf{\begin{pmatrix} 3 \\ 6 \end{pmatrix}}$$

---

### Example 15 — Classifying a Triangle Using Vectors and Lengths
The vertices of $\triangle ABC$ are $A(0, 0)$, $B(3, 4)$, and $C(-4, 3)$. Show that $\triangle ABC$ is a **right-angled isosceles** triangle.

**Solution:**
1. Find the side vectors from $A$: $\overrightarrow{AB} = \begin{pmatrix} 3 \\ 4 \end{pmatrix}$ and $\overrightarrow{AC} = \begin{pmatrix} -4 \\ 3 \end{pmatrix}$.
2. **Test for right angle:** $\overrightarrow{AB} \cdot \overrightarrow{AC} = 3(-4) + 4(3) = -12 + 12 = 0 \implies \angle BAC = \mathbf{90^\circ}$.
3. **Test for equal sides:** $|\overrightarrow{AB}| = \sqrt{3^2 + 4^2} = \sqrt{25} = 5$, and $|\overrightarrow{AC}| = \sqrt{(-4)^2 + 3^2} = \sqrt{25} = 5$. Since $|AB| = |AC| = 5$ and $\angle A = 90^\circ$, $\triangle ABC$ is **right-angled isosceles**!

---

### Example 16 — Finding the Fourth Vertex of a Parallelogram via Equal Vectors
$KLMN$ is a parallelogram with vertices $K(1, 1)$, $L(6, 3)$, $M(8, 7)$, and $N(x, y)$. Find the coordinates of $N$, and verify the Parallelogram Law $\overrightarrow{KL} + \overrightarrow{KN} = \overrightarrow{KM}$.

**Solution:**
1. In cyclic parallelogram $KLMN$, opposite sides have equal vectors: $\overrightarrow{KL} = \overrightarrow{NM}$:
   $$\overrightarrow{KL} = \begin{pmatrix} 6 - 1 \\ 3 - 1 \end{pmatrix} = \begin{pmatrix} 5 \\ 2 \end{pmatrix}, \qquad \overrightarrow{NM} = \begin{pmatrix} 8 - x \\ 7 - y \end{pmatrix}$$
2. Equate top and bottom components:
   $$8 - x = 5 \implies x = 3, \qquad 7 - y = 2 \implies y = 5$$
   So **$N = \mathbf{(3, 5)}$**.
3. **Parallelogram Law Check:** $\overrightarrow{KN} = \begin{pmatrix} 3 - 1 \\ 5 - 1 \end{pmatrix} = \begin{pmatrix} 2 \\ 4 \end{pmatrix}$, and $\overrightarrow{KM} = \begin{pmatrix} 8 - 1 \\ 7 - 1 \end{pmatrix} = \begin{pmatrix} 7 \\ 6 \end{pmatrix}$.
   $$\overrightarrow{KL} + \overrightarrow{KN} = \begin{pmatrix} 5 \\ 2 \end{pmatrix} + \begin{pmatrix} 2 \\ 4 \end{pmatrix} = \begin{pmatrix} 7 \\ 6 \end{pmatrix} = \overrightarrow{KM}$$

---

## 7. Comprehensive Exercise Battery (8 Sections × 5 Questions = 40 Questions)

*Sections 1–3 follow **Paper 1 Objective** format (choose A–D). Sections 4–8 follow **Paper 2 Structured** format with mark allocations. Items tagged `[Review]` revisit earlier Grade 9 lessons (`15%` spiral review).*

### Exercise 1 — Paper 1 Objective: 3-D Solids, Cuboid Properties & Nets (`B9.3.2.1.1–2`)

**1.1** *(Authentic BECE 2009 `Q_149efc6d76c0`)* How many faces has a cuboid?  
**A.** $12$  |  **B.** $8$  |  **C.** $6$  |  **D.** $4$

**1.2** *(Authentic Bank `Q_9cecae668c4d`)* How many edges has a cuboid?  
**A.** $16$  |  **B.** $12$  |  **C.** $8$  |  **D.** $4$

**1.3** *(Authentic Bank `Q_d6bb37e60ec6`)* How many vertices has a cuboid?  
**A.** $6$  |  **B.** $7$  |  **C.** $8$  |  **D.** $14$

**1.4** *(Authentic BECE 1994 Q35 `Q_daacae836cef`)* Which of the diagrams **A**, **B**, **C**, or **D** in **Figure 2** is the net of a cube? *(See Figure 2 above.)*  
**A.** Diagram A  |  **B.** Diagram B  |  **C.** Diagram C  |  **D.** Diagram D

**1.5** *(Authentic BECE 2002 Q36 `Q_f1f3dd2a90d3`)* **Figure 7** shows a cuboid $PQRVOTSU$ with dimensions $x\text{ cm}$ by $y\text{ cm}$ by $z\text{ cm}$. Find the area of the face $PQRV$.

![Figure 7: Cuboid PQRVOTSU with dimensions x cm, y cm, and z cm (BECE 2002 Q36)](diagrams/g9_l26_bece_cuboid_pqrv.png)

**A.** $xy\text{ cm}^2$  |  **B.** $yz\text{ cm}^2$  |  **C.** $x^2\text{ cm}^2$  |  **D.** $xz\text{ cm}^2$

---

### Exercise 2 — Paper 1 Objective: Triangular Prisms, Nets & Cube Faces (`B9.3.2.1.1–3`)

**2.1** *(Authentic Bank `Q_4a2d104da613`)* How many edges has a triangular prism?  
**A.** $3$  |  **B.** $5$  |  **C.** $6$  |  **D.** $9$

**2.2** *(Authentic Mock 2023 `Q_9a10ad6074df`)* Which of the solid shapes below has $5$ faces, $6$ vertices, and $9$ edges?  
**A.** Triangular pyramid  |  **B.** Triangular prism  |  **C.** Square pyramid  |  **D.** Rectangular prism

**2.3** *(Authentic BECE 2008 Q9 `Q_d3f4b08df5e5`)* Which solid figure can be made from **Net A** in **Figure 1(i)**? *(See Figure 1 above.)*  
**A.** Triangular prism  |  **B.** Square pyramid  |  **C.** Triangular pyramid  |  **D.** Cuboid

**2.4** *(Authentic BECE 1992 `Q_0c408fcf74c9`)* The volume of a cube is $27\text{ cm}^3$. Find the area of one of its faces.  
**A.** $3\text{ cm}^2$  |  **B.** $6\text{ cm}^2$  |  **C.** $9\text{ cm}^2$  |  **D.** $18\text{ cm}^2$

**2.5** *(Authentic Bank `Q_0b383f5ab2b1`)* From the solid shapes below, which of them is classified in BECE as a prism-type solid (uniform cross-section with two congruent parallel ends)?  
**A.** Pyramid  |  **B.** Cone  |  **C.** Sphere  |  **D.** Cylinder

---

### Exercise 3 — Paper 1 Objective: Parallel/Perpendicular Vectors & Surface Area (`B9.3.2.2.1–2`)

**3.1** *(Authentic Bank `Q_32f0eca26176`)* Which of the following vectors is parallel to $\begin{pmatrix} 5 \\ 2 \end{pmatrix}$?  
**A.** $\begin{pmatrix} -10 \\ -25 \end{pmatrix}$  |  **B.** $\begin{pmatrix} -15 \\ -6 \end{pmatrix}$  |  **C.** $\begin{pmatrix} -2 \\ 5 \end{pmatrix}$  |  **D.** $\begin{pmatrix} 2 \\ 5 \end{pmatrix}$

**3.2** *(Authentic Bank `Q_71a1610e7d6b`)* The vectors $\mathbf{d} = \begin{pmatrix} 4 \\ 1 \end{pmatrix}$ and $\mathbf{e} = \begin{pmatrix} 2m \\ 3 \end{pmatrix}$ are parallel. Find the value of $m$.  
**A.** $4$  |  **B.** $5$  |  **C.** $6$  |  **D.** $7$

**3.3** *(NaCCA `B9.3.2.2.1` E.g.2(ii))* Which of the following vectors is **perpendicular** to $\begin{pmatrix} 3 \\ 4 \end{pmatrix}$?  
**A.** $\begin{pmatrix} -3 \\ 4 \end{pmatrix}$  |  **B.** $\begin{pmatrix} -3 \\ -4 \end{pmatrix}$  |  **C.** $\begin{pmatrix} -4 \\ 3 \end{pmatrix}$  |  **D.** $\begin{pmatrix} -4 \\ -3 \end{pmatrix}$

**3.4** *(Triangle Law Drill)* In $\triangle PQR$, $\overrightarrow{PQ} = \begin{pmatrix} 6 \\ -2 \end{pmatrix}$ and $\overrightarrow{QR} = \begin{pmatrix} -1 \\ 7 \end{pmatrix}$. Find $\overrightarrow{PR}$.  
**A.** $\begin{pmatrix} 5 \\ 5 \end{pmatrix}$  |  **B.** $\begin{pmatrix} 7 \\ -9 \end{pmatrix}$  |  **C.** $\begin{pmatrix} -7 \\ 9 \end{pmatrix}$  |  **D.** $\begin{pmatrix} 5 \\ 9 \end{pmatrix}$

**3.5** *(Cuboid Surface Area Drill)* A closed cuboid measures $5\text{ cm}$ by $4\text{ cm}$ by $2\text{ cm}$. What is its total surface area?  
**A.** $40\text{ cm}^2$  |  **B.** $38\text{ cm}^2$  |  **C.** $76\text{ cm}^2$  |  **D.** $80\text{ cm}^2$

---

### Exercise 4 — Paper 2 Structured: Visual Figures, Nets & Conceptual Understanding

**4.1** Look at **Figure 3** (the $6\text{ cm} \times 4\text{ cm} \times 3\text{ cm}$ cuboid and its flattened net).  
(a) Write down the dimensions and area of each of the **three pairs** of opposite rectangular faces shown in the net. *(3 marks)*  
(b) Sum all six face areas from the net and verify that $SA = 2(lw + lh + wh)$ produces the exact same answer. *(2 marks)*

**4.2** Look at **Figure 4** (the $3\text{-}4\text{-}5\text{ cm}$ right triangular prism of length $L = 10\text{ cm}$).  
(a) Calculate the combined area of the two congruent triangular end faces. *(2 marks)*  
(b) Explain why the three lateral rectangles unfold into a single strip of width $(3 + 4 + 5)\text{ cm}$, and find the total surface area of the prism. *(3 marks)*

**4.3** Look at **Figure 1** (`BECE 1997 Q6` `Q_17d576b03697`, `BECE 1996 Q39` `Q_9e64acdc397e`, and `NaCCA B9.3.2.1.1 E.g.2`).  
(a) Name the 3-D solid formed by folding each of **(ii) Net B**, **(iii) Net C**, and **(iv) Net D**. *(3 marks)*  
(b) State the number of faces, edges, and vertices of the solid formed by **Net D**, and verify Euler's rule $F + V - E = 2$. *(2 marks)*

**4.4** Look at **Figure 5** (Parallel and Perpendicular Vectors).  
(a) Using **Figure 5(a)**, show algebraically via $\mathbf{a} = k\mathbf{b}$ and $x_1 y_2 = x_2 y_1$ why $\mathbf{u} = \begin{pmatrix} 2 \\ 1 \end{pmatrix}$, $2\mathbf{u} = \begin{pmatrix} 4 \\ 2 \end{pmatrix}$, and $-\mathbf{u} = \begin{pmatrix} -2 \\ -1 \end{pmatrix}$ are all parallel. *(2 marks)*  
(b) Using **Figure 5(b)**, confirm with $x_1 x_2 + y_1 y_2 = 0$ that $\mathbf{p} = \begin{pmatrix} 3 \\ 4 \end{pmatrix}$ and $\mathbf{q} = \begin{pmatrix} -4 \\ 3 \end{pmatrix}$ are perpendicular, then write down **two different** vectors perpendicular to $\begin{pmatrix} 5 \\ -2 \end{pmatrix}$. *(3 marks)*

**4.5** `[Review]` *(Grade 9 Surds — `Lesson-04-Surds-And-Irrational-Roots`)*  
Simplify $\sqrt{72} + \sqrt{50} - \sqrt{98}$, and rationalise the denominator of $\dfrac{10}{\sqrt{5}}$. *(3 marks)*

---

### Exercise 5 — Paper 2 Structured: Surface Area of Cuboids & Triangular Prisms (`B9.3.2.1.1–3`)

**5.1** *(Authentic BECE 2004 Paper 2 Q3(b), `Q_3eadb9a5d081`)* A rectangular water tank has length $60\text{ cm}$, width $45\text{ cm}$, and height $50\text{ cm}$. Find:  
(i) the total surface area of the tank when closed; *(3 marks)*  
(ii) the volume of the tank; *(1 mark)*  
(iii) the height of the water in the tank, if the tank contains $81{,}000\text{ cm}^3$ of water. *(2 marks)*

**5.2** *(Authentic BECE Mock Paper 2 — Chop Box Net & TSA)* A chop box has a length of $6\text{ cm}$, a breadth of $4\text{ cm}$, and a height of $11\text{ cm}$.  
(i) Describe and sketch the measurements of the $6$ faces on a flattened 2-D net of the chop box. *(2 marks)*  
(ii) Find the total surface area of the chop box. *(3 marks)*

**5.3** *(Open-Top Tank & Reverse Cube Surface Area)*  
(a) An open-top rectangular glass aquarium has length $80\text{ cm}$, width $30\text{ cm}$, and height $40\text{ cm}$. Calculate the total area of glass required to build the open-top tank ($5$ faces only). *(3 marks)*  
(b) A closed cube has a total surface area of $294\text{ cm}^2$. Find the length of one edge of the cube. *(2 marks)*

**5.4** *(Triangular Prism Tent Surface Area — `B9.3.2.1.3`)* A camping tent shaped as a right triangular prism has triangular ends with base $6\text{ m}$, perpendicular height $4\text{ m}$, and two equal slant roof edges of $5\text{ m}$ each. The length of the tent is $12\text{ m}$.  
(a) Calculate the total surface area of the closed prism (including the rectangular floor). *(3 marks)*  
(b) If waterproof canvas covers only the two triangular ends and the two sloping roof rectangles (excluding the floor), what area of canvas is required? *(2 marks)*

**5.5** `[Review]` *(Grade 9 Standard Form — `Lesson-01-Place-Value-And-Standard-Form`)*  
(a) Express $0.0005678$ in standard form correct to $3$ significant figures. *(1 mark)*  
(b) Without using a calculator, evaluate $\dfrac{4.8 \times 10^5}{1.2 \times 10^{-2}}$, leaving your answer in standard form. *(2 marks)*

---

### Exercise 6 — Paper 2 Structured: Parallel & Perpendicular Vectors (`B9.3.2.2.1`)

**6.1** *(Authentic BECE Mock Paper 2 Q4(a))* If the vectors $\mathbf{a} = \begin{pmatrix} 4 \\ -1 \end{pmatrix}$ and $\mathbf{b} = \begin{pmatrix} 3x - 6 \\ 3 \end{pmatrix}$ are perpendicular, find the value of $x$. *(3 marks)*

**6.2** *(Authentic BestBrain BECE Mock Q51)* Given that $\mathbf{r} = \begin{pmatrix} 4a \\ 3 \end{pmatrix}$, $\mathbf{q} = \begin{pmatrix} 5 \\ -4 \end{pmatrix}$, and $\mathbf{r} \cdot \mathbf{q} = -2$, find the value of $a$. *(3 marks)*

**6.3** *(NaCCA `B9.3.2.2.1` E.g.2(i))*  
(a) Find **all** possible values of $x$ if the vectors $\begin{pmatrix} 3x \\ 2 \end{pmatrix}$ and $\begin{pmatrix} 6 \\ x \end{pmatrix}$ are parallel. *(3 marks)*  
(b) Verify that each value of $x$ satisfies $\mathbf{u} = k\mathbf{v}$, and state which value gives vectors in the **opposite** direction. *(2 marks)*

**6.4** *(Classifying Vector Pairs & Solving for an Unknown)* Given $\mathbf{u} = \begin{pmatrix} 2 \\ -5 \end{pmatrix}$, $\mathbf{v} = \begin{pmatrix} 10 \\ 4 \end{pmatrix}$, and $\mathbf{w} = \begin{pmatrix} k + 1 \\ 2 \end{pmatrix}$:  
(a) Show whether $\mathbf{u}$ and $\mathbf{v}$ are parallel, perpendicular, or neither. *(2 marks)*  
(b) Find the value of $k$ if $\mathbf{u}$ and $\mathbf{w}$ are perpendicular. *(2 marks)*

**6.5** `[Review]` *(Grade 9 Asset Depreciation — `Lesson-02-Taxes-Depreciation-And-SSNIT`)*  
A school printer bought for GH₵\,12,000.00 depreciates at $15\%$ per annum on the reducing-balance method. Calculate:  
(a) its book value at the end of $2$ years; *(2 marks)*  
(b) the total depreciation over the $2$ years. *(1 mark)*

---

### Exercise 7 — Paper 2 Structured: Triangle Law, Vector Arithmetic & Triangles (`B9.3.2.2.2`)

**7.1** *(Authentic Bank `Q_7bb3bf0076ea`, Aug 2026 Mock Q1(b))* Given that $\mathbf{x} = \begin{pmatrix} 4 \\ 5 \end{pmatrix}$, $\mathbf{y} = \begin{pmatrix} 0 \\ -3 \end{pmatrix}$, and $\mathbf{z} = \begin{pmatrix} -2 \\ 7 \end{pmatrix}$, find $2(\mathbf{x} + 3\mathbf{y} + 5\mathbf{z})$. *(4 marks)*

**7.2** *(Authentic Bank `Q_01fac6464021` & `Q_623538ae6349`)*  
(a) If $\overrightarrow{AB} = \begin{pmatrix} 1 \\ 2 \end{pmatrix}$ and $\overrightarrow{BC} = \begin{pmatrix} 3 \\ -2 \end{pmatrix}$, use the Triangle Law to find $\overrightarrow{AC}$. *(2 marks)*  
(b) Given $\overrightarrow{PQ} = \begin{pmatrix} 2 \\ -3 \end{pmatrix}$ and $\overrightarrow{QR} = \begin{pmatrix} -5 \\ 7 \end{pmatrix}$, find $\overrightarrow{QP}$ and $\overrightarrow{PR}$. *(2 marks)*

**7.3** *(Authentic Bank `Q_8373e57199e2` part (a) adapted)* Given $\mathbf{p} = \begin{pmatrix} 2 \\ 2 \end{pmatrix}$ and $\mathbf{q} - \mathbf{p} = \begin{pmatrix} 12 \\ 9 \end{pmatrix}$, find:  
(i) the column vector $\mathbf{q}$; *(2 marks)*  
(ii) the magnitude $|\mathbf{q} - \mathbf{p}|$. *(2 marks)*

**7.4** *(NaCCA `B9.3.2.2.2` E.g.2 — Triangle Vertices, Isosceles Proof & Line Equation)* The vertices of a triangle are $P(1, -3)$, $Q(7, 5)$, and $R(-3, 5)$.  
(i) Express $\overrightarrow{PQ}$, $\overrightarrow{QR}$, and $\overrightarrow{PR}$ as column vectors. *(3 marks)*  
(ii) Show that $\triangle PQR$ is isosceles. *(2 marks)*  
(iii) Find the equation of the line $PQ$. *(2 marks)*

**7.5** `[Review]` *(Bearings & Perpendicular Turning Angles)* A boat sails from port $A$ to port $B$ on a three-figure bearing of $065^\circ$, then turns to sail from $B$ to port $C$ on a bearing of $155^\circ$.  
(a) Find the back bearing of $A$ from $B$. *(1 mark)*  
(b) Prove that $\angle ABC = 90^\circ$ (showing the route makes a perpendicular right-angle turn at $B$). *(2 marks)*

---

### Exercise 8 — Paper 2 Structured: Parallelogram Law, Vertex Problems & Cumulative Review (`B9.3.2.2.2`)

**8.1** *(Authentic Metro Mock March 2026 / NaCCA `B9.3.2.2.2` E.g.4; see Figure 6(b))* $PQRS$ is a parallelogram with vertices $P(x, y)$, $Q(5, 7)$, $R(2, 4)$, and $S(1, 3)$. Find:  
(i) $\overrightarrow{PQ}$ and $\overrightarrow{SR}$, hence find the values of $x$ and $y$; *(4 marks)*  
(ii) $|\overrightarrow{RQ}|$, leaving your answer in simplest surd form. *(2 marks)*

**8.2** *(Authentic BestBrain BECE Mock Q41–42)* $A, B, C,$ and $D$ are the vertices of parallelogram $ABCD$ (in order around the shape). Given $A(1, 2)$, $B(3, -1)$, and $C(-1, -1)$:  
(i) use equal opposite vectors ($\overrightarrow{AB} = \overrightarrow{DC}$) to find the coordinates of $D$; *(3 marks)*  
(ii) find the diagonal vector $\overrightarrow{AC}$ and verify that $\overrightarrow{AB} + \overrightarrow{AD} = \overrightarrow{AC}$. *(3 marks)*

**8.3** *(Multi-Step Vector + Triangular Prism Synthesis)* A right triangular prism of length $L = 10\text{ cm}$ has a triangular end whose two shorter edges from one vertex are represented by $\mathbf{u} = \begin{pmatrix} 9 \\ 12 \end{pmatrix}$ and $\mathbf{v} = \begin{pmatrix} -16 \\ 12 \end{pmatrix}$ (in $\text{cm}$).  
(a) Show that $\mathbf{u}$ and $\mathbf{v}$ are perpendicular, and calculate their magnitudes $|\mathbf{u}|$ and $|\mathbf{v}|$. *(2 marks)*  
(b) Find the third edge length $|\mathbf{u} - \mathbf{v}|$ of the triangular face, and calculate the **total surface area** of the closed prism. *(4 marks)*

**8.4** `[Review]` *(Grade 9 Change of Subject — `Lesson-02-Change-Of-Subject-And-Factorisation`)*  
The total surface area of a closed cuboid is $S = 2(lw + lh + wh)$.  
(a) Make $h$ the subject of the formula. *(2 marks)*  
(b) Calculate $h$ when $S = 148\text{ cm}^2$, $l = 6\text{ cm}$, and $w = 4\text{ cm}$. *(2 marks)*

**8.5** `[Review]` *(Grade 9 Surds & Vector Length — `Lesson-04-Surds-And-Irrational-Roots`)*  
A triangle has vertices $A(1, 2)$, $B(4, 5)$, and $C(7, 2)$. Find $|\overrightarrow{AB}|$ and $|\overrightarrow{BC}|$ in simplest surd form, and simplify $|\overrightarrow{AB}| + |\overrightarrow{BC}|$. *(3 marks)*

---

## 8. Complete Worked Solutions & Marking Scheme

### Solutions — Exercise 1 (Paper 1 Objective)

#### Q1.1 Faces of a Cuboid *(BECE 2009 `Q_149efc6d76c0`)*
**Correct Answer: C. $6$**
1. **Visualise a closed box (cuboid):** It has a top and bottom ($2$ faces), front and back ($2$ faces), and left and right ends ($2$ faces).
2. **Add all flat faces:** $2 + 2 + 2 = 6$ rectangular faces.

#### Q1.2 Edges of a Cuboid *(Bank `Q_9cecae668c4d`)*
**Correct Answer: B. $12$**
1. **Count edges by direction:** A cuboid has $4$ horizontal length edges, $4$ depth width edges, and $4$ vertical height edges.
2. **Total edges:** $4 + 4 + 4 = 12$ edges (also confirmed by Euler's rule: $6 + 8 - 12 = 2$).

#### Q1.3 Vertices of a Cuboid *(Bank `Q_d6bb37e60ec6`)*
**Correct Answer: C. $8$**
1. **Count corner points:** A cuboid has $4$ corners on the top face and $4$ matching corners on the bottom face.
2. **Total vertices:** $4 + 4 = 8$ vertices.

#### Q1.4 Identifying the Net of a Cube *(BECE 1994 Q35 `Q_daacae836cef`; see Figure 2)*
**Correct Answer: B. Diagram B**
1. **Check the face count first:** A cube has $6$ congruent square faces. Diagrams **A** ($5$ squares) and **D** ($5$ squares) have too few faces, while Diagram **C** ($7$ squares) has too many faces.
2. **Verify folding of Diagram B:** The $4$ squares in a row fold around to form the $4$ side walls, while the single square above and single square below fold over to close the top and bottom cleanly without overlapping.

#### Q1.5 Area of Labelled Cuboid Face *(BECE 2002 Q36 `Q_f1f3dd2a90d3`; see Figure 7)*
**Correct Answer: D. $xz\text{ cm}^2$**
1. **Identify the dimensions of face $PQRV$ in Figure 7:** $PQRV$ is the front vertical rectangle whose bottom horizontal edge is $PQ = x\text{ cm}$ and vertical edge is $PV = z\text{ cm}$.
2. **Multiply length by height:** $\text{Area}(PQRV) = x \times z = xz\text{ cm}^2$.

---

### Solutions — Exercise 2 (Paper 1 Objective)

#### Q2.1 Edges of a Triangular Prism *(Bank `Q_4a2d104da613`)*
**Correct Answer: D. $9$**
1. **Count edges systematically:** There are $3$ edges forming the front triangle, $3$ edges forming the back triangle, and $3$ long edges joining corresponding corners.
2. **Total edges:** $3 + 3 + 3 = 9$ edges.

#### Q2.2 Identifying a Solid from Faces, Vertices & Edges *(2023 Mock 2 `Q_9a10ad6074df`)*
**Correct Answer: B. Triangular prism**
1. **Check each solid's counts:**
   - Triangular pyramid: $4$ faces, $4$ vertices, $6$ edges.
   - Triangular prism: $5$ faces ($2$ triangles + $3$ rectangles), $6$ vertices, $9$ edges.
   - Square pyramid: $5$ faces, $5$ vertices, $8$ edges.
   - Rectangular prism (cuboid): $6$ faces, $8$ vertices, $12$ edges.
2. **Match:** Only the triangular prism has $5$ faces, $6$ vertices, and $9$ edges.

#### Q2.3 Identifying a Solid from Net A *(BECE 2008 Q9 `Q_d3f4b08df5e5`; see Figure 1(i))*
**Correct Answer: B. Square pyramid**
1. **Inspect the shapes in Net A (Figure 1(i)):** There is $1$ central square base surrounded by $4$ congruent triangular flaps.
2. **Fold mentally:** Lifting all $4$ triangles upward joins their outer points at a single apex directly above the square base, forming a square pyramid.

#### Q2.4 Area of One Face of a Cube from Its Volume *(BECE 1992 `Q_0c408fcf74c9`)*
**Correct Answer: C. $9\text{ cm}^2$**
1. **Find the cube's side length $s$:** Since $V = s^3 = 27$, take the cube root: $s = \sqrt[3]{27} = 3\text{ cm}$.
2. **Calculate the area of one square face:** $\text{Face area} = s^2 = 3^2 = 9\text{ cm}^2$.

#### Q2.5 Solid with a Uniform Cross-Section *(Bank `Q_0b383f5ab2b1`)*
**Correct Answer: D. Cylinder**
1. **Compare cross-sections:** A pyramid and a cone taper smoothly down to a sharp apex, and a sphere has a constantly changing circular slice — none has a uniform cross-section.
2. **Match BECE convention:** A cylinder has two congruent parallel circular ends and a uniform cross-section along its entire height (often called a circular prism in BECE objectives, though strictly a prism has polygonal bases).

---

### Solutions — Exercise 3 (Paper 1 Objective)

#### Q3.1 Identifying a Parallel Vector *(Bank `Q_32f0eca26176`)*
**Correct Answer: B. $\begin{pmatrix} -15 \\ -6 \end{pmatrix}$**
1. **Test for a scalar multiple $k$:** For $\begin{pmatrix} 5 \\ 2 \end{pmatrix}$ to be parallel to another vector, both components must be multiplied by the **same** scalar $k$.
2. **Check option B:** Multiplying by $k = -3$ gives $-3\begin{pmatrix} 5 \\ 2 \end{pmatrix} = \begin{pmatrix} -15 \\ -6 \end{pmatrix}$ (cross-check: $5(-6) = -30 = 2(-15)$).
3. **Rule out distractors:** Option A swaps the components before scaling; Options C and D swap $5$ and $2$.

#### Q3.2 Finding an Unknown in Parallel Vectors *(Bank `Q_71a1610e7d6b`)*
**Correct Answer: C. $6$**
1. **Apply the parallel condition $x_1 y_2 = x_2 y_1$** to $\mathbf{d} = \begin{pmatrix} 4 \\ 1 \end{pmatrix}$ and $\mathbf{e} = \begin{pmatrix} 2m \\ 3 \end{pmatrix}$:
   $$4 \times 3 = 1 \times 2m \implies 12 = 2m$$
2. **Divide by $2$:** $m = \frac{12}{2} = 6$ (and indeed $\mathbf{e} = \binom{12}{3} = 3\mathbf{d}$).

#### Q3.3 Identifying a Perpendicular Vector *(NaCCA `B9.3.2.2.1` E.g.2(ii))*
**Correct Answer: C. $\begin{pmatrix} -4 \\ 3 \end{pmatrix}$**
1. **Recall the dot-product test ($x_1 x_2 + y_1 y_2 = 0$):** Swap the components of $\begin{pmatrix} 3 \\ 4 \end{pmatrix}$ and negate one component.
2. **Check Option C:** $3(-4) + 4(3) = -12 + 12 = 0$, confirming an exact $90^\circ$ angle.
3. **Rule out Option B:** $\begin{pmatrix} -3 \\ -4 \end{pmatrix} = -1\begin{pmatrix} 3 \\ 4 \end{pmatrix}$ is parallel (opposite direction), not perpendicular.

#### Q3.4 Applying the Triangle Law of Vector Addition
**Correct Answer: A. $\begin{pmatrix} 5 \\ 5 \end{pmatrix}$**
1. **Write the Triangle Law:** $\overrightarrow{PR} = \overrightarrow{PQ} + \overrightarrow{QR}$.
2. **Add corresponding components:**
   $$\overrightarrow{PR} = \begin{pmatrix} 6 \\ -2 \end{pmatrix} + \begin{pmatrix} -1 \\ 7 \end{pmatrix} = \begin{pmatrix} 6 + (-1) \\ -2 + 7 \end{pmatrix} = \begin{pmatrix} 5 \\ 5 \end{pmatrix}$$

#### Q3.5 Total Surface Area of a Closed Cuboid
**Correct Answer: C. $76\text{ cm}^2$**
1. **Apply $SA = 2(lw + lh + wh)$** with $l = 5\text{ cm}$, $w = 4\text{ cm}$, $h = 2\text{ cm}$:
   $$SA = 2(5 \times 4 + 5 \times 2 + 4 \times 2) = 2(20 + 10 + 8)$$
2. **Evaluate:** $SA = 2(38) = 76\text{ cm}^2$. *(Option B, $38\text{ cm}^2$, forgets to multiply by $2$ for the opposite faces!)*

---

### Solutions — Exercise 4 (Paper 2 Structured)

- **4.1** *(5 marks)*
  - **(a)** From Figure 3:
    - Top and Bottom ($l \times w$): $6\text{ cm} \times 4\text{ cm} \implies 24\text{ cm}^2$ each ($48\text{ cm}^2$ pair).
    - Front and Back ($l \times h$): $6\text{ cm} \times 3\text{ cm} \implies 18\text{ cm}^2$ each ($36\text{ cm}^2$ pair).
    - Left and Right ($w \times h$): $4\text{ cm} \times 3\text{ cm} \implies 12\text{ cm}^2$ each ($24\text{ cm}^2$ pair). *(3 marks — 1 mark per pair)*
  - **(b)** Net sum $= 24 + 24 + 18 + 18 + 12 + 12 = \mathbf{108\text{ cm}^2}$. Formula: $2(6\times 4 + 6\times 3 + 4\times 3) = 2(24 + 18 + 12) = 2(54) = \mathbf{108\text{ cm}^2}$ (exact match). *(2 marks)*

- **4.2** *(5 marks)*
  - **(a)** One right-angled triangle end has area $\frac{1}{2} \times 4 \times 3 = 6\text{ cm}^2$, so the **two** congruent ends together have area $2 \times 6 = \mathbf{12\text{ cm}^2}$ (same as $bh = 4 \times 3$). *(2 marks)*
  - **(b)** Each of the $3$ rectangular side faces shares the prism length $L = 10\text{ cm}$ and lies along one of the $3$ triangle edges ($3\text{ cm}, 4\text{ cm}, 5\text{ cm}$). When laid flat side-by-side, they form one long strip of width $3 + 4 + 5 = 12\text{ cm}$ and length $10\text{ cm}$, giving lateral area $12 \times 10 = 120\text{ cm}^2$. Total Surface Area $= 12 + 120 = \mathbf{132\text{ cm}^2}$. *(3 marks — explanation 1, lateral area $120$ 1, TSA $132\text{ cm}^2$ 1)*

- **4.3** *(5 marks — Figure 1)*
  - **(a)** **(ii) Net B:** Triangular pyramid *(tetrahedron)* *(BECE 1997 Q6)*; **(iii) Net C:** Cone *(BECE 1996 Q39)*; **(iv) Net D:** Triangular prism *(NaCCA `B9.3.2.1.1`)*. *(3 marks — 1 each)*
  - **(b)** For the triangular prism (Net D): $F = 5$, $V = 6$, $E = 9$. Euler check: $F + V - E = 5 + 6 - 9 = 2$. *(2 marks — counts 1, Euler check 1)*

- **4.4** *(5 marks — Figure 5)*
  - **(a)** $2\mathbf{u} = 2\binom{2}{1} = \binom{4}{2}$ ($k = 2$; cross-check $2\times 2 = 1\times 4 = 4$) and $-\mathbf{u} = (-1)\binom{2}{1} = \binom{-2}{-1}$ ($k = -1$; cross-check $2(-1) = 1(-2) = -2$). All share the same scalar-multiple condition so all three are parallel. *(2 marks)*
  - **(b)** $\mathbf{p} \cdot \mathbf{q} = 3(-4) + 4(3) = -12 + 12 = 0$, confirming a $90^\circ$ angle. Using swap-and-negate-one on $\binom{5}{-2}$ gives e.g. **$\begin{pmatrix} 2 \\ 5 \end{pmatrix}$** and **$\begin{pmatrix} -2 \\ -5 \end{pmatrix}$** (or $\binom{4}{10}$ — check $5(2) + (-2)(5) = 0$). *(3 marks — dot product 1, two perpendicular vectors 2)*

- **4.5** *(3 marks)* `[Review]`
  - $\sqrt{72} + \sqrt{50} - \sqrt{98} = 6\sqrt{2} + 5\sqrt{2} - 7\sqrt{2} = \mathbf{4\sqrt{2}}$. *(2 marks)*
  - $\dfrac{10}{\sqrt{5}} \times \dfrac{\sqrt{5}}{\sqrt{5}} = \dfrac{10\sqrt{5}}{5} = \mathbf{2\sqrt{5}}$. *(1 mark)*

---

### Solutions — Exercise 5 (Paper 2 Structured)

- **5.1** *(6 marks — BECE 2004 P2 Q3(b) `Q_3eadb9a5d081`)*
  - **(i)** Closed cuboid total surface area: *(3 marks — formula 1, three areas 1, $15{,}900\text{ cm}^2$ 1)*
    $$SA = 2(lw + lh + wh) = 2(60\times 45 + 60\times 50 + 45\times 50) = 2(2{,}700 + 3{,}000 + 2{,}250) = 2(7{,}950) = \mathbf{15{,}900\text{ cm}^2}$$
  - **(ii)** Volume $= 60 \times 45 \times 50 = 2{,}700 \times 50 = \mathbf{135{,}000\text{ cm}^3}$. *(1 mark)*
  - **(iii)** Height of water $h = \dfrac{\text{Volume}}{\text{Base Area}} = \dfrac{81{,}000}{60 \times 45} = \dfrac{81{,}000}{2{,}700} = \mathbf{30\text{ cm}}$. *(2 marks)*

- **5.2** *(5 marks — Authentic BECE Mock Chop Box)*
  - **(i)** A valid 6-face cross net showing: Bottom & Top each $6\text{ cm} \times 4\text{ cm}$, Front & Back each $6\text{ cm} \times 11\text{ cm}$, and Left & Right flaps each $4\text{ cm} \times 11\text{ cm}$, joined by fold lines. *(2 marks)*
  - **(ii)** $SA = 2(6\times 4 + 6\times 11 + 4\times 11) = 2(24 + 66 + 44) = 2(134) = \mathbf{268\text{ cm}^2}$. *(3 marks — pair areas 2, $268\text{ cm}^2$ 1)*

- **5.3** *(5 marks)*
  - **(a)** Open-top tank ($5$ faces: $1$ base + $4$ walls): *(3 marks — omitting top face 1, substitution 1, $11{,}200\text{ cm}^2$ 1)*
    $$SA_{\text{open}} = lw + 2lh + 2wh = (80\times 30) + 2(80\times 40) + 2(30\times 40) = 2{,}400 + 6{,}400 + 2{,}400 = \mathbf{11{,}200\text{ cm}^2}$$
  - **(b)** For a closed cube, $6s^2 = 294 \implies s^2 = \frac{294}{6} = 49 \implies s = \sqrt{49} = \mathbf{7\text{ cm}}$. *(2 marks)*

- **5.4** *(5 marks)*
  - **(a)** Closed tent triangular prism ($b = 6\text{ m}, h = 4\text{ m}$, sides $5\text{ m}, 6\text{ m}, 5\text{ m}$, $L = 12\text{ m}$):
    - Two triangular ends $= bh = 6 \times 4 = 24\text{ m}^2$.
    - Lateral area $= (5 + 6 + 5) \times 12 = 16 \times 12 = 192\text{ m}^2$.
    - Total Surface Area $= 24 + 192 = \mathbf{216\text{ m}^2}$. *(3 marks)*
  - **(b)** Excluding the rectangular floor ($6 \times 12 = 72\text{ m}^2$): *(2 marks)*
    $$\text{Canvas Area} = 216 - 72 = \mathbf{144\text{ m}^2} \quad \text{(or } 24 + (5 + 5)\times 12 = 24 + 120 = 144\text{ m}^2\text{)}$$

- **5.5** *(3 marks)* `[Review]`
  - **(a)** $0.0005678 \approx \mathbf{5.68 \times 10^{-4}}$ *(to 3 s.f.)*. *(1 mark)*
  - **(b)** $\dfrac{4.8 \times 10^5}{1.2 \times 10^{-2}} = \left(\dfrac{4.8}{1.2}\right) \times 10^{5 - (-2)} = \mathbf{4 \times 10^7}$ *(or $4.0 \times 10^7$)*. *(2 marks)*

---

### Solutions — Exercise 6 (Paper 2 Structured)

- **6.1** *(3 marks — Authentic BECE Mock P2 Q4(a))*
  - Since $\mathbf{a} \perp \mathbf{b}$, set $\mathbf{a} \cdot \mathbf{b} = 0$:
    $$4(3x - 6) + (-1)(3) = 0 \implies 12x - 24 - 3 = 0 \implies 12x = 27$$ *(3 marks — dot product $= 0$ 1, $12x = 27$ 1, $x = \frac{9}{4}$ 1)*
    $$x = \frac{27}{12} = \mathbf{\frac{9}{4}} \quad \text{(or } 2\tfrac{1}{4}\text{ or } 2.25\text{)}$$

- **6.2** *(3 marks — Authentic BestBrain BECE Mock Q51)*
  - Compute $\mathbf{r} \cdot \mathbf{q} = -2$: *(3 marks — expanding dot product 1, $20a = 10$ 1, $a = \frac{1}{2}$ 1)*
    $$(4a)(5) + (3)(-4) = -2 \implies 20a - 12 = -2 \implies 20a = 10 \implies \mathbf{a = \frac{1}{2}} \quad \text{(or } 0.5\text{)}$$

- **6.3** *(5 marks — NaCCA `B9.3.2.2.1` E.g.2(i))*
  - **(a)** Using $x_1 y_2 = x_2 y_1$: *(3 marks — cross-product 1, $x^2 = 4$ 1, both roots $\pm 2$ 1)*
    $$(3x)(x) = 2(6) \implies 3x^2 = 12 \implies x^2 = 4 \implies \mathbf{x = 2 \;\text{ or }\; x = -2}$$
  - **(b)** When $x = 2$: $\binom{6}{2} = 1\binom{6}{2}$ ($k = 1$, same direction). When $x = -2$: $\binom{-6}{2} = (-1)\binom{6}{-2}$ ($k = -1$, **opposite direction**). Therefore **$x = -2$** gives vectors in the opposite direction. *(2 marks)*

- **6.4** *(4 marks)*
  - **(a)** Check parallel cross-product: $2(4) = 8 \ne 10(-5) = -50$ (not parallel). Check dot product: $\mathbf{u} \cdot \mathbf{v} = 2(10) + (-5)(4) = 20 - 20 = 0 \implies$ **$\mathbf{u}$ and $\mathbf{v}$ are perpendicular**. *(2 marks)*
  - **(b)** For $\mathbf{u} \perp \mathbf{w}$: $2(k + 1) + (-5)(2) = 0 \implies 2k + 2 - 10 = 0 \implies 2k = 8 \implies \mathbf{k = 4}$. *(2 marks)*

- **6.5** *(3 marks)* `[Review]`
  - **(a)** Reducing-balance factor $= 1 - 0.15 = 0.85$: *(2 marks)*
    $$\text{Book Value} = 12{,}000 \times (0.85)^2 = 12{,}000 \times 0.7225 = \mathbf{GH₵\,8{,}670.00}$$
  - **(b)** Total Depreciation $= 12{,}000 - 8{,}670 = \mathbf{GH₵\,3{,}330.00}$. *(1 mark)*

---

### Solutions — Exercise 7 (Paper 2 Structured)

- **7.1** *(4 marks — Bank `Q_7bb3bf0076ea`, Aug 2026 Mock Q1(b))*
  1. Compute $3\mathbf{y}$ and $5\mathbf{z}$:
     $$3\mathbf{y} = 3\begin{pmatrix} 0 \\ -3 \end{pmatrix} = \begin{pmatrix} 0 \\ -9 \end{pmatrix}, \qquad 5\mathbf{z} = 5\begin{pmatrix} -2 \\ 7 \end{pmatrix} = \begin{pmatrix} -10 \\ 35 \end{pmatrix}$$
  2. Add inside the brackets:
     $$\mathbf{x} + 3\mathbf{y} + 5\mathbf{z} = \begin{pmatrix} 4 + 0 - 10 \\ 5 - 9 + 35 \end{pmatrix} = \begin{pmatrix} -6 \\ 31 \end{pmatrix}$$
  3. Multiply by $2$: *(4 marks — scalar multiples 1, sum inside brackets 2, final column vector 1)*
    $$2\begin{pmatrix} -6 \\ 31 \end{pmatrix} = \mathbf{\begin{pmatrix} -12 \\ 62 \end{pmatrix}}$$

- **7.2** *(4 marks — Bank `Q_01fac6464021` & `Q_623538ae6349`)*
  - **(a)** $\overrightarrow{AC} = \overrightarrow{AB} + \overrightarrow{BC} = \begin{pmatrix} 1 \\ 2 \end{pmatrix} + \begin{pmatrix} 3 \\ -2 \end{pmatrix} = \mathbf{\begin{pmatrix} 4 \\ 0 \end{pmatrix}}$. *(2 marks)*
  - **(b)** $\overrightarrow{QP} = -\overrightarrow{PQ} = \mathbf{\begin{pmatrix} -2 \\ 3 \end{pmatrix}}$, and $\overrightarrow{PR} = \overrightarrow{PQ} + \overrightarrow{QR} = \begin{pmatrix} 2 - 5 \\ -3 + 7 \end{pmatrix} = \mathbf{\begin{pmatrix} -3 \\ 4 \end{pmatrix}}$. *(2 marks)*

- **7.3** *(4 marks — Bank `Q_8373e57199e2` part (a))*
  - **(i)** $\mathbf{q} = (\mathbf{q} - \mathbf{p}) + \mathbf{p} = \begin{pmatrix} 12 \\ 9 \end{pmatrix} + \begin{pmatrix} 2 \\ 2 \end{pmatrix} = \mathbf{\begin{pmatrix} 14 \\ 11 \end{pmatrix}}$. *(2 marks)*
  - **(ii)** $|\mathbf{q} - \mathbf{p}| = \sqrt{12^2 + 9^2} = \sqrt{144 + 81} = \sqrt{225} = \mathbf{15\text{ units}}$. *(2 marks)*

- **7.4** *(7 marks — NaCCA `B9.3.2.2.2` E.g.2)*
  - **(i)** Column vectors: *(3 marks — 1 each)*
    $$\overrightarrow{PQ} = \begin{pmatrix} 7 - 1 \\ 5 - (-3) \end{pmatrix} = \mathbf{\begin{pmatrix} 6 \\ 8 \end{pmatrix}}, \quad \overrightarrow{QR} = \begin{pmatrix} -3 - 7 \\ 5 - 5 \end{pmatrix} = \mathbf{\begin{pmatrix} -10 \\ 0 \end{pmatrix}}, \quad \overrightarrow{PR} = \begin{pmatrix} -3 - 1 \\ 5 - (-3) \end{pmatrix} = \mathbf{\begin{pmatrix} -4 \\ 8 \end{pmatrix}}$$
  - **(ii)** Calculate side lengths:
    $$|PQ| = \sqrt{6^2 + 8^2} = \sqrt{36 + 64} = 10, \qquad |QR| = \sqrt{(-10)^2 + 0^2} = 10$$
    Since $|PQ| = |QR| = 10\text{ units}$, $\triangle PQR$ has two equal sides and is therefore **isosceles**. *(2 marks)*
  - **(iii)** Gradient of $PQ$ is $m = \frac{8}{6} = \frac{4}{3}$. Using $P(1, -3)$ in $y - y_1 = m(x - x_1)$: *(2 marks)*
    $$y + 3 = \frac{4}{3}(x - 1) \implies 3y + 9 = 4x - 4 \implies \mathbf{3y = 4x - 13} \quad \left(\text{or } y = \frac{4}{3}x - \frac{13}{3}\right)$$

- **7.5** *(3 marks)* `[Review]`
  - **(a)** Since $065^\circ < 180^\circ$, add $180^\circ$: Back bearing of $A$ from $B = 065^\circ + 180^\circ = \mathbf{245^\circ}$. *(1 mark)*
  - **(b)** At point $B$, both bearings are measured clockwise from North: North-to-$BC$ is $155^\circ$ clockwise, and North-to-$BA$ is $245^\circ$ clockwise. Therefore $\angle ABC = 245^\circ - 155^\circ = \mathbf{90^\circ}$ (a right-angle turn). *(2 marks)*

---

### Solutions — Exercise 8 (Paper 2 Structured)

- **8.1** *(6 marks — Authentic Metro Mock March 2026 / NaCCA `B9.3.2.2.2` E.g.4; see Figure 6(b))*
  - **(i)** Write the opposite side vectors:
    $$\overrightarrow{PQ} = \begin{pmatrix} 5 - x \\ 7 - y \end{pmatrix}, \qquad \overrightarrow{SR} = \begin{pmatrix} 2 - 1 \\ 4 - 3 \end{pmatrix} = \mathbf{\begin{pmatrix} 1 \\ 1 \end{pmatrix}}$$
    Since $PQRS$ is a parallelogram, $\overrightarrow{PQ} = \overrightarrow{SR}$: *(4 marks — $\overrightarrow{PQ}$ 1, $\overrightarrow{SR} = \binom{1}{1}$ 1, $x = 4$ 1, $y = 6$ 1)*
    $$5 - x = 1 \implies \mathbf{x = 4}, \qquad 7 - y = 1 \implies \mathbf{y = 6}$$
  - **(ii)** $\overrightarrow{RQ} = \begin{pmatrix} 5 - 2 \\ 7 - 4 \end{pmatrix} = \begin{pmatrix} 3 \\ 3 \end{pmatrix}$, so: *(2 marks)*
    $$|\overrightarrow{RQ}| = \sqrt{3^2 + 3^2} = \sqrt{18} = \sqrt{9 \times 2} = \mathbf{3\sqrt{2}\text{ units}}$$
    *(Sharp-eyes geometry note: Although NaCCA/Mock treats $PQRS$ algebraically as a parallelogram via $\overrightarrow{PQ} = \overrightarrow{SR}$, notice that all four points $(4,6), (5,7), (2,4), (1,3)$ satisfy $y = x + 2$ and lie on one straight line — a degenerate case! Exercise 8.2 below gives a true non-collinear parallelogram.)*

- **8.2** *(6 marks — Authentic BestBrain BECE Mock Q41–42)*
  - **(i)** In parallelogram $ABCD$, $\overrightarrow{AB} = \overrightarrow{DC}$:
    $$\overrightarrow{AB} = \begin{pmatrix} 3 - 1 \\ -1 - 2 \end{pmatrix} = \begin{pmatrix} 2 \\ -3 \end{pmatrix}, \qquad \overrightarrow{DC} = \begin{pmatrix} -1 - x_D \\ -1 - y_D \end{pmatrix}$$
    Equating components: $-1 - x_D = 2 \implies x_D = -3$ and $-1 - y_D = -3 \implies y_D = 2$. Thus **$D = \mathbf{(-3, 2)}$**. *(3 marks)*
  - **(ii)** $\overrightarrow{AC} = \begin{pmatrix} -1 - 1 \\ -1 - 2 \end{pmatrix} = \mathbf{\begin{pmatrix} -2 \\ -3 \end{pmatrix}}$. Also $\overrightarrow{AD} = \begin{pmatrix} -3 - 1 \\ 2 - 2 \end{pmatrix} = \begin{pmatrix} -4 \\ 0 \end{pmatrix}$, so: *(3 marks — $\overrightarrow{AC}$ 1, $\overrightarrow{AD}$ 1, Parallelogram Law check 1)*
    $$\overrightarrow{AB} + \overrightarrow{AD} = \begin{pmatrix} 2 \\ -3 \end{pmatrix} + \begin{pmatrix} -4 \\ 0 \end{pmatrix} = \begin{pmatrix} -2 \\ -3 \end{pmatrix} = \overrightarrow{AC}$$

- **8.3** *(6 marks)*
  - **(a)** Dot product $\mathbf{u} \cdot \mathbf{v} = 9(-16) + 12(12) = -144 + 144 = 0 \implies$ **perpendicular**. Magnitudes: $|\mathbf{u}| = \sqrt{9^2 + 12^2} = \sqrt{225} = \mathbf{15\text{ cm}}$ and $|\mathbf{v}| = \sqrt{(-16)^2 + 12^2} = \sqrt{400} = \mathbf{20\text{ cm}}$. *(2 marks)*
  - **(b)** Third edge vector $\mathbf{u} - \mathbf{v} = \begin{pmatrix} 9 - (-16) \\ 12 - 12 \end{pmatrix} = \begin{pmatrix} 25 \\ 0 \end{pmatrix}$, so hypotenuse length $= \mathbf{25\text{ cm}}$ *(check: $\sqrt{15^2 + 20^2} = 25\text{ cm}$)*.
    Total surface area of the prism ($b = 15, h = 20, L = 10$): *(4 marks — third side $25\text{ cm}$ 1, ends $300$ 1, lateral $600$ 1, TSA $900\text{ cm}^2$ 1)*
    $$SA = bh + (a + b + c)L = (15 \times 20) + (15 + 20 + 25) \times 10 = 300 + 600 = \mathbf{900\text{ cm}^2}$$

- **8.4** *(4 marks)* `[Review]`
  - **(a)** Expand or divide by $2$ first: $\dfrac{S}{2} = lw + h(l + w) \implies h(l + w) = \dfrac{S}{2} - lw \implies \mathbf{h = \dfrac{S - 2lw}{2(l + w)}}$. *(2 marks)*
  - **(b)** Substitute $S = 148, l = 6, w = 4$: *(2 marks)*
    $$h = \frac{148 - 2(6)(4)}{2(6 + 4)} = \frac{148 - 48}{20} = \frac{100}{20} = \mathbf{5\text{ cm}}$$

- **8.5** *(3 marks)* `[Review]`
  - $\overrightarrow{AB} = \begin{pmatrix} 3 \\ 3 \end{pmatrix} \implies |\overrightarrow{AB}| = \sqrt{3^2 + 3^2} = \sqrt{18} = \mathbf{3\sqrt{2}\text{ units}}$.
  - $\overrightarrow{BC} = \begin{pmatrix} 3 \\ -3 \end{pmatrix} \implies |\overrightarrow{BC}| = \sqrt{3^2 + (-3)^2} = \sqrt{18} = \mathbf{3\sqrt{2}\text{ units}}$.
  - Sum: $|\overrightarrow{AB}| + |\overrightarrow{BC}| = 3\sqrt{2} + 3\sqrt{2} = \mathbf{6\sqrt{2}\text{ units}}$. *(3 marks — $|\overrightarrow{AB}|$ 1, $|\overrightarrow{BC}|$ 1, sum $6\sqrt{2}$ 1)*

---

## 9. Lesson Summary & Quick Checklist

| Skill | Formula / Rule | Watch Out For |
| :--- | :--- | :--- |
| **Euler's Check** | $F + V - E = 2$ | Triangular prism has $5$ faces, $6$ vertices, $9$ edges; cuboid has $6, 8, 12$. |
| **Cuboid TSA** | $SA = 2(lw + lh + wh)$ | Drop one $lw$ if the box or tank is **open-top**! |
| **Triangular Prism TSA** | $SA = bh + (a + b + c)L$ | Two triangles make **$bh$** (no $\frac{1}{2}$ left!); use perpendicular height $h$, not slant edges! |
| **Parallel Vectors** | $\mathbf{a} = k\mathbf{b}$ or $x_1 y_2 = x_2 y_1$ | Negative $k$ (or negative root $-\sqrt{\dots}$) is **still parallel**! |
| **Perpendicular Vectors** | $x_1 x_2 + y_1 y_2 = 0$ | Swap components and negate **only one**; never confuse with parallel! |
| **Triangle & Parallelogram Laws** | $\overrightarrow{AB} + \overrightarrow{BC} = \overrightarrow{AC}$; $\overrightarrow{PQ} = \overrightarrow{SR}$ | Match the **same direction** on opposite sides of $PQRS$! |
