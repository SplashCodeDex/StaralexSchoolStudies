# Strand 1: Number
## Sub-strand 4: Ratios and Proportions
### Lesson 2: Taxes (VAT/NHIL), Asset Depreciation, Insurance, and SSNIT Contributions & Benefits

---

## 1. Curriculum Standard, Scope, and Question Bank Coverage

- **Strand:** 1 — Number
- **Sub-strand:** 4 — Number: Ratios and Proportion
- **Content Standard:** `B9.1.4.1` — Apply the understanding of ratio, rate, and proportions to solve problems that involve rates, ratios, and proportional reasoning and use it to solve real-world mathematical problems.
- **Indicators Covered:**
  - **B9.1.4.1.2** — Use proportional relationships to solve multi-step ratio and percent problems, including simple interest, discount, commission, taxes (VAT, NHIL, income/property tax), asset depreciation, and insurance.
  - **B9.1.4.1.3** — Use knowledge of rates and proportional reasoning to solve problems involving SSNIT contributions and benefits under the **National Pensions Act, 2008 (Act 766)** and **PNDC Law 247**.
- **How this builds on Lesson 1:** Lesson 1 (`Lesson_01_Ratios_Proportion_and_Financial_Maths`) covered simplifying ratios, sharing in ratios, direct/inverse proportion, speed, pump rates, and basic hourly wages. This lesson completes Strand 1 for Grade 9 by tackling **commercial percentages, government taxes, insurance, asset depreciation, and Ghana's SSNIT pension system**.
- **Honest BECE Question Bank Coverage (`catalog.db` audit):**
  - Across Sub-strand `Number: Ratios and Proportion` (`B7–B9.1.4.1`), `280` questions are currently tagged (`58` under `B9.1.4.1.2` and `9` under `B9.1.4.1.3`, though the `9` items under `B9.1.4.1.3` are rate/speed questions already used in Lesson 1).
  - Searching the entire `3,410`-question Mathematics bank confirms strong authentic coverage for **Simple Interest (`20+` items)**, **Commission (`12` items)**, and **Discount (`10+` items)**, light authentic coverage for **VAT (`2` items: `Q_7006524e60c3`, `Q_7c5727cb56e9`)**, **Income/Property Tax (`1` item: `Q_d0b5787074a1`)**, and **Insurance (`1` item: `Q_d17876c24067`)**, and **`0` authentic bank items** for **NHIL**, **Asset Depreciation**, and **SSNIT** (because these three topics were newly introduced under the NaCCA Common Core Programme).
  - Accordingly, this lesson integrates **18 authentic BECE/mock bank items** (including flagging and correcting a scraped bank key error on `Q_af38bf6bf65f`) and fills the NHIL, Depreciation, and SSNIT syllabus gaps with authentic NaCCA-aligned questions to meet the full **`8 × 5 = 40` exercise quota**.
- **Exercise Quota:** **8 exercise sections × 5 questions = 40 questions** (`15` Paper 1 Objective MCQs + `25` Paper 2 Structured questions with `[marks]`), including **`12.5%` spiral review (`5/40` questions tagged `[Review]`)** from earlier Grade 9 Strand 1 lessons, plus complete step-by-step worked solutions.

---

## 2. Preamble — How Percentages Run Everyday Money in Ghana

Every time someone buys a television at Makola or Melcom, pays a monthly bill, saves money at a bank, buys car insurance, or receives a monthly payslip in Ghana, **percentages** are working quietly behind the scenes.

Look at a typical Ghanaian shop receipt or payslip:
- A shopkeeper marks a fridge at $\text{GH₵}\,4{,}000.00$, then the government adds **VAT** ($12.5\%$ or $15\%$) and **NHIL** ($2.5\%$) before you pay at the till.
- A brand-new phone bought for $\text{GH₵}\,1{,}800.00$ loses value every year through wear and tear (**depreciation**).
- A worker receiving a basic salary of $\text{GH₵}\,3{,}000.00$ has **$5.5\%$** deducted automatically for **SSNIT** while their employer adds another **$13.0\%$** on top so the worker will have a monthly pension at age $60$.

Every single problem in this lesson rests on **one golden proportional principle**:

> **The $100\%$ Anchor Rule:** Always ask yourself, *"What quantity represents **$100\%$**?"*
> - For **Simple Interest**, $100\%$ is the **Principal** (original money saved or borrowed).
> - For **Discount**, $100\%$ is the **Marked Price** (original price tag before discount).
> - For **Commission**, $100\%$ is the **Total Sales** (value of goods sold).
> - For **VAT / NHIL**, $100\%$ is the **Basic (Tax-Exclusive) Cost** — *never* the tax-inclusive price!
> - For **Insurance**, $100\%$ is the **Insured Value** of the house, car, or shop.
> - For **SSNIT**, $100\%$ is the worker's **Basic Monthly Salary** (for contributions) or **Average Best 3 Years' Salary** (for pension benefits).

Once you know what $100\%$ is, **every forward problem** multiplies by a fraction over $100$, and **every reverse problem** divides by the corresponding percentage!

### Words to Know First (Plain-English Financial Glossary)

| Term | Plain-English Meaning | Everyday Ghanaian Example |
| :--- | :--- | :--- |
| **Principal ($P$)** | The original sum of money deposited, invested, or borrowed. | Saving $\text{GH₵}\,4{,}500.00$ in a bank account. |
| **Interest ($I$)** | Extra money earned on savings, or charged on a loan. | Earning $\text{GH₵}\,135.00$ extra per year on savings. |
| **Per annum (p.a.)** | **"Per year"** (from Latin *annus* = year). Time $T$ MUST be in years! | $8\text{ months} = \frac{8}{12} = \frac{2}{3}\text{ year}$. |
| **Total Amount ($A$)** | Principal plus total interest: $A = P + I$. | $\text{GH₵}\,4{,}500 + \text{GH₵}\,675 = \text{GH₵}\,5{,}175$. |
| **Marked price** | The original price printed on the shop's price tag. | A textbook marked at $\text{GH₵}\,150.00$. |
| **Discount** | Money taken **off** the marked price to attract buyers. | $10\%$ off $\text{GH₵}\,150.00$ saves $\text{GH₵}\,15.00$. |
| **Commission** | A percentage fee paid to an agent or salesperson for making sales (or a bank fee for transferring money). | Earning $5\%$ on $\text{GH₵}\,68{,}000$ car sales. |
| **Tax** | Compulsory money paid to the government to fund roads, schools, hospitals, and public services. | VAT, NHIL, GETFund, income tax, property tax. |
| **VAT** | **Value Added Tax** — a consumption tax added to the basic cost of goods and services. | $12.5\%$ (NaCCA syllabus) or $15\%$ (recent papers) — *always use the rate stated in the question!* |
| **VAT-exclusive** | The **basic price before VAT** is added ($100\%$). | Basic cost of a deep freezer $= \text{GH₵}\,600.00$. |
| **VAT-inclusive** | The **final price after VAT** has been added ($100\% + \text{VAT rate}$). | Final till price $= \text{GH₵}\,690.00$ ($115\%$). |
| **NHIL** | **National Health Insurance Levy** — a **$2.5\%$** levy charged in Ghana to fund the National Health Insurance Scheme (NHIS). | $2.5\%$ of $\text{GH₵}\,2{,}400 = \text{GH₵}\,60.00$. |
| **Asset** | A valuable item owned by a person or business (phone, car, machine, building). | A school bus bought for $\text{GH₵}\,320{,}000.00$. |
| **Depreciation** | The **loss in value** of an asset over time due to use, age, or newer models coming out. | A $\text{GH₵}\,10{,}000$ machine dropping to $\text{GH₵}\,8{,}000$. |
| **Book value** | The remaining value of an asset at the end of a given year after deducting depreciation. | Value after Year 2 $= \text{GH₵}\,6{,}400.00$. |
| **Insurance** | A protection contract: you pay a small regular fee so the insurer pays out if fire, theft, or accident happens. | Insuring a shop against fire damage. |
| **Premium** | The fee paid by the customer to the insurance company (usually a percentage of the insured value). | Paying $5\%$ of $\text{GH₵}\,600{,}000 = \text{GH₵}\,30{,}000$. |
| **SSNIT** | **Social Security and National Insurance Trust** — Ghana's statutory public pension scheme for workers. | Mandatory deductions under **Act 766** (formerly **PNDC Law 247**). |
| **Pension right (%)** | The percentage of your average best 3 years' salary that SSNIT pays you each year after retirement. | $20$ years under Act 766 gives $43.125\%$. |

---

## 3. Simple Interest, Discounts, and Commissions (`B9.1.4.1.2`)

### 3.1 Simple Interest

When money is saved or borrowed at **simple interest**, the bank calculates interest **only on the original Principal ($P$)** every single year. That means the interest added each year is **strictly equal**!

![Figure 1: Simple interest timeline bar model showing equal annual interest slices added to the Principal](diagrams/simple_interest_amount_bar.png)

Look at **Figure 1** above. A deposit of $P = \text{GH₵}\,4{,}500.00$ at $R = 3\%$ per annum earns exactly $3\% \times 4{,}500 = \text{GH₵}\,135.00$ every year. After $3$ years, the interest is $3 \times 135 = \text{GH₵}\,405.00$. After $5$ years, the interest is $5 \times 135 = \text{GH₵}\,675.00$, giving a total amount of $4{,}500 + 675 = \text{GH₵}\,5{,}175.00$.

This leads directly to the **Simple Interest Formula** and its rearrangements:

$$I = \frac{P \times R \times T}{100} \qquad \text{and} \qquad A = P + I$$

where $P$ = Principal, $R$ = annual rate in $\%$, $T$ = time in **years**, $I$ = simple interest, and $A$ = total amount.

Rearranging to find any missing letter:

$$P = \frac{100 \times I}{R \times T}, \qquad R = \frac{100 \times I}{P \times T}, \qquad T = \frac{100 \times I}{P \times R}$$

**Two Classic BECE Traps to Watch For:**
1. **Time given in months:** Always divide months by $12$ to convert to years! For example, $8\text{ months} = \frac{8}{12} = \frac{2}{3}\text{ year}$, and $2\text{ years } 6\text{ months} = 2\frac{1}{2} = 2.5\text{ years}$.
2. **Given the Total Amount $A$ instead of Interest $I$:** Remember that $A = P + I = P\left(1 + \frac{RT}{100}\right)$. Therefore, when a question asks *"What principal will **amount to** $A$?"*, compute:

$$P = \frac{A}{1 + \dfrac{RT}{100}} = \frac{100 \times A}{100 + RT}$$

### 3.2 Discounts (Price Reductions)

A **discount** reduces the marked price ($100\%$). If the discount rate is $d\%$, the customer pays $(100 - d)\%$ of the marked price:

$$\text{Discount} = \frac{d}{100} \times \text{Marked Price}, \qquad \text{Sale Price} = \frac{100 - d}{100} \times \text{Marked Price}$$

**Reverse Discount (Finding the original Marked Price when given the Sale Price):**
If a customer paid after a $10\%$ discount, the amount paid is **$90\%$** of the marked price:

$$\text{Marked Price} = \frac{100}{100 - d} \times \text{Sale Price}$$

### 3.3 Commissions

A **commission** is a percentage $c\%$ of total sales (or a bank transfer amount):

$$\text{Commission} = \frac{c}{100} \times \text{Total Sales}$$

Rearranging for **Total Sales** or **Percentage Commission**:

$$\text{Total Sales} = \frac{100}{c} \times \text{Commission}, \qquad \text{Commission Rate (\%)} = \frac{\text{Commission}}{\text{Total Sales}} \times 100\%$$

*(Watch the wording carefully: if someone sends money through a bank charging $8\%$ commission, the recipient receives $100\% - 8\% = 92\%$ of the sum sent!)*

---

## 4. Taxes — VAT, NHIL, GETFund, and Income/Property Tax (`B9.1.4.1.2`)

### 4.1 Value Added Tax (VAT) and NHIL

In Ghana, **VAT** (Value Added Tax) and **NHIL** (National Health Insurance Levy, $2.5\%$) are added on top of the **Basic Cost** (also called the *tax-exclusive price*, which is always **$100\%$**).

- **Note on Ghana tax rates in exams:** Different BECE papers and NaCCA textbooks state different VAT rates depending on the year of publication ($12.5\%$ in the NaCCA B9 curriculum exemplars, or $15\%$ in several BECE past papers). **Always use the exact rate stated in the exam question.** NHIL is always **$2.5\%$**.

![Figure 2: VAT-inclusive price bar model showing forward (x 1.125) and reverse (/ 1.125) percentage reasoning](diagrams/vat_nhil_reverse_bar_model.png)

Look closely at **Figure 2**. This diagram cures the single most common mistake students make in BECE tax questions!

- **Forward Calculation (Given Basic Cost, find Tax & Final Price):**
  $$\text{Tax} = \frac{r}{100} \times \text{Basic Cost}, \qquad \text{Inclusive Price} = \frac{100 + r}{100} \times \text{Basic Cost}$$

- **Reverse Calculation (Given Tax-Inclusive Price, find Basic Cost & Tax):**
  Because the inclusive price ALREADY represents $(100 + r)\%$, you must **NEVER** take $r\%$ of the inclusive price! Instead, scale back to $100\%$:
  $$\text{Basic Cost} = \frac{100}{100 + r} \times \text{Inclusive Price}, \qquad \text{Tax Paid} = \text{Inclusive Price} - \text{Basic Cost}$$
  *(Or directly: $\text{Tax Paid} = \dfrac{r}{100 + r} \times \text{Inclusive Price}$.)*

- **Same Reverse Rule for NHIL ($2.5\%$):**
  An NHIL-inclusive price represents $100\% + 2.5\% = \mathbf{102.5\%}$ of the basic cost! Therefore:
  $$\text{NHIL-Exclusive Cost} = \frac{100}{102.5} \times \text{NHIL-Inclusive Price}$$

### 4.2 Income Tax and Property Tax

**Income tax** is a percentage of a worker's or landlord's earnings paid to the Ghana Revenue Authority (GRA). **Property tax** is paid on the rental or assessed value of a building.

- Always read whether taxes are calculated **on the original gross income** (e.g., $15\%$ of rent as income tax and $25\%$ of rent as property tax → total tax is $40\%$ of the original rent) or **on the remaining amount**.
- $\text{Net Income (Remainder)} = \text{Gross Income} - \text{Total Taxes and Expenses}$.

---

## 5. Insurance and Asset Depreciation (`B9.1.4.1.2`)

### 5.1 Insurance (Premiums and Insured Value)

When a shop owner, homeowner, or driver buys **insurance**, the property is assessed at an **Insured Value** ($100\%$). The customer pays a small percentage called the **Premium** each year:

$$\text{Premium} = \frac{\text{Rate}}{100} \times \text{Insured Value}$$

To recover the **Insured Value** when given the premium and rate:

$$\text{Insured Value} = \frac{100}{\text{Rate}} \times \text{Premium}$$

### 5.2 Asset Depreciation — Two Methods You Must Know

Almost all physical equipment — mobile phones, laptops, cars, printers, buses — loses value every year. This loss in value is called **depreciation**. In BECE and NaCCA B9 Maths, depreciation is calculated in **two distinct ways**. Always check which wording the question uses!

1. **Original-Value Depreciation (Straight-Line or Fixed-Base Schedule):**
   - Each year's loss is calculated as a percentage of the **original purchase price $V_0$**.
   - If the rate is a fixed $r\%$ every year (true **straight-line depreciation**), the asset drops by the **exact same cedi amount** $D = \frac{r}{100} \times V_0$ every year:
     $$V_n = V_0 - n \left(\frac{r}{100} \times V_0\right)$$
   - Sometimes a question gives a **schedule of different percentages on the original value** (as in NaCCA E.g.5: $5\%$ in Year 1, $10\%$ in Year 2, $15\%$ in Year 3, $22\%$ in Year 4). Simply compute each year's cedi loss from $V_0$ and subtract it step by step!

2. **Reducing-Balance (Compound) Depreciation:**
   - Each year's loss is calculated as a percentage of the **current book value at the start of that year** (not the original price).
   - Because the book value shrinks each year, the cedi amount lost **gets smaller each year**, and the asset never hits $\text{GH₵}\,0$!
   - Multiplying by $\left(1 - \frac{r}{100}\right)$ each year gives the exact formula:
     $$V_n = V_0 \left(1 - \frac{r}{100}\right)^n$$

![Figure 3: Straight-line versus reducing-balance asset depreciation of GH₵ 10,000 at 20% per year over 4 years](diagrams/depreciation_comparison_graph.png)

Study **Figure 3** carefully! Both methods start at $\text{GH₵}\,10{,}000$ and give the **exact same value ($\text{GH₵}\,8{,}000$) after Year 1**, because at the start of Year 1 the book value equals the original value. From Year 2 onwards, the **straight-line graph** falls steadily along a straight line by $\text{GH₵}\,2{,}000$ every year (reaching $\text{GH₵}\,2{,}000$ in Year 4 and $\text{GH₵}\,0$ in Year 5), whereas the **reducing-balance curve** bends upwards because $20\%$ of a smaller number is a smaller drop ($\text{GH₵}\,8{,}000 \to 6{,}400 \to 5{,}120 \to 4{,}096$).

---

## 6. SSNIT Contributions and Benefits — Act 766 vs PNDC Law 247 (`B9.1.4.1.3`)

In Ghana, the **Social Security and National Insurance Trust (SSNIT)** protects workers financially when they retire (old age), become permanently disabled (invalidity), or pass away (survivor's lump sum for dependants).

The NaCCA Grade 9 syllabus requires you to master **two Ghanaian pension laws**:
- **National Pensions Act, 2008 (Act 766)** — Ghana's current **Three-Tier Pension Scheme**.
- **PNDC Law 247 (1991)** — Ghana's earlier pension law (still tested in NaCCA comparison problems!).

### 6.1 Contribution Rates — Employer and Employee Obligations

Both the **employer** and the **employee (worker)** are legally obliged to contribute a fixed percentage of the worker's **basic monthly salary** every month.

![Figure 4: Ghana SSNIT Act 766 three-tier mandatory contribution split (13.0% + 5.5% = 18.5%) and PNDCL 247 comparison](diagrams/ssnit_act766_three_tier_flow.png)

Look at **Figure 4** and memorise this compact comparison table:

| Feature | National Pensions Act, 2008 (**Act 766**) | Legacy **PNDC Law 247** (1991) |
| :--- | :---: | :---: |
| **Employer Contribution** | **$13.0\%$** of basic salary | **$12.5\%$** of basic salary |
| **Employee (Worker) Contribution** | **$5.5\%$** of basic salary | **$5.0\%$** of basic salary |
| **Total Mandatory Contribution** | **$18.5\%$** of basic salary | **$17.5\%$** of basic salary |
| **Allocation of Total Contribution** | **Tier 1 (SSNIT):** $13.5\%$ ($11.0\%$ pension + $2.5\%$ NHIA); **Tier 2 (Private Trustee):** $5.0\%$ lump sum; *(Tier 3 is voluntary)* | Full $17.5\%$ managed under SSNIT |
| **Minimum Qualifying Age (Full Pension)** | $60$ years | $60$ years |
| **Minimum Contribution Period** | **$15$ years** ($180$ months) | **$20$ years** ($240$ months) |
| **Starting Pension Right (at minimum yrs)** | **$37.500\%$** | **$50.0\%$** |
| **Extra Pension Right per Additional Year** | **$+1.125\%$** per year ($+0.09375\%$ per month) | **$+1.5\%$** per year |
| **Maximum Pension Right Cap** | **$60.000\%$** (at $35$ years / $420$ months) | **$80.0\%$** (at $40$ years & above) |

> **Salary Note:** Only the **employee's share** ($5.5\%$ under Act 766 or $5.0\%$ under PNDCL 247) is deducted from the worker's gross basic salary. The employer pays its $13.0\%$ (or $12.5\%$) **separately on top** of the worker's salary!

### 6.2 How to Calculate Pension Rights Without Memorising Every Row

Instead of memorising 21 rows of numbers, use the two **exact linear rules** built into the NaCCA curriculum tables:

1. **Act 766 Pension Right Formula** (for $15 \le n \le 35$ years of contributions):
   $$\text{Pension Right (\%)} = 37.5 + 1.125 \times (n - 15) \qquad (\text{capped at } 60.0\%)$$

   | Years ($n$) | $15$ | $16$ | $17$ | $18$ | $20$ | $25$ | $30$ | $31$ | $32$ | $35+$ |
   | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
   | **Act 766 Right (%)** | $37.500$ | $38.625$ | $39.750$ | $40.875$ | $43.125$ | $48.750$ | $54.375$ | $55.500$ | $56.625$ | $60.000$ |

   *(Note: In NaCCA E.g.4(a), $43.125\%$ is rounded to $2$ decimal places as $43.13\%$; in exam working, always check if the question gives you a rounded table value or asks for the exact formula value!)*

2. **PNDC Law 247 Pension Right Formula** (for $20 \le n \le 40$ years of contributions):
   $$\text{Pension Right (\%)} = 50.0 + 1.5 \times (n - 20) \qquad (\text{capped at } 80.0\%)$$

   | Years ($n$) | $20$ | $21$ | $22$ | $23$ | $24$ | $25$ | $26$ | $28$ | $30$ | $40+$ |
   | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
   | **PNDCL 247 Right (%)** | $50.0$ | $51.5$ | $53.0$ | $54.5$ | $56.0$ | $57.5$ | $59.0$ | $62.0$ | $65.0$ | $80.0$ |

### 6.3 The Three Main SSNIT Benefit Calculations

1. **Old Age (Superannuation) Full Pension (Age 60+):**
   $$\text{Annual Pension} = \frac{\text{Pension Right (\%)}}{100} \times \text{Average of Best 3 Years' Annual Salary}$$
   $$\text{Monthly Pension} = \frac{\text{Annual Pension}}{12}$$

2. **Invalidity Pension (Permanent Incapacity / Disability under Act 766):**
   - Paid monthly to a contributor medically certified as permanently unable to work (provided they contributed for at least $12$ months within the last $36$ months).
   - If the worker contributed for **fewer than $15$ years ($180$ months)**, SSNIT grants the **minimum pension right of $37.5\%$** of the average of their best $3$ years' annual salary!
   - If the worker contributed for **$15$ years or more**, they receive their full earned pension right ($37.5\% + 1.125\%(n - 15)$, capped at $60\%$).

3. **Survivor's Lump Sum Benefit:**
   - Paid as a **one-off lump sum** to the nominated dependant(s) if a contributor dies in service (or dies on pension before age $75$ under Act 766 / age $72$ under PNDCL 247).
   - In NaCCA JHS 3 problems where the deceased member's **total contributions** ($C$) and an **interest rate** ($r\%$) are given:
     $$\text{Survivor's Lump Sum} = C + \left(\frac{r}{100} \times C\right) = C \times \left(1 + \frac{r}{100}\right)$$

---

## 7. Seventeen Fully Worked Examples

### Example 1 — Simple Interest and Total Amount (NaCCA `B9.1.4.1.2` E.g.1; see Figure 1)
A girl deposited $\text{GH₵}\,4{,}500.00$ at the bank at a rate of $3\%$ per annum for $3$ years.
(a) Find the simple interest for $3$ years.
(b) What is the total amount in her account at the end of the $5\text{th}$ year?

**Solution:**
- **(a)** Given $P = 4{,}500$, $R = 3\%$, $T = 3$ years:
  $$I_3 = \frac{P \times R \times T}{100} = \frac{4500 \times 3 \times 3}{100} = 45 \times 9 = \mathbf{GH₵\,405.00}$$
- **(b)** For $T = 5$ years:
  $$I_5 = \frac{4500 \times 3 \times 5}{100} = 45 \times 15 = \text{GH₵}\,675.00$$
  $$A_5 = P + I_5 = 4{,}500 + 675 = \mathbf{GH₵\,5{,}175.00}$$

---

### Example 2 — Finding Principal and Time in Simple Interest (Authentic Bank `Q_07d20fdbe08e` & `Q_abfe6cc3fc93`)
(a) Kofi paid an interest of $\text{GH₵}\,30.00$ on a loan he took for $4$ years at $3\%$ per annum simple interest. Find the amount borrowed.
(b) How long will it take $\text{GH₵}\,550.00$ invested at $12\%$ per annum simple interest to earn $\text{GH₵}\,132.00$?

**Solution:**
- **(a)** Here $I = 30$, $T = 4$, $R = 3\%$:
  $$P = \frac{100 \times I}{R \times T} = \frac{100 \times 30}{3 \times 4} = \frac{3000}{12} = \mathbf{GH₵\,250.00}$$
- **(b)** Here $P = 550$, $R = 12\%$, $I = 132$:
  $$T = \frac{100 \times I}{P \times R} = \frac{100 \times 132}{550 \times 12} = \frac{13200}{6600} = \mathbf{2\text{ years}}$$

---

### Example 3 — Discount: Forward and Reverse Marked Price (NaCCA E.g.3 & Authentic BECE `Q_6540988658c6` style)
(a) If a car costs $\text{GH₵}\,80{,}500.00$, what is its new value if there is a discount of $10\%$?
(b) Abban paid $\text{GH₵}\,630.00$ for a bicycle after receiving a discount of $10\%$. Find the original marked price of the bicycle.

**Solution:**
- **(a)** Forward discount:
  $$\text{Discount} = \frac{10}{100} \times 80{,}500 = \text{GH₵}\,8{,}050.00$$
  $$\text{New Value} = 80{,}500 - 8{,}050 = \mathbf{GH₵\,72{,}450.00}$$
- **(b)** Reverse discount: After a $10\%$ discount, $\text{GH₵}\,630.00$ represents $100\% - 10\% = \mathbf{90\%}$ of the marked price:
  $$\text{Marked Price} = \frac{100}{90} \times 630 = 100 \times 7 = \mathbf{GH₵\,700.00}$$
  *(Check: $10\%$ of $700 = 70$, and $700 - 70 = 630$ ✓.)*

---

### Example 4 — Commission: Forward and Reverse Sales (NaCCA E.g.4 & BECE 2009 `Q_23288bc25bce`)
(a) A car agent's commission on the sale of a car is $3\frac{1}{2}\%$. Calculate the commission on a car sold for $\text{GH₵}\,68{,}000.00$.
(b) A salesgirl receives a $5\%$ commission on all she sells. How much must she sell to receive $\text{GH₵}\,15.00$?

**Solution:**
- **(a)** Convert $3\frac{1}{2}\% = 3.5\% = \frac{7}{2}\%$:
  $$\text{Commission} = \frac{3.5}{100} \times 68{,}000 = 3.5 \times 680 = \mathbf{GH₵\,2{,}380.00}$$
- **(b)** Here $5\%$ of Total Sales $= \text{GH₵}\,15.00$:
  $$\text{Total Sales} = \frac{100}{5} \times 15 = 20 \times 15 = \mathbf{GH₵\,300.00}$$

---

### Example 5 — VAT Forward Calculation
The VAT-exclusive (basic) price of a gas cooker is $\text{GH₵}\,1{,}600.00$. If VAT is charged at $15\%$, calculate (a) the VAT charged, and (b) the final VAT-inclusive price.

**Solution:**
- **(a)** $\text{VAT} = \frac{15}{100} \times 1{,}600 = 15 \times 16 = \mathbf{GH₵\,240.00}$.
- **(b)** $\text{VAT-Inclusive Price} = 1{,}600 + 240 = \mathbf{GH₵\,1{,}840.00}$.

---

### Example 6 — VAT Reverse Percentage (NaCCA `B9.1.4.1.2` E.g.2; see Figure 2)
The VAT rate of Ghana is $12.5\%$. A man bought an item at $\text{GH₵}\,4{,}500.00$, VAT-inclusive. Calculate:
(a) the basic cost of the item;
(b) the VAT paid by the man.

**Solution:**
- **(a)** Let the basic cost be $100\%$. Then the VAT-inclusive price is $100\% + 12.5\% = 112.5\%$:
  $$\text{Basic Cost} = \frac{100}{112.5} \times 4{,}500 = \frac{450{,}000}{112.5} = \mathbf{GH₵\,4{,}000.00}$$
- **(b)** Subtract the basic cost from the inclusive price:
  $$\text{VAT Paid} = 4{,}500 - 4{,}000 = \mathbf{GH₵\,500.00}$$
  *(Check: $12.5\%$ of $4{,}000 = \frac{1}{8} \times 4{,}000 = 500$ ✓.)*

---

### Example 7 — NHIL Reverse Percentage
A microwave oven is sold for $\text{GH₵}\,820.00$, NHIL-inclusive. Given that NHIL is charged at $2.5\%$, find (a) the NHIL-exclusive cost, and (b) the NHIL charged.

**Solution:**
- **(a)** The NHIL-inclusive price equals $100\% + 2.5\% = 102.5\%$ of the basic cost:
  $$\text{NHIL-Exclusive Cost} = \frac{100}{102.5} \times 820 = \frac{82{,}000}{102.5} = \mathbf{GH₵\,800.00}$$
- **(b)** $\text{NHIL Charged} = 820 - 800 = \mathbf{GH₵\,20.00}$. *(Check: $2.5\% \times 800 = 20$ ✓.)*

---

### Example 8 — Income Tax and Deductions
A technician earns a gross monthly salary of $\text{GH₵}\,3{,}600.00$. Each month, he pays $10\%$ of his salary as income tax and $\text{GH₵}\,180.00$ as a municipal levy. Calculate his total monthly deductions and his net take-home pay.

**Solution:**
- Income tax $= \frac{10}{100} \times 3{,}600 = \text{GH₵}\,360.00$.
- Total deductions $= 360 + 180 = \mathbf{GH₵}\,540.00$.
- Net take-home pay $= 3{,}600 - 540 = \mathbf{GH₵\,3{,}060.00}$.

---

### Example 9 — Insurance: Finding Insured Value from Premium (NaCCA `B9.1.4.1.2` E.g.7)
Kofi Mereku insured his house and paid an annual premium of $\text{GH₵}\,30{,}000.00$. If the insurance company fixed the rate at $5\%$ of the value of the house, calculate the insured value of the house.

**Solution:**
- Here $5\%$ of the insured value equals $\text{GH₵}\,30{,}000.00$:
  $$\text{Insured Value} = \frac{100}{5} \times 30{,}000 = 20 \times 30{,}000 = \mathbf{GH₵\,600{,}000.00}$$

---

### Example 10 — Comparing Straight-Line and Reducing-Balance Depreciation (see Figure 3)
A business buys a photocopier for $\text{GH₵}\,10{,}000.00$. Compare its value over $4$ years if it depreciates at $20\%$ per year using:
(a) the **straight-line method** (on original value);
(b) the **reducing-balance method** (on current book value).

**Solution:**
- **(a) Straight-Line:** Every year loses $20\% \times 10{,}000 = \text{GH₵}\,2{,}000.00$.
- **(b) Reducing-Balance:** Each year keeps $100\% - 20\% = 80\%$ (multiply previous year's value by $0.8$).

| End of Year | Straight-Line Loss | Straight-Line Value | Reducing-Balance Loss ($20\%$ of start) | Reducing-Balance Value |
| :---: | :---: | :---: | :---: | :---: |
| **Year 0** | — | $\text{GH₵}\,10{,}000.00$ | — | $\text{GH₵}\,10{,}000.00$ |
| **Year 1** | $\text{GH₵}\,2{,}000.00$ | $\text{GH₵}\,8{,}000.00$ | $20\% \times 10{,}000 = \text{GH₵}\,2{,}000.00$ | $\text{GH₵}\,8{,}000.00$ |
| **Year 2** | $\text{GH₵}\,2{,}000.00$ | $\text{GH₵}\,6{,}000.00$ | $20\% \times 8{,}000 = \text{GH₵}\,1{,}600.00$ | $\text{GH₵}\,6{,}400.00$ |
| **Year 3** | $\text{GH₵}\,2{,}000.00$ | $\text{GH₵}\,4{,}000.00$ | $20\% \times 6{,}400 = \text{GH₵}\,1{,}280.00$ | $\text{GH₵}\,5{,}120.00$ |
| **Year 4** | $\text{GH₵}\,2{,}000.00$ | **$\text{GH₵}\,2{,}000.00$** | $20\% \times 5{,}120 = \text{GH₵}\,1{,}024.00$ | **$\text{GH₵}\,4{,}096.00$** |

Notice how this table matches every single plotted point in **Figure 3**!

---

### Example 11 — Variable-Rate Depreciation on Original Value
A laptop originally costing $\text{GH₵}\,4{,}000.00$ depreciates on its **original value** by $10\%$ in Year 1 and by $15\%$ in Year 2. Find its book value at the end of Year 1 and Year 2.

**Solution:**
- **Year 1:** Loss $= 10\% \times 4{,}000 = \text{GH₵}\,400.00 \implies \text{Value} = 4{,}000 - 400 = \mathbf{GH₵\,3{,}600.00}$.
- **Year 2:** Loss $= 15\% \times 4{,}000 = \text{GH₵}\,600.00 \implies \text{Value} = 3{,}600 - 600 = \mathbf{GH₵\,3{,}000.00}$.

---

### Example 12 — SSNIT Contributions and Tier Allocation under Act 766 (see Figure 4)
Kwabena's basic monthly salary is $\text{GH₵}\,2{,}000.00$. Under **Act 766**, calculate:
(a) the employer's monthly contribution ($13.0\%$);
(b) Kwabena's monthly contribution ($5.5\%$);
(c) the total monthly contribution ($18.5\%$);
(d) the breakdown into SSNIT pension ($11.0\%$), NHIA ($2.5\%$), and Tier 2 ($5.0\%$).

**Solution:**
- **(a)** Employer $= \frac{13}{100} \times 2{,}000 = \mathbf{GH₵\,260.00}$.
- **(b)** Employee $= \frac{5.5}{100} \times 2{,}000 = \mathbf{GH₵\,110.00}$.
- **(c)** Total $= 260 + 110 = \mathbf{GH₵\,370.00}$ *(check: $18.5\% \times 2{,}000 = 370$ ✓)*.
- **(d)** Tier 1 SSNIT ($11.0\%$) $= \text{GH₵}\,220.00$; NHIA ($2.5\%$) $= \text{GH₵}\,50.00$; Tier 2 ($5.0\%$) $= \text{GH₵}\,100.00$. *(Check: $220 + 50 + 100 = 370$ ✓.)*

---

### Example 13 — Reverse SSNIT Contribution under PNDC Law 247
Under **PNDC Law 247**, a worker's monthly employee SSNIT contribution ($5.0\%$) is $\text{GH₵}\,150.00$. Calculate (a) the employer's monthly contribution ($12.5\%$), and (b) the worker's basic monthly salary.

**Solution:**
- **(a)** By direct proportion, $5.0\% \to \text{GH₵}\,150.00$, so $12.5\%$ is $\frac{12.5}{5.0} = 2.5$ times as much:
  $$\text{Employer Contribution} = \frac{12.5}{5.0} \times 150 = 2.5 \times 150 = \mathbf{GH₵\,375.00}$$
- **(b)** Basic salary represents $100\%$:
  $$\text{Basic Salary} = \frac{100}{5} \times 150 = 20 \times 150 = \mathbf{GH₵\,3{,}000.00}$$

---

### Example 14 — SSNIT Full Old Age Pension under Act 766
Madam Afia retired at age $60$ after contributing to SSNIT for $25$ years under **Act 766**. If the average of her best $3$ years' annual salary was $\text{GH₵}\,24{,}000.00$, calculate her annual pension and monthly pension.

**Solution:**
1. **Find her Pension Right (%):**
   $$\text{Pension Right} = 37.5\% + 1.125\% \times (25 - 15) = 37.5\% + 11.25\% = \mathbf{48.75\%}$$
2. **Calculate Annual Pension:**
   $$\text{Annual Pension} = \frac{48.75}{100} \times 24{,}000 = 48.75 \times 240 = \mathbf{GH₵\,11{,}700.00}$$
3. **Calculate Monthly Pension:**
   $$\text{Monthly Pension} = \frac{11{,}700}{12} = \mathbf{GH₵\,975.00}$$

---

### Example 15 — SSNIT Invalidity Pension under Act 766
A factory worker contributed to SSNIT for $9$ years under **Act 766** before suffering a permanent injury that left him unable to work. His average best $3$ years' annual salary was $\text{GH₵}\,16{,}000.00$. Calculate his annual and monthly invalidity pension.

**Solution:**
1. Because he contributed for **fewer than $15$ years**, Act 766 awards him the **minimum pension right of $37.5\%$**.
2. **Annual Invalidity Pension:**
   $$\frac{37.5}{100} \times 16{,}000 = 37.5 \times 160 = \mathbf{GH₵\,6{,}000.00}$$
3. **Monthly Invalidity Pension:**
   $$\frac{6{,}000}{12} = \mathbf{GH₵\,500.00}$$

---

### Example 16 — SSNIT Survivor's Lump Sum Benefit
A contributor's total SSNIT contributions stood at $\text{GH₵}\,40{,}000.00$ when he passed away in service. Calculate the survivor's lump sum benefit payable to his nominated dependants if the current interest rate is $15\%$.

**Solution:**
1. **Interest earned:** $\frac{15}{100} \times 40{,}000 = \text{GH₵}\,6{,}000.00$.
2. **Survivor's Lump Sum:** $40{,}000 + 6{,}000 = \mathbf{GH₵\,46{,}000.00}$.

---

### Example 17 — SSNIT Full Old Age Pension under PNDC Law 247 (NaCCA `B9.1.4.1.3` E.g.5)
Mr Bema, a history teacher, retired in 2009 at age $60$ after $25$ years of active SSNIT contributions under **PNDC Law 247**. Using his average best $3$ years' annual salary of $\text{GH₵}\,19{,}500.00$, calculate (a) his annual pension, and (b) his monthly pension correct to the nearest pesewa.

**Solution:**
1. **Pension Right under PNDC Law 247:**
   $$\text{Pension Right} = 50.0\% + 1.5\% \times (25 - 20) = 50.0\% + 7.5\% = \mathbf{57.5\%}$$
2. **(a) Annual Pension:**
   $$\frac{57.5}{100} \times 19{,}500 = 57.5 \times 195 = \mathbf{GH₵\,11{,}212.50}$$
3. **(b) Monthly Pension:**
   $$\frac{11{,}212.50}{12} = 934.375 \approx \mathbf{GH₵\,934.38}$$

---

## 8. Comprehensive Exercise Battery (8 Sections × 5 Questions = 40 Questions)

*Sections 1–3 follow **Paper 1 Objective** format (choose A–D). Sections 4–8 follow **Paper 2 Structured** format with explicit mark allocations. Items tagged `[Review]` revisit earlier Grade 9 Strand 1 lessons (`12.5%` spiral review).*

### Exercise 1 — Paper 1 Objective: Simple Interest (`I, A, P, R, T`)

**1.1** *(Authentic Bank `Q_6e64b017c366`)* Find the simple interest on $\text{GH₵}\,600.00$ which was saved for $8$ months at $5\%$ per annum.  
**A.** $\text{GH₵}\,40.00$  |  **B.** $\text{GH₵}\,20.00$  |  **C.** $\text{GH₵}\,240.00$  |  **D.** $\text{GH₵}\,45.00$

**1.2** *(Authentic BECE 2012 `Q_18a4876aa4ea`)* Kofi invested $\text{GH₵}\,150{,}000.00$ at $2.5\%$ per annum simple interest. How long will it take this amount to yield an interest of $\text{GH₵}\,11{,}250.00$?  
**A.** $2\text{ years}$  |  **B.** $3\text{ years}$  |  **C.** $4\text{ years}$  |  **D.** $5\text{ years}$

**1.3** *(Authentic BECE 2010 `Q_05888838973a`)* A simple interest of $\text{GH₵}\,37{,}500.00$ is earned on an amount of $\text{GH₵}\,500{,}000.00$ for $3$ years. Find the rate of interest per annum.  
**A.** $20.0\%$  |  **B.** $10.0\%$  |  **C.** $5.0\%$  |  **D.** $2.5\%$

**1.4** *(Authentic Bank `Q_af38bf6bf65f`)* What principal will amount to $\text{GH₵}\,300.00$ in $5$ years at $4\%$ simple interest per annum?  
**A.** $\text{GH₵}\,350.00$  |  **B.** $\text{GH₵}\,300.00$  |  **C.** $\text{GH₵}\,250.00$  |  **D.** $\text{GH₵}\,200.00$

**1.5** `[Review]` *(Authentic BECE 2008 `Q_7b1e77866a55`)* Write $0.55$ as a fraction in its lowest terms.  
**A.** $\frac{11}{200}$  |  **B.** $\frac{11}{20}$  |  **C.** $\frac{11}{2}$  |  **D.** $\frac{11}{5}$

---

### Exercise 2 — Paper 1 Objective: Discounts, Commissions, VAT & Insurance

**2.1** *(Authentic BECE 2023 `Q_d961d72f8c09`)* Lois is a phone shopkeeper. She allows a discount of $6\%$ on any Infinix phone. Find the total discount on three Infinix phones priced at $\text{GH₵}\,560.00$ each.  
**A.** $\text{GH₵}\,33.60$  |  **B.** $\text{GH₵}\,100.80$  |  **C.** $\text{GH₵}\,336.00$  |  **D.** $\text{GH₵}\,1{,}680.00$

**2.2** *(Authentic Bank `Q_0ad9d191445d`)* The marked price of a textbook is $\text{GH₵}\,150.00$. How much does Cynthia pay for $3$ of such books at a discount of $10\%$?  
**A.** $\text{GH₵}\,135.00$  |  **B.** $\text{GH₵}\,450.00$  |  **C.** $\text{GH₵}\,335.00$  |  **D.** $\text{GH₵}\,405.00$

**2.3** *(Authentic BECE 2023 `Q_f523756c7a7a`)* Mr Senyo's son sent him $\text{GH₵}\,5{,}000.00$ through a bank which charges $8\%$ commission. How much will Mr Senyo receive?  
**A.** $\text{GH₵}\,5{,}250.00$  |  **B.** $\text{GH₵}\,5{,}000.00$  |  **C.** $\text{GH₵}\,4{,}600.00$  |  **D.** $\text{GH₵}\,3{,}250.00$

**2.4** *(Authentic Bank `Q_7006524e60c3`)* The VAT-exclusive price of an item is $\text{GH₵}\,600.00$ and VAT is charged at $15\%$. Find the final VAT-inclusive price.  
**A.** $\text{GH₵}\,90.00$  |  **B.** $\text{GH₵}\,690.00$  |  **C.** $\text{GH₵}\,510.00$  |  **D.** $\text{GH₵}\,650.00$

**2.5** *(Authentic Bank `Q_d17876c24067`)* An insurance company issues fire insurance at a premium of $5.5\%$ of the insured value. If a customer pays a premium of $\text{GH₵}\,330.00$, find the insured value of the customer's shop.  
**A.** $\text{GH₵}\,600.00$  |  **B.** $\text{GH₵}\,6{,}000.00$  |  **C.** $\text{GH₵}\,60{,}000.00$  |  **D.** $\text{GH₵}\,60.00$

---

### Exercise 3 — Paper 1 Objective: Commission Rates, NHIL, Depreciation & SSNIT

**3.1** *(Authentic BECE 2010 `Q_68afc1b15f82`)* A housing agent makes a commission of $\text{GH₵}\,103{,}500.00$ when he sells a house for $\text{GH₵}\,690{,}000.00$. Calculate the percentage of his commission.  
**A.** $15.0\%$  |  **B.** $10.0\%$  |  **C.** $7.5\%$  |  **D.** $5.0\%$

**3.2** *(Authentic Bank `Q_b1c2170db4a1`)* Mary receives a commission of $15\%$ on articles sold in a week. If her commission was $\text{GH₵}\,60.00$, how much sales did she make?  
**A.** $\text{GH₵}\,40.00$  |  **B.** $\text{GH₵}\,900.00$  |  **C.** $\text{GH₵}\,400.00$  |  **D.** $\text{GH₵}\,90.00$

**3.3** *(NHIL Drill)* The NHIL-exclusive cost of a washing machine is $\text{GH₵}\,2{,}400.00$. If NHIL is charged at $2.5\%$, find the NHIL payable.  
**A.** $\text{GH₵}\,48.00$  |  **B.** $\text{GH₵}\,60.00$  |  **C.** $\text{GH₵}\,96.00$  |  **D.** $\text{GH₵}\,240.00$

**3.4** *(Depreciation Drill)* A generator bought for $\text{GH₵}\,8{,}000.00$ depreciates by $15\%$ in its first year. What is its value at the end of the first year?  
**A.** $\text{GH₵}\,1{,}200.00$  |  **B.** $\text{GH₵}\,6{,}500.00$  |  **C.** $\text{GH₵}\,6{,}800.00$  |  **D.** $\text{GH₵}\,7{,}200.00$

**3.5** *(SSNIT Act 766 Drill)* Under Ghana's National Pensions Act, 2008 (Act 766), what percentage of a worker's basic monthly salary is contributed by the **employer**, the **employee**, and in **total**, respectively?  
**A.** $12.5\%,\; 5.0\%,\; 17.5\%$  |  **B.** $13.0\%,\; 5.5\%,\; 18.5\%$  |  **C.** $13.5\%,\; 5.0\%,\; 18.5\%$  |  **D.** $11.0\%,\; 2.5\%,\; 13.5\%$

---

### Exercise 4 — Paper 2 Structured: Visual Models & Diagram Reasoning

**4.1** Look at **Figure 2** (VAT-inclusive bar model).  
(a) Explain why subtracting $12.5\%$ of $\text{GH₵}\,4{,}500.00$ gives the wrong basic cost, and find the exact cedi error produced if a student makes that mistake. *(2 marks)*  
(b) Using the reverse-percentage model in **Figure 2**, calculate the basic cost and VAT paid on a fridge sold for $\text{GH₵}\,3{,}375.00$, VAT-inclusive at $12.5\%$. *(3 marks)*

**4.2** Look at **Figure 3** (Asset Depreciation Comparison graph for a $\text{GH₵}\,10{,}000$ asset at $20\%$ per year).  
(a) Why do both graphs pass through the exact same point $(1,\; 8{,}000)$ at the end of Year 1? *(1 mark)*  
(b) From **Figure 3**, calculate the difference in remaining book value between the reducing-balance method and the straight-line method at the end of Year 4. *(2 marks)*  
(c) Which method brings the book value down to $\text{GH₵}\,0.00$ at the end of Year 5? Verify both Year 5 values by calculation. *(2 marks)*

**4.3** Look at **Figure 1** (Simple Interest timeline bar model).  
(a) State the interest earned each year and show how the timeline produces the $3$-year simple interest of $\text{GH₵}\,405.00$. *(2 marks)*  
(b) Using the same principal ($\text{GH₵}\,4{,}500.00$) and rate ($3\%$ p.a.), calculate the total amount in the account after $8$ years. *(2 marks)*

**4.4** Look at **Figure 4** (SSNIT Act 766 three-tier contribution flow).  
(a) A teacher's basic monthly salary is $\text{GH₵}\,4{,}000.00$. Using the tier percentages in **Figure 4**, calculate how much money goes each month to: (i) Tier 1 SSNIT monthly pension ($11.0\%$), (ii) NHIA ($2.5\%$), and (iii) Tier 2 private trustee ($5.0\%$). *(3 marks)*  
(b) Verify that the sum of parts (i), (ii), and (iii) equals $18.5\%$ of $\text{GH₵}\,4{,}000.00$. *(1 mark)*

**4.5** `[Review]` *(Authentic BECE 2009 `Q_e7c6bd21c2e0` adapted)* Subtract $125.47$ from $203.90$, and write your final answer correct to $1$ decimal place. *(2 marks)*

---

### Exercise 5 — Paper 2 Structured: VAT, NHIL, Income Tax & Insurance (`B9.1.4.1.2`)

**5.1** *(Authentic Bank `Q_7c5727cb56e9` part (a))* The Value Added Tax (VAT) paid by a man on a deep freezer was $\text{GH₵}\,90.00$. If VAT was charged at $15\%$:  
(a) What was the basic (VAT-exclusive) price of the deep freezer? *(2 marks)*  
(b) How much did the man pay altogether, including VAT? *(2 marks)*

**5.2** *(NaCCA `B9.1.4.1.2` E.g.6 — NHIL Reverse Percentage)* The NHIL-inclusive price of a television set is $\text{GH₵}\,1{,}200.00$. If NHIL is charged at a rate of $2.5\%$, calculate correct to the nearest pesewa:  
(a) the cost of the television set (NHIL-exclusive); *(3 marks)*  
(b) the NHIL charged. *(1 mark)*

**5.3** *(Combined Ghana Receipt Levies)* A laptop has a basic (tax-exclusive) price of $\text{GH₵}\,6{,}000.00$. On the invoice, NHIL ($2.5\%$), GETFund levy ($2.5\%$), and VAT ($15\%$) are each calculated on the basic price.  
(a) State the combined tax percentage charged on the basic price. *(1 mark)*  
(b) Calculate the total tax in cedis and the final invoice price payable by the customer. *(3 marks)*

**5.4** *(Authentic BECE 1992 `Q_d0b5787074a1` adapted to `GH₵`)* A landlady rented out her house for $\text{GH₵}\,24{,}000.00$ for one year. During the year she paid $15\%$ of the rent as income tax, $25\%$ of the rent as property tax, and spent $\text{GH₵}\,1{,}000.00$ on repairs. Calculate:  
(a) the landlady's total expenses; *(3 marks)*  
(b) the remainder of the rent after all expenses; *(1 mark)*  
(c) the percentage of the rent she retained, correct to $2$ decimal places. *(2 marks)*

**5.5** *(Insurance Premium & Reverse Insured Value)*  
(a) A trader insures her warehouse valued at $\text{GH₵}\,450{,}000.00$ at an annual fire-insurance rate of $2.4\%$. Calculate her annual premium. *(2 marks)*  
(b) A motorist pays an annual comprehensive insurance premium of $\text{GH₵}\,4{,}200.00$ at a rate of $3.5\%$ of the car's insured value. Calculate the insured value of the car. *(3 marks)*

---

### Exercise 6 — Paper 2 Structured: Asset Depreciation (`B9.1.4.1.2`)

**6.1** *(NaCCA `B9.1.4.1.2` E.g.5)* The original value of a mobile phone is $\text{GH₵}\,1{,}800.00$. Its annual depreciation on the **original value** is $5\%$ in Year 1, $10\%$ in Year 2, $15\%$ in Year 3, and $22\%$ in Year 4. Find the value of the mobile phone at the end of each of the first four years. *(5 marks)*

**6.2** *(Straight-Line Depreciation)* A school bus bought for $\text{GH₵}\,320{,}000.00$ depreciates by a fixed $12.5\%$ of its **original cost** every year.  
(a) Find the annual depreciation in cedis. *(2 marks)*  
(b) Find the book value of the bus after $5$ years. *(2 marks)*  
(c) After how many years will its straight-line book value reach $\text{GH₵}\,0.00$? *(1 mark)*

**6.3** *(Reducing-Balance Depreciation)* A printing machine costing $\text{GH₵}\,50{,}000.00$ depreciates at $10\%$ per annum on its **reducing balance** (value at the start of each year). Calculate its value at the end of $3$ years and the total depreciation over the $3$-year period. *(4 marks)*

**6.4** *(Finding Depreciation Rate)* A delivery van was purchased for $\text{GH₵}\,120{,}000.00$. After one year of use, its value dropped to $\text{GH₵}\,102{,}000.00$. Calculate:  
(a) the depreciation in cedis; *(1 mark)*  
(b) the percentage rate of depreciation. *(2 marks)*

**6.5** `[Review]` *(Authentic BECE 2026 `Q_e18d5923a4f6` & Laws of Indices)*  
(a) Find the smallest positive whole number that is divisible by both $16$ and $20$. *(2 marks)*  
(b) Simplify and evaluate $(2^5 \times 3^3) \div (2^3 \times 3^2)$. *(2 marks)*

---

### Exercise 7 — Paper 2 Structured: SSNIT Contributions — Act 766 & PNDC Law 247 (`B9.1.4.1.3`)

**7.1** *(NaCCA `B9.1.4.1.3` E.g.2 — Act 766)* A worker's basic monthly salary is $\text{GH₵}\,3{,}256.50$. Under **Act 766**, calculate correct to the nearest pesewa:  
(a) the monthly contribution by the employer ($13.0\%$); *(2 marks)*  
(b) the monthly contribution by the employee ($5.5\%$); *(2 marks)*  
(c) the total monthly SSNIT contribution ($18.5\%$), and the worker's salary remaining after his $5.5\%$ SSNIT deduction. *(2 marks)*

**7.2** *(NaCCA `B9.1.4.1.3` E.g.3 — PNDC Law 247)* Mr Bediako's monthly employee SSNIT contribution under **PNDC Law 247** ($5.0\%$) is $\text{GH₵}\,440.54$.  
(a) How much does his employer contribute to SSNIT each month ($12.5\%$)? *(2 marks)*  
(b) Calculate Mr Bediako's basic monthly salary. *(2 marks)*  
(c) Find the total monthly SSNIT contribution paid on his behalf. *(1 mark)*

**7.3** *(Act 766 Reverse Proportion & Annual Tier 2)* Akua pays $\text{GH₵}\,264.00$ every month as her $5.5\%$ employee SSNIT contribution under **Act 766**.  
(a) Calculate Akua's basic monthly salary. *(2 marks)*  
(b) Calculate her employer's monthly contribution ($13.0\%$). *(2 marks)*  
(c) How much is paid into her Tier 2 private pension fund ($5.0\%$) over a full year ($12$ months)? *(2 marks)*

**7.4** *(Comparing Act 766 vs PNDC Law 247)* A civil servant earns a basic monthly salary of $\text{GH₵}\,5{,}000.00$. Calculate the difference in **total annual ($12$-month)** mandatory SSNIT contributions between Act 766 ($18.5\%$) and PNDC Law 247 ($17.5\%$). *(3 marks)*

**7.5** `[Review]` *(Authentic BECE 2010 `Q_367c0c10b638` & Sets)* Given $\mathcal{U} = \{1, 2, 3, 4, 5, 6, 7, 8, 9, 10\}$, $P = \{2, 4, 6, 8, 10\}$, and $Q = \{4, 8\}$:  
(a) Explain why $Q \subset P$. *(1 mark)*  
(b) List the elements of $P \cap Q'$ and state $n(P \cup Q)$. *(2 marks)*

---

### Exercise 8 — Paper 2 Structured: SSNIT Pension Benefits & Cumulative Review (`B9.1.4.1.3`)

**8.1** *(NaCCA `B9.1.4.1.3` E.g.4a — Act 766 Full Old Age Pension)* Mr Addai retired at age $60$ after contributing to SSNIT for $20$ years under **Act 766**. The average of his best $3$ years' annual salary was $\text{GH₵}\,15{,}000.00$.  
(a) Using the Act 766 pension right rule ($37.5\% + 1.125\%$ per additional year above $15$), calculate his exact pension right percentage. *(2 marks)*  
(b) Calculate his annual pension and his monthly pension (to the nearest pesewa) using the exact pension right $43.125\%$ *(also verify the NaCCA syllabus rounded figure using $43.13\%$)*. *(3 marks)*

**8.2** *(NaCCA `B9.1.4.1.3` E.g.4b — Act 766 Invalidity Pension)* A worker contributed to SSNIT for $7\frac{1}{2}$ years under **Act 766** before being rendered permanently incapacitated. If the average of his best $3$ years' annual salary was $\text{GH₵}\,8{,}450.40$, calculate his annual invalidity benefit and his monthly invalidity benefit (correct to the nearest pesewa). *(4 marks)*

**8.3** *(NaCCA `B9.1.4.1.3` E.g.4c — Survivor's Lump Sum Benefit)* Mr Mensah's total SSNIT contribution stood at $\text{GH₵}\,112{,}426.29$ at the time of his demise. Calculate his survivor's lump sum benefit if the current interest rate is $15\%$ (correct to the nearest pesewa). *(3 marks)*

**8.4** *(PNDC Law 247 Full Old Age Pension)* Madam Ama retired at age $60$ under **PNDC Law 247** after $28$ years of active SSNIT contributions. Her average best $3$ years' annual salary was $\text{GH₵}\,24{,}000.00$.  
(a) Find her pension right percentage under PNDC Law 247 ($50.0\% + 1.5\%$ per additional year above $20$). *(2 marks)*  
(b) Calculate her annual pension and her monthly pension. *(3 marks)*

**8.5** `[Review]` *(Authentic BECE 2006 `Q_47db633e7887` & Mock 2026 `Q_9ececd81b447`)*  
(a) Arrange the fractions $\frac{3}{4},\; \frac{2}{3},\; \frac{4}{5}$ in ascending order of magnitude. *(2 marks)*  
(b) Evaluate $(0.07 \times 0.02) \div 14$, expressing your answer in standard form $A \times 10^n$. *(2 marks)*

---

## 9. Complete Worked Solutions & Marking Scheme

### Solutions — Exercise 1 (Paper 1 Objective)

#### Q1.1 Simple Interest with Time in Months *(Bank `Q_6e64b017c366`)*
**Correct Answer: B. $\text{GH₵}\,20.00$**
1. **Convert the time from months to years:** Since $12\text{ months} = 1\text{ year}$, divide $8$ months by $12$:
   $$T = \frac{8}{12} = \frac{2}{3}\text{ year}$$
2. **Substitute into the simple interest formula $I = \dfrac{P \times R \times T}{100}$:** Here $P = 600$ and $R = 5$:
   $$I = \frac{600 \times 5 \times 2}{100 \times 3}$$
3. **Cancel and multiply cleanly:** $600 \div 100 = 6$, and $6 \div 3 = 2$, leaving:
   $$I = 2 \times 5 \times 2 = \text{GH₵}\,20.00$$

#### Q1.2 Finding Time ($T$) in Simple Interest *(BECE 2012 `Q_18a4876aa4ea`)*
**Correct Answer: B. $3\text{ years}$**
1. **Identify the known values:** $P = \text{GH₵}\,150{,}000$, $R = 2.5\%$, and $I = \text{GH₵}\,11{,}250$.
2. **Use the rearranged time formula $T = \dfrac{100 \times I}{P \times R}$:**
   $$T = \frac{100 \times 11{,}250}{150{,}000 \times 2.5}$$
3. **Simplify the denominator first:** $150{,}000 \times 2.5 = 375{,}000$, while the numerator is $1{,}125{,}000$:
   $$T = \frac{1{,}125{,}000}{375{,}000} = \frac{1125}{375} = 3\text{ years}$$

#### Q1.3 Finding Rate ($R$) in Simple Interest *(BECE 2010 `Q_05888838973a`)*
**Correct Answer: D. $2.5\%$**
1. **Identify the known values:** $I = \text{GH₵}\,37{,}500$, $P = \text{GH₵}\,500{,}000$, and $T = 3\text{ years}$.
2. **Substitute into $R = \dfrac{100 \times I}{P \times T}$:**
   $$R = \frac{100 \times 37{,}500}{500{,}000 \times 3}$$
3. **Cancel zeros and divide:** Dividing top and bottom by $100{,}000$ gives:
   $$R = \frac{37.5}{5 \times 3} = \frac{37.5}{15} = 2.5\%$$

#### Q1.4 Finding Principal from Total Amount *(Bank `Q_af38bf6bf65f` — scraped key `D` corrected to `C`)*
**Correct Answer: C. $\text{GH₵}\,250.00$**
1. **Recognise what is given:** $\text{GH₵}\,300.00$ is the **Total Amount** ($A = P + I$), *not* just the interest! Here $T = 5$ years and $R = 4\%$.
2. **Express the Total Amount as a percentage of the Principal:**
   $$\text{Interest percentage over } 5\text{ years} = R \times T = 4\% \times 5 = 20\%$$
   $$\text{Total Amount } A = 100\% + 20\% = 120\% \text{ of } P$$
3. **Solve for Principal $P$:**
   $$1.20 \times P = 300 \implies P = \frac{300}{1.20} = \frac{3000}{12} = \text{GH₵}\,250.00$$
4. **Verify:** Interest on $\text{GH₵}\,250$ for $5$ years at $4\%$ is $\frac{250 \times 4 \times 5}{100} = \text{GH₵}\,50$, and $250 + 50 = \text{GH₵}\,300$ ✓. *(Note: The original scraped bank file erroneously listed option D = $\text{GH₵}\,200$, which only yields $200 + 40 = \text{GH₵}\,240 \ne 300$. Option **C** is mathematically exact.)*

#### Q1.5 `[Review]` Converting a Terminating Decimal to a Simplified Fraction *(BECE 2008 `Q_7b1e77866a55`)*
**Correct Answer: B. $\dfrac{11}{20}$**
1. **Write the decimal over its place value:** Because $0.55$ has two decimal places (hundredths):
   $$0.55 = \frac{55}{100}$$
2. **Divide numerator and denominator by their HCF ($5$):**
   $$\frac{55 \div 5}{100 \div 5} = \frac{11}{20}$$
3. **Check lowest terms:** $11$ is prime and does not divide $20$, so $\frac{11}{20}$ is completely simplified.

---

### Solutions — Exercise 2 (Paper 1 Objective)

#### Q2.1 Multi-Item Discount Calculation *(BECE 2023 `Q_d961d72f8c09`)*
**Correct Answer: B. $\text{GH₵}\,100.80$**
1. **Find the total marked price of all $3$ phones:**
   $$3 \times \text{GH₵}\,560.00 = \text{GH₵}\,1{,}680.00$$
2. **Calculate $6\%$ of the total marked price:**
   $$\text{Discount} = \frac{6}{100} \times 1{,}680 = 6 \times 16.80 = \text{GH₵}\,100.80$$
3. **Watch the distractors:** Option A ($\text{GH₵}\,33.60$) is the discount on just *one* phone, and Option D ($\text{GH₵}\,1{,}680$) is the full price before discount.

#### Q2.2 Sale Price of Multiple Items After Discount *(Bank `Q_0ad9d191445d`)*
**Correct Answer: D. $\text{GH₵}\,405.00$**
1. **Find the total marked price of $3$ textbooks:**
   $$3 \times \text{GH₵}\,150.00 = \text{GH₵}\,450.00$$
2. **Find the $10\%$ discount:**
   $$\text{Discount} = \frac{10}{100} \times 450 = \text{GH₵}\,45.00$$
3. **Subtract the discount from the total marked price:**
   $$\text{Amount Paid} = 450 - 45 = \text{GH₵}\,405.00$$

#### Q2.3 Net Amount Received After Bank Commission *(BECE 2023 `Q_f523756c7a7a`)*
**Correct Answer: C. $\text{GH₵}\,4{,}600.00$**
1. **Calculate the $8\%$ bank commission on $\text{GH₵}\,5{,}000.00$:**
   $$\text{Commission} = \frac{8}{100} \times 5{,}000 = 8 \times 50 = \text{GH₵}\,400.00$$
2. **Subtract the bank's commission from the sum sent:**
   $$\text{Amount Received} = 5{,}000 - 400 = \text{GH₵}\,4{,}600.00$$

#### Q2.4 Forward VAT-Inclusive Price *(Bank `Q_7006524e60c3`)*
**Correct Answer: B. $\text{GH₵}\,690.00$**
1. **Calculate the $15\%$ VAT on the basic price of $\text{GH₵}\,600.00$:**
   $$\text{VAT} = \frac{15}{100} \times 600 = 15 \times 6 = \text{GH₵}\,90.00$$
2. **Add VAT to the basic price to get the final price:**
   $$\text{Final Price} = 600 + 90 = \text{GH₵}\,690.00$$

#### Q2.5 Finding Insured Value from Fire-Insurance Premium *(Bank `Q_d17876c24067`)*
**Correct Answer: B. $\text{GH₵}\,6{,}000.00$**
1. **Relate the premium to the insured value:** $5.5\%$ of the shop's insured value equals $\text{GH₵}\,330.00$.
2. **Scale up to $100\%$:**
   $$\text{Insured Value} = \frac{100}{5.5} \times 330$$
3. **Clear the decimal by multiplying top and bottom by $10$:**
   $$\text{Insured Value} = \frac{1000 \times 330}{55} = 1000 \times 6 = \text{GH₵}\,6{,}000.00$$

---

### Solutions — Exercise 3 (Paper 1 Objective)

#### Q3.1 Finding Percentage Commission Rate *(BECE 2010 `Q_68afc1b15f82`)*
**Correct Answer: A. $15.0\%$**
1. **Form the fraction $\dfrac{\text{Commission}}{\text{Total Sales}}$ and multiply by $100\%$:**
   $$\text{Percentage Commission} = \frac{103{,}500}{690{,}000} \times 100\%$$
2. **Cancel zeros carefully:**
   $$\frac{1035}{69} = 15.0\%$$
3. **Quick check:** $10\%$ of $690{,}000 = 69{,}000$; $5\% = 34{,}500$; $69{,}000 + 34{,}500 = 103{,}500$ ✓.

#### Q3.2 Reverse Commission — Finding Total Sales *(Bank `Q_b1c2170db4a1`)*
**Correct Answer: C. $\text{GH₵}\,400.00$**
1. **Link percentage to cedi amount:** $15\%$ of Mary's weekly sales $= \text{GH₵}\,60.00$.
2. **Find $1\%$ first, then multiply by $100$:**
   $$1\% = \frac{60}{15} = \text{GH₵}\,4.00 \implies 100\% = 4 \times 100 = \text{GH₵}\,400.00$$

#### Q3.3 Calculating NHIL at $2.5\%$
**Correct Answer: B. $\text{GH₵}\,60.00$**
1. **Multiply the NHIL-exclusive cost by $2.5\%$:**
   $$\text{NHIL} = \frac{2.5}{100} \times 2{,}400 = 2.5 \times 24$$
2. **Compute mentally:** $2 \times 24 = 48$ and $0.5 \times 24 = 12$, so $48 + 12 = \text{GH₵}\,60.00$.

#### Q3.4 First-Year Asset Depreciation
**Correct Answer: C. $\text{GH₵}\,6{,}800.00$**
1. **Calculate the $15\%$ depreciation loss in Year 1:**
   $$\text{Depreciation} = \frac{15}{100} \times 8{,}000 = 15 \times 80 = \text{GH₵}\,1{,}200.00$$
2. **Subtract the loss from the original price:**
   $$\text{End-of-Year Value} = 8{,}000 - 1{,}200 = \text{GH₵}\,6{,}800.00$$
   *(Trap alert: Option A, $\text{GH₵}\,1{,}200.00$, is only the amount lost — always read whether the question asks for the depreciation or the remaining value!)*

#### Q3.5 Statutory SSNIT Contribution Rates under Act 766
**Correct Answer: B. $13.0\%,\; 5.5\%,\; 18.5\%$**
1. **Recall Act 766 rates (see Figure 4):** Employer pays **$13.0\%$**, Employee pays **$5.5\%$**, and Total Mandatory Contribution is $13.0\% + 5.5\% = \mathbf{18.5\%}$.
2. **Rule out the distractors:**
   - **A** ($12.5\%, 5.0\%, 17.5\%$) are the older **PNDC Law 247** rates.
   - **C** ($13.5\%, 5.0\%, 18.5\%$) is the **Tier 1 / Tier 2 split**, not the employer/employee split.
   - **D** ($11.0\%, 2.5\%, 13.5\%$) is the internal breakdown of **Tier 1** (SSNIT pension + NHIA).

---

### Solutions — Exercise 4 (Paper 2 Structured)

- **4.1** *(5 marks)*
  - **(a)** $\text{GH₵}\,4{,}500.00$ already includes VAT ($112.5\%$), so $12.5\%$ must be applied to the $100\%$ basic cost, not to the inflated $112.5\%$ price. Taking $12.5\%$ of $4{,}500$ gives $\text{GH₵}\,562.50$ and a wrong basic cost of $4{,}500 - 562.50 = \text{GH₵}\,3{,}937.50$, which is too low by $4{,}000.00 - 3{,}937.50 = \mathbf{GH₵\,62.50}$. *(2 marks — reason 1, numerical error $\text{GH₵}\,62.50$ 1)*
  - **(b)** At $12.5\%$ VAT, $\text{GH₵}\,3{,}375.00$ represents $112.5\%$:
    $$\text{Basic Cost} = \frac{100}{112.5} \times 3{,}375 = \frac{337{,}500}{112.5} = \mathbf{GH₵\,3{,}000.00}$$
    $$\text{VAT Paid} = 3{,}375 - 3{,}000 = \mathbf{GH₵\,375.00}$$
    *(3 marks — setting $112.5\%$ 1, basic cost $\text{GH₵}\,3{,}000$ 1, VAT $\text{GH₵}\,375$ 1)*

- **4.2** *(5 marks)*
  - **(a)** At the start of Year 1, the asset's current book value **equals** its original cost ($\text{GH₵}\,10{,}000$), so $20\%$ of original cost and $20\%$ of book value both remove $\text{GH₵}\,2{,}000$, leaving $\text{GH₵}\,8{,}000$. *(1 mark)*
  - **(b)** From Figure 3 at Year 4: Reducing-balance value $= \text{GH₵}\,4{,}096$; Straight-line value $= \text{GH₵}\,2{,}000$.
    $$\text{Difference} = 4{,}096 - 2{,}000 = \mathbf{GH₵\,2{,}096.00}$$
    *(2 marks — reading both values 1, subtraction $\text{GH₵}\,2{,}096$ 1)*
  - **(c)** The **straight-line method** reaches $\text{GH₵}\,0.00$ at Year 5:
    - Straight-line Year 5: $2{,}000 - 2{,}000 = \mathbf{GH₵\,0.00}$.
    - Reducing-balance Year 5: $4{,}096 \times 0.8 = \mathbf{GH₵\,3{,}276.80}$.
    *(2 marks — identifying straight-line 1, verifying both Year 5 values 1)*

- **4.3** *(4 marks)*
  - **(a)** Annual interest $= \frac{4{,}500 \times 3}{100} = \text{GH₵}\,135.00$ per year. Three equal yearly blocks give $3 \times 135 = \mathbf{GH₵\,405.00}$. *(2 marks)*
  - **(b)** For $8$ years: $I_8 = 8 \times 135 = \text{GH₵}\,1{,}080.00$, so Total Amount:
    $$A_8 = 4{,}500 + 1{,}080 = \mathbf{GH₵\,5{,}580.00}$$
    *(2 marks — 8-year interest 1, total amount $\text{GH₵}\,5{,}580$ 1)*

- **4.4** *(4 marks)*
  - **(a)** On basic monthly salary $\text{GH₵}\,4{,}000.00$:
    - (i) Tier 1 SSNIT ($11.0\%$): $0.11 \times 4{,}000 = \mathbf{GH₵\,440.00}$.
    - (ii) NHIA ($2.5\%$): $0.025 \times 4{,}000 = \mathbf{GH₵\,100.00}$.
    - (iii) Tier 2 Trustee ($5.0\%$): $0.05 \times 4{,}000 = \mathbf{GH₵\,200.00}$.
    *(3 marks — 1 mark each)*
  - **(b)** Sum $= 440 + 100 + 200 = \text{GH₵}\,740.00$. Check: $18.5\% \times 4{,}000 = 0.185 \times 4{,}000 = \text{GH₵}\,740.00$ ✓. *(1 mark)*

- **4.5** *(2 marks)* `[Review]`
  $$203.90 - 125.47 = 78.43 \approx \mathbf{78.4}\text{ (to 1 d.p.)}$$
  *(2 marks — exact subtraction $78.43$ 1, rounding to $78.4$ 1)*

---

### Solutions — Exercise 5 (Paper 2 Structured)

- **5.1** *(4 marks — Bank `Q_7c5727cb56e9` part (a))*
  - **(a)** Since $15\%$ of the basic price $= \text{GH₵}\,90.00$:
    $$\text{Basic Price} = \frac{100}{15} \times 90 = 100 \times 6 = \mathbf{GH₵\,600.00}$$
    *(2 marks — method 1, answer $\text{GH₵}\,600.00$ 1)*
  - **(b)** Total amount paid including VAT:
    $$600.00 + 90.00 = \mathbf{GH₵\,690.00}$$
    *(2 marks — addition 1, answer $\text{GH₵}\,690.00$ 1)*

- **5.2** *(4 marks — NaCCA `B9.1.4.1.2` E.g.6)*
  - **(a)** NHIL-inclusive price represents $100\% + 2.5\% = 102.5\%$:
    $$\text{NHIL-Exclusive Cost} = \frac{100}{102.5} \times 1{,}200 = \frac{120{,}000}{102.5} = 1{,}170.7317… \approx \mathbf{GH₵\,1{,}170.73}$$
    *(3 marks — $102.5\%$ ratio 1, division 1, rounded $\text{GH₵}\,1{,}170.73$ 1)*
  - **(b)** $\text{NHIL Charged} = 1{,}200.00 - 1{,}170.73 = \mathbf{GH₵\,29.27}$. *(1 mark)*

- **5.3** *(4 marks)*
  - **(a)** Combined tax percentage $= 2.5\% + 2.5\% + 15\% = \mathbf{20\%}$. *(1 mark)*
  - **(b)** Total tax $= \frac{20}{100} \times 6{,}000 = \mathbf{GH₵\,1{,}200.00}$; Final invoice price $= 6{,}000 + 1{,}200 = \mathbf{GH₵\,7{,}200.00}$. *(3 marks — tax formula 1, $\text{GH₵}\,1{,}200$ 1, final price $\text{GH₵}\,7{,}200$ 1)*

- **5.4** *(6 marks — BECE 1992 `Q_d0b5787074a1` adapted)*
  - **(a)** Expenses:
    - Income tax $= 15\% \times 24{,}000 = \text{GH₵}\,3{,}600.00$.
    - Property tax $= 25\% \times 24{,}000 = \text{GH₵}\,6{,}000.00$.
    - Repairs $= \text{GH₵}\,1{,}000.00$.
    - Total expenses $= 3{,}600 + 6{,}000 + 1{,}000 = \mathbf{GH₵\,10{,}600.00}$. *(3 marks — each tax 1, total 1)*
  - **(b)** Remainder $= 24{,}000 - 10{,}600 = \mathbf{GH₵\,13{,}400.00}$. *(1 mark)*
  - **(c)** Percentage retained:
    $$\frac{13{,}400}{24{,}000} \times 100\% = \frac{1340}{24}\% = 55.8333…\% \approx \mathbf{55.83\%}$$
    *(2 marks — ratio × 100 1, rounded $55.83\%$ 1)*

- **5.5** *(5 marks)*
  - **(a)** Annual premium $= \frac{2.4}{100} \times 450{,}000 = 2.4 \times 4{,}500 = \mathbf{GH₵\,10{,}800.00}$. *(2 marks)*
  - **(b)** Here $3.5\%$ of Insured Value $= \text{GH₵}\,4{,}200.00$:
    $$\text{Insured Value} = \frac{100}{3.5} \times 4{,}200 = \frac{420{,}000}{3.5} = \mathbf{GH₵\,120{,}000.00}$$
    *(3 marks — reverse proportion 1, calculation 1, $\text{GH₵}\,120{,}000$ 1)*

---

### Solutions — Exercise 6 (Paper 2 Structured)

- **6.1** *(5 marks — NaCCA `B9.1.4.1.2` E.g.5)*  
  Original value $V_0 = \text{GH₵}\,1{,}800.00$. Each year's loss is calculated on $\text{GH₵}\,1{,}800.00$:
  - **Year 1 ($5\%$):** Loss $= 0.05 \times 1{,}800 = \text{GH₵}\,90.00 \implies \text{Value} = 1{,}800 - 90 = \mathbf{GH₵\,1{,}710.00}$. *(1 mark)*
  - **Year 2 ($10\%$):** Loss $= 0.10 \times 1{,}800 = \text{GH₵}\,180.00 \implies \text{Value} = 1{,}710 - 180 = \mathbf{GH₵\,1{,}530.00}$. *(1 mark)*
  - **Year 3 ($15\%$):** Loss $= 0.15 \times 1{,}800 = \text{GH₵}\,270.00 \implies \text{Value} = 1{,}530 - 270 = \mathbf{GH₵\,1{,}260.00}$. *(1 mark)*
  - **Year 4 ($22\%$):** Loss $= 0.22 \times 1{,}800 = \text{GH₵}\,396.00 \implies \text{Value} = 1{,}260 - 396 = \mathbf{GH₵\,864.00}$. *(2 marks — Year 4 loss 1, final value $\text{GH₵}\,864.00$ 1)*

- **6.2** *(5 marks)*
  - **(a)** Annual depreciation $= \frac{12.5}{100} \times 320{,}000 = \frac{1}{8} \times 320{,}000 = \mathbf{GH₵\,40{,}000.00}$. *(2 marks)*
  - **(b)** Total depreciation over $5$ years $= 5 \times 40{,}000 = \text{GH₵}\,200{,}000.00$.
    $$\text{Book Value after 5 Years} = 320{,}000 - 200{,}000 = \mathbf{GH₵\,120{,}000.00}$$
    *(2 marks)*
  - **(c)** Years to reach $\text{GH₵}\,0$: $\frac{320{,}000}{40{,}000} = \mathbf{8\text{ years}}$. *(1 mark)*

- **6.3** *(4 marks)*  
  Reducing balance at $10\%$ keeps $90\%$ ($0.9$) each year:
  - End of Year 1: $50{,}000 \times 0.9 = \text{GH₵}\,45{,}000.00$.
  - End of Year 2: $45{,}000 \times 0.9 = \text{GH₵}\,40{,}500.00$.
  - End of Year 3: $40{,}500 \times 0.9 = \mathbf{GH₵\,36{,}450.00}$. *(Or directly: $50{,}000 \times (0.9)^3 = 50{,}000 \times 0.729 = \text{GH₵}\,36{,}450.00$.)*
  - Total depreciation $= 50{,}000 - 36{,}450 = \mathbf{GH₵\,13{,}550.00}$.
  *(4 marks — Year 1/2 values 1, Year 3 value $\text{GH₵}\,36{,}450$ 2, total depreciation $\text{GH₵}\,13{,}550$ 1)*

- **6.4** *(3 marks)*
  - **(a)** Depreciation $= 120{,}000 - 102{,}000 = \mathbf{GH₵\,18{,}000.00}$. *(1 mark)*
  - **(b)** Percentage rate $= \frac{18{,}000}{120{,}000} \times 100\% = \frac{18}{120} \times 100\% = \mathbf{15\%}$. *(2 marks)*

- **6.5** *(4 marks)* `[Review]`
  - **(a)** Prime factors: $16 = 2^4$, $20 = 2^2 \times 5$. Therefore $\text{LCM}(16, 20) = 2^4 \times 5 = 16 \times 5 = \mathbf{80}$. *(2 marks)*
  - **(b)** $(2^5 \times 3^3) \div (2^3 \times 3^2) = 2^{5-3} \times 3^{3-2} = 2^2 \times 3^1 = 4 \times 3 = \mathbf{12}$. *(2 marks)*

---

### Solutions — Exercise 7 (Paper 2 Structured)

- **7.1** *(6 marks — NaCCA `B9.1.4.1.3` E.g.2)*  
  Basic monthly salary $= \text{GH₵}\,3{,}256.50$:
  - **(a)** Employer ($13.0\%$): $0.13 \times 3{,}256.50 = 423.345 \approx \mathbf{GH₵\,423.35}$. *(2 marks)*
  - **(b)** Employee ($5.5\%$): $0.055 \times 3{,}256.50 = 179.1075 \approx \mathbf{GH₵\,179.11}$. *(2 marks)*
  - **(c)** Total monthly contribution ($18.5\%$): $0.185 \times 3{,}256.50 = 602.4525 \approx \mathbf{GH₵\,602.45}$ *(note: summing the two pre-rounded figures gives $\text{GH₵}\,602.46$; always compute from unrounded values to avoid rounding drift)*.  
    Salary left after employee's $5.5\%$ deduction $= 3{,}256.50 - 179.11 = \mathbf{GH₵\,3{,}077.39}$. *(2 marks — total 1, remaining salary 1)*

- **7.2** *(5 marks — NaCCA `B9.1.4.1.3` E.g.3)*  
  Under PNDC Law 247, employee ($5.0\%$) $= \text{GH₵}\,440.54$:
  - **(a)** Employer ($12.5\%$):
    $$\frac{12.5}{5.0} \times 440.54 = 2.5 \times 440.54 = \mathbf{GH₵\,1{,}101.35}$$
    *(2 marks)*
  - **(b)** Basic monthly salary ($100\%$):
    $$\frac{100}{5} \times 440.54 = 20 \times 440.54 = \mathbf{GH₵\,8{,}810.80}$$
    *(2 marks)*
  - **(c)** Total monthly contribution $= 440.54 + 1{,}101.35 = \mathbf{GH₵\,1{,}541.89}$. *(1 mark)*

- **7.3** *(6 marks)*  
  Under Act 766, Akua's $5.5\%$ $= \text{GH₵}\,264.00$:
  - **(a)** Basic monthly salary:
    $$\frac{100}{5.5} \times 264 = \frac{26{,}400}{5.5} = \mathbf{GH₵\,4{,}800.00}$$
    *(2 marks)*
  - **(b)** Employer monthly contribution ($13.0\%$): $0.13 \times 4{,}800 = \mathbf{GH₵\,624.00}$. *(2 marks)*
  - **(c)** Monthly Tier 2 ($5.0\%$) $= 0.05 \times 4{,}800 = \text{GH₵}\,240.00$. Over $12$ months: $12 \times 240 = \mathbf{GH₵\,2{,}880.00}$. *(2 marks)*

- **7.4** *(3 marks)*  
  Percentage difference between Act 766 ($18.5\%$) and PNDC Law 247 ($17.5\%$) $= 1.0\%$ per month.
  - Monthly difference $= 1\% \times 5{,}000 = \text{GH₵}\,50.00$.
  - Annual ($12$-month) difference $= 12 \times 50 = \mathbf{GH₵\,600.00}$. *(3 marks — $1\%$ rate diff 1, monthly $\text{GH₵}\,50$ 1, annual $\text{GH₵}\,600$ 1)*

- **7.5** *(3 marks)* `[Review]`
  - **(a)** Every element of $Q$ ($4$ and $8$) is also a member of $P = \{2, 4, 6, 8, 10\}$ (and $Q \ne P$), so $Q$ is a proper subset of $P$ ($Q \subset P$). *(1 mark)*
  - **(b)** $P \cap Q' = \mathbf{\{2, 6, 10\}}$; since $Q \subset P$, $P \cup Q = P$, so $n(P \cup Q) = \mathbf{5}$. *(2 marks)*

---

### Solutions — Exercise 8 (Paper 2 Structured)

- **8.1** *(5 marks — NaCCA `B9.1.4.1.3` E.g.4a)*
  - **(a)** For $n = 20$ years under Act 766:
    $$\text{Pension Right} = 37.5\% + 1.125\% \times (20 - 15) = 37.5\% + 5.625\% = \mathbf{43.125\%}$$
    *(2 marks — formula substitution 1, exact $43.125\%$ 1)*
  - **(b)** Using exact $43.125\%$:
    $$\text{Annual Pension} = \frac{43.125}{100} \times 15{,}000 = \mathbf{GH₵\,6{,}468.75}$$
    $$\text{Monthly Pension} = \frac{6{,}468.75}{12} = 539.0625 \approx \mathbf{GH₵\,539.06}$$
    *(Note: Using the NaCCA print rounded figure $43.13\%$ gives Annual $= \text{GH₵}\,6{,}469.50$ and Monthly $= 6{,}469.50 \div 12 \approx \text{GH₵}\,539.13$. Both methods are credited when clearly stated!)* *(3 marks — annual formula 1, annual value 1, monthly $\div 12$ 1)*

- **8.2** *(4 marks — NaCCA `B9.1.4.1.3` E.g.4b)*  
  Since $7\frac{1}{2}\text{ years} < 15\text{ years}$, the worker receives Act 766's **minimum invalidity pension right of $37.5\%$**:
  - **Annual Invalidity Benefit:**
    $$\frac{37.5}{100} \times 8{,}450.40 = 0.375 \times 8{,}450.40 = \mathbf{GH₵\,3{,}168.90}$$
  - **Monthly Invalidity Benefit:**
    $$\frac{3{,}168.90}{12} = 264.075 \approx \mathbf{GH₵\,264.08}$$
  *(4 marks — identifying $37.5\%$ rule 1, annual calculation $\text{GH₵}\,3{,}168.90$ 2, monthly $\text{GH₵}\,264.08$ 1)*

- **8.3** *(3 marks — NaCCA `B9.1.4.1.3` E.g.4c)*  
  Total contributions $C = \text{GH₵}\,112{,}426.29$, interest rate $= 15\%$:
  - **Interest accrued:** $0.15 \times 112{,}426.29 = 16{,}863.9435 \approx \text{GH₵}\,16{,}863.94$.
  - **Survivor's Lump Sum Benefit:**
    $$112{,}426.29 + 16{,}863.9435 = 129{,}290.2335 \approx \mathbf{GH₵\,129{,}290.23}$$
  *(3 marks — $15\%$ interest 1, addition 1, rounded $\text{GH₵}\,129{,}290.23$ 1)*

- **8.4** *(5 marks)*
  - **(a)** For $n = 28$ years under PNDC Law 247:
    $$\text{Pension Right} = 50.0\% + 1.5\% \times (28 - 20) = 50.0\% + 12.0\% = \mathbf{62.0\%}$$
    *(2 marks)*
  - **(b)** Annual and monthly pension on $\text{GH₵}\,24{,}000.00$:
    $$\text{Annual Pension} = \frac{62}{100} \times 24{,}000 = 62 \times 240 = \mathbf{GH₵\,14{,}880.00}$$
    $$\text{Monthly Pension} = \frac{14{,}880}{12} = \mathbf{GH₵\,1{,}240.00}$$
    *(3 marks — annual formula 1, $\text{GH₵}\,14{,}880$ 1, monthly $\text{GH₵}\,1{,}240$ 1)*

- **8.5** *(4 marks)* `[Review]`
  - **(a)** Convert to common denominator $60$: $\frac{2}{3} = \frac{40}{60}$, $\frac{3}{4} = \frac{45}{60}$, $\frac{4}{5} = \frac{48}{60}$. Ascending order: $\mathbf{\frac{2}{3},\; \frac{3}{4},\; \frac{4}{5}}$. *(2 marks)*
  - **(b)** $(0.07 \times 0.02) \div 14 = 0.0014 \div 14 = 0.0001 = \mathbf{1 \times 10^{-4}}$ *(or $1.0 \times 10^{-4}$)*. *(2 marks)*
