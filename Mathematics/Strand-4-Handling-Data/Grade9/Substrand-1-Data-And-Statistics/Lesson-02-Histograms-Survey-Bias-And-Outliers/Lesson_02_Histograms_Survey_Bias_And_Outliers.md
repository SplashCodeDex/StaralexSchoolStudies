# Strand 4: Handling Data
## Sub-strand 1: Data and Statistics
### Lesson 2: Survey Bias & Ethics, Continuous Grouped Histograms, Modal Estimation & Outlier Effects

---

## 1. Curriculum Standard and Overview

- **Strand**: 4 — Handling Data
- **Sub-strand**: 1 — Data and Statistics
- **Content Standards**:
  - `B9.4.1.1` — Select, justify, and use appropriate methods of collecting data (grouped/ungrouped), use the data to construct and interpret frequency tables and histograms, and use them to determine the mode and solve and/or pose problems.
  - `B9.4.1.2` — Select, justify, and use appropriate methods of collecting data (quantitative and qualitative), organise and analyse the data (grouped/ungrouped) to interpret the results using descriptive statistics (measures of central tendency and range).
- **Indicators**:
  - **B9.4.1.1.3** — Use a histogram to determine the mode of given data to solve and/or pose real-life cases.
  - **B9.4.1.2.3** — Demonstrate the effect on the mean, median, and mode when extreme data (an outlier) is included in a data set.
  - **B9.4.1.2.1** — Select a method for collecting data (quantitative and qualitative), taking into consideration how bias (use of language, ethics, cost, time and timing, privacy, or cultural sensitivity) may influence data.
- **Scope of this lesson**:
  1. Words to know first: continuous data, class limits, class boundaries, class width, class midpoint, histogram, modal class, estimated mode, outlier, resistant measure, quantitative/qualitative data, bias, anonymity, confidentiality, and informed consent.
  2. Building continuous grouped frequency tables (`±0.5` class boundaries), contrasting **Histograms vs Bar Charts**, drawing equal-width histograms, and estimating the **Mode** both graphically (diagonal cross-lines) and algebraically (modal interpolation formula).
  3. Proving quantitatively how a single high or low **outlier (extreme value)** pulls the **Mean** and inflates the **Range**, while leaving the **Median** and **Mode** resistant — and choosing the fairest average for real Ghanaian decisions.
  4. Choosing the right quantitative or qualitative **data-collection method** (questionnaire, interview, observation, experiment, secondary records) while guarding against all **six NaCCA bias and ethics factors** (use of language, ethics, cost, time and timing, privacy, cultural sensitivity).
- **Authentic BECE and Mock Bank links covered (`18` verified items)**:
  - `Q_918a06694c75` (`B9.4.1.2.1`, Paper 1) — Choosing a questionnaire for Madam Joyce's teacher-preference survey.
  - `Q_d9e14b3e3500` (`B9.4.1.2.3`, **2024 WAEC BECE Paper 2**) — Range, median, and mean of 10 test marks (extended to prove outlier impact).
  - `Q_ce0e621499c7` (`B9.4.1.2.3`, BECE 1996 Paper 1) — Low-mass 5th boy pulling the mean mass from `45 kg` down to `40 kg`.
  - `Q_f4442ebb7570` (`B9.4.1.2.3`, Paper 1) — Finding the removed value when the mean of 6 numbers drops from `2.5` to `2.4`.
  - `Q_c4f20791f608` / `Q_569010ba5cbe` (`B9.4.1.2.3` / `B9.4.1.2.2`, Paper 1 & 2026 Mock) — Removing a low value (`40`) raising the mean of 10 numbers from `58` to `60`.
  - `Q_c73e4ef498a9` (`B9.4.1.2.3`, Paper 1) — Range of 10 values inflated by extreme value `33`.
  - `Q_785fe543b030` (`B9.4.1.2.3`, BECE 2004 Paper 2) — Finding `x`, modal age, and median age from a mean-age distribution.
  - `Q_6bb7a39b05e5` & `Q_b1eba80c1ce8` (`B9.4.1.2.3`, BECE 2017 Paper 1) — Skewed hospital attendance data (mode `1`, median `2`, mean `3`).
  - `Q_aa609c9d52d8` (`B9.4.1.2.3`, BECE 2010 Paper 1, `[Review]`) — Median of 10 unsorted exam scores.
  - `Q_47db633e7887` (`B9.1.3.1.2`, BECE 2006 Paper 1, `[Review]`) — Ordering fractions in ascending order.
  - `Q_e840a711cf78` (`B9.4.1.2.1`, BECE 2012 Paper 1, `[Review]`) — Direct proportion for printing questionnaires.
  - `Q_ced292a653d6` (`B9.4.1.1.2`, 2026 Mock Paper 2, `[Review]`) — Stem-and-leaf plot, mode, and median of 20 marks.
  - `Q_f45081cd55df` (`B9.4.1.2.3`, BECE 2021 Paper 1, `[Review]`) — Finding unknown `x` given an ordered median.
  - `Q_8d36db858a03` (`B9.4.1.2.3`, Paper 1, `[Review]`) — Combined four-subject mean for Amina.
  - `Q_2021f701b90b` (`B9.4.1.2.2`, 2026 Mock Paper 2, `[Review]`) — Algebraic median from interview data.
  - `Q_f1192b6dfda4` (`B9.4.1.2.3`, BECE 2018 Paper 1, `[Review]`) & `Q_92fbaebcc0eb` (`B9.4.1.2.3`, BECE 2004 Paper 1, `[Review]`) — Ungrouped mean and negative-temperature modal value.
- **Exercise quota**: **8 exercise sections × 5 questions = 40 questions** (Sections 1–3 Paper 1 Objective MCQs A–D; Sections 4–8 Paper 2 Structured Theory with `[marks]`), including **20% spiral review (`8/40` questions tagged `[Review]`)** from earlier Grade 9 topics, plus complete step-by-step worked solutions and marking scheme.

---

## 2. Preamble — Why Bad Numbers Fool Smart People

In Lesson 1 of this sub-strand, you learned how to organise small lists of data into frequency tables, stem-and-leaf plots, and pie charts, and how to compute the **mean**, **median**, **mode**, and **range**. In real life — across Ghana's schools, hospitals, farms, markets, and ministries — statisticians face three much bigger challenges every day:

1. **Large continuous measurements:** When a school records the test marks, heights, or travel times of 200 learners, listing every single value separately is clumsy. You must group the data into **continuous classes** and draw a **histogram** to see where most values cluster and estimate the **mode**.
2. **Extreme values (outliers):** Suppose six junior apprentices in a workshop earn around `GH₵ 1,000` a month, while the master owner earns `GH₵ 7,000`. If an advertisement announces *"Average pay here is GH₵ 2,000!"*, the arithmetic is technically right for the **mean**, yet deeply misleading for a new apprentice! Knowing how **outliers** hijack the mean while barely moving the median protects you from statistical tricks.
3. **Flawed or unethical data collection:** Even the sharpest calculation is useless if the data was gathered carelessly — for instance, asking leading questions, interviewing only one neighbourhood, or recording names on a sensitive bullying survey. Clean mathematics always starts with **unbiased, ethical data collection**.

### Words to know first

| Term | Plain-English meaning | Classroom / Ghanaian example |
| :--- | :--- | :--- |
| **Quantitative data** | Data expressed as **numbers** that you can count or measure and perform arithmetic on. | Heights (`158 cm`), test marks (`42`), pocket money (`GH₵ 14`) |
| **Qualitative data** | Descriptive, **non-numerical** data grouped by qualities, labels, or categories. | Favourite subject, blood group, home language (`Twi`, `Ga`, `Ewe`) |
| **Discrete data** | Countable numerical data that takes distinct whole-number steps (cannot take in-between values). | Number of pupils (`28`), goals scored (`4`), textbooks (`6`) |
| **Continuous data** | Measurable numerical data that can take **any value** along a scale, including decimals. | Height (`162.4 cm`), mass (`65.2 kg`), waiting time (`12.5 min`) |
| **Class limits** | The stated smallest (**lower class limit**) and largest (**upper class limit**) recorded values in a class interval. | In `30 – 39`, lower limit = `30`, upper limit = `39` |
| **Class boundaries** | The **true continuous cut-off points** halfway between neighbouring classes so there are zero gaps. | For `30 – 39`, boundaries are `29.5` and `39.5` (`±0.5`) |
| **Class width (`c`)** | The true span of one class interval: $\text{Upper Class Boundary} - \text{Lower Class Boundary}$. | $39.5 - 29.5 = 10$ *(never $39 - 30 = 9$!)* |
| **Class midpoint (`x`)** | The exact centre of a class interval, used to estimate the grouped mean. | $(30 + 39) \div 2 = 34.5$ (same as $(29.5 + 39.5) \div 2$) |
| **Histogram** | A statistical chart of **touching rectangular bars** plotted over continuous class boundaries where bar **area** represents frequency. | Marks grouped in `9.5–19.5`, `19.5–29.5`, ..., `49.5–59.5` |
| **Modal class** | The class interval with the **highest frequency** (tallest bar when class widths are equal). | Class `30 – 39` with frequency `14` |
| **Estimated mode** | The single most typical value estimated inside the modal class from a histogram's cross-lines or formula. | `35.5` marks (see Figure 1) |
| **Outlier (extreme value)** | A data value that sits **far above** or **far below** the main cluster of the rest of the dataset. | One `GH₵ 70` value among seven values in `GH₵ 10–17` |
| **Resistant measure** | A statistic that changes very little (or not at all) when an extreme outlier is added or removed. | **Median** and **Mode** are resistant; Mean and Range are not |
| **Bias** | Any unfair design flaw that systematically pushes survey results away from the true picture. | Surveying food budgets only at a luxury mall on Christmas Eve |
| **Informed consent** | Asking respondents' clear permission **after** explaining why the data is collected and how it will be used. | Telling parents and learners the purpose before a survey |
| **Anonymity** | Collecting responses **without names or IDs** so nobody can link an answer back to a specific person. | Unsigned suggestion boxes or anonymous questionnaires |
| **Confidentiality** | Keeping respondents' private details securely protected and never sharing them without permission. | School clinic health records kept locked and private |

---

## 3. Continuous Grouped Frequency Tables, Histograms & Modal Estimation (`B9.4.1.1.3`)

### 3.1 Class Limits vs Class Boundaries, Width & Midpoints

When raw integer scores are grouped into classes such as `10 – 19`, `20 – 29`, `30 – 39`, notice that there appears to be a gap of `1` unit between `19` and `20`. On a continuous number scale, a rounded score of `19` actually covers values up to `19.5`, and `20` begins at `19.5`.

To close every gap before drawing a histogram:
- **Lower Class Boundary (LCB)** $= \text{Lower Class Limit} - 0.5$
- **Upper Class Boundary (UCB)** $= \text{Upper Class Limit} + 0.5$
- **Class Width (`c`)** $= \text{UCB} - \text{LCB}$
- **Class Midpoint (`x`)** $= (\text{Lower Limit} + \text{Upper Limit}) \div 2 = (\text{LCB} + \text{UCB}) \div 2$

*(Important exception: If a table is already written with continuous inequality intervals such as `140 ≤ h < 145`, `145 ≤ h < 150`, there are **already no gaps** — the numbers `140`, `145`, `150` are already the exact class boundaries, so do **not** add or subtract `0.5`!)*

Here is our model Grade 9 Mathematics test dataset for **40 students** (marks out of 60):

| Class Limits (Marks) | Class Boundaries | Class Width (`c`) | Midpoint (`x`) | Frequency (`f`) | `f × x` |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `10 – 19` | `9.5 – 19.5` | `10` | `14.5` | `4` | `58.0` |
| `20 – 29` | `19.5 – 29.5` | `10` | `24.5` | `8` | `196.0` |
| **`30 – 39`** *(Modal)* | **`29.5 – 39.5`** | **`10`** | **`34.5`** | **`14`** | **`483.0`** |
| `40 – 49` | `39.5 – 49.5` | `10` | `44.5` | `10` | `445.0` |
| `50 – 59` | `49.5 – 59.5` | `10` | `54.5` | `4` | `218.0` |
| **Total** | — | — | — | **$\sum f = 40$** | **$\sum fx = 1,400.0$** |

### 3.2 Histogram vs Bar Chart — Never Confuse the Two!

WAEC examiners test this contrast directly in both Paper 1 and Paper 2:

| Feature | **Bar Chart** | **Histogram** |
| :--- | :--- | :--- |
| **Type of data** | **Discrete** or **qualitative (categorical)** data (e.g. favourite drink, blood group, days of the week). | **Continuous grouped** numerical data (e.g. marks, heights, masses, waiting times). |
| **Spaces between bars** | **Equal gaps** separate neighbouring bars. | **Zero gaps** — adjacent bars **touch** tightly along the class boundaries. |
| **Horizontal axis** | Category labels (order can often be rearranged). | A **true continuous numerical scale** plotted with **class boundaries** in strict ascending order. |
| **What represents frequency?** | The **height** of each bar (all bars have arbitrary equal width). | The **area** of each bar (when all class widths are equal, height is directly proportional to frequency). |

### 3.3 Drawing a Histogram & Estimating the Mode Graphically

![Figure 1: Continuous grouped histogram of 40 Grade 9 test marks showing touching bars along class boundaries and diagonal cross-line modal estimation at 35.5](diagrams/figure_01_histogram_modal_estimation.png)

Study **Figure 1** carefully. Notice the small **zigzag (broken-axis) mark** between `0` and `9.5`: whenever the first class boundary does not start at `0`, draw a neat axis break so the horizontal scale stays honest without wasting blank paper.

To **estimate the Mode graphically** from any equal-width histogram:
1. Identify the **tallest bar** — this is the **modal class** (`29.5 – 39.5`, height `14`).
2. Draw a straight ruler line from the **top-left corner of the modal bar** `(29.5, 14)` to the **top of the right-hand neighbour** where it meets the modal bar `(39.5, 10)`.
3. Draw a second straight ruler line from the **top-right corner of the modal bar** `(39.5, 14)` to the **top of the left-hand neighbour** where it meets the modal bar `(29.5, 8)`.
4. Mark the **exact point where the two diagonal lines cross**.
5. From that crossing point, drop a **vertical dashed line straight down** to the horizontal axis and read off the **estimated mode** (`35.5` marks in Figure 1).

*(Notice why the estimated mode `35.5` is slightly to the **right** of the modal midpoint `34.5`: the bar on the right has frequency `10`, which is taller than the bar on the left with frequency `8`, so the peak of the distribution leans gently towards the higher-frequency neighbour!)*

### 3.4 Checking the Mode with the Algebraic Modal Interpolation Formula

By similar triangles inside the modal bar, the graphical cross-line construction ALWAYS lands at the exact value given by the **modal interpolation formula**:

$$M_o = L + \left(\frac{f_m - f_1}{(f_m - f_1) + (f_m - f_2)}\right) \times c = L + \left(\frac{d_1}{d_1 + d_2}\right) \times c$$

where:
- `L` = **lower class boundary** of the modal class (`29.5`),
- `f_m` = **frequency of the modal class** (`14`),
- `f_1` = **frequency of the class immediately before** the modal class (`8`; use `0` if the modal class is the very first class!),
- `f_2` = **frequency of the class immediately after** the modal class (`10`; use `0` if the modal class is the very last class!),
- `d₁ = f_m − f₁` and `d₂ = f_m − f₂`,
- `c` = **class width** of the modal class (`39.5 − 29.5 = 10`).

Applying the formula to **Figure 1** gives:

$$M_o = 29.5 + \frac{14 - 8}{(14 - 8) + (14 - 10)} \times 10 = 29.5 + \frac{6}{6 + 4} \times 10 = 29.5 + 6 = 35.5$$

It matches the graphical crossing point `35.5` **to the exact tenth**! And we can also estimate the grouped mean from the midpoint column:

$$\bar{x} = \frac{\sum fx}{\sum f} = \frac{1{,}400}{40} = 35.0\text{ marks}$$

---

## 4. Outliers (Extreme Values) & Their Effect on Averages (`B9.4.1.2.3`)

An **outlier** (also called an **extreme value**) is a score or measurement that sits far away from the main cluster of the dataset — either **much higher** (e.g. a company director's salary in a list of junior staff wages) or **much lower** (e.g. a score of `7%` from a student who fell ill halfway through a test where everyone else scored `66%–77%`).

![Figure 2: Paired dot plot of daily pocket money before and after adding one extreme high outlier (GHS 70), showing how the Mean shifts by +7.0 while the Median shifts by only +0.5 and the Mode stays unchanged](diagrams/figure_02_outlier_distortion_dotplot.png)

Look closely at **Figure 2**. Seven Grade 9 students in a study group bring daily pocket money (in `GH₵`) of `10, 12, 14, 14, 15, 16, 17`.
- **Before the outlier (`n = 7`):** Every measure agrees — **Mean = `GH₵ 14.00`**, **Median = `GH₵ 14.00`**, **Mode = `GH₵ 14`**, and **Range = `GH₵ 7`**.
- **After adding one extreme high outlier (`GH₵ 70`, `n = 8`):**

| Measure | Before Outlier (`n = 7`) | After Adding `GH₵ 70` (`n = 8`) | Change | Behaviour |
| :--- | :---: | :---: | :---: | :--- |
| **Mean** | `GH₵ 14.00` | **`GH₵ 21.00`** | **`+GH₵ 7.00` (`+50%`)** | **Heavily distorted** — pulled strongly toward the outlier (now higher than ALL 7 original students!). |
| **Median** | `GH₵ 14.00` | **`GH₵ 14.50`** | **`+GH₵ 0.50` (`+3.6%`)** | **Resistant** — barely moves because it depends only on the middle position, not on how extreme the ends are. |
| **Mode** | `GH₵ 14` | **`GH₵ 14`** | **`GH₵ 0.00` (`0%`)** | **Resistant** — completely unchanged unless the extreme value repeats more than the current mode. |
| **Range** | `GH₵ 7` | **`GH₵ 60`** | **`+GH₵ 53` (`8.6×` wider)** | **Severely inflated** — because $\text{Range} = \text{Max} - \text{Min}$ uses the two outermost extremes directly! |

### Golden Rule: Choosing the Most Representative Average

| Situation | Best Average to Report | Plain-English Reason |
| :--- | :--- | :--- |
| Data is **roughly symmetric with no extreme outliers** (e.g. normal class test scores). | **Mean** | Uses every single observation accurately without distortion. |
| Data is **skewed or contains one or more extreme outliers** (e.g. Ghanaian household incomes, land prices in Accra, workshop salaries). | **Median** | Not fooled by a single millionaire or one unusually low score; reflects the true "typical" middle person. |
| Data is **qualitative / categorical** or you want the **most popular size/item** (e.g. most popular shoe size or school uniform size to stock). | **Mode** | You cannot calculate a mean of "Blue" and "Green", and a shopkeeper needs the most demanded size! |

*(Quick direction check for exams: Adding a **high outlier** pulls the Mean **up** so $\text{Mean} > \text{Median}$; adding a **low outlier** pulls the Mean **down** so $\text{Mean} < \text{Median}$!)*

---

## 5. Selecting Data-Collection Methods, Survey Bias & Ethics (`B9.4.1.2.1`)

### 5.1 Choosing the Right Data-Collection Method

Before collecting data, match the **type of investigation** to the most appropriate collection tool:

| Method | Best Used When... | Typical Ghanaian Example | Main Caution |
| :--- | :--- | :--- | :--- |
| **Questionnaire** | Gathering opinions, preferences, or facts from **many people** quickly — especially **sensitive topics** needing anonymity. | Finding which teacher learners like best (`Q_918a06694c75`), or surveying 200 pupils on canteen meals. | Questions must be clear and neutral; low response rates if too long. |
| **Interview** | Exploring **detailed qualitative reasons** or working with respondents who prefer speaking in a local language rather than reading/writing. | Asking elders in a town about changes in rainfall patterns over 30 years. | Time-consuming; interviewer tone must stay neutral so respondents are not pressured. |
| **Observation** | Recording **actual behaviour or counts** directly without relying on people's memory or honesty. | Counting vehicles passing a junction per hour, or timing queue length at a school tap. | People may act differently if they notice they are being watched. |
| **Experiment** | Testing **cause and effect** under controlled conditions to measure numerical outcomes. | Comparing maize yield on two school-farm plots with and without compost. | Must keep all other conditions (soil, watering, sunlight) fair and identical. |
| **Secondary records (Database)** | Analysing **already-collected official statistics** over long periods or large regions. | Using Ghana Meteorological Agency rainfall records or Ghana Statistical Service census reports. | Always verify the source is credible, up to date, and matches your exact question. |

### 5.2 The Six NaCCA Bias & Ethics Pillars (`B9.4.1.2.1`)

Even with the right method, data becomes untrustworthy whenever **bias** creeps in. The NaCCA Grade 9 curriculum highlights **six critical factors** you must evaluate before and during every survey:

![Figure 3: Six NaCCA pillars for unbiased and ethical data collection showing the specific bias risk and practical classroom or community safeguard for each pillar](diagrams/figure_03_survey_bias_six_pillars.png)

Study **Figure 3** carefully — be ready to identify any pillar from a real-life story and write a concrete safeguard:

1. **Use of Language:** Avoid **leading** questions (*"Don't you agree our school canteen serves terrible food?"*), **loaded/emotional** words, or **ambiguous** terms (*"Do you study often?"* — what does *"often"* mean? Specify *"How many hours per week?"*). Keep wording plain, balanced, and neutral.
2. **Ethics:** Research must be **honest and respectful**. Always obtain **informed consent** (tell participants the true purpose and let them refuse without punishment), never **fabricate** (make up) answers to finish faster, and never **hide** results that disagree with what you hoped to find.
3. **Cost:** Collecting data from every single person in a city (a full **census**) costs too much money and paper. However, cutting costs the wrong way — such as surveying only your own street or only people with smartphones — creates **selection bias**. The smart safeguard is a **well-planned random sample** that fits your budget while still representing every group fairly.
4. **Time and Timing:** **When** you collect data can completely twist the numbers. Counting traffic only at 6:00 a.m. on Sunday underestimates busy weekday congestion; measuring household food spending only during Christmas week or surveying market attendance only on non-market days produces **timing bias**. Collect across normal days and representative hours.
5. **Privacy:** If learners must write their **full names** on a survey about teacher ratings, cheating, pocket money, or bullying, many will hide the truth out of fear of embarrassment or punishment. Safeguard privacy through **anonymity** (no names on forms, sealed collection box) and **confidentiality** (safe storage of records).
6. **Cultural Sensitivity:** Questions must respect **local customs, religious beliefs, age etiquette, and languages**. Handing out an English-only form in a community where many traders read Twi, Ewe, Ga, Dagbani, or Hausa excludes their voices. Asking invasive questions disrespectfully causes refusals or false answers. Translate clearly and follow respectful community greetings.

---

## 6. Step-by-Step Worked Examples

### Example 1 — Choosing the Best Data-Collection Method (`Q_918a06694c75`, Authentic Bank)
Madam Joyce wants to know which of the teachers in her school is liked best by most of the learners. Which of the following methods is most suitable for collecting the data: **A.** database, **B.** questionnaire, **C.** experiment, **D.** observation? Explain your choice using one NaCCA ethics/bias pillar.

**Solution:**
- **Correct answer:** **B. questionnaire**.
- **Reason:** Liking a teacher is a personal **opinion/preference** that cannot be discovered reliably by an experiment, an existing database, or mere observation. Using an **anonymous questionnaire** protects learners' **Privacy** (Pillar 5) so they can answer honestly without fearing punishment from any teacher.

---

### Example 2 — Matching Quantitative/Qualitative Data & Collection Methods
For each Ghanaian investigation below, state (i) whether the data is **quantitative** or **qualitative**, and (ii) the best **collection method**:
(a) Measuring how many minutes learners wait in line at the school borehole during break.
(b) Finding the favourite local dish of 150 JHS learners.
(c) Testing whether soaking bean seeds overnight helps them germinate faster than dry seeds.
(d) Comparing Ghana's national cocoa production tonnage over the past 10 years.

**Solution:**
- **(a)** **Quantitative (continuous)** — **Observation** (use a stopwatch directly at the borehole rather than guessing).
- **(b)** **Qualitative (categorical)** — **Questionnaire** (fast and uniform across 150 learners).
- **(c)** **Quantitative** — **Experiment** (controlled comparison keeping soil, light, and water identical).
- **(d)** **Quantitative** — **Secondary records / Database** (official COCOBOD / Ghana Statistical Service annual records).

---

### Example 3 — Fixing "Use of Language" Bias
A school prefect writes two questions for a study-habits survey:
- *Question 1:* "Don't you agree that Mathematics homework is far too heavy and stressful?"
- *Question 2:* "Do you read books regularly?"

Identify the language flaw in each question and rewrite both as unbiased questions.

**Solution:**
- **Question 1 flaw:** **Leading and loaded wording** (*"Don't you agree..."*, *"far too heavy and stressful"*) pushes respondents to say *"Yes"*.
  - **Neutral rewrite:** *"How would you rate the amount of Mathematics homework given each week? (Too light / Just right / Too heavy)"*
- **Question 2 flaw:** **Ambiguous wording** (*"regularly"* means daily to one pupil and once a month to another).
  - **Neutral rewrite:** *"How many days per week do you read non-textbook storybooks for at least 20 minutes? (0 / 1–2 / 3–4 / 5–7)"*

---

### Example 4 — Diagnosing All Other NaCCA Bias & Ethics Pillars
Identify the main NaCCA pillar violated in each scenario and state one fix:
(a) A student group has to hand in 50 surveys by Friday; having only 38, they invent 12 extra sheets themselves.
(b) A town council surveys opinions on a new market toll only at 11:00 a.m. on Tuesday when farmers are out on their farms.
(c) A clinic asks teenagers to write their full name and house address on a survey about mental stress.
(d) A researcher prints a community health questionnaire in English only in a village where most elders speak Dagbani.
(e) Because printing is costly, a researcher asks only her 15 classmates to represent the entire 600-student school.

**Solution:**
- **(a) Ethics** (fabrication of data) → Report honestly using the 38 genuine responses or request time to collect 12 real ones.
- **(b) Time and Timing** (timing bias) → Conduct surveys across multiple times (early morning, evening, and weekend/market days).
- **(c) Privacy** → Remove names and addresses so forms are strictly **anonymous**, and store results confidentially.
- **(d) Cultural Sensitivity** → Conduct respectful oral interviews or provide translated Dagbani forms with local approval.
- **(e) Cost** (convenience sampling driven by budget) → Select a **random sample** (e.g. 5 learners picked randomly from every class across B7–B9) within budget.

---

### Example 5 — Converting Class Limits to Boundaries, Width & Midpoints
Complete the continuous table properties for the grouped masses (in `kg`) of JHS learners: `35 – 39`, `40 – 44`, `45 – 49`, `50 – 54`.

**Solution:**
- Subtract `0.5` from each lower limit and add `0.5` to each upper limit:
  - `35 – 39` → Boundaries `34.5 – 39.5`, Width $c = 39.5 - 34.5 = 5$, Midpoint $x = (35 + 39) \div 2 = 37.0$.
  - `40 – 44` → Boundaries `39.5 – 44.5`, Width $c = 44.5 - 39.5 = 5$, Midpoint $x = (40 + 44) \div 2 = 42.0$.
  - `45 – 49` → Boundaries `44.5 – 49.5`, Width $c = 49.5 - 44.5 = 5$, Midpoint $x = (45 + 49) \div 2 = 47.0$.
  - `50 – 54` → Boundaries `49.5 – 54.5`, Width $c = 54.5 - 49.5 = 5$, Midpoint $x = (50 + 54) \div 2 = 52.0$.
*(Notice the common trap avoided: the class width is **5**, NOT $39 - 35 = 4$!)*

---

### Example 6 — Choosing Between a Bar Chart and a Histogram
State whether a **bar chart** or a **histogram** is more suitable for each dataset, giving one clear reason:
(a) Number of learners choosing each of 4 SHS tracks (General Science, Business, Visual Arts, Home Economics).
(b) Heights (in `cm`) of 60 athletes grouped into `150–159`, `160–169`, `170–179`, `180–189`.

**Solution:**
- **(a) Bar chart** — SHS tracks are **qualitative categories**, so bars must be separated by equal gaps.
- **(b) Histogram** — Heights are **continuous grouped numerical data**, so touching bars over class boundaries (`149.5–159.5`, etc.) correctly show a continuous scale.

---

### Example 7 — Interpreting the Continuous Grouped Histogram (Matches Figure 1)
From **Figure 1** (`40` Grade 9 Mathematics test marks grouped into `10–19`, `20–29`, `30–39`, `40–49`, `50–59` with frequencies `4, 8, 14, 10, 4`):
(a) State the modal class and its class boundaries.
(b) Find the percentage of learners who scored `40` marks or higher.

**Solution:**
- **(a)** Tallest bar has frequency `14`, so the **modal class** is `30 – 39` and its **class boundaries** are `29.5 – 39.5`.
- **(b)** Learners scoring `40` or higher are in classes `40–49` (`10`) and `50–59` (`4`):
$$\text{Count} = 10 + 4 = 14 \implies \text{Percentage} = \frac{14}{40} \times 100\% = 35\%$$

---

### Example 8 — Graphical & Algebraic Modal Estimation + Grouped Mean (Matches Figure 1)
Using **Figure 1**, (a) verify the graphical estimated mode (`35.5`) using the modal interpolation formula, and (b) calculate the estimated mean mark of the 40 learners.

**Solution:**
- **(a) Modal Estimation:** From Figure 1, modal class = `29.5 – 39.5`, so $L = 29.5$, $c = 10$, modal frequency `f_m = 14`, `f₁ = 8`, `f₂ = 10`.
  - `d₁ = 14 − 8 = 6` and `d₂ = 14 − 10 = 4`.
$$M_o = 29.5 + \frac{6}{6 + 4} \times 10 = 29.5 + \frac{6}{10} \times 10 = 29.5 + 6 = 35.5\text{ marks}$$
  - On Figure 1, the red diagonal cross-lines intersect at `(35.5, 11.6)` and drop straight down to `35.5`. Exact match!
- **(b) Estimated Grouped Mean:** Using midpoints `14.5, 24.5, 34.5, 44.5, 54.5`:
$$\sum fx = 4(14.5) + 8(24.5) + 14(34.5) + 10(44.5) + 4(54.5) = 58 + 196 + 483 + 445 + 218 = 1{,}400$$
$$\bar{x} = \frac{1{,}400}{40} = 35.0\text{ marks}$$

---

### Example 9 — Edge Case: Modal Class Is the VERY FIRST Class (`f₁ = 0`)
The waiting times (in minutes) of `28` customers at a mobile-money kiosk are grouped into continuous intervals:
`0 ≤ t < 5` (`f = 12`), `5 ≤ t < 10` (`f = 8`), `10 ≤ t < 15` (`f = 5`), `15 ≤ t < 20` (`f = 3`).
Estimate the modal waiting time.

**Solution:**
- Modal class is `0 ≤ t < 5`, so $L = 0$, $c = 5$, modal frequency `f_m = 12`, `f₂ = 8`.
- Because there is **no bar to the left** of the first class, set `f₁ = 0`!
- Thus `d₁ = 12 − 0 = 12` and `d₂ = 12 − 8 = 4`.
$$M_o = 0 + \frac{12}{12 + 4} \times 5 = \frac{12}{16} \times 5 = \frac{3}{4} \times 5 = 3.75\text{ minutes}$$
*(Graphically, the second diagonal connects the top-right corner `(5, 12)` to the origin `(0, 0)` on the left edge!)*

---

### Example 10 — Modal Estimation with Already-Continuous Intervals
The heights (`h`, in `cm`) of `40` JHS 3 students are recorded as:
`140 ≤ h < 145` (`f = 3`), `145 ≤ h < 150` (`f = 7`), `150 ≤ h < 155` (`f = 15`), `155 ≤ h < 160` (`f = 9`), `160 ≤ h < 165` (`f = 6`).
Estimate the modal height correct to 2 decimal places.

**Solution:**
- Intervals are already continuous (`145` meets `145`), so **no `±0.5` adjustment** is made.
- Modal class: `150 ≤ h < 155` → $L = 150$, $c = 5$, modal frequency `f_m = 15`, `f₁ = 7`, `f₂ = 9`.
- `d₁ = 15 − 7 = 8` and `d₂ = 15 − 9 = 6`.
$$M_o = 150 + \frac{8}{8 + 6} \times 5 = 150 + \frac{40}{14} = 150 + 2\frac{6}{7} \approx 152.86\text{ cm}$$

---

### Example 11 — High Outlier Distortion Proof (Matches Figure 2)
Seven students bring daily pocket money (in `GH₵`) of `10, 12, 14, 14, 15, 16, 17`. An eighth student brings `GH₵ 70` (extreme high outlier). Prove quantitatively how this outlier changes the **mean**, **median**, **mode**, and **range**.

**Solution:**
- **Before (`n = 7`, sum = `98`):**
  - Mean $= \frac{98}{7} = \text{GH₵ } 14.00$; Median (4th value) $= \text{GH₵ } 14.00$; Mode $= \text{GH₵ } 14$; Range $= 17 - 10 = \text{GH₵ } 7$.
- **After adding `70` (`n = 8`, sum $= 98 + 70 = 168$):**
  - New Mean $= \frac{168}{8} = \text{GH₵ } 21.00$ (**jumps by `+GH₵ 7.00`**, a `+50%` rise!).
  - New Median (average of 4th & 5th: `14` and `15`) $= (14 + 15) \div 2 = \text{GH₵ } 14.50$ (**shifts by only `+GH₵ 0.50`**).
  - New Mode $= \text{GH₵ } 14$ (**unchanged**).
  - New Range $= 70 - 10 = \text{GH₵ } 60$ (**inflates by `+GH₵ 53`**).

---

### Example 12 — Low Outlier Distortion Proof
Seven learners score `66, 68, 70, 70, 72, 74, 77` in an ICT quiz. An eighth learner who fell ill midway scores `7` (extreme low outlier). Compare the mean, median, mode, and range before and after including `7`.

**Solution:**
- **Before (`n = 7`, sum = `497`):**
  - Mean $= \frac{497}{7} = 71.0$; Median $= 70$; Mode $= 70$; Range $= 77 - 66 = 11$.
- **After adding `7` (`n = 8`, sorted: `7, 66, 68, 70, 70, 72, 74, 77`, sum $= 504$):**
  - New Mean $= \frac{504}{8} = 63.0$ (**pulled down sharply by `−8.0` marks** — below every single one of the original 7 students!).
  - New Median (average of 4th & 5th: `70` and `70`) $= 70.0$ (**0 change!**).
  - New Mode $= 70$ (**0 change!**).
  - New Range $= 77 - 7 = 70$ (**explodes from `11` to `70`**).

---

### Example 13 — Authentic 2024 BECE Paper 2 + Outlier Extension (`Q_d9e14b3e3500`)
The data shows the marks obtained by 10 students in a test: `7, 6, 10, 8, 4, 5, 7, 12, 6, 5`.
Find the: (a) range; (b) median; (c) mean.
**(d) Extension:** If an 11th student writes a bonus test and scores `29`, find the new mean, median, and range.

**Solution:**
First sort the 10 marks in ascending order: `4, 5, 5, 6, 6, 7, 7, 8, 10, 12` (sum $= 70$).
- **(a) Range** $= 12 - 4 = 8$.
- **(b) Median** (average of 5th and 6th values `6` and `7`) $= (6 + 7) \div 2 = 6.5$.
- **(c) Mean** $= \frac{70}{10} = 7.0$.
- **(d) With 11th mark `29`** (`n = 11`, sum $= 70 + 29 = 99$):
  - New Mean $= \frac{99}{11} = 9.0$ (`+2.0` jump).
  - New Median (6th value of 11) $= 7.0$ (only `+0.5` shift).
  - New Range $= 29 - 4 = 25$ (more than `3×` larger!).

---

### Example 14 — Low Outlier Pulling Down a Mean (`Q_ce0e621499c7`, BECE 1996 Paper 1)
The average (mean) mass of `4` boys is `45 kg`. When a fifth boy joins them, the average mass changes to `40 kg`. What is the mass of the fifth boy?

**Solution:**
- Total mass of the first `4` boys $= 4 \times 45 = 180\text{ kg}$.
- Total mass of all `5` boys $= 5 \times 40 = 200\text{ kg}$.
- Mass of the fifth boy $= 200 - 180 = 20\text{ kg}$.
*(Notice how one very light child of `20 kg` pulled the whole group's mean down by `5 kg`!)*

---

### Example 15 — Effect of Removing a Value (`Q_f4442ebb7570` & `Q_c4f20791f608`, Authentic Bank)
- **(a)** The mean of `6` numbers is `2.5`. When one number is taken out, the mean drops to `2.4`. Find the number taken out.
- **(b)** The mean of `10` numbers is `58`. One of the numbers is `40`. Find the mean of the remaining `9` numbers.

**Solution:**
- **(a)** Original sum $= 6 \times 2.5 = 15.0$; New sum $= 5 \times 2.4 = 12.0$; Removed value $= 15.0 - 12.0 = 3$. *(Removing a value above the mean pulls the mean down.)*
- **(b)** Original sum $= 10 \times 58 = 580$; Remaining sum $= 580 - 40 = 540$; New mean $= \frac{540}{9} = 60$. *(Removing a low value below the mean pushes the mean up!)*

---

### Example 16 — Single-Outlier Range Inflation (`Q_c73e4ef498a9`, Authentic Bank)
Find the range of the numbers `15, 7, 4, 9, 2, 5, 18, 33, 10, 5`, and show how much the range changes if the high outlier `33` is excluded.

**Solution:**
- **With `33`:** Maximum $= 33$, Minimum $= 2 \implies \text{Range} = 33 - 2 = 31$.
- **Without `33`:** Maximum $= 18$, Minimum $= 2 \implies \text{Range} = 18 - 2 = 16$.
- Removing just **one** extreme value cut the range almost in half (a drop of `15` units)!

---

### Example 17 — Real-World Decision: Mean vs Median for Accra Salaries
A small tech studio in Accra pays six junior staff monthly salaries (in `GH₵`) of `2,200; 2,400; 2,400; 2,500; 2,600; 2,800`, while the managing director earns `GH₵ 23,600`.
(a) Calculate the mean, median, and mode of all `7` salaries.
(b) Explain which average the studio should quote honestly to a new junior applicant.

**Solution:**
- **(a)** Total of all `7` salaries $= 2,200 + 2,400 + 2,400 + 2,500 + 2,600 + 2,800 + 23,600 = \text{GH₵ } 38,500$.
$$\text{Mean} = \frac{38{,}500}{7} = \text{GHS } 5{,}500.00$$
  - **Mean** $= \text{GH₵ } 5,500.00$.
  - **Median** (4th of 7 ordered values) $= \text{GH₵ } 2,500.00$.
  - **Mode** (appears twice) $= \text{GH₵ } 2,400.00$.
- **(b) Honest recommendation:** Quote the **Median (`GH₵ 2,500`)**! The director's `GH₵ 23,600` salary is a massive upper outlier that inflates the mean to `GH₵ 5,500` — nearly **double** what any junior staff member actually earns!

---

## 7. BECE-Shaped Exercises (8 Sections × 5 Questions = 40 Questions)

### Section 1 — Paper 1 Objective: Data-Collection Methods & the Six Bias/Ethics Pillars (`B9.4.1.2.1`)
*Choose the correct option A–D.*

1. *(Bank `Q_918a06694c75`)* Madam Joyce wants to know which of the teachers in her school is liked best by most of the learners. Which of the following methods is most suitable for collecting the data?
   A. database
   B. questionnaire
   C. experiment
   D. observation
2. A student writes on a school survey: *"Don't you agree that our library needs far more interesting storybooks?"* Which NaCCA bias factor is violated by this wording?
   A. Cost
   B. Time and timing
   C. Use of language
   D. Privacy
3. A town planner wants to measure normal weekday traffic on Kumasi High Street, but collects counts only at 6:30 a.m. on a Sunday morning. Which bias factor most strongly affects the data?
   A. Time and timing
   B. Cultural sensitivity
   C. Use of language
   D. Privacy
4. Which practice best protects **Privacy** when conducting a sensitive survey among JHS learners about exam anxiety or bullying?
   A. Requiring learners to write their full names and class numbers
   B. Interviewing each learner aloud in front of the class
   C. Using unsigned, anonymous questionnaires placed in a sealed box
   D. Posting each learner's response on the school noticeboard
5. A researcher needs 40 survey responses by evening. Having collected only 32 genuine forms, he fills in 8 imaginary forms himself. This is a direct breach of:
   A. Cost
   B. Ethics
   C. Time and timing
   D. Cultural sensitivity

### Section 2 — Paper 1 Objective: Continuous Grouped Data, Boundaries & Histograms (`B9.4.1.1.3`)

6. In a grouped frequency table of whole-number test marks, one class interval is written as `20 – 29`. What are its continuous **class boundaries**?
   A. `20 – 29`
   B. `19.5 – 29.5`
   C. `20.5 – 28.5`
   D. `19 – 30`
7. A frequency table groups shoe-repair times (rounded to the nearest minute) into classes `10 – 14`, `15 – 19`, `20 – 24`, `25 – 29`. What is the true **class width (`c`)** of each interval?
   A. `4`
   B. `4.5`
   C. `5`
   D. `10`
8. Which of the following statements is TRUE of a **histogram** but NOT a **bar chart**?
   A. Bars are separated by equal gaps.
   B. It is used strictly for qualitative categories like favourite colours.
   C. Adjacent bars touch tightly along continuous class boundaries with zero gaps.
   D. The horizontal order of the bars can be rearranged freely.
9. In a grouped table of heights (`cm`), the classes and frequencies are `140–149` (`f = 5`), `150–159` (`f = 13`), `160–169` (`f = 9`), `170–179` (`f = 3`). What is the **lower class boundary (`L`)** of the modal class?
   A. `149.5`
   B. `150.0`
   C. `159.5`
   D. `160.0`
10. A histogram has modal class `39.5 – 49.5` (class width `10`) with frequency `16`. The frequencies of the classes immediately before and after it are `10` and `12` respectively. What is the **estimated mode**?
    A. `43.5`
    B. `44.5`
    C. `45.5`
    D. `46.0`

### Section 3 — Paper 1 Objective: Outliers, Average Shifts & Spiral Review (`B9.4.1.2.3` + `[Review]`)

11. *(Bank `Q_ce0e621499c7`, BECE 1996)* The average mass of `4` boys is `45 kg`. When a fifth boy joins them, the average mass changes to `40 kg`. What is the mass of the fifth boy?
    A. `5 kg`
    B. `10 kg`
    C. `15 kg`
    D. `20 kg`
12. *(Bank `Q_f4442ebb7570`)* The mean of six numbers is `2.5`. When one of the numbers was taken out, the mean dropped to `2.4`. What is the value of the number taken out?
    A. `4`
    B. `5`
    C. `2`
    D. `3`
13. *(Bank `Q_c73e4ef498a9`)* Find the range of the numbers `15, 7, 4, 9, 2, 5, 18, 33, 10` and `5`.
    A. `31`
    B. `30`
    C. `18`
    D. `10`
14. **[Review — Bank `Q_aa609c9d52d8`, BECE 2010]** The scores of `10` students in an examination are `45, 12, 75, 81, 54, 51, 24, 67, 19` and `39`. What is the median of the scores?
    A. `39`
    B. `48`
    C. `51`
    D. `54`
15. **[Review — Bank `Q_47db633e7887`, BECE 2006]** Arrange the fractions $\frac{3}{4}$, $\frac{2}{3}$, $\frac{4}{5}$ in ascending order of magnitude.
    A. $\frac{3}{4},\; \frac{2}{3},\; \frac{4}{5}$
    B. $\frac{4}{5},\; \frac{2}{3},\; \frac{3}{4}$
    C. $\frac{4}{5},\; \frac{3}{4},\; \frac{2}{3}$
    D. $\frac{2}{3},\; \frac{3}{4},\; \frac{4}{5}$

### Section 4 — Paper 2 Structured: Reading Lesson Diagrams (Figures 1, 2 & 3)

16. Refer to **Figure 1** (Continuous Grouped Histogram of 40 test marks).
    (a) State the **modal class** (in class limits) and its **class boundaries**. `(2 marks)`
    (b) Verify from the bar heights that `40` students sat the test. `(1 mark)`
    (c) How many students scored `40` marks or higher, and what percentage of the class is this? `(2 marks)`
17. Refer to **Figure 1**. Explain step by step how the red diagonal lines inside the modal bar locate the estimated mode, and confirm the graphical reading (`35.5`) using the modal interpolation formula, clearly listing `L`, `f_m`, `f_1`, `f_2`, and `c`. `(4 marks)`
18. Refer to **Figure 2** (Paired Dot Plot of Daily Pocket Money).
    (a) Copy and complete the comparison of **Mean**, **Median**, **Mode**, and **Range** BEFORE and AFTER adding `GH₵ 70`. `(4 marks)`
    (b) In one plain sentence, state which average gives the most honest picture of a typical student's pocket money in Panel B and why. `(1 mark)`
19. Refer to **Figure 3** (Six NaCCA Pillars). A JHS 3 group wants to survey household monthly spending in their town. To finish quickly, they interview people face-to-face in **English only** at **10:00 a.m. on a Tuesday**, and write each person's **full name** at the top of the sheet. Identify **three** distinct NaCCA pillars from Figure 3 that are violated and give one practical safeguard for each. `(6 marks)`
20. Refer to **Figure 1**. Using the class midpoints (`14.5, 24.5, 34.5, 44.5, 54.5`) and bar frequencies (`4, 8, 14, 10, 4`), calculate the **estimated mean** mark of the class and compare it with the estimated mode (`35.5`). `(4 marks)`

### Section 5 — Paper 2 Structured: Survey Design, Bias Diagnosis & Ethics (`B9.4.1.2.1`)

21. For each investigation below, state (i) whether the data is **quantitative** or **qualitative**, and (ii) the best **data-collection method** with one brief reason:
    (a) Counting how many vehicles fail to stop at a zebra crossing outside your school between 7:00 a.m. and 8:00 a.m. `(2 marks)`
    (b) Finding out why some parents in a rural community prefer sending children to a nearby vocational institute. `(2 marks)`
22. Identify the **Use of language** flaw in each survey question below and rewrite it as a neutral, clear question:
    (a) *"Surely you support banning sugary drinks from our school compound, don't you?"* `(2 marks)`
    (b) *"Do you spend a lot of money on mobile data?"* `(2 marks)`
23. A student researcher wants to know the typical weekly food budget of families across Ghana. To save transport money, she surveys only `20` shoppers leaving an upscale supermarket in East Legon on **24 December (Christmas Eve)**.
    (a) Identify **two** distinct NaCCA bias factors distorting her findings. `(2 marks)`
    (b) Suggest two concrete improvements to make her survey fair and unbiased. `(2 marks)`
24. A school prefect is asked to survey JHS learners about cyberbullying on social media. Explain carefully how **Privacy** and **Ethics** (including **informed consent**) should guide how the survey is conducted and how the findings are shared. `(4 marks)`
25. **[Review — Bank `Q_e840a711cf78`, BECE 2012]** A printing machine prints `600` survey questionnaires in `3` hours.
    (a) How many questionnaires will the machine print in `5` hours at the same rate? `(2 marks)`
    (b) If each questionnaire costs `GH₵ 0.40` to print, find the total printing cost for the `5`-hour batch. `(2 marks)`

### Section 6 — Paper 2 Structured: Grouped Tables, Histograms & Modal Estimation (`B9.4.1.1.3`)

26. The heights (to the nearest `cm`) of `20` potted okra seedlings in a school garden are:
    `12, 16, 21, 22, 18, 26, 20, 14, 23, 19, 24, 17, 21, 27, 11, 22, 15, 20, 25, 23`.
    (a) Construct a grouped frequency table using classes `10 – 14`, `15 – 19`, `20 – 24`, `25 – 29`, showing **Class Limits**, **Class Boundaries**, **Midpoint**, and **Frequency**. `(3 marks)`
    (b) State the modal class and calculate the estimated mode using the modal interpolation formula. `(2 marks)`
27. The masses (to the nearest `kg`) of `50` bags of dried cocoa beans at a buying centre are grouped below:

    | Mass (`kg`) | `55 – 59` | `60 – 64` | `65 – 69` | `70 – 74` | `75 – 79` |
    | :--- | :---: | :---: | :---: | :---: | :---: |
    | **Frequency** | `5` | `11` | `17` | `13` | `4` |

    (a) Write down the continuous class boundaries for all five classes and state the class width `c`. `(2 marks)`
    (b) Use the modal interpolation formula to calculate the estimated modal mass of the cocoa bags. `(3 marks)`
28. The waiting times (`t`, in minutes) of `35` patients at a Kumasi community clinic are grouped as:
    `0 ≤ t < 10` (`f = 6`), `10 ≤ t < 20` (`f = 15`), `20 ≤ t < 30` (`f = 9`), `30 ≤ t < 40` (`f = 5`).
    (a) Explain in one sentence why you do **not** subtract or add `0.5` to find class boundaries here. `(1 mark)`
    (b) Calculate the estimated modal waiting time. `(3 marks)`
29. Copy and complete a two-column comparison stating **three** clear differences between a **Histogram** and a **Bar Chart**. `(3 marks)`
30. **[Review — Bank `Q_ced292a653d6`, Mock 2026 Paper 2]** The marks obtained by `20` students in a class examination are:
    `68, 42, 63, 57, 66, 54, 72, 58, 57, 73, 61, 54, 63, 45, 38, 40, 57, 58, 56, 48`.
    (a) Arrange the marks on an ordered **stem-and-leaf plot** and include a clear key. `(3 marks)`
    (b) State the **mode** and calculate the **median** of the distribution. `(2 marks)`

### Section 7 — Paper 2 Structured: Outlier Impact & Authentic BECE Averages (`B9.4.1.2.3`)

31. *(Bank `Q_d9e14b3e3500`, 2024 WAEC BECE Paper 2 + Outlier Extension)* The data shows the marks obtained by `10` students in a test: `7, 6, 10, 8, 4, 5, 7, 12, 6, 5`.
    (a) Find the **range**. `(1 mark)`
    (b) Find the **median**. `(2 marks)`
    (c) Calculate the **mean**. `(2 marks)`
    (d) An 11th student takes a bonus paper and scores `29`. Calculate the new mean, median, and range, and state which statistic was least affected. `(4 marks)`
32. *(Bank `Q_785fe543b030`, BECE 2004 Paper 2)* The following are the ages (in years) of members of a youth group: `8, 11, 8, 10, 6, 7, 3x, 11, 11`. If the mean age is `9` years, find:
    (a) the value of `x`; `(2 marks)`
    (b) the modal age; `(1 mark)`
    (c) the median age. `(2 marks)`
33. **Low Outlier Effect:** Six students in a Science quiz score `76, 78, 80, 80, 82, 84`. A seventh student who arrived late due to heavy rain scores `10`.
    (a) Calculate the mean, median, mode, and range **before** including `10`. `(2 marks)`
    (b) Recalculate the mean, median, mode, and range **after** including `10`. `(3 marks)`
    (c) State which average best represents typical class performance and why. `(1 mark)`
34. *(Bank `Q_6bb7a39b05e5` & `Q_b1eba80c1ce8`, BECE 2017)* The number of pupils who attended hospital from eight classes on a particular day are: `1, 5, 3, 1, 7, 5, 1, 1`.
    (a) Find the **mode**, **median**, and **mean** of the distribution. `(3 marks)`
    (b) Explain in one clear sentence why the mean (`3`) is higher than both the mode (`1`) and the median (`2`). `(2 marks)`
35. **[Review — Bank `Q_f45081cd55df`, BECE 2021]** The median of the ordered numbers `9, 10, 12, x, 20, 25` is `14`.
    (a) Find the value of `x`. `(2 marks)`
    (b) Using your value of `x`, calculate the **mean** of all six numbers (give your answer as an exact mixed number and correct to 2 decimal places). `(2 marks)`

### Section 8 — Paper 2 Structured: Integrated Ghanaian Data Investigations & Spiral Review

36. **Workshop Wages Audit (Accra):** Five tailoring apprentices earn monthly stipends of `GH₵ 900`, `GH₵ 950`, `GH₵ 1,000`, `GH₵ 1,000`, and `GH₵ 1,150`, while the master tailor earns `GH₵ 7,000`.
    (a) Calculate the **mean**, **median**, **mode**, and **range** of all `6` monthly earnings. `(4 marks)`
    (b) Recalculate the **mean** and **range** for the `5` apprentices alone (excluding the master tailor). `(2 marks)`
    (c) Which average honestly reflects what a new apprentice can expect to earn? `(1 mark)`
37. **First-Class Modal Estimation (School Bus Lateness):** The arrival lateness (`t`, in minutes) of `40` pupils on a rainy morning is recorded below:
    `0 ≤ t < 5` (`f = 16`), `5 ≤ t < 10` (`f = 12`), `10 ≤ t < 15` (`f = 8`), `15 ≤ t < 20` (`f = 4`).
    (a) State the modal class and the value of `f_1` (the frequency before the modal class). `(1 mark)`
    (b) Use the modal interpolation formula to calculate the estimated modal lateness. `(3 marks)`
    (c) What percentage of the `40` pupils were at least `10` minutes late? `(2 marks)`
38. **[Review — Bank `Q_c4f20791f608` / `Q_569010ba5cbe` & `Q_8d36db858a03`]**
    (a) The mean of `10` numbers is `58`. One of the numbers is `40`. Find the mean of the remaining `9` numbers. `(2 marks)`
    (b) Amina scored an average of `53` in French and Mathematics. If she scored `50` in Science and `60` in Social Studies, find her mean score across all `4` subjects. `(2 marks)`
39. **[Review — Bank `Q_2021f701b90b`, Mock 2026 Paper 2]** The following ordered data were collected from an interview: `2, 3, (4m − 3), (3m + 1), 11, 13`.
    (a) If the median in ascending order is `6`, find the value of `m`. `(2 marks)`
    (b) Substitute your value of `m` to write all `6` values, verify they are in ascending order, and state the **range**. `(2 marks)`
40. **[Review — Bank `Q_f1192b6dfda4` (BECE 2018) & `Q_92fbaebcc0eb` (BECE 2004)]**
    (a) Calculate the mean mark of the `11` test scores `10, 4, 1, 4, 3, 3, 2, 1, 1, 7, 8`. `(2 marks)`
    (b) The temperatures (in `°C`) recorded in `10` European cities are `−4, 5, 2, 0, −6, −4, 3, −6, −4, 7`. Find the **modal temperature** and the **range**. `(2 marks)`

---

## 8. Complete Worked Solutions & Marking Scheme

### Sections 1–3 — Paper 1 Objective Keys (with Reasons)

1. **B (`questionnaire`)** — Personal preferences of many learners are best gathered via an anonymous questionnaire.
2. **C (`Use of language`)** — *"Don't you agree..."* and *"far too interesting"* are leading/loaded wording that pushes respondents toward *"Yes"*.
3. **A (`Time and timing`)** — Sunday 6:30 a.m. is quiet and unrepresentative of busy weekday traffic.
4. **C (`Using unsigned, anonymous questionnaires placed in a sealed box`)** — Anonymity prevents answers from being traced back to individuals.
5. **B (`Ethics`)** — Fabricating (making up) data violates research honesty and ethical conduct.
6. **B (`19.5 – 29.5`)** — Subtract `0.5` from lower limit (`20 − 0.5 = 19.5`) and add `0.5` to upper limit (`29 + 0.5 = 29.5`).
7. **C (`5`)** — Class boundaries of `15 – 19` are `14.5 – 19.5`, so $c = 19.5 - 14.5 = 5$.
8. **C (`Adjacent bars touch tightly along continuous class boundaries with zero gaps`)** — Histograms represent continuous scales with touching bars; bar charts have gaps.
9. **A (`149.5`)** — Highest frequency is `13` (class `150 – 159`), whose lower class boundary is $150 - 0.5 = 149.5$.
10. **C (`45.5`)** — `d₁ = 16 − 10 = 6`, `d₂ = 16 − 12 = 4`; Estimated mode $= 39.5 + \frac{6}{10} \times 10 = 39.5 + 6 = 45.5$.
11. **D (`20 kg`)** — Total for 4 boys $= 4 \times 45 = 180\text{ kg}$; total for 5 boys $= 5 \times 40 = 200\text{ kg}$; 5th boy $= 200 - 180 = 20\text{ kg}$.
12. **D (`3`)** — Original sum $= 6 \times 2.5 = 15$; new sum $= 5 \times 2.4 = 12$; removed value $= 15 - 12 = 3$.
13. **A (`31`)** — $\text{Range} = \text{Max} - \text{Min} = 33 - 2 = 31$.
14. **B (`48`)** — `[Review]` Ordered scores: `12, 19, 24, 39, 45, 51, 54, 67, 75, 81`; median $= (45 + 51) \div 2 = 48$.
15. **D ($\frac{2}{3},\; \frac{3}{4},\; \frac{4}{5}$)** — `[Review]` Over LCM `60`: $\frac{2}{3} = \frac{40}{60}$, $\frac{3}{4} = \frac{45}{60}$, $\frac{4}{5} = \frac{48}{60}$.

### Section 4 — Solutions (Figures 1, 2 & 3)

16. (a) Modal class = `30 – 39` `(1 mark)`; class boundaries = `29.5 – 39.5` `(1 mark)`.
    (b) Total students $= 4 + 8 + 14 + 10 + 4 = 40$ `(1 mark)`.
    (c) Scored `40` or higher $= 10 + 4 = 14$ students `(1 mark)`; percentage $= \frac{14}{40} \times 100\% = 35\%$ `(1 mark)`.
17. Graphical method: join top-left corner of modal bar `(29.5, 14)` to right neighbour top `(39.5, 10)`, join top-right corner `(39.5, 14)` to left neighbour top `(29.5, 8)`, and drop a vertical dashed line from the crossing point `(35.5, 11.6)` to read `35.5` `(2 marks)`.
    Formula check: $L = 29.5$, `f_m = 14`, `f₁ = 8`, `f₂ = 10`, $c = 10 \implies$ `d₁ = 6`, `d₂ = 4` `(1 mark)`;
    $$M_o = 29.5 + \frac{6}{6 + 4} \times 10 = 29.5 + 6 = 35.5\text{ marks}\quad (1\text{ mark})$$
18. (a) Mean: `GH₵ 14.00 → GH₵ 21.00` (`+7.00`) `(1 mark)`; Median: `GH₵ 14.00 → GH₵ 14.50` (`+0.50`) `(1 mark)`; Mode: `GH₵ 14 → GH₵ 14` (`0`) `(1 mark)`; Range: `GH₵ 7 → GH₵ 60` (`+53`) `(1 mark)`.
    (b) The **Median (`GH₵ 14.50`)** is the most honest typical value because it is resistant to the extreme `GH₵ 70` outlier, whereas the mean (`GH₵ 21.00`) exceeds all seven original students `(1 mark)`.
19. Three violated pillars + safeguards `(2 marks each)`:
    - **Cultural Sensitivity** (English-only interviews exclude non-English-speaking residents) → Translate questions or conduct interviews in local languages respectfully.
    - **Time & Timing** (Tuesday 10:00 a.m. misses workers, traders, and farmers away from home) → Interview across evenings, early mornings, and weekends.
    - **Privacy** (writing full names on household income sheets discourages honest answers) → Use anonymous forms without names and keep records confidential.
20. $\sum fx = 4(14.5) + 8(24.5) + 14(34.5) + 10(44.5) + 4(54.5) = 58 + 196 + 483 + 445 + 218 = 1,400$ `(2 marks)`.
    Estimated mean $= \frac{1,400}{40} = 35.0$ marks `(1 mark)`, very close to the estimated mode (`35.5` marks) because the histogram is nearly symmetric `(1 mark)`.

### Section 5 — Solutions (Survey Design, Bias & Ethics)

21. (a) **Quantitative (discrete)** — **Observation** (counting vehicles directly on-site avoids memory errors) `(2 marks)`.
    (b) **Qualitative** — **Interview** (allows open follow-up explanations in the parents' preferred local language) `(2 marks)`.
22. (a) Flaw: **Leading question** (*"Surely you support... don't you?"*) `(1 mark)`. Neutral rewrite: *"Do you think sugary drinks should be permitted or banned on the school compound?"* `(1 mark)`.
    (b) Flaw: **Ambiguous wording** (*"a lot of money"* means different amounts to different people) `(1 mark)`. Neutral rewrite: *"Approximately how much (in GH₵) do you spend on mobile data in a typical week?"* `(1 mark)`.
23. (a) **Cost / Selection bias** (picking only 20 wealthy shoppers in East Legon to save travel cost) and **Time and Timing** (Christmas Eve holiday shopping is abnormally high) `(2 marks)`.
    (b) Sample households randomly across multiple regions and income groups (urban and rural), and collect data during an ordinary non-festive week `(2 marks)`.
24. **Privacy:** Use anonymous questionnaires (no names, emails, or class seat numbers), sealed return boxes, and strict confidentiality when storing responses `(2 marks)`.
    **Ethics:** Explain the study's purpose clearly and obtain **informed consent** (making participation voluntary), never fabricate or alter answers, and report findings honestly in summary form only `(2 marks)`.
25. `[Review]` (a) Rate $= \frac{600}{3} = 200$ questionnaires/hour; in `5` hours $= 200 \times 5 = 1,000$ questionnaires `(2 marks)`.
    (b) Total printing cost $= 1,000 \times 0.40 = \text{GH₵ } 400.00$ `(2 marks)`.

### Section 6 — Solutions (Grouped Tables, Histograms & Modal Estimation)

26. (a) Grouped table for the 20 seedling heights `(3 marks)`:
    - `10 – 14`: boundaries `9.5 – 14.5`, midpoint `12.0`, frequency `3` (`11, 12, 14`).
    - `15 – 19`: boundaries `14.5 – 19.5`, midpoint `17.0`, frequency `5` (`15, 16, 17, 18, 19`).
    - `20 – 24`: boundaries `19.5 – 24.5`, midpoint `22.0`, frequency `9` (`20, 20, 21, 21, 22, 22, 23, 23, 24`).
    - `25 – 29`: boundaries `24.5 – 29.5`, midpoint `27.0`, frequency `3` (`25, 26, 27`). *(Check: $3 + 5 + 9 + 3 = 20$.)*
    (b) Modal class = `20 – 24` ($L = 19.5$, $c = 5$, `f_m = 9`, `f₁ = 5`, `f₂ = 3` → `d₁ = 4`, `d₂ = 6`) `(1 mark)`.
    $$M_o = 19.5 + \frac{4}{4 + 6} \times 5 = 19.5 + 2.0 = 21.5\text{ cm}\quad (1\text{ mark})$$
27. (a) Class boundaries: `54.5 – 59.5`, `59.5 – 64.5`, `64.5 – 69.5`, `69.5 – 74.5`, `74.5 – 79.5` `(1 mark)`; class width $c = 59.5 - 54.5 = 5\text{ kg}$ `(1 mark)`.
    (b) Modal class: `65 – 69` ($L = 64.5$, `f_m = 17`, `f₁ = 11`, `f₂ = 13` → `d₁ = 6`, `d₂ = 4`) `(1 mark)`.
    $$M_o = 64.5 + \frac{6}{6 + 4} \times 5 = 64.5 + 3.0 = 67.5\text{ kg}\quad (2\text{ marks})$$
28. (a) The intervals (`0 ≤ t < 10`, `10 ≤ t < 20`, ...) already join seamlessly with no gap between upper and next lower values, so the stated endpoints are already exact class boundaries `(1 mark)`.
    (b) Modal class: `10 ≤ t < 20` ($L = 10$, $c = 10$, `f_m = 15`, `f₁ = 6`, `f₂ = 9` → `d₁ = 9`, `d₂ = 6`) `(1 mark)`.
    $$M_o = 10 + \frac{9}{9 + 6} \times 10 = 10 + \frac{9}{15} \times 10 = 10 + 6 = 16.0\text{ minutes}\quad (2\text{ marks})$$
29. Three valid differences `(1 mark each)`:
    1. **Bar spacing:** Histogram bars touch with zero gaps; Bar Chart bars have equal spaces between them.
    2. **Data type:** Histogram displays continuous grouped numerical data; Bar Chart displays discrete or categorical (qualitative) data.
    3. **Horizontal axis & meaning:** Histogram uses an ordered continuous class-boundary scale where bar **area** represents frequency; Bar Chart uses category labels where bar **height** represents frequency.
30. `[Review]` (a) Ordered stem-and-leaf plot `(3 marks — 2 for ordered leaves, 1 for key)`:
    - `3 | 8`
    - `4 | 0, 2, 5, 8`
    - `5 | 4, 4, 6, 7, 7, 7, 8, 8`
    - `6 | 1, 3, 3, 6, 8`
    - `7 | 2, 3`
    - **Key:** `3 | 8` means `38` marks *(count check: $1 + 4 + 8 + 5 + 2 = 20$)*.
    (b) **Mode** $= 57$ (appears 3 times) `(1 mark)`. **Median** (average of 10th and 11th values, which are both `57`) $= (57 + 57) \div 2 = 57$ `(1 mark)`.

### Section 7 — Solutions (Outliers & Authentic BECE Averages)

31. Ordered marks (`n = 10`): `4, 5, 5, 6, 6, 7, 7, 8, 10, 12` (sum $= 70$).
    (a) Range $= 12 - 4 = 8$ `(1 mark)`.
    (b) Median $= (6 + 7) \div 2 = 6.5$ `(2 marks)`.
    (c) Mean $= \frac{70}{10} = 7.0$ `(2 marks)`.
    (d) With `29` (`n = 11`, sum $= 99$): New Mean $= \frac{99}{11} = 9.0$ (`+2.0`) `(1 mark)`; New Median (6th value) $= 7.0$ (`+0.5`) `(1 mark)`; New Range $= 29 - 4 = 25$ (`+17`) `(1 mark)`. The **median** changed least `(1 mark)`.
32. (a) Sum $= 8 + 11 + 8 + 10 + 6 + 7 + 3x + 11 + 11 = 72 + 3x$; since mean is `9`, $(72 + 3x) \div 9 = 9 \implies 72 + 3x = 81 \implies 3x = 9 \implies x = 3$ `(2 marks)`.
    (b) Since $3x = 9$, ordered ages are `6, 7, 8, 8, 9, 10, 11, 11, 11`. **Modal age** $= 11\text{ years}$ (appears 3 times) `(1 mark)`.
    (c) **Median age** (5th of 9 values) $= 9\text{ years}$ `(2 marks)`.
33. (a) Before (`n = 6`, sum $= 480$): Mean $= 80$, Median $= (80 + 80) \div 2 = 80$, Mode $= 80$, Range $= 84 - 76 = 8$ `(2 marks)`.
    (b) After adding `10` (`n = 7`, sorted: `10, 76, 78, 80, 80, 82, 84`, sum $= 490$): Mean $= \frac{490}{7} = 70$ (`−10`) `(1 mark)`; Median (4th value) $= 80$ (`0` change) and Mode $= 80$ (`0` change) `(1 mark)`; Range $= 84 - 10 = 74$ (`+66`) `(1 mark)`.
    (c) **Median** (or Mode `80`) best represents the class because `10` is a low outlier that artificially drags the mean down to `70` `(1 mark)`.
34. (a) Ordered counts (`n = 8`, sum $= 24$): `1, 1, 1, 1, 3, 5, 5, 7`.
    - **Mode** $= 1$ `(1 mark)`; **Median** $= (1 + 3) \div 2 = 2$ `(1 mark)`; **Mean** $= \frac{24}{8} = 3$ `(1 mark)`.
    (b) Most classes had only `1` hospital visit, so the higher values (`5, 5, 7`) act as upper extreme pulls that drag the **mean** upward above both the mode and median `(2 marks)`.
35. `[Review]` (a) Median of 6 ordered values $= (12 + x) \div 2 = 14 \implies 12 + x = 28 \implies x = 16$ `(2 marks)`.
    (b) Sum $= 9 + 10 + 12 + 16 + 20 + 25 = 92 \implies \text{Mean} = \frac{92}{6} = \frac{46}{3} = 15\frac{1}{3} \approx 15.33$ `(2 marks)`.

### Section 8 — Solutions (Integrated Investigations & Spiral Review)

36. (a) All `6` workers (`900, 950, 1000, 1000, 1150, 7000`, sum $= \text{GH₵ } 12,000$):
    - **Mean** $= \frac{12,000}{6} = \text{GH₵ } 2,000.00$ `(1 mark)`; **Median** $= (1,000 + 1,000) \div 2 = \text{GH₵ } 1,000.00$ `(1 mark)`; **Mode** $= \text{GH₵ } 1,000.00$ `(1 mark)`; **Range** $= 7,000 - 900 = \text{GH₵ } 6,100.00$ `(1 mark)`.
    (b) Five apprentices only (sum $= \text{GH₵ } 5,000$): **Mean** $= \frac{5,000}{5} = \text{GH₵ } 1,000.00$ `(1 mark)`; **Range** $= 1,150 - 900 = \text{GH₵ } 250.00$ `(1 mark)`.
    (c) **Median (`GH₵ 1,000`)** (or Mode `GH₵ 1,000`), because the master tailor's `GH₵ 7,000` income doubles the mean misleadingly to `GH₵ 2,000` `(1 mark)`.
37. (a) Modal class $= 0 \le t < 5$; since it is the first class, `f₁ = 0` `(1 mark)`.
    (b) $L = 0$, $c = 5$, `f_m = 16`, `f₁ = 0`, `f₂ = 12` → `d₁ = 16`, `d₂ = 4` `(1 mark)`.
    $$M_o = 0 + \frac{16}{16 + 4} \times 5 = \frac{16}{20} \times 5 = 4.0\text{ minutes}\quad (2\text{ marks})$$
    (c) Pupils at least `10` minutes late $= 8 + 4 = 12$; Percentage $= \frac{12}{40} \times 100\% = 30\%$ `(2 marks)`.
38. `[Review]` (a) Total of 10 numbers $= 10 \times 58 = 580$; remaining 9 sum $= 580 - 40 = 540$; new mean $= \frac{540}{9} = 60$ `(2 marks)`.
    (b) Total of 4 subjects $= (2 \times 53) + 50 + 60 = 106 + 110 = 216$; Mean $= \frac{216}{4} = 54$ `(2 marks)`.
39. `[Review]` (a) Middle values are 3rd and 4th: $[(4m - 3) + (3m + 1)] \div 2 = 6 \implies 7m - 2 = 12 \implies 7m = 14 \implies m = 2$ `(2 marks)`.
    (b) Substituting $m = 2$: $4(2) - 3 = 5$ and $3(2) + 1 = 7$, giving `2, 3, 5, 7, 11, 13` (strictly ascending ✓); **Range** $= 13 - 2 = 11$ `(2 marks)`.
40. `[Review]` (a) Sum $= 10 + 4 + 1 + 4 + 3 + 3 + 2 + 1 + 1 + 7 + 8 = 44$; Mean $= \frac{44}{11} = 4$ `(2 marks)`.
    (b) **Modal temperature** $= -4^\circ\text{C}$ (appears 3 times) `(1 mark)`; **Range** $= 7 - (-6) = 13^\circ\text{C}$ `(1 mark)`.

---

*Lesson prepared under `Mathematics/Rules.md` — plain British English, LaTeX-typeset equations, 300 DPI TikZ figures, and full statistical workings verified computationally.*
