# Lesson 17 — Number Systems: Binary Data Representation (Base 10 ↔ Base 2) & Character Codes

**Subject:** Computing (Grade 9 / Basic 9)
**Strand 4:** Computational Thinking | **Sub-strand 1:** Introduction to Programming
**NaCCA Indicator:** `B9.4.1.1.1` *(Describe the conversion of decimal into binary data type for a computer to recognise the meaning, process and store — including Decimal ↔ Binary ↔ Hexadecimal conversions, Base-2 arithmetic and ASCII/Unicode character encoding)*
**BECE Paper 2 Alignment:** Compulsory 24-mark practical / scenario (`Q1`) + 12-mark structured theory (`Q2–Q5`)

---

## Preamble

When you type the letter **`A`**, enter your BECE score **`45`**, tap a Mobile Money amount in **`GH₵`**, or save a voice recording on a phone, it feels as if the computer naturally understands English letters, decimal numbers and music. Inside the processor, however, there are no letters or decimal digits at all — only billions of microscopic electronic switches called **transistors**. Each transistor can hold only **two reliable electrical states**: **OFF (`0`, low/no voltage)** or **ON (`1`, high voltage)**. Because every number, word, image and instruction inside a computer is translated into patterns of `0`s and `1`s, digital computers are built on the **Binary number system (Base 2)**.

Humans count in **Decimal (Base 10)** because we have ten fingers (`0–9`), whereas programmers and engineers also use **Hexadecimal (Base 16, digits `0–9` and `A–F`)** as a compact shorthand because every single hexadecimal digit matches exactly **four binary bits** (one **nibble**). In Basic 7 and Basic 8, you learnt fundamental programming data types (`Integer`, `Float`, `String`, `Boolean`), variables and operators. Grade 9 opens the hood to reveal how the computer stores those values at the machine level. In BECE Computing Paper 1 and Paper 2, examiners heavily test **Decimal → Binary** conversion (such as `15₁₀ → 1111₂` and `29₁₀ → 11101₂`), **Binary → Decimal** conversion (such as `10010₂ → 18₁₀` and `11011₂ → 27₁₀`), **Hexadecimal ↔ Binary** conversion (such as `A2₁₆ → 10100010₂`), **binary addition and subtraction**, **data storage units** (`Bit, Nibble, Byte, KB, MB, GB, TB`) and **ASCII / Unicode** character encoding.

**Words to know first:**
- **Number system (base / radix)** — a method of representing numbers using a fixed count of unique symbols; the **base** tells you how many digits exist and what power each column multiplies by (Base 10, Base 2 or Base 16).
- **Binary number system (Base 2)** — the machine number system used by digital computers, containing only **two digits: `0` and `1`**.
- **Decimal (denary) number system (Base 10)** — the everyday human counting system using **ten digits (`0, 1, 2, 3, 4, 5, 6, 7, 8, 9`)** with place values in powers of 10 (`1, 10, 100, 1000…`).
- **Hexadecimal number system (Base 16)** — a compact 16-symbol computer shorthand using **`0–9`** plus **`A=10, B=11, C=12, D=13, E=14, F=15`**; one hex digit equals one 4-bit nibble.
- **Transistor** — a microscopic semiconductor electronic switch inside a CPU or memory chip that turns **OFF (`0`)** or **ON (`1`)** millions of times per second.
- **Bit (Binary Digit, `b`)** — the smallest single unit of digital data inside a computer, storing either **`0`** (OFF) or **`1`** (ON).
- **Nibble** — a group of **4 bits** (half of a byte), capable of representing values `0` to `15` (one hexadecimal digit).
- **Byte (`B`)** — a standard group of **8 bits** (two nibbles), capable of holding `256` distinct binary patterns (`00000000₂` to `11111111₂`, or decimal `0` to `255`) — enough to encode one standard ASCII character.
- **MSB (Most Significant Bit)** — the **leftmost** bit in a binary number, carrying the **largest** place value (for example, `128` in an 8-bit byte).
- **LSB (Least Significant Bit)** — the **rightmost** bit in a binary number, carrying the **smallest** place value (`2⁰ = 1`), which also tells whether the number is odd (`1`) or even (`0`).
- **Data storage units (`KB, MB, GB, TB`)** — progressively larger multiples of bytes (**Kilobyte, Megabyte, Gigabyte, Terabyte**), where each binary step multiplies by **`1,024` (`2¹⁰`)** — commonly approximated as **`1,000`** in exam estimates.
- **Digital format** — representing information as discrete binary numbers (`0`s and `1`s) rather than continuous analogue waves.
- **Character encoding** — a standardised lookup table assigning a unique numeric code (and binary bit pattern) to every keyboard letter, digit, punctuation mark and symbol.
- **ASCII (American Standard Code for Information Interchange)** — a classic 7-bit (128 characters) / extended 8-bit (256 characters) encoding standard covering English letters (`'A' = 65`, `'a' = 97`), digits (`'0' = 48`) and basic punctuation.
- **Unicode (UTF-8)** — the modern universal character-encoding standard capable of representing over 149,000 global characters across every world language, including Ghanaian currency (`GH₵`) and Twi/Ewe/Ga letters (`ɛ`, `ɔ`).

---

## Theory Questions and Answers

### A. Why Computers Use Binary and Data Storage Units (`B9.4.1.1.1`)

Q1. Why do digital computers use the **binary number system (Base 2)** instead of the everyday decimal system (Base 10)?
Ans. Digital computers use binary because their electronic circuits consist of microscopic switches called **transistors** that reliably hold only **two clear voltage states** — **OFF (`0`)** and **ON (`1`)** — making processing fast, simple and highly resistant to electrical noise.

Q2. What do the two binary digits **`0`** and **`1`** represent inside a computer's electronic circuits?
Ans. Inside a computer circuit, **`0`** represents an **OFF** switch (low or no electrical voltage / Boolean `False`), whereas **`1`** represents an **ON** switch (high electrical voltage / Boolean `True`).

Q3. What is a **bit**, a **nibble**, and a **byte**?
Ans. A **bit** (*binary digit*) is a single `0` or `1`, a **nibble** is a group of **4 bits** (half a byte), and a **byte** is a standard group of **8 bits** (two nibbles) used to store one basic character.

Q4. Copy and study the **Data Storage Units Hierarchy** shown in **Panel `A`** of **Figure 2**, from smallest to largest.
Ans.

| Unit | Symbol | Exact Binary Equivalent | Common Exam Approximation | Real-World File Example |
| :--- | :---: | :--- | :--- | :--- |
| **Bit** | `b` | Single `0` or `1` | 1 switch state | One `True`/`False` flag |
| **Nibble** | — | `4 bits` | Half a byte | One hexadecimal digit (`0–F`) |
| **Byte** | `B` | `8 bits` (`2 nibbles`) | `8 bits` | One ASCII letter (e.g. `'A'`) |
| **Kilobyte** | `KB` | `1,024 Bytes` (`2¹⁰ B`) | `≈ 1,000 Bytes` | Short plain-text essay page |
| **Megabyte** | `MB` | `1,024 KB` (`2²⁰ B`) | `≈ 1,000 KB` | Smartphone photo or MP3 song |
| **Gigabyte** | `GB` | `1,024 MB` (`2³⁰ B`) | `≈ 1,000 MB` | HD movie or OS installer |
| **Terabyte** | `TB` | `1,024 GB` (`2⁴⁰ B`) | `≈ 1,000 GB` | External backup hard drive |

The pattern is that moving up from **Byte → KB → MB → GB → TB** multiplies by **`1,024`** in exact binary computing (or **`1,000`** in standard SI exam approximations).

---

### B. Converting Decimal (Base 10) ↔ Binary (Base 2) (`B9.4.1.1.1`)

Q5. State the **eight place values** of an 8-bit binary byte from left (**MSB**) to right (**LSB**).
Ans. Reading from left (**MSB**, `2⁷`) to right (**LSB**, `2⁰`), the eight binary place values double at every step leftward: **`128, 64, 32, 16, 8, 4, 2, 1`**.

Q6. Write **four** sequential procedural steps to convert a **Binary number (Base 2)** into a **Decimal number (Base 10)** using the **8-bit place-value table** (shown in **Panel `A`** of **Figure 1**).
Ans.
1. Write the powers-of-two place-value headings from right to left (`1, 2, 4, 8, 16, 32, 64, 128`) as far as the binary number requires.
2. Place each bit of the binary number neatly beneath its matching place-value column, aligning the rightmost bit (**LSB**) under **`1`**.
3. Multiply every bit by its column's place value (keeping every column that has a **`1`** and ignoring columns that have a **`0`**).
4. Add all the kept place values together to obtain the exact **Base 10 (decimal)** result.

Q7. Write **four** sequential procedural steps to convert a **Decimal number (Base 10)** into a **Binary number (Base 2)** using the **repeated division-by-2 method** (shown in **Panel `B`** of **Figure 1**).
Ans.
1. Divide the decimal number by **`2`**, writing down the **whole-number quotient** and recording the **remainder** (`0` if even, `1` if odd) beside it.
2. Divide the new quotient by **`2`** again and record the next remainder.
3. Repeat dividing each new quotient by **`2`** until the **quotient reaches `0`**.
4. Read all recorded remainders **from bottom to top** (from the last remainder **MSB** up to the first remainder **LSB**) to form the exact **Base 2 (binary)** number.

![Converting Between Base 2 Binary and Base 10 Decimal](diagrams/figure_01_binary_place_value_and_division.png)

*Figure 1: Side-by-side exact inverse conversion methods — Panel A: 8-bit place-value table converting 00101101₂ → 45₁₀ (showing MSB badge C and LSB badge D); Panel B: repeated division-by-2 ladder converting 45₁₀ → 101101₂ by reading remainders bottom-to-top.*

Q8. Explain the alternative **Sum-of-Powers-of-2** method for converting Decimal (`45₁₀`) to Binary quickly.
Ans. Write the binary place values (`128, 64, 32, 16, 8, 4, 2, 1`), subtract the largest place value that fits into the decimal number placing a **`1`** in that column and **`0`** where a column is too large: for **`45₁₀`**, `45 − 32 = 13` (`32 → 1`), `16 > 13` (`16 → 0`), `13 − 8 = 5` (`8 → 1`), `5 − 4 = 1` (`4 → 1`), `2 > 1` (`2 → 0`), `1 − 1 = 0` (`1 → 1`), giving **`101101₂`** (or **`00101101₂`** in 8 bits).

Q9. Study the worked **Decimal ↔ Binary conversion verification table** below.
Ans.

| Decimal (Base 10) | Powers-of-2 Breakdown | Binary (Base 2) | 8-Bit Byte Form |
| :---: | :--- | :---: | :---: |
| **`10₁₀`** | `8 + 2` | `1010₂` | `00001010₂` |
| **`15₁₀`** | `8 + 4 + 2 + 1` | `1111₂` | `00001111₂` |
| **`18₁₀`** | `16 + 2` | `10010₂` | `00010010₂` |
| **`27₁₀`** | `16 + 8 + 2 + 1` | `11011₂` | `00011011₂` |
| **`29₁₀`** | `16 + 8 + 4 + 1` | `11101₂` | `00011101₂` |
| **`45₁₀`** | `32 + 8 + 4 + 1` | `101101₂` | `00101101₂` |
| **`65₁₀`** | `64 + 1` | `1000001₂` | `01000001₂` |
| **`156₁₀`** | `128 + 16 + 8 + 4` | `10011100₂` | `10011100₂` |
| **`255₁₀`** | `128 + 64 + 32 + 16 + 8 + 4 + 2 + 1` | `11111111₂` | `11111111₂` |

---

### C. Hexadecimal (Base 16) Conversions (`B9.4.1.1.1` NaCCA Exemplar 1)

Q10. Why do programmers use the **Hexadecimal number system (Base 16)** alongside binary?
Ans. Programmers use hexadecimal because long strings of `0`s and `1`s are hard for humans to read without error, whereas every **one hexadecimal digit (`0–9, A–F`)** compresses exactly **four binary bits (1 nibble)** cleanly — making memory addresses, MAC addresses and web RGB colour codes (such as `#1F4E79`) short and easy to read.

Q11. Write **three** sequential procedural steps to convert **Hexadecimal (Base 16) → Binary (Base 2)** using the 4-bit Nibble Map in **Panel `C`** of **Figure 2**.
Ans.
1. Separate each hexadecimal digit cleanly (for example, **`A2₁₆`** → **`A`** and **`2`**).
2. Replace every single hex digit with its exact **4-bit binary nibble** from the nibble map (`A = 10₁₀ = 1010₂`, `2 = 0010₂`, keeping leading zeros inside each 4-bit group).
3. Join the 4-bit nibbles in order to form the final binary value: **`A2₁₆ = 10100010₂`**.

Q12. Write **three** sequential procedural steps to convert **Binary (Base 2) → Hexadecimal (Base 16)** using 4-bit nibbles.
Ans.
1. Group the binary bits into **4-bit nibbles starting from the right (LSB)**, padding the leftmost group with leading zeros if it has fewer than 4 bits (for example, `11001010₂` → `1100` and `1010`).
2. Convert each 4-bit nibble into its single Base 16 symbol (`1100₂ = 12₁₀ = C`, `1010₂ = 10₁₀ = A`).
3. Combine the symbols in order to write the hexadecimal value: **`11001010₂ = CA₁₆`**.

Q13. How do you convert **Decimal (Base 10) → Hexadecimal (Base 16)**?
Ans. Divide the decimal number repeatedly by **`16`** and read remainders **bottom-to-top** (replacing `10–15` with `A–F`): for **`180₁₀`**, `180 ÷ 16 = 11` remainder `4`, then `11 ÷ 16 = 0` remainder `11 (B)`, giving **`B4₁₆`**.

Q14. How do you convert **Hexadecimal (Base 16) → Decimal (Base 10)**?
Ans. Multiply each hexadecimal digit (replacing `A–F` with `10–15`) by its power-of-16 place value (`…, 256, 16, 1`) and add the products: for **`A2₁₆`**, `(10 × 16) + (2 × 1) = 160 + 2 = 162₁₀`.

![Data Storage Units Hierarchy, ASCII Encoding and 4-Bit Hexadecimal Nibble Map](diagrams/figure_02_data_units_and_ascii_encoding.png)

*Figure 2: Panel A — Data storage units hierarchy ladder (Bit to Terabyte); Panel B — 8-bit ASCII binary strips for 'A' (65) and 'a' (97) plus Unicode/UTF-8 overview; Panel C — Complete 4-bit Binary–Hexadecimal nibble map with worked BECE conversion A2₁₆ → 10100010₂.*

---

### D. Binary Arithmetic: Addition and Subtraction (`B9.4.1.1.1` NaCCA Exemplar 2)

Q15. State the **five fundamental rules of binary addition** (Base 2).
Ans.
- **`0 + 0 = 0`** *(sum `0`, carry `0`)*
- **`0 + 1 = 1`** *(sum `1`, carry `0`)*
- **`1 + 0 = 1`** *(sum `1`, carry `0`)*
- **`1 + 1 = 10₂`** *(write **`0`**, **carry `1`** to the next left column — because `1 + 1 = 2₁₀ = 10₂`)*
- **`1 + 1 + 1 = 11₂`** *(write **`1`**, **carry `1`** to the next left column — because `1 + 1 + 1 = 3₁₀ = 11₂`)*

Q16. Study the worked **Binary Addition** example: **`1011₂ + 0110₂`**.
Ans. Working right-to-left (LSB to MSB) and checking in decimal (`11 + 6 = 17`):

| Column (Place Value) | `16` (`2⁴`) | `8` (`2³`) | `4` (`2²`) | `2` (`2¹`) | `1` (`2⁰`) | Decimal Check |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Carry In** | `1` | `1` | `1` | `0` | — | — |
| **First number** | `0` | `1` | `0` | `1` | `1` | `11₁₀` |
| **Second number** | `0` | `0` | `1` | `1` | `0` | `+ 6₁₀` |
| **Binary Sum** | **`1`** | **`0`** | **`0`** | **`0`** | **`1`** | **`= 17₁₀`** |

Step-by-step: Col `1`: `1 + 0 = 1`; Col `2`: `1 + 1 = 10₂` (write `0`, carry `1`); Col `4`: `0 + 1 + 1(carry) = 10₂` (write `0`, carry `1`); Col `8`: `1 + 0 + 1(carry) = 10₂` (write `0`, carry `1`); Col `16`: `1(carry)`. Therefore **`1011₂ + 0110₂ = 10001₂`** (checked: `16 + 1 = 17₁₀`).

Q17. State the **four fundamental rules of binary subtraction** (Base 2).
Ans.
- **`0 − 0 = 0`**
- **`1 − 0 = 1`**
- **`1 − 1 = 0`**
- **`0 − 1 = 1`** *with a **borrow of `1`** from the next left column — borrowing `1` from the column to the left brings **`2₁₀` (`10₂`)** into the current column, so **`10₂ − 1 = 1`**.*

Q18. Study the worked **Binary Subtraction** example: **`1101₂ − 0110₂`**.
Ans. Working right-to-left (LSB to MSB) and checking in decimal (`13 − 6 = 7`):
1. Col `1` (`2⁰`): `1 − 0 = 1`.
2. Col `2` (`2¹`): `0 − 1` cannot be done directly, so **borrow `1`** from Col `4` (leaving `0` in Col `4` and bringing `10₂ = 2` into Col `2`): `10₂ − 1 = 1`.
3. Col `4` (`2²`): now `0 − 1`, so **borrow `1`** from Col `8` (leaving `0` in Col `8` and bringing `10₂ = 2` into Col `4`): `10₂ − 1 = 1`.
4. Col `8` (`2³`): now `0 − 0 = 0`.
Therefore **`1101₂ − 0110₂ = 0111₂`** (`111₂`), checked in decimal: `13 − 6 = 7` (`4 + 2 + 1 = 7`).

---

### E. Character Encoding: ASCII vs Unicode (UTF-8) (`B9.4.1.1.1`)

Q19. How does a computer store text characters such as **`'A'`**, **`'a'`** and **`'0'`** in binary?
Ans. A computer uses a standardised **character encoding table** (such as **ASCII** or **Unicode**) that assigns every character a fixed decimal code number, then stores that number in memory as an 8-bit binary byte (for example, **`'A' = 65₁₀ = 01000001₂`**, **`'a' = 97₁₀ = 01100001₂`**, and **`'0' = 48₁₀ = 00110000₂`** — illustrated in **Panel `B`** of **Figure 2**).

Q20. Differentiate between **ASCII** and **Unicode (UTF-8)** character encoding.
Ans.

| Feature | ASCII | Unicode (UTF-8) |
| :--- | :--- | :--- |
| **Bit length per character** | **7 bits** (standard, `128` characters) or **8 bits** (extended, `256` characters). | Variable **1 to 4 bytes** (`8` to `32` bits); backwards-compatible with standard ASCII for English letters. |
| **Character coverage** | English alphabet (`A–Z`, `a–z`), digits (`0–9`), punctuation and control characters only. | Over **149,000+ global characters** across African, European, Arabic, Asian and technical scripts. |
| **Ghanaian & global support** | **Cannot** represent Ghana's Cedi symbol **`₵`** or Twi/Ewe/Ga letters **`ɛ`** and **`ɔ`**. | **Fully encodes** Ghanaian **`₵`** (`U+20B5`), **`ɛ`** (`U+025B`), **`ɔ`** (`U+0254`), maths symbols and emojis. |

The difference is that ASCII is a compact 7/8-bit code limited mainly to English characters, whereas Unicode (UTF-8) is a universal multi-byte encoding capable of representing every world script including Ghanaian currency and local-language letters.

Q21. Copy and study the **Key Acronyms and Quick-Reference Table** for Number Systems and Data Representation.
Ans.

| Acronym / Symbol | Full Meaning | Exam Fact to Remember |
| :--- | :--- | :--- |
| **Bit (`b`)** | Binary Digit | Smallest data unit (`0` = OFF, `1` = ON) |
| **Byte (`B`)** | 8 Binary Digits (`2 nibbles`) | Holds values `0–255` (`11111111₂`) or 1 ASCII character |
| **MSB / LSB** | Most Significant Bit / Least Significant Bit | Leftmost bit (largest weight) vs rightmost bit (`2⁰ = 1`) |
| **KB / MB / GB / TB** | Kilobyte / Megabyte / Gigabyte / Terabyte | Exact binary step = `× 1,024` (`2¹⁰`); exam estimate `≈ 1,000` |
| **ASCII** | American Standard Code for Information Interchange | `'0' = 48`, `'A' = 65`, `'a' = 97` (uppercase + 32 = lowercase) |
| **UTF-8** | Unicode Transformation Format — 8-bit | Dominant web encoding supporting `₵, ɛ, ɔ` and global scripts |
| **Hex (`₁₆`)** | Hexadecimal (Base 16) | Uses `0–9` and `A–F` (`A=10 … F=15`); 1 Hex digit = 4 bits |

---

## Worked BECE Examination Exemplars

*Study these authentic BECE Computing questions and model marking-scheme answers carefully before attempting the 40-question drill battery.*

### Exemplar 1 *(Official BECE 2025, Paper 2 — `Q_dfb482278514` + Base-10 to Base-2 Model, 6 Marks)*

**(a)** Convert **`10010₂`** to a decimal number. `[2 marks]`
**(b)** Using repeated division by 2, convert **`45₁₀`** to a binary number, showing all quotients and remainders clearly. `[4 marks]`

**Model Marking-Scheme Answer:**
- **(a)** Expand **`10010₂`** using binary place values (`16, 8, 4, 2, 1`):
  `(1 × 2⁴) + (0 × 2³) + (0 × 2²) + (1 × 2¹) + (0 × 2⁰)`
  `= (1 × 16) + 0 + 0 + (1 × 2) + 0` `(1 mark for expansion)`
  `= 16 + 2 =` **`18₁₀`** `(1 mark for final answer)`. `[2 marks]`
- **(b)** Repeated division of **`45₁₀`** by `2`:
  - `45 ÷ 2 = 22` remainder **`1`** *(LSB)*
  - `22 ÷ 2 = 11` remainder **`0`**
  - `11 ÷ 2 = 5` remainder **`1`**
  - `5 ÷ 2 = 2` remainder **`1`**
  - `2 ÷ 2 = 1` remainder **`0`**
  - `1 ÷ 2 = 0` remainder **`1`** *(MSB)* `(3 marks for accurate division steps & remainders)`
  - Reading remainders **bottom-to-top**: **`45₁₀ = 101101₂`** `(1 mark)`. `[4 marks]`

---

### Exemplar 2 *(Official WAEC BECE 2024 & 2025, Paper 1 Objective — `Q_1f4121d12d1c` & `Q_2866c33ef3a6`, 2 × 1 = 2 Marks)*

**Item A *(WAEC BECE 2024)*:** Convert **`15ten`** to a binary
A. `1111₂`        B. `1110₂`        C. `1011₂`        D. `1101₂`

**Item B *(BECE 2025)*:** A student is very good at converting any integer to binary but finds it difficult to convert from hexadecimal to binary. Help the student to convert the hexadecimal number **`A2`** to binary.
A. `10100010`        B. `10010001`        C. `10001010`        D. `10000110`

**Model Answers:**
- **Item A: A — `1111₂`** `[1 mark]`. *Why:* `15 ÷ 2 = 7 R 1`, `7 ÷ 2 = 3 R 1`, `3 ÷ 2 = 1 R 1`, `1 ÷ 2 = 0 R 1` → bottom-to-top gives **`1111₂`** (checked: `8 + 4 + 2 + 1 = 15`).
- **Item B: A — `10100010`** `[1 mark]`. *Why:* Split `A2₁₆` into two 4-bit nibbles: `A` (`10₁₀`) = **`1010`** and `2` (`2₁₀`) = **`0010`** → joining gives **`10100010₂`**.

---

### Exemplar 3 *(NaCCA `B9.4.1.1.1` Exemplar 2 — Binary Arithmetic & ASCII Encoding, 8 Marks)*

**(a)** Calculate the binary sum **`10110₂ + 01101₂`**, verifying your answer in Base 10. `[3 marks]`
**(b)** Calculate the binary difference **`10010₂ − 01101₂`**, verifying your answer in Base 10. `[3 marks]`
**(c)** Given that uppercase **`'A'`** has ASCII code **`65`**, write the **8-bit ASCII binary code** for **`'B'`** (`66`). `[2 marks]`

**Model Marking-Scheme Answer:**
- **(a)** Binary addition **`10110₂ + 01101₂`** (right-to-left):
  - Col `1`: `0 + 1 = 1`; Col `2`: `1 + 0 = 1`; Col `4`: `1 + 1 = 10₂` (write `0`, carry `1`); Col `8`: `0 + 1 + 1(carry) = 10₂` (write `0`, carry `1`); Col `16`: `1 + 0 + 1(carry) = 10₂` (write `0`, carry `1`); Col `32`: `1`.
  - Answer: **`100011₂`** `(2 marks)`. *Decimal check:* `22 + 13 = 35` (`32 + 2 + 1 = 35`) `(1 mark)`. `[3 marks]`
- **(b)** Binary subtraction **`10010₂ − 01101₂`** (`18 − 13`):
  - Col `1`: `0 − 1` (borrow from Col `2`, leaving `0`): `10₂ − 1 = 1`; Col `2`: `0 − 0 = 0`; Col `4`: `0 − 1` (borrow across Col `8` from Col `16`, making Col `16 = 0`, Col `8 = 1`, Col `4 = 10₂`): `10₂ − 1 = 1`; Col `8`: `1 − 1 = 0`; Col `16`: `0 − 0 = 0`.
  - Answer: **`00101₂`** *(or **`101₂`**)* `(2 marks)`. *Decimal check:* `18 − 13 = 5` (`4 + 1 = 5`) `(1 mark)`. `[3 marks]`
- **(c)** `'B' = 66₁₀ = 64 + 2` → 8-bit binary: **`01000010₂`** `(2 marks — decimal breakdown 1, exact 8-bit byte 1)`. `[2 marks]`

---

<!-- pagebreak -->

## Exercises (BECE Paper 1 & Paper 2 Blueprint — 40 Questions)

### Section 1 — Paper 1: Core Definitions and Concept Identification *(5 × 1 = 5 marks)*

1. *(bank, `Q_60b045f67653`)* The two digits used by a computer in data processing are
   A. 0 and 1.        B. 2 and 3.        C. 0 and 2.        D. 1 and 2.

2. *(bank, `Q_19c7f6f3eb6a`)* A bit that is turned OFF represents
   A. 1        B. –1        C. 0        D. ±1

3. *(bank, `Q_a387cc2a13d6`)* In computing, 8 bits can technically be called a
   A. Word.        B. Byte.        C. Bit.        D. Nibble.

4. *(bank, `Q_8a20afeb273a`)* Information in the computer is represented in
   A. continuous format.        B. analogue format.        C. digital format.        D. straight format.

5. *(bank, `Q_0a72de003100`)* In computing, raw or unprocessed text or fact is called
   A. record.        B. information.        C. data.        D. file.

---

### Section 2 — Paper 1: Conversions and Storage Unit Values *(5 × 1 = 5 marks)*

6. *(bank, `Q_1f4121d12d1c`)* Convert `15ten` to a binary
   A. `1111₂`        B. `1110₂`        C. `1011₂`        D. `1101₂`

7. *(bank, `Q_718436bbaaf8`)* Convert `29(base 10)` to binary.
   A. `11100`        B. `11000`        C. `11101`        D. `10101`

8. *(bank, `Q_1d03549970e9`)* The binary number `1010` is equal to decimal number
   A. `10`        B. `8`        C. `12`        D. `9`

9. *(bank, `Q_3efdde901e72`)* Convert the binary number `11011` to its decimal equivalence.
   A. `21`        B. `27`        C. `20`        D. `18`

10. *(bank, `Q_2866c33ef3a6`)* A student is very good at converting any integer to binary but finds it difficult to convert from hexadecimal to binary. Help the student to convert the hexadecimal number `A2` to binary.
    A. `10100010`        B. `10010001`        C. `10001010`        D. `10000110`

---

### Section 3 — Paper 1: Storage Specs, Exceptions (`NOT`) and Spiral Review *(5 × 1 = 5 marks)*

11. *(bank, `Q_7e0e780afe09`)* One gigabyte of data approximates to
    A. 10 megabytes of data        B. 100 megabytes of data        C. 1000 megabytes of data        D. 10,000 megabytes of data

12. *(bank, `Q_a94d15ea2aa9`)* Computer programmes use data types to hold information when developing software. The data type that is **not** valid in programming is
    A. Circular.        B. Integer.        C. Boolean.        D. Float.

13. *(bank, `Q_d92bcbc5e720`) [Review — B9 Strand 1 L02]* Which of the following is **not** a portable computing device?
    A. Desktop computer        B. Laptop        C. Tablet        D. Smart watch

14. *(bank, `Q_3d3a97e5cf7f`) [Review — B9 Strand 1 L03]* When you transfer a file from your phone to a cloud storage like Google Drive, the process is called
    A. downloading.        B. browsing.        C. uploading.        D. streaming.

15. *(bank, `Q_44fd2851f5f0`) [Review — B9 Strand 2 L09]* Which of the following is the file extension for MS Excel?
    A. `.exe`        B. `.docx`        C. `.xlsx`        D. `.mp4`

---

### Section 4 — Paper 2: Visual / Diagram Identification and Sketching *(5 Questions)*

16. Study **Figure 1** showing the two inverse methods for converting between Base 2 and Base 10.
    (a) Identify the conversion method illustrated in **Panel `A`** and the conversion method illustrated in **Panel `B`**. `(2 marks)`
    (b) Name the two bit-position labels marked **`C`** and **`D`** in Panel `A` and state the place value of each in an 8-bit byte. `(4 marks)`

17. Refer to **Panel `B`** of **Figure 1** (repeated division by 2).
    (a) Explain why the bold red arrow on the right points **upward** (*"Read remainders bottom-to-top"*) instead of downward. `(2 marks)`
    (b) State the stopping condition at the bottom of the division ladder, and verify why leading zeros in **`00101101₂`** do not change the decimal value **`45₁₀`**. `(2 marks)`

18. Study **Panel `A`** of **Figure 2** (Data Storage Units Ladder).
    (a) Arrange the following six storage units in order from **smallest to largest**: `GB, Bit, Byte, TB, Nibble, KB`. `(3 marks)`
    (b) Using the exact binary multipliers shown beside the ladder, calculate:
        (i) how many **bits** are in **2 Bytes**; `(1 mark)`
        (ii) how many **exact Megabytes (MB)** are in **3 Gigabytes (GB)**. `(2 marks)`

19. Refer to **Panel `B`** (ASCII strips) and **Panel `C`** (4-bit Hexadecimal Nibble Map) of **Figure 2**.
    (a) Looking at the two 8-bit binary strips in Panel `B` (`'A' = 01000001₂` and `'a' = 01100001₂`), identify the **single bit column** (by place value) that changes between uppercase `'A'` and lowercase `'a'`. `(2 marks)`
    (b) Using the 4-bit nibble map in Panel `C`, convert **`7B₁₆`** to an 8-bit binary number, showing each nibble clearly. `(3 marks)`

20. Draw a neat, labelled **8-bit place-value conversion table** (matching **Panel `A`** of Figure 1) showing powers of 2 (`2⁷` to `2⁰`), place values (`128` to `1`), and binary bits to convert **`10101100₂`** to **Base 10**, circling the **MSB** and **LSB** and showing the final sum clearly. `(6 marks)`

---

### Section 5 — Paper 2: Structured Theory — Definitions and Enumerated Lists *(5 Questions)*

21. (a) Explain **why** digital computers represent and process all data in the **binary number system (Base 2)** instead of decimal. `(2 marks)`
    (b) State what the binary digits **`0`** and **`1`** represent electrically inside a transistor. `(2 marks)`

22. *(bank, `Q_dfb482278514` & `Q_3ad3487295ce`)*
    (a) Convert **`10010₂`** to a decimal number, showing your place-value working. `(2 marks)`
    (b) State the number of **bits** contained in: (i) **one nibble**; (ii) **one byte**; (iii) **eight bytes (64 bits = ? nibbles)**. `(3 marks)`

23. (a) What is the **Hexadecimal number system (Base 16)**, and list all **six** letter symbols used in it alongside their decimal values (`10–15`). `(4 marks)`
    (b) State **two** practical computing uses of hexadecimal notation. `(2 marks)`

24. (a) What is **character encoding** in computing? `(2 marks)`
    (b) Explain **why** Ghana's national currency symbol **`GH₵`** and local language letters such as Twi/Ewe **`ɛ`** and **`ɔ`** require **Unicode (UTF-8)** rather than standard 7-bit **ASCII**. `(3 marks)`

25. *(bank, `Q_48abd73247a3` adapted)*
    (a) State **four** fundamental data types used in computer programming (including the type for whole numbers with no fractional part). `(4 marks)`
    (b) State how many **bytes** and **bits** are required to store the 4-letter word **`BECE`** in standard 8-bit ASCII. `(2 marks)`

---

### Section 6 — Paper 2: Comparisons, Differentiations and Table Completion *(5 Questions)*

26. Differentiate between:
    (a) **Decimal (Base 10)**, **Binary (Base 2)** and **Hexadecimal (Base 16)** number systems in terms of their base and valid digits; `(3 marks)`
    (b) the **Most Significant Bit (MSB)** and the **Least Significant Bit (LSB)** of an 8-bit binary number. `(2 marks)`

27. Differentiate between:
    (a) a **Nibble** and a **Byte**; `(2 marks)`
    (b) **ASCII** and **Unicode (UTF-8)** character encoding. `(2 marks)`

28. Differentiate between:
    (a) **digital data** and **analogue data**; `(2 marks)`
    (b) the **exact binary Kilobyte (`1,024 Bytes`)** and the **approximate exam Kilobyte (`1,000 Bytes`)**. `(2 marks)`

29. Copy and complete the **Number Systems Conversion Table** below. Show brief working beside each row in your notebook. `(8 marks)`

| Decimal (Base 10) | 8-Bit Binary (Base 2) | Hexadecimal (Base 16) |
| :---: | :---: | :---: |
| **`31₁₀`** | ……… | ……… |
| ……… | **`00111100₂`** | ……… |
| **`180₁₀`** | ……… | ……… |
| ……… | **`11111111₂`** | ……… |

30. *[Review — B9 Strand 1 L01]* Copy and complete the comparison table distinguishing a **Classical Binary Bit** from a **Quantum Computer Qubit**. `(4 marks)`

| Feature | Classical Binary Bit | Quantum Qubit |
| :--- | :--- | :--- |
| States held at one instant | ……… | ……… |
| Underlying hardware principle | ……… | ……… |

---

### Section 7 — Paper 2: Conversions, Binary Arithmetic and Acronyms *(5 Questions)*

31. Convert each of the following **Decimal (Base 10)** numbers into **Binary (Base 2)** using repeated division by 2, showing every quotient and remainder:
    (a) **`37₁₀`**; `(3 marks)`
    (b) **`100₁₀`**. `(3 marks)`

32. Convert each of the following **Binary (Base 2)** numbers into **Decimal (Base 10)** using place-value expansion:
    (a) **`110101₂`**; `(2 marks)`
    (b) **`10011001₂`**. `(3 marks)`

33. Convert the following values involving **Hexadecimal (Base 16)** using 4-bit nibbles or division by 16:
    (a) Convert **`C5₁₆`** to **8-bit binary**; `(2 marks)`
    (b) Convert **`10011101₂`** to **hexadecimal**; `(2 marks)`
    (c) Convert **`42₁₀`** to **hexadecimal**. `(2 marks)`

34. Perform each of the following **Base-2 (binary) arithmetic** operations, showing carries or borrows clearly, and verify each result in decimal:
    (a) **`1101₂ + 1011₂`**; `(3 marks)`
    (b) **`10101₂ + 11011₂`**; `(3 marks)`
    (c) **`10110₂ − 01011₂`**. `(3 marks)`

35. Write the full meaning of each of the following **six** computing acronyms from this topic:
    (a) **Bit**; `(1 mark)`
    (b) **MSB**; `(1 mark)`
    (c) **LSB**; `(1 mark)`
    (d) **ASCII**; `(1 mark)`
    (e) **UTF-8**; `(1 mark)`
    (f) **TB**. `(1 mark)`

---

### Section 8 — Paper 2: Real-World BECE Case-Study Scenarios and Spiral Review *(5 Questions)*

36. **BECE Compulsory Digital Classroom & Encoding Scenario (`10 marks`):** The Staralex JHS Computing Club is building a digital attendance display board powered by an 8-bit microcontroller.
    (a) On Monday morning, **`53`** Grade 9 pupils sign in. Convert **`53₁₀`** to an **8-bit binary byte** so the microcontroller can store the count in memory. `(3 marks)`
    (b) On Tuesday, **`26`** boys (`11010₂`) and **`23`** girls (`10111₂`) attend. Add **`11010₂ + 10111₂`** directly in **binary** and verify that your binary sum equals **`49₁₀`**. `(3 marks)`
    (c) The display board prints the 2-letter country tag **`GH`**. Given that `'A' = 65`, determine the decimal ASCII codes for **`'G'`** and **`'H'`** and write both characters as **8-bit binary bytes**. `(4 marks)`

37. **Web Colour & Storage Budget Scenario (`6 marks`):** A JHS 3 web-design student sets her school website banner to the hexadecimal colour code **`#1F4E79`** (Red = `1F₁₆`, Green = `4E₁₆`, Blue = `79₁₆`) and wants to save a **512 MB** video tutorial on a **2 GB** flash drive that already holds **1,024 MB** of school notes.
    (a) Convert the Green channel value **`4E₁₆`** into both **8-bit binary** and **decimal**. `(3 marks)`
    (b) Calculate in **exact binary Megabytes (`1 GB = 1,024 MB`)** how much free space remains on the 2 GB flash drive after saving the 512 MB video. `(3 marks)`

38. *[Review — B9 Strand 1 L03 & L04]*
    (a) A student uploads a **4 KB** text file to Google Drive. Calculate the exact size of the file in **bytes** (`1 KB = 1,024 B`) and state **one** advantage of storing school assignments in cloud storage. `(3 marks)`
    (b) Explain how a **keyboard device driver** works together with ASCII/Unicode encoding so that pressing the physical **`A`** key displays **`'A'`** on the screen. `(2 marks)`

39. *[Review — B9 Strand 2 L06]* Your Grade 9 study group is compiling a **Microsoft Word** revision leaflet on *Number Systems*.
    (a) Recommend the best **SmartArt category** to show the step-by-step workflow *Decimal Number → Divide by 2 Repeatedly → Read Remainders Bottom-to-Top → Binary Result*, and give one reason for your choice. `(2 marks)`
    (b) State the exact keyboard shortcuts inside the **SmartArt Text Pane** to **Demote** and **Promote** a bullet item. `(2 marks)`

40. *(bank, `Q_5eaee95846a2` adapted) [Review — B9 Strand 1 L05]* During a two-hour afternoon computing laboratory session practising binary-to-hexadecimal conversions, Kwesi tilts his head far forward towards a low monitor and forgets to rest his eyes.
    (a) Explain why tilting the head forward towards a low monitor is poor posture, and state **two** resulting workstation health risks. `(3 marks)`
    (b) State **two** practical ergonomic corrections — including the **20-20-20 visual rest rule** — that Kwesi should follow. `(2 marks)`

---

<!-- pagebreak -->

## Complete Answers and Marking Scheme

### Paper 1 — Objective Answers (Sections 1–3)

1. **A** — Digital computers process all data using only the two binary digits **`0`** (OFF) and **`1`** (ON).
2. **C** — In binary electronic logic, an **OFF** transistor switch represents **`0`** (while ON represents `1`).
3. **B** — **8 bits** equal **1 Byte** (whereas 4 bits make 1 Nibble).
4. **C** — Computers store and process information in discrete **digital format** (binary `0`s and `1`s), not continuous analogue signals.
5. **C** — **Data** refers to raw, unprocessed facts or text before the computer processes them into meaningful information.
6. **A** — `15₁₀ = 8 + 4 + 2 + 1 =` **`1111₂`** (`15÷2=7 R 1`, `7÷2=3 R 1`, `3÷2=1 R 1`, `1÷2=0 R 1`).
7. **C** — `29₁₀ = 16 + 8 + 4 + 1 =` **`11101₂`** (`29÷2=14 R 1`, `14÷2=7 R 0`, `7÷2=3 R 1`, `3÷2=1 R 1`, `1÷2=0 R 1`).
8. **A** — `1010₂ = (1 × 8) + (0 × 4) + (1 × 2) + (0 × 1) = 8 + 2 =` **`10₁₀`**.
9. **B** — `11011₂ = 16 + 8 + 0 + 2 + 1 =` **`27₁₀`**.
10. **A** — Splitting `A2₁₆` into 4-bit nibbles gives `A (10) = 1010` and `2 = 0010` → **`10100010₂`**.
11. **C** — In standard exam approximations, `1 Gigabyte (GB) ≈` **`1,000 Megabytes (MB)`** (exact binary value: `1,024 MB`).
12. **A** — **Circular** is NOT a valid programming data type; Integer, Boolean and Float are standard primitive data types.
13. **A** — `[Review]` A **Desktop computer** is a stationary workstation, whereas laptops, tablets and smartwatches are portable computing devices.
14. **C** — `[Review]` Transferring a local file up from a phone or PC to remote cloud storage (such as Google Drive) is called **uploading**.
15. **C** — `[Review]` **`.xlsx`** is the standard modern file extension for Microsoft Excel workbooks (`.docx` is Word, `.exe` is an executable, `.mp4` is video).

---

### Paper 2 — Theory Marking Scheme (Sections 4–8)

16. **(a)** (`1 mark each = 2 marks`):
    - **Panel `A`:** Binary → Decimal conversion using the **8-bit place-value table**.
    - **Panel `B`:** Decimal → Binary conversion using **repeated division by 2**.
    **(b)** (`2 marks each: name 1 + place value 1 = 4 marks`):
    - **`C`:** **MSB (Most Significant Bit)** — leftmost bit, place value **`128`** (`2⁷`).
    - **`D`:** **LSB (Least Significant Bit)** — rightmost bit, place value **`1`** (`2⁰`).

17. **(a)** The **first** remainder obtained from dividing by 2 belongs in the units column (**LSB**, `2⁰ = 1`), while the **last** remainder carries the highest power of 2 (**MSB**); therefore reading **bottom-to-top** places the MSB on the left and the LSB on the right in correct place-value order `(2 marks)`.
    **(b)** **Stopping condition:** stop dividing when the **quotient reaches `0`** `(1 mark)`. Leading zeros (`00` in `00101101₂`) multiply `128` and `64` by `0`, contributing zero to the sum while padding the 6-bit value cleanly into a full 8-bit byte `(1 mark)`. `(2 marks)`

18. **(a)** Ascending order (`½ mark each = 3 marks`): **`Bit` → `Nibble` → `Byte` → `KB` → `GB` → `TB`**.
    **(b)**
    - (i) `2 Bytes = 2 × 8 =` **`16 bits`** `(1 mark)`.
    - (ii) `3 GB = 3 × 1,024 MB =` **`3,072 MB`** `(2 marks — method 1, exact answer 1)`.

19. **(a)** The **`32`** (`2⁵`) bit column changes (`0` in `'A' = 65` becomes `1` in `'a' = 97`, because `97 − 65 = 32`) `(2 marks)`.
    **(b)** Converting **`7B₁₆`** via 4-bit nibbles (`3 marks`):
    - `7₁₆ =` **`0111₂`** `(1 mark)`
    - `B₁₆ (11₁₀) =` **`1011₂`** `(1 mark)`
    - Combined 8-bit binary: **`01111011₂`** `(1 mark)`.

20. Neat 8-bit place-value table earning `6 marks`:
    - Accurate 8-column header with powers (`2⁷…2⁰`) and place values (`128, 64, 32, 16, 8, 4, 2, 1`) `(2 marks)`;
    - Bits `1, 0, 1, 0, 1, 1, 0, 0` aligned accurately with **MSB** (`1` under `128`) and **LSB** (`0` under `1`) circled and labelled `(2 marks)`;
    - Active sum: `128 + 32 + 8 + 4 =` **`172₁₀`** `(2 marks)`.

21. **(a)** Computer hardware is built from billions of microscopic electronic switches (**transistors**) that reliably hold only **two distinct electrical states** (OFF and ON), making Base 2 fast, simple and immune to minor voltage fluctuations `(2 marks)`.
    **(b)** **`0`** = **OFF** (low/no electrical voltage) `(1 mark)`; **`1`** = **ON** (high electrical voltage) `(1 mark)`. `(2 marks)`

22. **(a)** `10010₂ = (1 × 16) + (0 × 8) + (0 × 4) + (1 × 2) + (0 × 1) = 16 + 2 =` **`18₁₀`** `(2 marks — expansion 1, answer 1)`.
    **(b)** (`1 mark each = 3 marks`):
    - (i) 1 nibble = **`4 bits`**
    - (ii) 1 byte = **`8 bits`**
    - (iii) 8 bytes (`64 bits`) = `64 ÷ 4 =` **`16 nibbles`**

23. **(a)** **Hexadecimal** is a **Base-16** number system using 16 symbols (`0–9` and `A–F`) `(1 mark)`. Six letter symbols (`½ mark each = 3 marks`): **`A = 10`**, **`B = 11`**, **`C = 12`**, **`D = 13`**, **`E = 14`**, **`F = 15`**. `(4 marks)`
    **(b)** Any **two** practical uses (`1 mark each = 2 marks`): web/HTML RGB colour codes (e.g. `#1F4E79`); computer memory addresses; network hardware MAC addresses; compact debugging dumps of binary bytes.

24. **(a)** **Character encoding** is a standardised lookup system that assigns a unique numeric code (and matching binary bit pattern) to every keyboard letter, digit, punctuation mark and symbol so computers can store and display text consistently `(2 marks)`.
    **(b)** Standard 7-bit **ASCII** contains only `128` slots reserved for English letters, digits and basic symbols (`0–127`), leaving no slots for Ghanaian currency **`₵`** (`U+20B5`) or local Twi/Ewe/Ga characters **`ɛ`** (`U+025B`) and **`ɔ`** (`U+0254`); **Unicode (UTF-8)** uses variable 1–4 byte codes supporting over 149,000 global characters so local scripts display accurately everywhere `(3 marks)`.

25. **(a)** Any **four** standard data types (`1 mark each = 4 marks`): **Integer** *(whole numbers with no fractional part)*, **Float / Real**, **String / Character**, **Boolean**.
    **(b)** **`BECE`** has `4` characters → **`4 Bytes`** `(1 mark)` = `4 × 8 =` **`32 bits`** `(1 mark)`. `(2 marks)`

26. **(a)** (`1 mark each = 3 marks`): **Decimal** is Base 10 using ten digits (`0–9`); **Binary** is Base 2 using two digits (`0, 1`); **Hexadecimal** is Base 16 using sixteen symbols (`0–9` and `A–F`).
    **(b)** The **MSB** (*Most Significant Bit*) is the **leftmost** bit carrying the largest place value (`128` in an 8-bit byte), whereas the **LSB** (*Least Significant Bit*) is the **rightmost** bit carrying the smallest place value (`1`, indicating odd/even) `(2 marks)`.

27. **(a)** A **Nibble** consists of **4 bits** (representing 1 hex digit, `0–15`), whereas a **Byte** consists of **8 bits** (2 nibbles, representing `0–255` or 1 ASCII character) `(2 marks)`.
    **(b)** **ASCII** uses 7/8 bits to encode `128–256` mainly English characters, whereas **Unicode (UTF-8)** uses 1–4 bytes to encode over `149,000` global symbols including Ghanaian `₵, ɛ, ɔ` `(2 marks)`.

28. **(a)** **Digital data** is represented in discrete binary steps (`0`s and `1`s) processed by computers, whereas **analogue data** varies smoothly and continuously (such as natural sound waves or mercury thermometer height) `(2 marks)`.
    **(b)** Because computers address memory in powers of 2, an **exact binary Kilobyte** equals **`2¹⁰ = 1,024 Bytes`**, whereas an **approximate exam/SI Kilobyte** rounds this to **`1,000 Bytes`** (`10³`) for quick estimation `(2 marks)`.

29. Completed table (`1 mark` per blank cell = `8 marks`):
    - Row 1 (`31₁₀`): 8-Bit Binary = **`00011111₂`** (`16+8+4+2+1`) | Hexadecimal = **`1F₁₆`** (`0001=1, 1111=F`)
    - Row 2 (`00111100₂`): Decimal = **`60₁₀`** (`32+16+8+4`) | Hexadecimal = **`3C₁₆`** (`0011=3, 1100=C`)
    - Row 3 (`180₁₀`): 8-Bit Binary = **`10110100₂`** (`128+32+16+4`) | Hexadecimal = **`B4₁₆`** (`1011=B, 0100=4`)
    - Row 4 (`11111111₂`): Decimal = **`255₁₀`** (`128+64+32+16+8+4+2+1`) | Hexadecimal = **`FF₁₆`** (`1111=F, 1111=F`)

30. `[Review — B9 Strand 1 L01]` Completed table (`1 mark` per cell = `4 marks`):
    - **States held at one instant:** Classical Bit: **Either `0` OR `1` (one state at a time)** | Quantum Qubit: **`0` AND `1` simultaneously (superposition)**
    - **Underlying hardware principle:** Classical Bit: **Electronic transistor switches (OFF/ON voltage)** | Quantum Qubit: **Subatomic quantum states (photons, trapped ions or superconducting circuits)**

31. **(a)** Convert **`37₁₀`** to binary (`3 marks`):
    - `37 ÷ 2 = 18 R 1`; `18 ÷ 2 = 9 R 0`; `9 ÷ 2 = 4 R 1`; `4 ÷ 2 = 2 R 0`; `2 ÷ 2 = 1 R 0`; `1 ÷ 2 = 0 R 1` `(2 marks)`
    - Reading bottom-to-top: **`100101₂`** *(checked: `32 + 4 + 1 = 37`)* `(1 mark)`.
    **(b)** Convert **`100₁₀`** to binary (`3 marks`):
    - `100 ÷ 2 = 50 R 0`; `50 ÷ 2 = 25 R 0`; `25 ÷ 2 = 12 R 1`; `12 ÷ 2 = 6 R 0`; `6 ÷ 2 = 3 R 0`; `3 ÷ 2 = 1 R 1`; `1 ÷ 2 = 0 R 1` `(2 marks)`
    - Reading bottom-to-top: **`1100100₂`** *(checked: `64 + 32 + 4 = 100`)* `(1 mark)`.

32. **(a)** `110101₂ = (1 × 32) + (1 × 16) + (0 × 8) + (1 × 4) + (0 × 2) + (1 × 1) = 32 + 16 + 4 + 1 =` **`53₁₀`** `(2 marks)`.
    **(b)** `10011001₂ = (1 × 128) + (0 × 64) + (0 × 32) + (1 × 16) + (1 × 8) + (0 × 4) + (0 × 2) + (1 × 1) = 128 + 16 + 8 + 1 =` **`153₁₀`** `(3 marks — place values 1, expansion 1, sum 1)`.

33. **(a)** `C5₁₆` → `C (12) = 1100`, `5 = 0101` → **`11000101₂`** `(2 marks)`.
    **(b)** `10011101₂` → split into nibbles `1001` (`9`) and `1101` (`13 = D`) → **`9D₁₆`** `(2 marks)`.
    **(c)** `42₁₀`: `42 ÷ 16 = 2` remainder `10 (A)`, `2 ÷ 16 = 0` remainder `2` → bottom-to-top gives **`2A₁₆`** *(checked: `2 × 16 + 10 = 42`)* `(2 marks)`.

34. **(a)** **`1101₂ + 1011₂`**:
    - Col `1`: `1 + 1 = 10₂` (`0`, carry `1`); Col `2`: `0 + 1 + 1 = 10₂` (`0`, carry `1`); Col `4`: `1 + 0 + 1 = 10₂` (`0`, carry `1`); Col `8`: `1 + 1 + 1 = 11₂` (`1`, carry `1`); Col `16`: `1`.
    - Sum: **`11000₂`** `(2 marks)`. *Decimal check:* `13 + 11 = 24` (`16 + 8 = 24`) `(1 mark)`. `(3 marks)`
    **(b)** **`10101₂ + 11011₂`**:
    - Col `1`: `1 + 1 = 10₂` (`0`, carry `1`); Col `2`: `0 + 1 + 1 = 10₂` (`0`, carry `1`); Col `4`: `1 + 0 + 1 = 10₂` (`0`, carry `1`); Col `8`: `0 + 1 + 1 = 10₂` (`0`, carry `1`); Col `16`: `1 + 1 + 1 = 11₂` (`1`, carry `1`); Col `32`: `1`.
    - Sum: **`110000₂`** `(2 marks)`. *Decimal check:* `21 + 27 = 48` (`32 + 16 = 48`) `(1 mark)`. `(3 marks)`
    **(c)** **`10110₂ − 01011₂`** (`22 − 11`):
    - Col `1`: `0 − 1` (borrow from Col `2`, leaving `0`): `10₂ − 1 = 1`; Col `2`: `0 − 1` (borrow from Col `4`, leaving `0`): `10₂ − 1 = 1`; Col `4`: `0 − 0 = 0`; Col `8`: `0 − 1` (borrow from Col `16`, leaving `0`): `10₂ − 1 = 1`; Col `16`: `0 − 0 = 0`.
    - Difference: **`01011₂`** *(or **`1011₂`**)* `(2 marks)`. *Decimal check:* `22 − 11 = 11` (`8 + 2 + 1 = 11`) `(1 mark)`. `(3 marks)`

35. Full meanings (`1 mark each = 6 marks`):
    - (a) **Bit:** Binary Digit
    - (b) **MSB:** Most Significant Bit
    - (c) **LSB:** Least Significant Bit
    - (d) **ASCII:** American Standard Code for Information Interchange
    - (e) **UTF-8:** Unicode Transformation Format — 8-bit
    - (f) **TB:** Terabyte

36. **(a)** Convert **`53₁₀`**: `53 ÷ 2 = 26 R 1`, `26 ÷ 2 = 13 R 0`, `13 ÷ 2 = 6 R 1`, `6 ÷ 2 = 3 R 0`, `3 ÷ 2 = 1 R 1`, `1 ÷ 2 = 0 R 1` → `110101₂` `(2 marks)`; padded to 8-bit byte: **`00110101₂`** `(1 mark)`. `(3 marks)`
    **(b)** Binary addition **`11010₂ + 10111₂`**:
    - Col `1`: `0 + 1 = 1`; Col `2`: `1 + 1 = 10₂` (`0`, carry `1`); Col `4`: `0 + 1 + 1 = 10₂` (`0`, carry `1`); Col `8`: `1 + 0 + 1 = 10₂` (`0`, carry `1`); Col `16`: `1 + 1 + 1 = 11₂` (`1`, carry `1`); Col `32`: `1`.
    - Sum: **`110001₂`** `(2 marks)`. *Verification:* `32 + 16 + 1 = 49₁₀` (`26 + 23 = 49`) `(1 mark)`. `(3 marks)`
    **(c)** ASCII codes for **`GH`** (`4 marks`):
    - Counting from `'A' = 65` (`B=66, C=67, D=68, E=69, F=70`): **`'G' = 71`** (`64 + 4 + 2 + 1`) → **`01000111₂`** `(2 marks)`;
    - **`'H' = 72`** (`64 + 8`) → **`01001000₂`** `(2 marks)`.

37. **(a)** **`4E₁₆`**:
    - 8-bit binary via 4-bit nibbles: `4 = 0100`, `E (14) = 1110` → **`01001110₂`** `(2 marks)`;
    - Decimal: `(4 × 16) + 14 = 64 + 14 =` **`78₁₀`** *(checked: `64 + 8 + 4 + 2 = 78`)* `(1 mark)`. `(3 marks)`
    **(b)** Exact binary flash-drive storage calculation (`3 marks`):
    - Total capacity of `2 GB` = `2 × 1,024 MB =` **`2,048 MB`** `(1 mark)`;
    - Total space used = `1,024 MB + 512 MB =` **`1,536 MB`** `(1 mark)`;
    - Free space remaining = `2,048 MB − 1,536 MB =` **`512 MB`** *(exact `0.5 GB`)* `(1 mark)`.

38. `[Review — B9 Strand 1 L03 & L04]`
    **(a)** Exact size of `4 KB` = `4 × 1,024 Bytes =` **`4,096 Bytes`** `(2 marks — formula 1, answer 1)`. *One advantage of cloud storage:* accessible from any Internet-connected device anywhere, or protects assignments against lost/damaged flash drives `(1 mark)`. `(3 marks)`
    **(b)** When the physical **`A`** key is pressed, the **keyboard device driver** translates the hardware electrical scan code into the operating system's standard ASCII/Unicode byte (`01000001₂ = 65`) so the application displays **`'A'`** accurately on screen `(2 marks)`.

39. `[Review — B9 Strand 2 L06]`
    **(a)** **Process** SmartArt `(1 mark)` — because decimal-to-binary conversion is a sequential step-by-step workflow with a clear start and end `(1 mark)`. `(2 marks)`
    **(b)** **Demote:** **`Tab`** `(1 mark)`; **Promote:** **`Shift + Tab`** `(1 mark)`. `(2 marks)`

40. `[Review — B9 Strand 1 L05]`
    **(a)** Tilting the head forward over a low monitor strains the cervical spine and forces the eyes to focus awkwardly `(1 mark)`. *Two health risks* (`1 mark each = 2 marks`): neck/shoulder/back pain (musculoskeletal strain), Computer Vision Syndrome (eyestrain, blurred vision and headaches). `(3 marks)`
    **(b)** Two ergonomic corrections (`1 mark each = 2 marks`):
    - Raise the monitor (or adjust chair height) so the top edge of the screen sits level with his eyes an arm's length (`50–70 cm`) away while sitting upright with feet flat on the floor.
    - Practise the **20-20-20 visual rest rule** (every 20 minutes, look at an object 20 feet / 6 metres away for 20 seconds).
