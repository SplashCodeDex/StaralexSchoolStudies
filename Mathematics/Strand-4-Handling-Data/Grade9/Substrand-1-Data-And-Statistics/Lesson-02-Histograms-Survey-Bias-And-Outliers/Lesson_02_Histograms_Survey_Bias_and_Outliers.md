# Strand 4: Handling Data
## Sub-strand 1: Data and Statistics
### Lesson 2: Survey Bias & Ethics, Continuous Grouped Histograms, Modal Estimation and Outlier Effects

---

## 1. Curriculum Standard, Scope, and Question Bank Coverage

- **Strand:** 4 — Handling Data
- **Sub-strand:** 1 — Data and Statistics
- **Content Standards:**
  - `B9.4.1.1` — Select, justify, and use appropriate methods of collecting data (grouped/ungrouped), construct and interpret frequency tables and histograms, and use them to determine the mode and solve real-life problems.
  - `B9.4.1.2` — Select, justify, and use appropriate methods of collecting data (quantitative and qualitative), organise and analyse the data to interpret results using descriptive statistics (measures of central tendency and range).
- **Indicators Covered:**
  - **B9.4.1.2.1** — Select a method for collecting data (quantitative and qualitative), taking into consideration how bias (use of language, ethics, cost, time and timing, privacy or cultural sensitivity) may influence data.
  - **B9.4.1.1.3** — Use a histogram to determine the mode of given continuous grouped data to solve and/or pose real-life cases.
  - **B9.4.1.2.3** — Demonstrate the effect on the mean, median, mode, and range when extreme data (an outlier) is included in or removed from a data set.
- **How this builds on Lesson 1:** Lesson 1 (`Lesson_01_Data_Statistics_and_Representations`) introduced raw frequency tables, stem-and-leaf plots, pie charts, and basic ungrouped mean, median, mode, and range. This lesson completes Grade 9 Sub-strand 1 by moving from **ungrouped counts** to **ethical data collection**, **continuous grouped histograms with graphical modal estimation**, and **the mathematics of outliers and skewed distributions**.
- **Honest BECE Question Bank Coverage (`catalog.db` audit):**
  - Across Sub-strand `Data` (`B7–B9.4.1`), `227` items are tagged (`B9.4.1.1.3` has `25` entries, `B9.4.1.2.1` has `34`, and `B9.4.1.2.3` has `72`), of which `121` across the sub-strand are Marking Scheme fragments or cross-topic false matches.
  - Auditing every non-marking-scheme item across the entire `3,410`-question Mathematics bank reveals **`0` authentic histogram / modal-estimation items**, **`0` explicit survey-bias / ethics items** (alongside `1` clean unsolved data-collection method question `Q_918a06694c75`), and **`0` explicit extreme-value replacement drills**, whereas **`B9.4.1.2.3` holds a rich set of clean, unsolved BECE/mock questions** on changing means when observations join or leave (`Q_ce0e621499c7`, `Q_f4442ebb7570`), range stretched by high values (`Q_c73e4ef498a9`), and central tendency comparisons on skewed test/attendance scores (`Q_d9e14b3e3500` from 2024 BECE, `Q_6bb7a39b05e5`, `Q_b1eba80c1ce8`, `Q_f1192b6dfda4`, `Q_aa609c9d52d8`, `Q_a8ff9e6627db`, `Q_92fbaebcc0eb`, `Q_f45081cd55df`, `Q_8d36db858a03`).
  - Accordingly, this lesson integrates **13 authentic unsolved Strand 4 BECE/mock items** directly into the Exercise Battery (plus **7 more** in the Worked Examples and **3 authentic `[Review]` spiral items**), while supplying rigorous NaCCA-aligned items (including official clinic waiting-time, Ama Mereku survey, and bulb-lifespan exemplars) to complete the full **`8 × 5 = 40` exercise quota**.
- **Exercise Quota:** **8 exercise sections × 5 questions = 40 questions** (`15` Paper 1 Objective MCQs + `25` Paper 2 Structured questions with mark allocations), including **`15%` spiral review (`6/40` questions tagged `[Review]`)** from earlier Grade 9 lessons (Indices, Factorisation, Simultaneous Linear Equations, Circle & Sector Area, SSNIT Act 766, and Linear Gradient), plus full worked marking-scheme solutions.

---

## 2. Preamble — Why Honest Questions, Smooth Bars, and Outliers Matter

Imagine three everyday situations at your school:

1. **A rigged survey:** Suppose a tuck-shop prefect asks only her five closest friends, *"Don't you agree our meat pies are the nicest food on campus?"* Clearly, that result cannot tell the headteacher what all $450$ students actually enjoy! Even numbers from a survey are useless if the **question wording**, **sample**, **timing**, or **ethics** are unfair.
2. **Smooth measurements vs separate categories:** Counting whether pupils travel by **Bus**, **Walk**, **Car**, or **Bicycle** puts people into **separate word buckets** — nobody takes "half a bus and half a bicycle". So a bar chart leaves **gaps** between bars. By contrast, measuring **clinic waiting times** ($0$ to $50$ minutes) or **parcel masses** flows smoothly without gaps — $10.4\text{ min}$ sits right next to $10.6\text{ min}$! To display continuous measurements honestly, we join the bars tightly together in a **histogram**.
3. **One giant number ruining the average:** Suppose six market stall assistants earn $\text{GH₵}\,2{,}000$ a month, while the shop owner earns $\text{GH₵}\,9{,}000$. The **mean** jumps to $\text{GH₵}\,3{,}000$, making it sound as if everyone earns $\text{GH₵}\,3{,}000$ — even though *six out of seven people* earn far less! Knowing how an **outlier** pulls the **mean** and stretches the **range** — while leaving the **median** and **mode** steady — protects you from being fooled by misleading statistics.

### Words to Know First (Plain-English Statistics Glossary)

| Term | Plain-English Meaning | Example |
| :--- | :--- | :--- |
| **Qualitative data** | Non-numerical information made of words, labels, or categories (also called **categorical data**). | Favourite dish, transport mode, blood group, eye colour. |
| **Quantitative data** | Numerical information obtained by counting or measuring. | Number of books (**discrete**); waiting time in minutes (**continuous**). |
| **Discrete data** | Numerical counts that take only separated whole steps (no in-between fractions). | $0, 1, 2, 3$ siblings; number of goals scored. |
| **Continuous data** | Numerical measurements that can take **any value** along a smooth scale, including decimals. | Height $162.4\text{ cm}$; time $26.5\text{ min}$; mass $54.8\text{ kg}$. |
| **Survey bias** | Any unfair design flaw that pushes survey answers away from the true picture of the population. | Asking only the football team about all school sport injuries. |
| **Convenience sample** | Surveying only the people who are easiest or closest to reach instead of a fair cross-section. | Asking only students sitting at the front gate at 6:45 a.m. |
| **Ethics & Privacy** | Rules requiring honesty about why data is collected and keeping personal answers confidential. | Telling pupils a form is for remedial help, then printing it in a magazine breaks ethics. |
| **Class limits** | The printed start and end numbers of a grouped table interval (often with a $1$-unit gap between classes). | $1\text{–}10$, $11\text{–}20$, $21\text{–}30$ (gap between $10$ and $11$). |
| **Class boundaries** | The exact touching edge values (found by subtracting $0.5$ from lower limits and adding $0.5$ to upper limits) used on a histogram axis. | $0.5\text{–}10.5$, $10.5\text{–}20.5$, $20.5\text{–}30.5$ (zero gap!). |
| **Class width & Midpoint** | **Width** = upper boundary minus lower boundary; **Midpoint** = average of the two boundaries. | For $20.5\text{–}30.5$: width $= 10$; midpoint $= \frac{20.5 + 30.5}{2} = 25.5$. |
| **Histogram** | A statistical graph of **touching rectangular bars** representing **continuous grouped data** along class boundaries. | Clinic waiting times from $0.5$ to $50.5$ minutes. |
| **Modal class** | The class interval with the **highest frequency** (the tallest bar when class widths are equal). | Interval $20.5\text{–}30.5$ with frequency $22$. |
| **Outlier (Extreme value)** | A data point that lies unusually far above or below the main cluster of values. | One $300\text{ h}$ bulb among $190\text{–}210\text{ h}$ bulbs, or a $70\text{ h}$ bulb. |

---

## 3. Data Types, Collection Methods, Survey Bias & Ethics (`B9.4.1.2.1`)

### 3.1 Choosing the Right Data Collection Method

Before collecting information, a statistician asks two questions: *"What type of data do I need?"* and *"Which collection tool gathers it fairly?"*

- **Quantitative vs Qualitative:**
  - **Qualitative (Categorical):** Words or labels — e.g. favourite teacher, preferred dish, marital status, method of cooking. You summarise it with **counts, percentages, mode, bar charts, or pie charts** (you cannot calculate a "mean favourite colour"!).
  - **Quantitative (Numerical):** Numbers — split into **discrete** (counts like number of chairs, goals, pupils) and **continuous** (measurements like height, mass, waiting time, temperature). Continuous data uses **grouped frequency tables, histograms, means, and medians**.
- **Five Common Data-Collection Tools:**
  1. **Questionnaire:** Written/digital questions answered by many respondents — ideal for **opinions, preferences, and large school surveys** (e.g. finding which teacher learners like best).
  2. **Interview:** Face-to-face or phone questioning — gives deep follow-up answers, though expensive and time-consuming for large groups.
  3. **Observation:** Watching and recording without interfering — ideal for counting traffic passing a junction or tallying how long patients wait in a clinic queue.
  4. **Experiment / Measurement:** Actively testing or measuring under controlled conditions — e.g. testing how many hours light bulbs last before burning out.
  5. **Existing Database / Records:** Using already recorded attendance registers, hospital logs, or national census figures.

### 3.2 Six Sources of Survey Bias & Ethical Failures (NaCCA Framework)

![Figure 1: Biased convenience sampling vs unbiased stratified sampling and six survey quality checkpoints](diagrams/g9_l29_survey_bias_sampling_tree.png)

Look at **Figure 1**. In Ghana's NaCCA B9 curriculum, six real-world factors can quietly corrupt a survey or violate participants' rights:

| Factor | Real Classroom Trap (From NaCCA `B9.4.1.2.1`) | Why It Corrupts Data / Breaks Trust | How to Fix It Properly |
| :--- | :--- | :--- | :--- |
| **1. Use of Language (Leading Questions)** | *"Overall, don't you think the teaching of mathematics is very good?"* | Negative/leading phrasing pressures people into saying "Yes" instead of giving honest feedback. | Use **neutral phrasing** with balanced choices: *"Overall, how would you rate the teaching of mathematics? Very poor / Poor / Fair / Good / Very Good."* |
| **2. Sampling & Time / Timing** | **Ama Mereku (B9)** surveys **only the school's football team** about sport-related injuries because she is short on time. | Football is a contact sport, so injury rates look artificially high and exaggerate injuries across the whole school. Also, surveying market traders only at 6:00 a.m. misses midday crowds. | Invest time to take a **stratified or representative sample** across both contact and non-contact sports (football, athletics, tennis, volleyball) and across varied times. |
| **3. Cost** | Attempting personal house-to-house interviews across an entire district of $10{,}000$ households. | Runs out of money halfway, leaving poorer or rural neighbourhoods uncounted (**non-response bias**). | Use an affordable **random or stratified sample** with short printed or digital questionnaires instead of an expensive full census. |
| **4. Privacy & Sensitivity** | A PE form asks non-anonymously: *"What is your current body weight?"* and *"What is your worst subject?"* | Learners feel embarrassed or judged, so they **skip the question or write fake numbers**. | Make surveys **anonymous** (no names), group sensitive numbers into ranges (e.g. $40\text{–}49\text{ kg}$), or take private measurements professionally. |
| **5. Ethics & Informed Consent** | Telling classmates a survey is for **planning remedial classes**, then using their answers to write a **school magazine article**. | **Dishonest misuse of data** destroys trust; learners will refuse to answer future surveys truthfully. | State the **exact true purpose** beforehand, obtain **consent**, and never repurpose private answers without permission. |
| **6. Cultural & Religious Sensitivity** | *"Tick your favourite method of cooking pork: Grilling / Frying / Boiling."* | Excludes Muslims, Seventh-day Adventists, and vegetarians who do not eat pork; forces false clicks or blank forms. | Add a filter or optional clause: *"If you eat pork, tick your favourite method of cooking it (Optional)"* or include *"I do not eat pork / Not applicable."* |

---

## 4. Continuous Grouped Data, Histograms & Graphical Mode Estimation (`B9.4.1.1.3`)

### 4.1 Bar Charts vs Histograms — Why Gaps Disappear

![Figure 2: Side-by-side comparison of a categorical bar chart with gaps and a continuous histogram with touching bars along class boundaries](diagrams/g9_l29_bar_chart_vs_histogram.png)

Look at **Figure 2**. Students often confuse bar charts and histograms because both use vertical rectangles. Keep these four rules crystal clear:

| Feature | Bar Chart | Histogram |
| :--- | :--- | :--- |
| **Data type** | **Qualitative (categorical)** or ungrouped **discrete** counts (`Bus`, `Walk`, `Car`, `Bike`). | **Continuous grouped** numerical data (`Mass`, `Height`, `Waiting time`). |
| **Horizontal axis** | Separate category labels centred under each bar. | Continuous **numerical scale** marked at **class boundaries** (`30.5, 40.5, 50.5, ...`). |
| **Gaps between bars?** | **Yes — equal gaps** between bars show categories are separate. | **No gaps — bars touch edge-to-edge** because one class ends exactly where the next begins. |
| **What represents frequency?** | Height of each bar (all bars have arbitrary equal width). | **Area** of each bar (when all class widths are equal, **height = frequency** directly). |

### 4.2 Closing the Gap: Class Limits vs Class Boundaries vs Inequalities

Suppose a clinic records patient waiting times to the nearest minute, grouped into integer **class limits**: $1\text{–}10$, $11\text{–}20$, $21\text{–}30$, $31\text{–}40$, $41\text{–}50$. Notice there is a **$1$-unit gap** between $10$ and $11$, between $20$ and $21$, and so on. Where would a true time of $10.4\text{ min}$ or $10.7\text{ min}$ sit?

To close the gap cleanly, split the $1$-unit gap right down the middle ($1 \div 2 = \mathbf{0.5}$):
- **Lower class boundary** $= \text{Lower class limit} - 0.5$
- **Upper class boundary** $= \text{Upper class limit} + 0.5$

Thus, integer limits $1\text{–}10$, $11\text{–}20$, $21\text{–}30$, $31\text{–}40$, $41\text{–}50$ become **touching continuous class boundaries**:
$$0.5\text{–}10.5, \quad 10.5\text{–}20.5, \quad 20.5\text{–}30.5, \quad 30.5\text{–}40.5, \quad 40.5\text{–}50.5$$

Notice two vital properties:
1. Every class now has the **exact same class width** $w = 10.5 - 0.5 = 20.5 - 10.5 = \mathbf{10}$. *(Note: in NaCCA `B9.4.1.1.3` E.g. 1, if $0$-minute immediate arrivals are included in the first bin, the printed syllabus writes `0–10.5; 10.5–20.5; 20.5–30.5`, whereas standard rounded integer classes $1\text{–}10, 11\text{–}20$ start at $0.5\text{–}10.5$ so every bin maintains uniform width $10$.)*
2. **Inequality Notation Alternative (`B9.4.1.1.3` E.g. 1(ii)):** You can also group unrounded continuous data directly using half-open inequalities:
   $$0 < x \le 10, \quad 10 < x \le 20, \quad 20 < x \le 30, \quad 30 < x \le 40, \quad 40 < x \le 50$$
   Here there are **no gaps at all**! Where does $x = 20$ belong? Look closely at the signs: $10 < x \le 20$ includes $20$ (`<=`), while $20 < x \le 30$ strictly excludes $20$ (`>`). So **$x = 20$ goes into $10 < x \le 20$**, and $x = 20.1$ goes into $20 < x \le 30$!

### 4.3 Estimating the Mode Graphically from a Histogram

Because grouped data hides the exact individual observations inside each bar, we cannot read off one single raw number as the mode. Instead, we:
1. Identify the **modal class** — the class interval with the **highest frequency** $f_m$ (the tallest bar when class widths are equal).
2. Use the two **neighbouring bars** (frequencies $f_1$ on the left and $f_2$ on the right) to locate the exact peak inside that modal bar! Why? If the right neighbour ($f_2$) is taller than the left neighbour ($f_1$), the true peak leans slightly toward the **right** side of the modal class!

![Figure 3: Clinic waiting times histogram for 60 patients showing diagonal intersection construction and exact modal estimation of 26.5 minutes](diagrams/g9_l29_histogram_modal_construction.png)

Look at **Figure 3** (clinic waiting times of $60$ patients across $0.5\text{–}50.5$ minutes). The modal class is **$20.5\text{–}30.5$** ($f_m = 22$), sitting between left neighbour **$10.5\text{–}20.5$** ($f_1 = 10$) and right neighbour **$30.5\text{–}40.5$** ($f_2 = 14$).

**Step-by-Step Graphical Construction (BECE Paper 2 Method):**
1. **Locate the tallest bar** (the modal bar from $L = 20.5$ to $U = 30.5$, height $f_m = 22$).
2. **Draw Diagonal 1** from the **top-left corner of the modal bar** $(20.5, 22)$ down to the **top-left corner of the right-adjacent bar** $(30.5, 14)$.
3. **Draw Diagonal 2** from the **top-right corner of the modal bar** $(30.5, 22)$ down to the **top-right corner of the left-adjacent bar** $(20.5, 10)$.
4. **Drop a perpendicular vertical dashed line** straight down from the crossing point of the two diagonals to the horizontal axis.
5. **Read the value on the horizontal axis:** Here the dashed line hits **$26.5\text{ minutes}$**!

**Algebraic Confirmation (Why Both Methods Always Agree!):**
Let $\Delta_1 = f_m - f_1$ (the height drop on the left) and $\Delta_2 = f_m - f_2$ (the height drop on the right). By similar triangles formed by the two crossing diagonals inside the modal rectangle of lower boundary $L$ and class width $w$:

$$\text{Estimated Mode} = L + \left(\frac{\Delta_1}{\Delta_1 + \Delta_2}\right) \times w = L + \left(\frac{f_m - f_1}{(f_m - f_1) + (f_m - f_2)}\right) \times w$$

Check **Figure 3** with this formula:
- $L = 20.5$, $w = 30.5 - 20.5 = 10$, $f_m = 22$, $f_1 = 10$, $f_2 = 14$.
- $\Delta_1 = 22 - 10 = 12$ and $\Delta_2 = 22 - 14 = 8$.
- Therefore:
  $$\text{Estimated Mode} = 20.5 + \left(\frac{12}{12 + 8}\right) \times 10 = 20.5 + \frac{12}{20} \times 10 = 20.5 + 6 = \mathbf{26.5\text{ minutes}}$$
Notice why the mode ($26.5$) sits slightly **right of centre** ($25.5$): because the right bar ($f_2 = 14$) is taller than the left bar ($f_1 = 10$)!

---

## 5. Effect of Extreme Values (Outliers) on Mean, Median, Mode & Range (`B9.4.1.2.3`)

![Figure 4: Three-track dot plot comparing balanced bulb lifespans against adding a high outlier (300 h) and a low outlier (70 h)](diagrams/g9_l29_outlier_mean_median_shift.png)

Look closely at **Figure 4** (adapted from NaCCA `B9.4.1.2.3` E.g. 1 on bulb lifespans). Suppose five LED bulbs last **$190, 200, 200, 200, 210$ hours**. Now test what happens when we replace one normal bulb with an **extreme value (outlier)**:

| Measure | Case A: Balanced (`190, 200, 200, 200, 210`) | Case B: High Outlier `300 h` (`190, 200, 200, 200, 300`) | Case C: Low Outlier `70 h` (`70, 200, 200, 200, 210`) | Sensitivity to Outliers |
| :--- | :---: | :---: | :---: | :--- |
| **Mean** | $\frac{1{,}000}{5} = \mathbf{200\text{ h}}$ | $\frac{1{,}090}{5} = \mathbf{218\text{ h}}$ **($+18\text{ h}$)** | $\frac{880}{5} = \mathbf{176\text{ h}}$ **($-24\text{ h}$)** | **Highly sensitive** — pulled sharply toward the outlier! |
| **Median** | $3\text{rd value} = \mathbf{200\text{ h}}$ | $3\text{rd value} = \mathbf{200\text{ h}}$ *(unchanged)* | $3\text{rd value} = \mathbf{200\text{ h}}$ *(unchanged)* | **Resistant (robust)** — depends only on middle position! |
| **Mode** | $\mathbf{200\text{ h}}$ | $\mathbf{200\text{ h}}$ *(unchanged)* | $\mathbf{200\text{ h}}$ *(unchanged)* | **Resistant** — unless an outlier is repeated many times! |
| **Range** | $210 - 190 = \mathbf{20\text{ h}}$ | $300 - 190 = \mathbf{110\text{ h}}$ **($+90\text{ h}$)** | $210 - 70 = \mathbf{140\text{ h}}$ **($+120\text{ h}$)** | **Extremely sensitive** — explodes immediately! |

### Which Measure Should You Choose? (Symmetric vs Skewed Data)

1. **Use the Mean** when data is **fairly symmetric with no extreme outliers** (e.g. balanced heights of JHS 3 students or Case A bulbs) — it uses every single observation in the dataset.
2. **Use the Median** when data is **skewed or contains extreme outliers** (e.g. Case B/C bulbs, household incomes, house prices, or sickbay outbreaks). Adding one millionaire into a room of teachers skyrockets the **mean** income, whereas the **median** stays loyal to the typical worker!
3. **Use the Mode** when working with **qualitative (categorical) data** (e.g. most popular shoe size, best-liked teacher, modal transport mode) or when you want the single most common value.

> **Quick Check for Adding or Removing One Value:**  
> Whenever an item of value $v$ is **added** to or **removed** from $n$ numbers with known mean $\bar{x}$, always go back to the **Total Sum** ($\text{Sum} = n \times \bar{x}$)!
> - **Adding one item $v$:** $\text{New Mean} = \dfrac{n\bar{x} + v}{n + 1}$.
> - **Removing one item $v$:** $\text{New Mean} = \dfrac{n\bar{x} - v}{n - 1}$.

---

## 6. Sixteen Fully Worked Examples

### Example 1 — Identifying Qualitative vs Quantitative Data
Classify each survey variable as **qualitative**, **discrete quantitative**, or **continuous quantitative**: (a) region of origin; (b) daily rainfall in millimetres; (c) number of absences per term.

**Solution:**
- **(a) Region of origin** $\rightarrow$ **Qualitative (categorical)** because responses are place names, not measurements.
- **(b) Daily rainfall (mm)** $\rightarrow$ **Continuous quantitative** because rainfall is measured on a continuous scale (e.g. $12.4\text{ mm}$).
- **(c) Number of absences** $\rightarrow$ **Discrete quantitative** because absences are counted in whole numbers ($0, 1, 2, \dots$).

---

### Example 2 — Fixing Leading-Question Bias (NaCCA `B9.4.1.2.1` E.g. 1)
A school questionnaire asks: *"Overall, don't you think the teaching of mathematics is very good?"* Why is this biased, and how should it be rewritten?

**Solution:**
- **Flaw:** The phrase *"don't you think ... is very good?"* is **leading language** — it reveals the designer's positive bias and nudges learners to agree.
- **Improved unbiased question:** *"Overall, how would you rate the teaching of mathematics?"* followed by a balanced five-point scale: **Very poor / Poor / Fair / Good / Very good**.

---

### Example 3 — Fixing Sampling Bias & Cultural Insensitivity (NaCCA `B9.4.1.2.1` E.g. 2 & 5)
Identify the bias and rewrite each survey plan fairly:
(a) Kwame wants to report on how much sleep B9 students get, so he interviews only the 6 students who arrive late at 8:00 a.m.
(b) A canteen survey asks: *"Tick your favourite way to eat beef stew: with banku, rice, or yam."*

**Solution:**
- **(a) Sampling & timing bias:** Latecomers are unrepresentative of all B9 students. **Fix:** Select a **random or stratified sample** across all B9 classrooms (punctual and late students alike).
- **(b) Cultural/dietary sensitivity:** Vegetarians and learners who avoid beef cannot answer honestly. **Fix:** Add an optional filter or opt-out choice: *"If you eat beef stew, which accompaniment do you prefer? (a) Banku (b) Rice (c) Yam (d) Not applicable / I do not eat beef."*

---

### Example 4 — Choosing a Data Collection Method (Authentic Bank `Q_918a06694c75`)
Madam Joyce wants to know which of the teachers in her school is liked best by most of the learners. Which method is most suitable: A. database, B. questionnaire, C. experiment, or D. observation?

**Solution:**
- Learners' personal preferences cannot be measured in a science experiment or merely observed from outside. Gathering anonymous preferences efficiently across the whole school requires a **questionnaire** $\rightarrow$ **B**.

---

### Example 5 — Converting Integer Class Limits to Continuous Class Boundaries
Convert the grouped test marks $11\text{–}20$, $21\text{–}30$, $31\text{–}40$, $41\text{–}50$ into continuous class boundaries, and state the **class width** and **midpoint** of the third class.

**Solution:**
- Subtract $0.5$ from each lower limit and add $0.5$ to each upper limit:
  $$10.5\text{–}20.5, \quad 20.5\text{–}30.5, \quad 30.5\text{–}40.5, \quad 40.5\text{–}50.5$$
- For the third class ($30.5\text{–}40.5$):
  - **Class width** $= 40.5 - 30.5 = \mathbf{10}$.
  - **Class midpoint** $= \dfrac{30.5 + 40.5}{2} = \dfrac{71}{2} = \mathbf{35.5}$.

---

### Example 6 — Inequality Intervals & Exact Boundary Placement (`B9.4.1.1.3` E.g. 1(ii))
A clinic groups patient waiting times $x$ (minutes) into $0 < x \le 10$, $10 < x \le 20$, $20 < x \le 30$, $30 < x \le 40$. Into which intervals do the times $10.0\text{ min}$, $10.5\text{ min}$, and $30.0\text{ min}$ fall?

**Solution:**
- $x = 10.0$: satisfies $0 < x \le 10$ (because $\le 10$ includes $10$) $\rightarrow$ **$0 < x \le 10$**.
- $x = 10.5$: greater than $10$ and $\le 20$ $\rightarrow$ **$10 < x \le 20$**.
- $x = 30.0$: satisfies $20 < x \le 30$ $\rightarrow$ **$20 < x \le 30$**.

---

### Example 7 — Estimating Mode from a Histogram (Algebraic + Graphical Check)
A histogram of tree heights (m) with equal class width $4\text{ m}$ shows: $4.5\text{–}8.5$ ($f=5$), $8.5\text{–}12.5$ ($f=14$), $12.5\text{–}16.5$ ($f=9$). State the modal class and estimate the mode.

**Solution:**
1. **Modal class:** $8.5\text{–}12.5\text{ m}$ (highest frequency $f_m = 14$).
2. **Excess drops:** $\Delta_1 = 14 - 5 = 9$ (left), $\Delta_2 = 14 - 9 = 5$ (right).
3. **Apply modal formula** ($L = 8.5, w = 4$):
   $$\text{Mode} \approx 8.5 + \left(\frac{9}{9 + 5}\right) \times 4 = 8.5 + \frac{36}{14} = 8.5 + 2.57 = \mathbf{11.07\text{ m}}\;\text{(2 d.p.)}$$
   *(Check intuition: since $f_2 = 9 > f_1 = 5$, the peak shifts right of the midpoint $10.5$ to $11.07\text{ m}$!)*

---

### Example 8 — Reading Mode & Median from Ungrouped Scores (Authentic BECE 2002 `Q_6f1dcd73cb99` & `Q_8b662c9f43cc`)
The marks obtained by $9$ students in a test are: $3, 3, 4, 5, 6, 7, 7, 7, 8$. Find (a) the median and (b) the mode.

**Solution:**
- The data is already in ascending order ($n = 9$).
- **(a) Median:** Position $\frac{9 + 1}{2} = 5\text{th}$ term $\rightarrow$ **$\mathbf{6}$**.
- **(b) Mode:** $7$ appears $3$ times (more than any other mark) $\rightarrow$ **$\mathbf{7}$**.

---

### Example 9 — Mean and Mode of Raw Marks (Authentic BECE 2003 `Q_b674c7aa3504` & `Q_ff9d33b3c735`)
Ten pupils scored: $2, 3, 5, 2, 3, 4, 2, 3, 5, 3$. Find (a) the mode and (b) the mean.

**Solution:**
- **(a) Mode:** Count frequencies — $2$ ($\times 3$), $3$ ($\times 4$), $4$ ($\times 1$), $5$ ($\times 2$). Most frequent is **$\mathbf{3}$**.
- **(b) Mean:** Sum $= 2 + 3 + 5 + 2 + 3 + 4 + 2 + 3 + 5 + 3 = 32$. Mean $= \dfrac{32}{10} = \mathbf{3.2}$.

---

### Example 10 — Effect of Adding an Extreme Low Value (NaCCA `B9.4.1.2.3` Style)
The masses of $5$ pumpkins are $4, 5, 5, 6, 5$ kg. A tiny $1\text{ kg}$ pumpkin is added to the basket. Compare the original and new mean, median, mode, and range.

**Solution:**
- **Original ($n = 5$):** Ordered $4, 5, 5, 5, 6$. Mean $= \frac{25}{5} = 5\text{ kg}$; Median $= 5\text{ kg}$; Mode $= 5\text{ kg}$; Range $= 6 - 4 = 2\text{ kg}$.
- **With $1\text{ kg}$ added ($n = 6$):** Ordered $1, 4, 5, 5, 5, 6$.
  - **Mean:** $\frac{25 + 1}{6} = \frac{26}{6} = \mathbf{4.33\text{ kg}}$ (pulled down by $0.67\text{ kg}$!).
  - **Median:** Mean of 3rd & 4th $= \frac{5 + 5}{2} = \mathbf{5\text{ kg}}$ (unchanged!).
  - **Mode:** **$\mathbf{5\text{ kg}}$** (unchanged!).
  - **Range:** $6 - 1 = \mathbf{5\text{ kg}}$ (more than doubled!).

---

### Example 11 — Finding the Value Added When Mean Changes (Authentic BECE 1996 `Q_ce0e621499c7` Style)
The mean score of $5$ students in a quiz is $14$. When a $6\text{th}$ student joins, the mean jumps to $16$. What did the $6\text{th}$ student score?

**Solution:**
1. Original total of $5$ students $= 5 \times 14 = 70$.
2. New total of $6$ students $= 6 \times 16 = 96$.
3. Score of $6\text{th}$ student $= 96 - 70 = \mathbf{26}$ *(a high score that lifted the mean by $+2$)*.

---

### Example 12 — Finding a Removed Observation from a Mean Shift
The mean of $8$ parcels is $12.5\text{ kg}$. One damaged parcel is removed, and the mean drops to $11.0\text{ kg}$. What was the mass of the removed parcel?

**Solution:**
1. Original sum $= 8 \times 12.5 = 100\text{ kg}$.
2. Remaining sum ($7$ parcels) $= 7 \times 11.0 = 77\text{ kg}$.
3. Removed parcel mass $= 100 - 77 = \mathbf{23\text{ kg}}$.

---

### Example 13 — Median of an Even-Sized Unordered List (Authentic BECE 2001 `Q_6dde2c89ef96`)
The scores of $8$ pupils are $2, 3, 3, 5, 7, 8, 8, 10$. Find the median score.

**Solution:**
- Ordered ($n = 8$): $2, 3, 3, 5, 7, 8, 8, 10$.
- The two middle positions are the $4\text{th}$ ($5$) and $5\text{th}$ ($7$).
- $\text{Median} = \dfrac{5 + 7}{2} = \mathbf{6}$.

---

### Example 14 — Median of Odd-Sized Unordered List (Authentic BECE 2006 `Q_73aca11fa444`)
The marks of $5$ girls are $10, 15, 8, 18, 12$. Find the median mark.

**Solution:**
- First sort ascending: $8, 10, 12, 15, 18$.
- Middle ($3\text{rd}$) value $= \mathbf{12}$.

---

### Example 15 — Estimating Mean from a Grouped Frequency Table
Find the estimated mean of the clinic waiting times in **Figure 3**: `0.5–10.5` ($6$), `10.5–20.5` ($10$), `20.5–30.5` ($22$), `30.5–40.5` ($14$), `40.5–50.5` ($8$).

**Solution:**
- Midpoints ($x_m$): $5.5, 15.5, 25.5, 35.5, 45.5$.
- Compute $\sum f x_m$:
  $$6(5.5) + 10(15.5) + 22(25.5) + 14(35.5) + 8(45.5) = 33 + 155 + 561 + 497 + 364 = 1{,}610$$
- Total frequency $\sum f = 60$.
- $\text{Estimated Mean} = \dfrac{1{,}610}{60} = \mathbf{26.83\text{ min}}\;\text{(2 d.p.)}$.

---

### Example 16 — Choosing Between Mean and Median for Skewed Data
Daily sales at a bookshop across $7$ days were (in $\text{GH₵}$): $320, 340, 350, 350, 360, 380, 1{,}400$ (due to a single bulk school order on Saturday). Which average best represents a typical weekday's takings?

**Solution:**
- **Mean** $= \dfrac{3{,}500}{7} = \text{GH₵}\,500.00$ (inflated above $6$ out of $7$ days!).
- **Median** $= \mathbf{GH₵\,350.00}$ (right in the middle of ordinary days).
- **Conclusion:** Use the **median ($\text{GH₵}\,350.00$)** because the dataset is **positively skewed** by the $\text{GH₵}\,1{,}400$ outlier.

---

## 7. Comprehensive Exercise Battery (8 Sections × 5 Questions = 40 Questions)

*Sections 1–3 follow **Paper 1 Objective** format (choose A–D). Sections 4–8 follow **Paper 2 Structured** format with mark allocations. Items tagged `[Review]` revisit earlier Grade 9 lessons (`15%` spiral review).*

### Exercise 1 — Paper 1 Objective: Data Types, Collection Methods & Survey Bias (`B9.4.1.2.1`)

**1.1** *(Authentic Bank `Q_918a06694c75`)* Madam Joyce wants to know which of the teachers in her school is liked best by most of the learners. Which of the following methods is most suitable for collecting the data?  
**A.** database  |  **B.** questionnaire  |  **C.** experiment  |  **D.** observation

**1.2** Which of the following collected in a hospital survey is **continuous quantitative** data?  
**A.** Patients' blood groups  |  **B.** Favourite hospital meal  |  **C.** Patient waiting time in minutes  |  **D.** Number of siblings at home

**1.3** Which survey question is **unbiased** and free of leading language?  
**A.** *"Don't you agree that mathematics homework is far too long?"*  |  **B.** *"Isn't our school library much better than last year?"*  |  **C.** *"Surely you support keeping morning assembly at 7:00 a.m.?"*  |  **D.** *"How would you rate the usefulness of weekly mathematics homework?"*

**1.4** Ama Mereku wants to write a school magazine article on all sport-related injuries, but interviews **only the school's football team**. Why will her conclusions be biased?  
**A.** Football is a contact sport, skewing school injury rates upward  |  **B.** Football players cannot count their injuries accurately  |  **C.** Questionnaires cannot be used for sports surveys  |  **D.** Quantitative data cannot describe injuries

**1.5** A teacher promises learners that answers on a class form are strictly for planning extra lessons, but later prints their personal complaints in the school magazine. Which survey factor has been violated?  
**A.** Class boundary alignment  |  **B.** Cost efficiency  |  **C.** Ethics and confidentiality  |  **D.** Continuous measurement

---

### Exercise 2 — Paper 1 Objective: Continuous Intervals, Boundaries & Histograms (`B9.4.1.1.3`)

**2.1** A grouped frequency table records integer test scores using intervals $1\text{–}10$, $11\text{–}20$, $21\text{–}30$, $31\text{–}40$. What are the true **continuous class boundaries** of the interval $11\text{–}20$?  
**A.** $11.0\text{–}20.0$  |  **B.** $10.5\text{–}20.5$  |  **C.** $10.0\text{–}21.0$  |  **D.** $11.5\text{–}19.5$

**2.2** A clinic groups waiting times $x$ (in minutes) into $0 < x \le 10$, $10 < x \le 20$, $20 < x \le 30$, $30 < x \le 40$. Into which class interval should a waiting time of **exactly $20.0\text{ minutes}$** be tallied?  
**A.** $0 < x \le 10$  |  **B.** $10 < x \le 20$  |  **C.** $20 < x \le 30$  |  **D.** Both $10 < x \le 20$ and $20 < x \le 30$

**2.3** Which statement correctly distinguishes a **histogram** from a **bar chart**?  
**A.** A histogram always has wider gaps between bars than a bar chart  |  **B.** A bar chart is only used for continuous measurements like height  |  **C.** A histogram has touching bars along continuous class boundaries with no gaps  |  **D.** A histogram never uses a frequency scale on the vertical axis

**2.4** Look at **Figure 3** (`g9_l29_histogram_modal_construction.png`). The modal bar $20.5\text{–}30.5$ has frequency $22$, flanked by frequencies $10$ and $14$. What is the estimated mode of waiting times?  
**A.** $25.0\text{ min}$  |  **B.** $25.5\text{ min}$  |  **C.** $26.5\text{ min}$  |  **D.** $27.5\text{ min}$

**2.5** A histogram bar spans from lower boundary $30.5\text{ kg}$ to upper boundary $45.5\text{ kg}$. What are its **class width** and **class midpoint**?  
**A.** Width $= 15\text{ kg}$, Midpoint $= 37.5\text{ kg}$  |  **B.** Width $= 14\text{ kg}$, Midpoint $= 38.0\text{ kg}$  |  **C.** Width $= 16\text{ kg}$, Midpoint $= 38.5\text{ kg}$  |  **D.** Width $= 15\text{ kg}$, Midpoint $= 38.0\text{ kg}$

---

### Exercise 3 — Paper 1 Objective: Outliers, Mean Shifts & Review (`B9.4.1.2.3`)

**3.1** *(Authentic BECE 1996 `Q_ce0e621499c7`)* The average mass of $4$ boys is $45\text{ kg}$. When a fifth boy joins them, the average mass changes to $40\text{ kg}$. What is the mass of the fifth boy?  
**A.** $5\text{ kg}$  |  **B.** $10\text{ kg}$  |  **C.** $15\text{ kg}$  |  **D.** $20\text{ kg}$

**3.2** *(Authentic Bank `Q_f4442ebb7570`)* The mean of six numbers is $2.5$. When one of the numbers was taken out, the mean dropped to $2.4$. What is the value of the number taken out?  
**A.** $4$  |  **B.** $5$  |  **C.** $2$  |  **D.** $3$

**3.3** *(Authentic Bank `Q_c73e4ef498a9`)* Find the range of the numbers $15, 7, 4, 9, 2, 5, 18, 33, 10$ and $5$.  
**A.** $31$  |  **B.** $30$  |  **C.** $18$  |  **D.** $10$

**3.4** *(Authentic Bank `Q_6bb7a39b05e5`)* The number of pupils who attended hospital from eight classes on a particular day are: $1, 5, 3, 1, 7, 5, 1, 1$. Find the median number.  
**A.** $1$  |  **B.** $2$  |  **C.** $3$  |  **D.** $4$

**3.5** `[Review]` *(Authentic BECE 2006 `Q_581826a08628` — Laws of Indices)* Simplify $6p^3 \times p^2 \div 3p^4$.  
**A.** $2p$  |  **B.** $3p$  |  **C.** $18p$  |  **D.** $2p^2$

---

### Exercise 4 — Paper 2 Structured: Visual Figures & Conceptual Interpretation

**4.1** Look at **Figure 1** (Survey Sampling: Biased vs Unbiased).  
(a) Explain why Ama Mereku's decision to survey only her school's football team leads to an inaccurate conclusion about sport injuries across the school. *(2 marks)*  
(b) Rewrite the following two flawed survey questions cleanly:  
  - (i) *"Overall, don't you think mathematics teaching in B9 is excellent?"* *(1 mark)*  
  - (ii) *"Tick your favourite method of cooking pork: Grilling / Frying / Boiling."* *(2 marks)*

**4.2** Look at **Figure 2** (Bar Chart vs Histogram).  
(a) Explain why the **Transport Mode** chart on the left leaves gaps between bars whereas the **Mass (kg)** chart on the right connects bars at $40.5$, $50.5$, and $60.5$ with zero gaps. *(2 marks)*  
(b) From the histogram on the right, determine: (i) the total number of parcels weighed; (ii) the modal class; (iii) the class midpoint of the modal class. *(3 marks)*

**4.3** Look at **Figure 3** (Clinic Waiting Times Histogram).  
(a) Confirm algebraically using $\text{Mode} = L + \left(\dfrac{\Delta_1}{\Delta_1 + \Delta_2}\right) w$ why the two red diagonal lines cross directly above **$26.5\text{ minutes}$**. *(3 marks)*  
(b) What percentage of the $60$ patients waited **more than $30.5\text{ minutes}$**? Give your answer correct to $1$ decimal place. *(2 marks)*

**4.4** Look at **Figure 4** (Outlier Effect on Bulb Lifespans).  
(a) Compare Case A, Case B (outlier $300\text{ h}$), and Case C (outlier $70\text{ h}$): explain why the **mean** shifts by $+18\text{ h}$ and $-24\text{ h}$ and the **range** jumps from $20\text{ h}$ to $110\text{ h}$ and $140\text{ h}$, while the **median** and **mode** stay fixed at $200\text{ h}$. *(3 marks)*  
(b) If a shopkeeper wants to advertise the typical lifespan of Case B bulbs without misleading customers, should she quote the mean ($218\text{ h}$) or the median ($200\text{ h}$)? Justify your choice. *(2 marks)*

**4.5** `[Review]` *(Authentic BECE 1998 `Q_332c9b6e4a33` — Factorisation by Grouping)* Factorise completely: $2xy - 8x + 5y - 20$. *(3 marks)*

---

### Exercise 5 — Paper 2 Structured: Survey Design, Ethics, Privacy & Sampling (`B9.4.1.2.1`)

**5.1** Classify each data set below as **qualitative**, **discrete quantitative**, or **continuous quantitative**, giving a one-line reason for each:  
(a) Heights of JHS 3 learners measured in centimetres. *(1 mark)*  
(b) Favourite Ghanaian dish among learners. *(1 mark)*  
(c) Number of exercise books in each pupil's bag. *(1 mark)*  
(d) Mass of dried cocoa beans per sack in kilograms. *(1 mark)*

**5.2** A market researcher wants to estimate average daily passenger traffic at Kejetia Lorry Terminal across the whole week, so she counts passengers only on Monday between 6:30 a.m. and 7:30 a.m. Identify **two** distinct sources of bias in her timing/sampling plan and propose an unbiased observation schedule. *(4 marks)*

**5.3** *(NaCCA `B9.4.1.2.1` E.g. 3 & 4)* A Physical Education teacher prints a non-anonymous form asking: *"Write your full name, your exact body weight in kg, and your worst academic subject,"* promising it is for fitness grouping, then posts the funniest answers on the school noticeboard.  
(a) Identify **two** survey problems (privacy/sensitivity and ethics). *(2 marks)*  
(b) Describe two concrete improvements to make the survey ethical and accurate. *(2 marks)*

**5.4** A municipal education director needs feedback from $4{,}800$ JHS learners across $24$ urban and rural schools within $3$ days on a tight budget. Explain whether she should carry out a full face-to-face census of all $4{,}800$ learners or a **stratified random questionnaire**, justifying with **cost**, **time**, and **fair representation**. *(4 marks)*

**5.5** `[Review]` *(Strand 2 Lesson 11 — Simultaneous Linear Equations)* Solve the pair of simultaneous equations algebraically and verify your solution by substitution *(4 marks)*:
$$2x + y = 11 \qquad \text{and} \qquad x - y = 4$$

---

### Exercise 6 — Paper 2 Structured: Continuous Grouped Tables & Histograms (`B9.4.1.1.3`)

**6.1** *(NaCCA `B9.4.1.1.3` E.g. 1)* The waiting times (rounded to the nearest minute) of $30$ patients at a community clinic are:  
`4, 8, 10, 12, 14, 15, 17, 19, 20, 21, 22, 23, 24, 25, 25, 26, 27, 28, 29, 30, 31, 32, 34, 35, 38, 40, 42, 44, 46, 48`  
(a) Construct a grouped frequency table using continuous inequality intervals $0 < x \le 10$, $10 < x \le 20$, $20 < x \le 30$, $30 < x \le 40$, and $40 < x \le 50$. *(3 marks)*  
(b) Rewrite the same five groups using $0.5$-adjusted class boundaries ($0.5\text{–}10.5$, $10.5\text{–}20.5$, etc.) and state the **modal class**. *(2 marks)*

**6.2** The masses (in $\text{kg}$) of $50$ courier parcels in Accra are summarised below:

| Class Boundaries (kg) | $0.5\text{–}5.5$ | $5.5\text{–}10.5$ | $10.5\text{–}15.5$ | $15.5\text{–}20.5$ | $20.5\text{–}25.5$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Frequency ($f$)** | $4$ | $9$ | $18$ | $12$ | $7$ |

(a) State the uniform class width and identify the modal class. *(2 marks)*  
(b) Estimate the mode using the histogram diagonal-intersection formula, showing $\Delta_1$ and $\Delta_2$ clearly. *(3 marks)*

**6.3** *(Reverse Histogram Mode Problem)* A histogram of JHS 3 test marks has equal class widths of $10$ across $10.5\text{–}20.5$, $20.5\text{–}30.5$, $30.5\text{–}40.5$, and $40.5\text{–}50.5$. The modal bar $20.5\text{–}30.5$ has frequency $16$, its left neighbour $10.5\text{–}20.5$ has frequency $8$, and the crossing diagonals estimate the mode at **$24.5$**. Calculate the frequency $f_2$ of the right neighbour $30.5\text{–}40.5$. *(4 marks)*

**6.4** Using the $50$ parcel masses in **Question 6.2**, calculate an estimate of the **mean parcel mass** using class midpoints ($\bar{x} = \dfrac{\sum f x_m}{\sum f}$), and compare it with your estimated mode of $13.5\text{ kg}$. *(4 marks)*

**6.5** `[Review]` *(Authentic BECE 1997 `Q_6322635ad9e7` adapted — Circle & Sector Area)* A circular tray has diameter $28\text{ cm}$ *(take $\pi = \frac{22}{7}$)*. Calculate:  
(a) the total area of the tray *(2 marks)*;  
(b) the area of a $90^\circ$ sector cut out of the tray *(2 marks)*.

---

### Exercise 7 — Paper 2 Structured: Outliers, Skewness & Authentic BECE Data (`B9.4.1.2.3`)

**7.1** *(Authentic BECE 2024 `Q_d9e14b3e3500`)* The data shows the marks obtained by $10$ students in a test:  
$$7, \quad 6, \quad 10, \quad 8, \quad 4, \quad 5, \quad 7, \quad 12, \quad 6, \quad 5$$
Find the: (a) range *(2 marks)*; (b) median *(2 marks)*; (c) mean *(2 marks)*.

**7.2** Suppose a clerk accidentally types the highest mark in **Question 7.1** as **$42$** instead of **$12$**, creating the dataset: $7, 6, 10, 8, 4, 5, 7, 42, 6, 5$.  
(a) Recalculate the new range, new median, and new mean. *(3 marks)*  
(b) State which average resisted the typing error and explain why. *(1 mark)*

**7.3** *(Authentic Bank Synthesis `Q_b1eba80c1ce8` & `Q_6bb7a39b05e5`)* The number of pupils who attended the school sickbay from eight classes on Monday were: $1, 5, 3, 1, 7, 5, 1, 1$.  
(a) Determine the mode, median, and mean of the eight classes. *(3 marks)*  
(b) Exclude the $7$-pupil outbreak class (leaving $7$ classes), recalculate the new mean and new median, and state which statistic gives a fairer picture of routine sickbay visits. *(3 marks)*

**7.4** Seven staff members at a Kumasi bookshop earn monthly salaries (in $\text{GH₵}$):  
$$1{,}800, \quad 1{,}900, \quad 2{,}000, \quad 2{,}000, \quad 2{,}100, \quad 2{,}200, \quad 9{,}000$$
(where $\text{GH₵}\,9{,}000$ is the owner's pay).  
(a) Calculate the mean, median, mode, and range of these salaries. *(4 marks)*  
(b) Explain why a recruitment poster claiming *"Average monthly salary is $\text{GH₵}\,3{,}000$!"* would mislead applicants, and state the fairer statistic. *(2 marks)*

**7.5** `[Review]` *(Strand 1 Lesson 9 — Ghana SSNIT Act 766)* A school bursar earns a basic monthly salary of $\text{GH₵}\,3{,}600.00$. Under Ghana's National Pensions Act, 2008 (Act 766), calculate:  
(a) the total mandatory monthly pension contribution ($18.5\%$ of basic salary) *(2 marks)*;  
(b) the exact cedis remitted to **NHIA** ($2.5\%$) and to **Tier 2** ($5.0\%$) *(2 marks)*.

---

### Exercise 8 — Paper 2 Structured: Mixed BECE Consolidation & Cumulative Review

**8.1** *(Authentic Bank `Q_f45081cd55df` & BECE 2010 `Q_aa609c9d52d8`)*  
(a) If the median of the ordered numbers $9, 10, 12, x, 20, 25$ is $14$, find the value of $x$. *(2 marks)*  
(b) The scores of $10$ students in an examination are $45, 12, 75, 81, 54, 51, 24, 67, 19, 39$. Find the median score. *(2 marks)*

**8.2** *(Authentic Bank `Q_f1192b6dfda4` & `Q_8d36db858a03`)*  
(a) The marks of $11$ students in a test are $10, 4, 1, 4, 3, 3, 2, 1, 1, 7, 8$. Find the mean mark and the median mark, and explain why the mean is higher than the median. *(3 marks)*  
(b) Amina scored an average of $53$ in French and Mathematics. If she scored $50$ in Science and $60$ in Social Studies, find her mean score across all four subjects. *(2 marks)*

**8.3** *(Authentic BECE 2004 `Q_a8ff9e6627db` & `Q_92fbaebcc0eb`)*  
(a) Eight pupils scored $3, 7, 8, 8, 5, 4, 8, 4$ in a science test. Find the median and mode, and determine how much the **mean** increases if the lowest mark ($3$) is replaced by $11$. *(3 marks)*  
(b) Ten European cities recorded winter temperatures ($^\circ\text{C}$): $-4, 5, 2, 0, -6, -4, 3, -6, -4, 7$. Find the modal temperature and the temperature range. *(2 marks)*

**8.4** A JHS 3 class recorded daily home-to-school travel times (in minutes) for $40$ learners:

| Travel Time (min) | $0.5\text{–}10.5$ | $10.5\text{–}20.5$ | $20.5\text{–}30.5$ | $30.5\text{–}40.5$ | $40.5\text{–}50.5$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Number of Learners ($f$)** | $5$ | $10$ | $16$ | $6$ | $3$ |

(a) State the modal class and estimate the mode using the histogram diagonal-intersection formula. *(3 marks)*  
(b) Estimate the mean travel time using class midpoints. *(3 marks)*

**8.5** `[Review]` *(Strand 2 Lessons 10 & 13 — Gradient & Quadratic Factorisation)*  
(a) Find the gradient and equation of the straight line passing through $P(2, 5)$ and $Q(6, 17)$ in the form $y = mx + c$. *(2 marks)*  
(b) Factorise completely: $3x^2 - 12x + 9$. *(2 marks)*

---

## 8. Complete Worked Solutions & Marking Scheme

### Solutions — Exercise 1 (Paper 1 Objective)

#### Q1.1 Selecting a Survey Tool *(Bank `Q_918a06694c75`)*
**Correct Answer: B. questionnaire**
1. Madam Joyce wants learners' personal opinions on which teacher they like best.
2. Personal preferences cannot be measured in a scientific experiment or merely watched via observation, nor does a school database hold opinions not yet collected.
3. Distributing a short anonymous **questionnaire** gathers learners' opinions quickly and fairly.

#### Q1.2 Identifying Continuous Quantitative Data
**Correct Answer: C. Patient waiting time in minutes**
1. Blood groups and favourite meals are **qualitative (categorical)** word labels.
2. Number of siblings is **discrete quantitative** (whole-number counts only).
3. Waiting time is measured along a continuous scale (allowing fractions of a minute like $12.5\text{ min}$), making it **continuous quantitative** data.

#### Q1.3 Recognising Unbiased Survey Language
**Correct Answer: D. "How would you rate the usefulness of weekly mathematics homework?"**
1. Options A, B, and C open with leading phrases (*"Don't you agree..."*, *"Isn't our..."*, *"Surely you support..."*) that nudge respondents toward a preset answer.
2. Option D uses neutral, non-leading language that allows positive, neutral, or negative answers equally.

#### Q1.4 Detecting Convenience Sampling Bias
**Correct Answer: A. Football is a contact sport, skewing school injury rates upward**
1. Ama Mereku surveyed only the school football team instead of all sports teams.
2. Because football involves heavy physical contact, injury frequency is far higher than in athletics, tennis, or volleyball.
3. Generalising from a football-only convenience sample skews the school-wide injury report upward.

#### Q1.5 Survey Ethics and Confidentiality
**Correct Answer: C. Ethics and confidentiality**
1. Learners answered on the understanding that responses would help plan remedial lessons.
2. Publishing personal complaints in a public magazine breaks **informed consent**, **privacy**, and **research ethics**, destroying trust for future surveys.

---

### Solutions — Exercise 2 (Paper 1 Objective)

#### Q2.1 Finding Continuous Class Boundaries
**Correct Answer: B. $10.5\text{–}20.5$**
1. Look at the gap between adjacent integer limits $10$ and $11$: gap $= 11 - 10 = 1$, half-gap $= 0.5$.
2. Subtract $0.5$ from the lower limit $11 \rightarrow 10.5$, and add $0.5$ to the upper limit $20 \rightarrow 20.5$.
3. The continuous class boundaries are **$10.5\text{–}20.5$**.

#### Q2.2 Inequality Interval Membership
**Correct Answer: B. $10 < x \le 20$**
1. Check the boundary $20$ in both neighbouring intervals: $10 < x \le 20$ vs $20 < x \le 30$.
2. The symbol $\le$ ("less than or equal to") includes $20.0$, whereas $>$ ("strictly greater than") excludes $20.0$.
3. Therefore $x = 20.0$ belongs in **$10 < x \le 20$**.

#### Q2.3 Distinguishing Histograms from Bar Charts
**Correct Answer: C. A histogram has touching bars along continuous class boundaries with no gaps**
1. Bar charts plot discrete/categorical items with gaps separating the bars.
2. Histograms plot continuous grouped data along numerical class boundaries, so bars touch side-by-side without gaps.

#### Q2.4 Graphical Modal Estimation from Figure 3
**Correct Answer: C. $26.5\text{ min}$**
1. From Figure 3, modal class is $20.5\text{–}30.5$ ($L = 20.5$, width $w = 10$, $f_m = 22$, $f_1 = 10$, $f_2 = 14$).
2. Compute $\Delta_1 = 22 - 10 = 12$ and $\Delta_2 = 22 - 14 = 8$.
3. Substitute into the modal formula:
   $$\text{Mode} \approx 20.5 + \frac{12}{12 + 8} \times 10 = 20.5 + \frac{12}{20} \times 10 = 20.5 + 6 = \mathbf{26.5\text{ min}}$$

#### Q2.5 Class Width and Midpoint from Boundaries
**Correct Answer: D. Width $= 15\text{ kg}$, Midpoint $= 38.0\text{ kg}$**
1. **Class width** $= \text{Upper boundary} - \text{Lower boundary} = 45.5 - 30.5 = \mathbf{15\text{ kg}}$.
2. **Class midpoint** $= \dfrac{30.5 + 45.5}{2} = \dfrac{76.0}{2} = \mathbf{38.0\text{ kg}}$.
3. Match both values: Width $= 15\text{ kg}$ and Midpoint $= 38.0\text{ kg}$ (Option D).

---

### Solutions — Exercise 3 (Paper 1 Objective)

#### Q3.1 Effect of Joining Observation on Mean *(BECE 1996 `Q_ce0e621499c7`)*
**Correct Answer: D. $20\text{ kg}$**
1. Find the total mass of the first $4$ boys: $4 \times 45\text{ kg} = 180\text{ kg}$.
2. Find the new total mass of all $5$ boys: $5 \times 40\text{ kg} = 200\text{ kg}$.
3. Subtract to get the fifth boy's mass: $200 - 180 = \mathbf{20\text{ kg}}$.

#### Q3.2 Effect of Removing an Observation on Mean *(Bank `Q_f4442ebb7570`)*
**Correct Answer: D. $3$**
1. Total of all $6$ numbers $= 6 \times 2.5 = 15.0$.
2. Total of the remaining $5$ numbers $= 5 \times 2.4 = 12.0$.
3. Value of the removed number $= 15.0 - 12.0 = \mathbf{3}$.

#### Q3.3 Range Stretched by an Extreme Value *(Bank `Q_c73e4ef498a9`)*
**Correct Answer: A. $31$**
1. Identify the minimum and maximum values in $15, 7, 4, 9, 2, 5, 18, 33, 10, 5$: $\min = 2$, outlier $\max = 33$.
2. Compute $\text{Range} = \max - \min = 33 - 2 = \mathbf{31}$.

#### Q3.4 Median of Skewed Attendance Data *(Bank `Q_6bb7a39b05e5`)*
**Correct Answer: B. $2$**
1. Arrange the $8$ values in ascending order: $1, 1, 1, 1, 3, 5, 5, 7$.
2. Identify the two middle values ($4\text{th}$ and $5\text{th}$): $1$ and $3$.
3. Compute the median: $\dfrac{1 + 3}{2} = \dfrac{4}{2} = \mathbf{2}$.

#### Q3.5 `[Review]` Simplifying Algebraic Indices *(BECE 2006 `Q_581826a08628`)*
**Correct Answer: A. $2p$**
1. Combine the numerator using the product law $p^a \times p^b = p^{a+b}$: $6p^3 \times p^2 = 6p^5$.
2. Divide numbers and apply the quotient law $p^a \div p^b = p^{a-b}$:
   $$\frac{6p^5}{3p^4} = \frac{6}{3} p^{5 - 4} = 2p^1 = \mathbf{2p}$$

---

### Solutions — Exercise 4 (Paper 2 Structured)

- **4.1** *(5 marks)*
  - **(a)** Football is a physical contact sport with far more collisions and injuries than non-contact sports (e.g. athletics, tennis, volleyball). Surveying only the football team is a biased convenience sample that overstates the true injury rate for the whole school. *(2 marks — contact-sport bias 1, unrepresentative conclusion 1)*
  - **(b)**
    - (i) Neutral rewrite: *"Overall, how would you rate the teaching of mathematics in B9? (Very poor / Poor / Fair / Good / Very good)"*. *(1 mark)*
    - (ii) Culturally sensitive rewrite: *"If you eat pork, please tick your favourite cooking method (Optional): Grilling / Frying / Boiling / I do not eat pork."* *(2 marks — conditional/optional clause 1, opt-out option 1)*

- **4.2** *(5 marks)*
  - **(a)** The left chart displays **qualitative (categorical)** transport modes (`Bus`, `Walk`, `Car`, `Bike`), which are separate categories requiring **gaps** between bars; the right chart displays **continuous quantitative** parcel masses grouped along touching **class boundaries** ($30.5\text{–}40.5\text{–}50.5\text{–}60.5\text{–}70.5$) with **no gaps**. *(2 marks)*
  - **(b)** (i) Total parcels $= 6 + 14 + 20 + 10 = \mathbf{50}$; (ii) Modal class $= \mathbf{50.5\text{–}60.5\text{ kg}}$ (highest $f = 20$); (iii) Midpoint $= \dfrac{50.5 + 60.5}{2} = \mathbf{55.5\text{ kg}}$. *(3 marks — 1 each)*

- **4.3** *(5 marks)*
  - **(a)** $L = 20.5$, $w = 10$, $f_m = 22$, $f_1 = 10$, $f_2 = 14$.
    $$\Delta_1 = 22 - 10 = 12, \qquad \Delta_2 = 22 - 14 = 8$$
    $$\text{Mode} = 20.5 + \left(\frac{12}{12 + 8}\right) \times 10 = 20.5 + \frac{12}{20} \times 10 = 20.5 + 6 = \mathbf{26.5\text{ minutes}}$$
    *(3 marks — identifying $L, w, \Delta_1, \Delta_2$ 1, substitution 1, exact $26.5\text{ min}$ 1)*
  - **(b)** Patients waiting $> 30.5\text{ min}$ belong to $30.5\text{–}40.5$ ($14$) and $40.5\text{–}50.5$ ($8$): $14 + 8 = 22$ patients out of $60$.
    $$\frac{22}{60} \times 100\% = 36.666\ldots\% \approx \mathbf{36.7\%}$$
    *(2 marks — $22/60$ 1, $36.7\%$ 1)*

- **4.4** *(5 marks)*
  - **(a)** The **mean** adds every value before dividing by $5$, so replacing $210$ with $300$ adds $+90$ to the sum ($+90 \div 5 = +18\text{ h}$), and replacing $190$ with $70$ subtracts $120$ ($-120 \div 5 = -24\text{ h}$). The **range** uses only $\max - \min$, so it jumps from $20\text{ h}$ to $110\text{ h}$ and $140\text{ h}$. However, the **median** depends only on the middle ($3\text{rd}$) value and the **mode** depends on the most frequent cluster, so both stay steady at **$200\text{ h}$**. *(3 marks)*
  - **(b)** She should quote the **median ($200\text{ h}$)** because four of the five bulbs last $190\text{–}200\text{ h}$; quoting $218\text{ h}$ exaggerates performance due to the single $300\text{ h}$ outlier. *(2 marks)*

- **4.5** *(3 marks)* `[Review]` *(BECE 1998 `Q_332c9b6e4a33`)*
  - Group in two pairs: $(2xy - 8x) + (5y - 20) = 2x(y - 4) + 5(y - 4) = \mathbf{(2x + 5)(y - 4)}$. *(3 marks — pair 1 = 1, pair 2 = 1, common binomial $(y-4)$ = 1)*

---

### Solutions — Exercise 5 (Paper 2 Structured)

- **5.1** *(4 marks — 1 mark each)*
  - **(a)** **Continuous quantitative** — height is measured along a continuous scale (decimals possible).
  - **(b)** **Qualitative (categorical)** — dish names are word categories, not numbers.
  - **(c)** **Discrete quantitative** — exercise books are counted in whole integers only.
  - **(d)** **Continuous quantitative** — mass is measured on a continuous scale (e.g. $64.5\text{ kg}$).

- **5.2** *(4 marks)*
  - **Two bias factors:** (1) **Timing / Time-of-day bias** — 6:30–7:30 a.m. only captures peak morning commuters, missing midday and afternoon lulls; (2) **Day-of-week / Sampling bias** — Monday is the start of the working week and differs from midweek, market days, and weekends. *(2 marks)*
  - **Fair schedule:** Observe across multiple days (weekdays and weekends) and varied time slots (morning, midday, evening) using equal observation blocks. *(2 marks)*

- **5.3** *(4 marks — NaCCA `B9.4.1.2.1` E.g. 3 & 4)*
  - **(a)** (1) **Privacy & sensitivity violation:** asking for full names next to body weight and worst subject causes embarrassment and inaccurate self-reporting. (2) **Ethical breach:** using data collected for fitness grouping to entertain readers on a noticeboard breaks informed consent and trust. *(2 marks)*
  - **(b)** (1) Make the questionnaire **anonymous** (or collect weight privately in ranges); (2) State the **true purpose** honestly beforehand and never share personal responses publicly without consent. *(2 marks)*

- **5.4** *(4 marks)*
  - She should use a **stratified random questionnaire** rather than a full face-to-face census. *(1 mark)*
  - **Justification:** (1) **Time:** Interviewing $4{,}800$ learners individually is impossible within $3$ days, whereas questionnaires across a random sample finish in hours; (2) **Cost:** Far lower printing/staff cost than $4{,}800$ interviews; (3) **Representativeness:** Stratifying ensures both urban and rural schools across all $24$ campuses are fairly included. *(3 marks)*

- **5.5** *(4 marks)* `[Review]`
  - Add the two equations to eliminate $y$: $(2x + y) + (x - y) = 11 + 4 \implies 3x = 15 \implies \mathbf{x = 5}$.
  - Substitute $x = 5$ into $x - y = 4$: $5 - y = 4 \implies \mathbf{y = 1}$.
  - **Check:** $2(5) + 1 = 11$ and $5 - 1 = 4$. Solution: **$(x, y) = (5, 1)$**. *(4 marks — elimination 1, $x=5$ 1, $y=1$ 1, check 1)*

---

### Solutions — Exercise 6 (Paper 2 Structured)

- **6.1** *(5 marks — NaCCA `B9.4.1.1.3` E.g. 1)*
  - **(a)** Tallying the $30$ sorted waiting times into inequality classes:
    - $0 < x \le 10$: $\{4, 8, 10\} \rightarrow f = \mathbf{3}$
    - $10 < x \le 20$: $\{12, 14, 15, 17, 19, 20\} \rightarrow f = \mathbf{6}$
    - $20 < x \le 30$: $\{21, 22, 23, 24, 25, 25, 26, 27, 28, 29, 30\} \rightarrow f = \mathbf{11}$
    - $30 < x \le 40$: $\{31, 32, 34, 35, 38, 40\} \rightarrow f = \mathbf{6}$
    - $40 < x \le 50$: $\{42, 44, 46, 48\} \rightarrow f = \mathbf{4}$
    - Check total: $3 + 6 + 11 + 6 + 4 = 30$. *(3 marks)*
  - **(b)** Continuous $0.5$-adjusted boundaries: **$0.5\text{–}10.5$, $10.5\text{–}20.5$, $20.5\text{–}30.5$, $30.5\text{–}40.5$, $40.5\text{–}50.5$**; Modal class $= \mathbf{20.5\text{–}30.5}$ *(or $20 < x \le 30$)*. *(2 marks)*

- **6.2** *(5 marks)*
  - **(a)** Class width $= 5.5 - 0.5 = \mathbf{5\text{ kg}}$; Modal class $= \mathbf{10.5\text{–}15.5\text{ kg}}$ ($f_m = 18$). *(2 marks)*
  - **(b)** $L = 10.5$, $w = 5$, $\Delta_1 = 18 - 9 = 9$, $\Delta_2 = 18 - 12 = 6$ *(3 marks — $\Delta_1, \Delta_2$ 1, formula 1, exact $13.5\text{ kg}$ 1)*:
    $$\text{Mode} = 10.5 + \left(\frac{9}{9 + 6}\right) \times 5 = 10.5 + \frac{9}{15} \times 5 = 10.5 + 3 = \mathbf{13.5\text{ kg}}$$

- **6.3** *(4 marks)*
  - Given $L = 20.5$, $w = 10$, $f_m = 16$, $f_1 = 8$, and Mode $= 24.5$ *(4 marks — equation setup 1, isolating fraction 1, clearing denominator 1, $f_2 = 4$ 1)*:
    $$24.5 = 20.5 + \left(\frac{16 - 8}{(16 - 8) + (16 - f_2)}\right) \times 10$$
    $$4 = \frac{8}{24 - f_2} \times 10 \implies 4(24 - f_2) = 80 \implies 24 - f_2 = 20 \implies \mathbf{f_2 = 4}$$

- **6.4** *(4 marks)*
  - Midpoints ($x_m$): $3, 8, 13, 18, 23$.
  - $\sum f x_m = 4(3) + 9(8) + 18(13) + 12(18) + 7(23) = 12 + 72 + 234 + 216 + 161 = 695$.
  - $\text{Estimated Mean} = \dfrac{695}{50} = \mathbf{13.9\text{ kg}}$.
  - **Comparison:** The estimated mean ($13.9\text{ kg}$) is slightly greater than the estimated mode ($13.5\text{ kg}$), showing mild positive skew toward the heavier parcel classes ($15.5\text{–}25.5\text{ kg}$). *(4 marks — midpoints 1, $\sum fx_m = 695$ 1, mean $13.9$ 1, comparison 1)*

- **6.5** *(4 marks)* `[Review]` *(BECE 1997 `Q_6322635ad9e7` adapted)*
  - **(a)** Diameter $d = 28\text{ cm} \implies r = 14\text{ cm}$ *(2 marks)*:
    $$A = \pi r^2 = \frac{22}{7} \times 14 \times 14 = 22 \times 2 \times 14 = \mathbf{616\text{ cm}^2}$$
  - **(b)** Sector angle $90^\circ$ is $\frac{90}{360} = \frac{1}{4}$ of the circle *(2 marks)*:
    $$A_{\text{sector}} = \frac{1}{4} \times 616 = \mathbf{154\text{ cm}^2}$$

---

### Solutions — Exercise 7 (Paper 2 Structured)

- **7.1** *(6 marks — BECE 2024 `Q_d9e14b3e3500`)*
  - First arrange in ascending order ($n = 10$): $4, 5, 5, 6, 6, 7, 7, 8, 10, 12$.
  - **(a) Range:** $12 - 4 = \mathbf{8}$. *(2 marks)*
  - **(b) Median:** Average of $5\text{th}$ and $6\text{th}$ values: $\dfrac{6 + 7}{2} = \mathbf{6.5}$. *(2 marks)*
  - **(c) Mean:** Sum $= 4 + 5 + 5 + 6 + 6 + 7 + 7 + 8 + 10 + 12 = 70$; Mean $= \dfrac{70}{10} = \mathbf{7}$. *(2 marks)*

- **7.2** *(4 marks)*
  - **(a)** Ordered with $42$: $4, 5, 5, 6, 6, 7, 7, 8, 10, 42$:
    - **New range** $= 42 - 4 = \mathbf{38}$ *(jumped by $+30$)*.
    - **New median** $= \dfrac{6 + 7}{2} = \mathbf{6.5}$ *(unchanged!)*.
    - **New mean** $= \dfrac{70 - 12 + 42}{10} = \dfrac{100}{10} = \mathbf{10}$ *(jumped from $7$ to $10$)*. *(3 marks)*
  - **(b)** The **median ($6.5$)** resisted the typing error completely because it depends only on the two central positions, not the numerical size of the top score. *(1 mark)*

- **7.3** *(6 marks — Bank `Q_b1eba80c1ce8` & `Q_6bb7a39b05e5` extended)*
  - **(a)** Ordered ($n = 8$): $1, 1, 1, 1, 3, 5, 5, 7$.
    - **Mode** $= \mathbf{1}$ (occurs $4$ times); **Median** $= \dfrac{1 + 3}{2} = \mathbf{2}$; **Mean** $= \dfrac{24}{8} = \mathbf{3}$. *(3 marks)*
  - **(b)** Excluding $7$ leaves $7$ classes: $1, 1, 1, 1, 3, 5, 5$ (sum $= 17$):
    - **New mean** $= \dfrac{17}{7} \approx \mathbf{2.43}$; **New median** $= 4\text{th value} = \mathbf{1}$.
    - The **median** ($2$ with $7$ included; $1$ without) gives a fairer routine picture because half the classes had only $1$ sick pupil, whereas the $7$-pupil outbreak pulled the mean up to $3$. *(3 marks)*

- **7.4** *(6 marks)*
  - **(a)** Ordered: $1{,}800;\; 1{,}900;\; 2{,}000;\; 2{,}000;\; 2{,}100;\; 2{,}200;\; 9{,}000$:
    - **Mean** $= \dfrac{21{,}000}{7} = \mathbf{GH₵\,3{,}000}$
    - **Median** $= 4\text{th value} = \mathbf{GH₵\,2{,}000}$
    - **Mode** $= \mathbf{GH₵\,2{,}000}$
    - **Range** $= 9{,}000 - 1{,}800 = \mathbf{GH₵\,7{,}200}$ *(4 marks — 1 each)*
  - **(b)** Six out of seven staff earn $\text{GH₵}\,2{,}200$ or less; quoting the mean ($\text{GH₵}\,3{,}000$) is distorted by the owner's $\text{GH₵}\,9{,}000$ outlier. The **median ($\text{GH₵}\,2{,}000$)** should be reported instead. *(2 marks)*

- **7.5** *(4 marks)* `[Review]`
  - **(a)** Total mandatory contribution ($18.5\%$) $= 0.185 \times 3{,}600 = \mathbf{GH₵\,666.00}$. *(2 marks)*
  - **(b)** **NHIA ($2.5\%$)** $= 0.025 \times 3{,}600 = \mathbf{GH₵\,90.00}$; **Tier 2 ($5.0\%$)** $= 0.05 \times 3{,}600 = \mathbf{GH₵\,180.00}$. *(2 marks)*

---

### Solutions — Exercise 8 (Paper 2 Structured)

- **8.1** *(4 marks — Bank `Q_f45081cd55df` & BECE 2010 `Q_aa609c9d52d8`)*
  - **(a)** Middle terms of $9, 10, 12, x, 20, 25$ are $12$ and $x$ *(2 marks)*:
    $$\frac{12 + x}{2} = 14 \implies 12 + x = 28 \implies \mathbf{x = 16}$$
  - **(b)** Arrange $10$ scores in ascending order: $12, 19, 24, 39, 45, 51, 54, 67, 75, 81$.
    - Average of $5\text{th}$ ($45$) and $6\text{th}$ ($51$): $\dfrac{45 + 51}{2} = \mathbf{48}$. *(2 marks)*

- **8.2** *(5 marks — Bank `Q_f1192b6dfda4` & `Q_8d36db858a03`)*
  - **(a)** Ordered ($n = 11$): $1, 1, 1, 2, 3, 3, 4, 4, 7, 8, 10$.
    - **Mean** $= \dfrac{44}{11} = \mathbf{4}$; **Median** $= 6\text{th value} = \mathbf{3}$.
    - The three high scores ($7, 8, 10$) create positive skew that pulls the mean ($4$) above the median ($3$). *(3 marks)*
  - **(b)** Total for French and Maths $= 2 \times 53 = 106$. Four-subject total $= 106 + 50 + 60 = 216$.
    - $\text{Mean} = \dfrac{216}{4} = \mathbf{54}$. *(2 marks)*

- **8.3** *(5 marks — BECE 2004 `Q_a8ff9e6627db` & `Q_92fbaebcc0eb`)*
  - **(a)** Ordered: $3, 4, 4, 5, 7, 8, 8, 8$.
    - **Median** $= \dfrac{5 + 7}{2} = \mathbf{6}$; **Mode** $= \mathbf{8}$.
    - Replacing $3$ with $11$ adds $11 - 3 = +8$ to the total sum across $8$ scores, so the **mean increases by $\dfrac{8}{8} = +1$** *(from $5.875$ to $6.875$)*. *(3 marks)*
  - **(b)** Temperatures: $-6, -6, -4, -4, -4, 0, 2, 3, 5, 7$.
    - **Modal temperature** $= \mathbf{-4^\circ\text{C}}$ (appears $3$ times); **Range** $= 7 - (-6) = \mathbf{13^\circ\text{C}}$. *(2 marks)*

- **8.4** *(6 marks)*
  - **(a)** **Modal class** $= \mathbf{20.5\text{–}30.5\text{ min}}$ ($f_m = 16$, $f_1 = 10$, $f_2 = 6$, $L = 20.5$, $w = 10$).
    - $\Delta_1 = 16 - 10 = 6$ and $\Delta_2 = 16 - 6 = 10$ *(3 marks — modal class 1, $\Delta_1, \Delta_2$ 1, exact $24.25\text{ min}$ 1)*:
      $$\text{Estimated Mode} = 20.5 + \left(\frac{6}{6 + 10}\right) \times 10 = 20.5 + \frac{6}{16} \times 10 = 20.5 + 3.75 = \mathbf{24.25\text{ min}}$$
  - **(b)** Midpoints: $5.5, 15.5, 25.5, 35.5, 45.5$.
    - $\sum f x_m = 5(5.5) + 10(15.5) + 16(25.5) + 6(35.5) + 3(45.5) = 27.5 + 155 + 408 + 213 + 136.5 = 940$.
    - $\text{Estimated Mean} = \dfrac{940}{40} = \mathbf{23.5\text{ min}}$. *(3 marks — midpoints 1, $\sum fx_m = 940$ 1, exact $23.5\text{ min}$ 1)*

- **8.5** *(4 marks)* `[Review]`
  - **(a)** Gradient $m = \dfrac{17 - 5}{6 - 2} = \dfrac{12}{4} = \mathbf{3}$. Substitute $(2, 5)$ into $y = 3x + c$: $5 = 3(2) + c \implies c = -1$. Equation: **$\mathbf{y = 3x - 1}$**. *(2 marks)*
  - **(b)** Pull out HCF $3$ first, then factorise the monic trinomial *(2 marks)*:
    $$3x^2 - 12x + 9 = 3(x^2 - 4x + 3) = \mathbf{3(x - 1)(x - 3)}$$

---

## 9. Lesson Summary & BECE Exam Checklist

| Skill / Concept | Golden Rule to Remember |
| :--- | :--- |
| **Qualitative vs Quantitative** | Words/labels = qualitative (mode/bar/pie); counts = discrete; measurements = continuous (histogram). |
| **Survey Bias & Ethics** | Guard against leading language, convenience samples (e.g. football-team-only), bad timing, excessive cost, lack of privacy, dishonest data reuse, and cultural insensitivity. |
| **Continuous Class Boundaries** | Close gaps between integer limits ($1\text{–}10, 11\text{–}20$) via $\pm 0.5$ ($0.5\text{–}10.5, 10.5\text{–}20.5$). For $a < x \le b$, the boundary value $b$ belongs in the **left** bin. |
| **Histogram Mode Construction** | Join modal-bar top corners to opposite adjacent-bar tops, drop down to the axis, and verify via $L + \frac{\Delta_1}{\Delta_1 + \Delta_2}w$. |
| **Outlier Resistance** | **Mean** and **Range** swing sharply toward outliers; **Median** and **Mode** resist outliers. Use the **median** for skewed data! |
| **Mean Change Trick** | Always multiply $\text{Sum} = n \times \bar{x}$ before adding or subtracting the changing item. |

---

*Lesson prepared under `Mathematics/Rules.md` — plain British English, textbook LaTeX notation, contextual TikZ figures, and full BECE marking-scheme workings.*
