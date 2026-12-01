# Lesson 12 — E-Commerce, Mobile Money (MoMo) & Cashless Society Foundations

**Subject:** Computing (Grade 9 / Basic 9)
**Strand 3:** Communication Networks | **Sub-strand 1:** Computer Networks
**NaCCA Indicator:** `B9.3.1.1.1` *(Discuss types of e-commerce and the cashless society — Bitcoin, Transaction cards, Quick Response [QR] code payment systems, Mobile Money and online banking)*
**BECE Paper 2 Alignment:** Compulsory 24-mark practical / scenario (`Q1`) + 12-mark structured theory (`Q2–Q5`)

---

## Preamble

Twenty years ago, buying a textbook, paying electricity bills or sending school fees from Accra to Kumasi meant carrying physical Ghana Cedi notes in a wallet, boarding transport and standing in long banking queues. Today, computer networks and the Internet have transformed trade and everyday payments into two connected systems: **Electronic Commerce (E-Commerce)** and the **Cashless Society**. Through an online storefront such as **Jumia Ghana**, **Melcom Online**, **Hubtel** or **Amazon**, a shopper can browse products at midnight, compare prices in seconds and pay digitally without handing over a single physical banknote.

In Ghana, the cashless economy runs on everyday tools you already see at shops, fuel stations and market stalls: **Mobile Money (MoMo)** wallets (**MTN MoMo**, **Telecel Cash**, **AT Money**), scannable **GhQR** Quick Response codes, chip-protected **Debit, Credit, ATM, Prepaid and E-zwich** transaction cards, **Online Banking** portals, and global decentralised **Cryptocurrencies** such as **Bitcoin**. In Basic 7 and Basic 8, you learnt how LANs, WANs, routers, switches and Internet protocols move data across networks. Grade 9 applies those same communication networks to digital business and financial security. In BECE Computing Paper 1 and Paper 2, examiners regularly test e-commerce models (**B2B, B2C, C2C, C2B, B2G**), cashless payment pillars (especially **Bitcoin**, **QR codes**, **Mobile Money** and **transaction cards**), **online banking** activities, benefits and challenges of e-commerce, and spotting **phishing** and **MoMo fraud**.

**Words to know first:**
- **E-Commerce (Electronic Commerce)** — the buying and selling of goods, digital products or services, and the transfer of funds or data, over an electronic network — primarily the Internet.
- **Online storefront** — a merchant's digital shop website or mobile app displaying product catalogues, prices, descriptions, a virtual shopping cart and a checkout page.
- **Shopping cart (virtual basket)** — a temporary checkout list on an e-commerce site that holds items a buyer plans to purchase and calculates the running subtotal before payment.
- **Payment gateway** — a secure intermediary software service (such as **Hubtel**, **Paystack**, **ExpressPay** or **PayPal**) that encrypts a buyer's card or Mobile Money details and routes the payment request to the bank or telecom network for approval.
- **Cashless society** — an economic system in which financial transactions are carried out electronically through mobile wallets, cards, QR codes, bank transfers or digital currencies rather than physical banknotes and coins.
- **Mobile Money (MoMo)** — a telecom-operated electronic wallet service linked to a user's mobile SIM card that allows deposits, withdrawals, bill payments and instant money transfers via **USSD** short codes (such as `*170#`) or smartphone apps.
- **USSD (Unstructured Supplementary Service Data)** — a short-code mobile menu protocol (for example, `*170#` or `*110#`) that works on both basic feature phones and smartphones without needing an Internet data bundle.
- **Transaction card** — a plastic or virtual payment card (such as an **ATM**, **Debit**, **Credit**, **Prepaid** or biometric **E-zwich** card) storing account credentials on a magnetic stripe or an **EMV** microchip.
- **EMV chip** — a small gold microchip embedded on modern debit and credit cards (*Europay, Mastercard, Visa* standard) that generates a unique encrypted security code for every POS or ATM transaction.
- **POS (Point of Sale) terminal** — an electronic retail machine at a shop counter that reads transaction cards, prints receipts or displays QR codes to settle customer purchases.
- **QR Code (Quick Response Code)** — a two-dimensional square matrix barcode made of black-and-white modules that stores payment or website data and can be scanned instantly by a smartphone camera or payment app (such as Ghana's **GhQR** system).
- **E-zwich** — Ghana's national **biometric smart card** payment system managed by **GhIPSS** (Ghana Interbank Payment and Settlement Systems), using fingerprint verification so transactions work across banks even offline.
- **Online banking (Internet banking)** — a secure web or mobile app service offered by banks that allows customers to check balances, transfer funds, pay utility bills and download statements 24/7 over the Internet.
- **Cryptocurrency** — a decentralised digital or virtual currency secured by cryptography that operates on a peer-to-peer computer network without a central bank or government issuer.
- **Bitcoin (BTC)** — the first and most widely known decentralised peer-to-peer cryptocurrency, created to send digital value directly between users worldwide without banking intermediaries.
- **Blockchain** — a shared, tamper-resistant digital ledger distributed across thousands of networked computers that permanently records cryptocurrency transactions in linked blocks.
- **HTTPS / SSL (TLS)** — secure web encryption protocols (`https://` plus the browser **padlock** icon) that scramble sensitive card numbers, passwords and order details while they travel across the Internet.
- **PIN (Personal Identification Number)** — a secret 4-digit numeric code used to authorise ATM withdrawals, POS card purchases and Mobile Money transfers.
- **OTP (One-Time Password)** — a temporary single-use security code sent by SMS or an authenticator app that expires within minutes to verify a specific digital payment or login.
- **2FA (Two-Factor Authentication)** — a security method requiring two independent proofs of identity (for example, something you know like a password plus something you hold like an SMS OTP) before granting account access.
- **Phishing** — a cyber fraud technique where attackers send deceptive emails, SMS alerts or fake websites pretending to be a bank, lottery or MoMo operator to steal passwords, PINs or card details.

---

## Theory Questions and Answers

### A. E-Commerce Foundations and Business Models (`B9.3.1.1.1`)

Q1. What is **e-commerce** (electronic commerce)?
Ans. E-commerce is the buying and selling of goods and services, together with the electronic transfer of money and order data, over computer networks — principally the Internet.

Q2. State **five** major e-commerce business models and give one Ghanaian or global example for each.
Ans.
- **B2B (Business-to-Business):** one company sells bulk goods, raw materials or business services to another company online (for example, **Alibaba** or a wholesaler supplying a supermarket chain).
- **B2C (Business-to-Consumer):** a registered business sells products directly to individual everyday shoppers through an online storefront (for example, **Jumia Ghana**, **Melcom Online**, **Hubtel** or **Amazon**).
- **C2C (Consumer-to-Consumer):** private individuals sell new or second-hand items directly to other individuals using a shared online classifieds marketplace (for example, **Jiji Ghana**, **Tonaton**, **eBay** or **Facebook Marketplace**).
- **C2B (Consumer-to-Business):** an individual freelancer, creator or consumer offers skills, designs, photographs or reviews to companies for payment (for example, **Upwork**, **Fiverr** or stock-photo platforms).
- **B2G (Business-to-Government):** private businesses supply goods, submit electronic tenders, file taxes or pay licences to public agencies online (for example, **Ghana.gov** and the **GRA** tax portal).

Q3. Copy and study the comparison table of the **four core trading models** illustrated in **Figure 1 (`A–D`)**.
Ans.

| Model | Full Meaning | Seller → Buyer | Typical Order Size | Real-World Examples |
| :--- | :--- | :--- | :--- | :--- |
| **B2B** (`A`) | Business-to-Business | Manufacturer / Wholesaler → Retailer / Firm | Large bulk orders & contracts | Alibaba, bulk ICT supply portals |
| **B2C** (`B`) | Business-to-Consumer | Online Storefront → Individual Shopper | Single or small household items | Jumia Ghana, Melcom Online, Amazon, Hubtel |
| **C2C** (`C`) | Consumer-to-Consumer | Private Seller ↔ Private Buyer | Single personal or used items | Jiji Ghana, Tonaton, eBay |
| **C2B** (`D`) | Consumer-to-Business | Freelancer / Creator → Hiring Company | Project, gig or licence fee | Upwork, Fiverr, stock-image sites |

The difference is that each e-commerce model is classified strictly by **who initiates the sale** and **who purchases the product or service** across businesses, individual consumers and government agencies.

Q4. What is an **online storefront**?
Ans. An online storefront is a merchant's digital shop website or mobile app displaying product catalogues, prices and a virtual shopping cart for online buyers.

Q5. What is the role of a **payment gateway** (labelled **`E`** in **Figure 1**) during online checkout?
Ans. A payment gateway (such as **Hubtel**, **Paystack** or **ExpressPay**) encrypts a buyer's card or Mobile Money details and safely carries the payment request between the storefront and the bank or telecom network for authorisation.

![E-Commerce Business Models and Online Payment Gateway Flow](diagrams/figure_01_ecommerce_models_payment_flow.png)

*Figure 1: Four primary e-commerce trading models (A: B2B, B: B2C, C: C2C, D: C2B, plus B2G note) and the secure five-stage online payment gateway settlement pipeline (E: Payment Gateway).*

Q6. Write **five** sequential steps showing how a customer completes an online purchase safely through a payment gateway.
Ans.
1. Browse the merchant's verified online storefront (`https://` with padlock icon), select the desired product and add it to the **virtual shopping cart**.
2. Proceed to **Checkout**, enter accurate delivery contact details and verify the final total including delivery charges in **GH₵**.
3. Choose a digital payment option (such as **Mobile Money** or **Debit/Credit Card**) so the storefront forwards the encrypted amount to the **Payment Gateway**.
4. Authorise the debit privately by entering your secret **PIN** on the official USSD approval prompt (for MoMo) or typing the SMS **OTP** (for a bank card).
5. Wait for the **Bank or MoMo network** to approve funds to the merchant account and save the instant **SMS/email e-receipt** and order-tracking code.

Q7. How do e-commerce websites suggest related products such as *"Customers who bought this also bought…"*?
Ans. E-commerce sites rely on **collaborative filtering**, a recommendation-system algorithm that analyses past shopping patterns across many customers to predict related items a buyer may want.

---

### B. Online Banking and the Cashless Society Pillars (`B9.3.1.1.1`)

Q8. What is a **cashless society**?
Ans. A cashless society is an economy in which people and businesses settle payments digitally through mobile wallets, payment cards, QR codes, online banking and cryptocurrencies instead of carrying physical banknotes and coins.

Q9. Mention **four** basic activities a customer can perform using **online banking** (Official BECE Mock core).
Ans.
- **Checking account balances and transaction history** in real time from a phone or computer.
- **Transferring funds electronically** between own accounts, other local banks or Mobile Money wallets.
- **Paying utility bills and institutional fees** (such as ECG prepaid power, Ghana Water, Internet bundles or school fees).
- **Downloading electronic bank statements (`e-statements`)**, requesting cheque books or blocking a lost ATM/debit card instantly.

Q10. Differentiate between **online banking** and **traditional (branch) banking**.
Ans.

| Feature | Online Banking | Traditional (Branch) Banking |
| :--- | :--- | :--- |
| **Availability** | Available **24 hours a day, 7 days a week** from any Internet-connected device. | Restricted to physical bank **opening hours** (typically weekday daytime). |
| **Location & travel** | Performed remotely from home, school or office without travel or queues. | Requires travelling physically to a bank hall and queuing at a teller counter. |
| **Receipts & records** | Generates instant digital **e-receipts** and downloadable statements. | Relies mainly on stamped paper deposit/withdrawal slips and passbooks. |
| **Connectivity need** | Requires an Internet connection, smartphone/computer and strong login security. | Works face-to-face even when a customer has no smartphone or Internet access. |

The difference is that online banking delivers 24/7 remote electronic financial services over the Internet, whereas traditional banking requires in-person visits to a physical bank branch during business hours.

Q11. State the **five** core cashless payment pillars in Ghana shown in **Figure 2 (`A–E`)** and explain how each operates.
Ans.
- **Mobile Money / MoMo (`A`):** a SIM-linked electronic wallet operated by telecom providers (**MTN MoMo**, **Telecel Cash**, **AT Money**) using USSD codes (`*170#`) or mobile apps to send cash, pay merchants and buy utilities without needing a bank account.
- **Quick Response [QR] Code Payment Systems (`B`):** a scannable 2-D matrix code — standardised nationally in Ghana as **GhQR** (managed by **GhIPSS**) — allowing customers to pay any bank or MoMo merchant instantly by scanning a printed or on-screen QR square with a smartphone camera or USSD dial code.
- **Transaction Cards (`C`):** electronic payment cards (**ATM**, **Debit**, **Credit**, **Prepaid** and biometric **E-zwich** cards) carrying an **EMV** chip or magnetic stripe read by **POS** terminals, magnetic card readers and ATMs.
- **Online Banking (`D`):** Internet web portals and mobile banking apps connecting customers directly to their bank accounts for instant transfers and bill payments.
- **Cryptocurrency / Bitcoin (`E`):** a decentralised, peer-to-peer digital currency system running on a shared **Blockchain** ledger, enabling borderless transfers without central banks or intermediaries.

![Ghana's Cashless Society Payment Ecosystem and Digital Security Shields](diagrams/figure_02_cashless_society_pillars.png)

*Figure 2: Ghana's five cashless society payment pillars (A: Mobile Money, B: GhQR Code, C: Transaction Cards, D: Online Banking, E: Cryptocurrency/Bitcoin) supported by four digital transaction security shields (S1–S4).*

Q12. Differentiate between a **Debit Card**, a **Credit Card**, a **Prepaid Card** and an **E-zwich Card**.
Ans.

| Card Type | Source of Funds | Key Characteristic |
| :--- | :--- | :--- |
| **Debit Card** | Deducts money **immediately** from the holder's existing bank savings or current account. | You can only spend money you already own in the bank (e.g. Visa/Mastercard Debit). |
| **Credit Card** | Spends **borrowed money** up to a bank-approved credit limit, repaid later monthly. | Charges interest if the full monthly balance is not settled by the due date. |
| **Prepaid Card** | Spends only the exact fixed amount **loaded in advance** onto the card. | Not directly linked to a main bank account; limits financial loss if stolen. |
| **E-zwich Card** | Ghana's **biometric smart card** storing electronic cash value on an embedded microchip. | Verified by the holder's **fingerprint**; works across all Ghanaian banks even offline. |

The difference is that a debit card draws straight from your bank balance, a credit card borrows funds from the bank to repay later, a prepaid card spends pre-loaded cash, and E-zwich uses biometric fingerprint verification on a national smart card.

Q13. What is **Bitcoin**?
Ans. **Bitcoin** is a decentralised peer-to-peer digital cryptocurrency that allows users to send value directly over the Internet without a central bank or single controlling intermediary.

Q14. What is the **Blockchain**?
Ans. The **Blockchain** is a shared, tamper-resistant digital ledger distributed across thousands of networked computers that permanently verifies and records cryptocurrency transactions in linked blocks.

Q15. Differentiate between a **QR Code** (2-D matrix code) and a traditional **1-D Barcode**.
Ans.

| QR Code (Quick Response Code) | Traditional 1-D Barcode |
| :--- | :--- |
| Stores data **both horizontally and vertically** inside a 2-D square pattern with three corner finder squares. | Stores data **horizontally only** using parallel black vertical bars and white spaces of varying widths. |
| Holds much larger data (merchant wallet IDs, URLs, GhQR payment strings) and scans rapidly from any angle using a smartphone camera. | Holds short numeric product codes (such as supermarket item prices) and typically needs a laser or optical barcode scanner. |

The difference is that a QR code stores far more information in two dimensions for fast smartphone scan-to-pay transactions, whereas a traditional barcode stores limited numeric data in one dimension.

---

### C. Benefits, Challenges and Digital Transaction Security (`B9.3.1.1.1`)

Q16. State **five** major benefits of e-commerce and cashless payment systems to buyers and businesses in Ghana.
Ans.
- **24/7 convenience and accessibility:** customers can shop, pay bills and transfer funds anytime from anywhere without queuing.
- **Wide product variety and price comparison:** buyers can compare dozens of shops and find competitive prices easily online.
- **Reduced cash-handling risks:** carrying less physical cash lowers the risk of armed robbery, counterfeit banknotes and misplaced change.
- **Faster record-keeping and transparency:** every MoMo, card or GhQR transaction leaves an automatic digital trail and SMS receipt, simplifying accounting and reducing petty theft.
- **Broader market reach for local businesses:** small Ghanaian traders in Kumasi, Takoradi or Tamale can sell nationwide or globally without renting expensive physical shops in every town.

Q17. State **five** challenges facing e-commerce and cashless adoption in Ghana.
Ans.
- **Unreliable Internet connectivity and high mobile data costs:** poor network coverage in some rural areas interrupts online checkouts and banking apps.
- **Cyber fraud and social engineering:** Mobile Money fraudsters, fake online shops and phishing emails target unsuspecting users.
- **Digital literacy gaps:** some citizens struggle to navigate banking apps, verify URLs or recover from mistaken transfers.
- **Transaction charges and service downtime:** network outages, failed POS connections or transfer fees discourage small-value digital payments.
- **Delivery logistics and trust barriers:** incomplete street addressing and fear of receiving counterfeit or damaged goods make some buyers insist on *"pay on delivery"*.

Q18. State **four** essential digital transaction security shields (labelled **`S1–S4`** in **Figure 2**) and explain how each protects online payments.
Ans.
- **HTTPS / SSL Padlock (`S1`):** verifying that a shopping or banking URL starts with **`https://`** (never plain `http://`) with a locked padlock ensures card and login data are encrypted in transit.
- **Secret Personal PIN (`S2`):** keeping your 4-digit MoMo, ATM and POS PIN strictly private — shielding the keypad and never giving it to callers or agents — blocks unauthorised withdrawals.
- **OTP — One-Time Password (`S3`):** entering a short-lived single-use SMS or app verification code stops criminals from using stolen card numbers or hijacked logins.
- **2FA and Anti-Phishing Vigilance (`S4`):** enabling two-factor authentication, ignoring fake lottery or bank-suspension emails, and never approving unrequested MoMo prompts prevent account takeovers.

Q19. Write **five** practical steps a Ghanaian student or parent should follow to avoid **Mobile Money (MoMo)** and **online banking phishing scams**.
Ans.
1. **Never share your secret PIN or SMS OTP** with anyone — genuine MTN, Telecel, AT or bank staff will never phone you to ask for your PIN or verification code.
2. **Verify every caller and SMS independently:** if someone claims they sent MoMo *"by mistake"* and demands a reversal, check your actual wallet balance directly via the official USSD menu (for example, `*170#`) rather than trusting a spoofed text message.
3. **Never click suspicious banking or lottery hyperlinks** in unsolicited emails or WhatsApp messages; instead, type the bank's official web address directly into the browser address bar.
4. **Confirm the exact recipient name** displayed on the USSD or GhQR approval screen before typing your PIN to authorise any transfer.
5. **Report fraud attempts immediately** by flagging phishing emails as spam, contacting your telecom's official fraud helpline (e.g. `100` on MTN) and changing compromised passwords right away.

Q20. Copy and study the table of **key syllabus acronyms** for E-Commerce and the Cashless Society.
Ans.

| Acronym | Full Meaning | Role in E-Commerce & Cashless Society |
| :--- | :--- | :--- |
| **B2B / B2C / C2C / C2B / B2G** | Business-to-Business / Business-to-Consumer / Consumer-to-Consumer / Consumer-to-Business / Business-to-Government | Five main e-commerce trading models |
| **MoMo** | Mobile Money | Telecom-based electronic wallet linked to a SIM card |
| **USSD** | Unstructured Supplementary Service Data | Interactive short-code mobile menus (`*170#`) requiring no data bundle |
| **QR / GhQR** | Quick Response / Ghana Quick Response | 2-D matrix code standard for instant scan-to-pay retail checkout |
| **ATM** | Automated Teller Machine | Self-service bank machine for card cash withdrawals and deposits |
| **POS** | Point of Sale | Retail checkout terminal accepting EMV cards, NFC taps and QR codes |
| **EMV** | Europay, Mastercard and Visa | Global security microchip standard embedded in modern bank cards |
| **GhIPSS** | Ghana Interbank Payment and Settlement Systems | National clearing body operating E-zwich, GhQR and MoMo interoperability |
| **HTTPS / SSL** | Hypertext Transfer Protocol Secure / Secure Sockets Layer | Encryption protocol protecting web checkout and banking data |
| **PIN / OTP / 2FA** | Personal Identification Number / One-Time Password / Two-Factor Authentication | Layered verification controls blocking unauthorised digital debits |

---

## Worked BECE Examination Exemplars

*Study these authentic BECE Computing questions and model marking-scheme answers carefully before attempting the 40-question drill battery.*

### Exemplar 1 *(Official BECE 2025, Paper 2 Q1 Model — `Q_d705c6e3e042`, 6 Marks)*

Kofi visited a stationery shop in town where four cashiers operate networked computers.
**(a)** Suggest **three** electronic (cashless) modes of payment Kofi could use to settle his bill at the shop. `[3 marks]`
**(b)** Describe **one** of the modes of payment suggested in **(a)** above. `[3 marks]`

**Model Marking-Scheme Answer:**
- **(a)** Any **three** valid cashless payment modes (`1 mark each = 3 marks`):
  - Mobile Money (MoMo — MTN MoMo, Telecel Cash or AT Money)
  - Quick Response (`GhQR`) code scan-to-pay
  - Transaction card (Debit card, Credit card, Prepaid card or E-zwich biometric card via a POS terminal)
  - Online / Mobile bank transfer
- **(b)** Clear 3-point description of **one** chosen mode (`3 marks`), for example **Mobile Money (MoMo)**:
  - The buyer dials the telecom's official USSD code (such as `*170#`) or opens the MoMo app on a mobile phone `(1 mark)`;
  - Selects **Pay Merchant / MoMoPay**, enters the shop's merchant ID and the exact purchase amount in GH₵ `(1 mark)`;
  - Confirms the shop's registered business name on screen and types their secret 4-digit **PIN** so funds transfer instantly with SMS receipts sent to both buyer and shop `(1 mark)`.

---

### Exemplar 2 *(Authentic BECE Mock Paper 1 Objective — `Q_cd6199826916` & `Q_7f98800b505b`, 2 × 1 = 2 Marks)*

**Item A:** Mr. Osafo, a business man made transaction to his business partner through decentralized, peer-to-peer network payment system. What appropriate name is given to this payment system?
A. Bitcoin        B. Mobile money        C. QR code        D. Master card and visa card

**Item B:** Which of the following is **not** a benefit of e-commerce?
A. Convenience        B. Low prices        C. Limited product variety        D. Accessibility

**Model Answers:**
- **Item A: A — Bitcoin** `[1 mark]`. *Why:* Bitcoin is a decentralised, peer-to-peer cryptocurrency operating on a shared blockchain without a central bank; MoMo, QR codes and bank cards all rely on centralised telecoms or banks.
- **Item B: C — Limited product variety** `[1 mark]`. *Why:* E-commerce expands product variety across local and global sellers; *limited product variety* is a drawback of small physical shops, not a benefit of e-commerce.

---

### Exemplar 3 *(Authentic BECE Mock Paper 2 — Online Banking Phishing Scenario, `Q_2688cc6bf0e1`, 6 Marks)*

An internet user received an unsolicited email claiming: *"Dear Customer, after three unsuccessful attempts to access your account, your 10thplanet Online Banking profile has been locked. To unlock your account and verify your identity, please follow this link and sign in: `http://www.10thplanet.com/web=cr/login_submit`."*
**(i)** What could happen if the reader clicks on the hyperlink below the email message? `[2 marks]`
**(ii)** How would you verify the hyperlink provided in the email? `[2 marks]`
**(iii)** State the action to take when you receive this type of email in your inbox. `[2 marks]`

**Model Marking-Scheme Answer:**
- **(i)** Clicking the hyperlink could redirect the reader to a fake (**phishing**) webpage designed to steal their online banking login credentials, PIN or financial information — or trigger a **malware** download onto their device `(2 marks)`.
- **(ii)** Hover the mouse pointer over the link (without clicking) to inspect the true destination URL, check that it lacks **`https://`** encryption, and instead open a new browser tab and **type the bank's official URL directly into the address bar** (or phone the bank's official helpline) to verify account status `(2 marks)`.
- **(iii)** Do **not** click the link or reply; **flag/mark the message as spam or phishing** and **delete** it from your inbox immediately `(2 marks)`.

---

<!-- pagebreak -->

## Exercises (BECE Paper 1 & Paper 2 Blueprint — 40 Questions)

### Section 1 — Paper 1: Core Definitions and Concept Identification *(5 × 1 = 5 marks)*

1. *(bank, `Q_f2df2c7d4fa4`)* Which of the following is commonly used for transactions in cryptocurrency?
   A. Mobile Money        B. PayPal        C. Credit Cards        D. Bitcoin

2. *(bank, `Q_cd6199826916`)* Mr. Osafo, a business man made transaction to his business partner through decentralized, peer-to-peer network payment system. What appropriate name is given to this payment system?
   A. Bitcoin        B. Mobile money        C. QR code        D. Master card and visa card

3. *(bank, `Q_420a86d2c237`)* A user receives an email claiming they have won a lottery and asking for their bank details. This is likely an example of
   A. spam        B. phishing        C. a virus        D. a cookie

4. *(bank, `Q_b584220469ad`)* The practice of using respectful and appropriate language online is known as
   A. netiquette        B. socializing        C. browsing        D. e-commerce

5. A Kumasi student sells his used science calculator to another student through **Jiji Ghana**. Which e-commerce business model best describes this transaction?
   A. B2B (Business-to-Business)        B. B2C (Business-to-Consumer)        C. C2C (Consumer-to-Consumer)        D. B2G (Business-to-Government)

---

### Section 2 — Paper 1: Payment Devices, Platforms and Feature Functions *(5 × 1 = 5 marks)*

6. *(bank, `Q_937097a09adf`)* To read the magnetic stripe on the back of a credit card, one needs the
   A. magnetic card reader.        B. optical card reader.        C. graphic tablet.        D. RFID reader.

7. *(bank, `Q_8964fc2ad569`)* Suggesting related products (*‘Customers also bought…’*) on e-commerce sites mostly relies on
   A. Collaborative filtering        B. Optical character recognition        C. Packet switching        D. Hashing

8. *(bank, `Q_75b2df8a5998`)* What can be done to protect learners' privacy and security when they are using online services?
   A. Educate learners about online safety and privacy.        B. Use secure encryption protocols to protect learners' data.        C. Implement strong security measures to protect online services from unauthorized access.        D. All of the above

9. During online checkout on **Jumia Ghana**, which software service encrypts the buyer's Mobile Money or card details and forwards them securely to the bank or telecom network for authorisation?
   A. Search engine        B. Payment gateway        C. Web crawler        D. Word processor

10. Which Ghanaian national payment system uses **fingerprint biometric verification** on a smart card so holders can transact securely across banks even without an active Internet link?
    A. GhQR        B. E-zwich        C. PayPal        D. Bitcoin

---

### Section 3 — Paper 1: Exceptions (`NOT`), Security and Spiral Review *(5 × 1 = 5 marks)*

11. *(bank, `Q_7f98800b505b`)* Which of the following is **not** a benefit of e-commerce?
    A. Convenience        B. Low prices        C. Limited product variety        D. Accessibility

12. *(bank, `Q_221bbe426d00`)* What is the main purpose of a computer network (the infrastructure supporting all e-commerce and online banking)?
    A. Sharing resources and information        B. Playing games        C. Writing letters        D. Editing photos

13. *(bank, `Q_e7805fdbbaa0`) [Review — B9 Strand 1 L03]* One disadvantage associated with **cloud computing** (often used to host online e-commerce storefronts) is
    A. limited storage capacity.        B. requiring internet connection.        C. high hardware cost.        D. limited accessibility.

14. *(bank, `Q_8746dd77f072`) [Review — B9 Strand 1 L03]* A good way to protect your files from an unauthorized access is
    A. using strong passwords for your computer and online accounts.        B. using file encryption software to delete your sensitive files.        C. storing your files on an unsecure cloud storage service.        D. using easy and guessable passwords.

15. *(bank, `Q_4260284e8478`) [Review — B9 Strand 2 L06]* When editing product photographs for an e-commerce catalogue in Microsoft Word, to **crop all four sides** of a picture at once while maintaining its proportions,
    A. press and hold down the Ctrl key as you drag the handles.        B. press and hold down the Shift key as you drag the handles.        C. press and hold down the Alt key as you drag the handles.        D. click and drag the handles while holding down the Space bar.

---

### Section 4 — Paper 2: Visual / Diagram Identification and Sketching *(5 Questions)*

16. Study **Figure 1** showing the four primary e-commerce trading models and the online payment pipeline.
    (a) Identify the **four** e-commerce business models labelled **`A`**, **`B`**, **`C`** and **`D`** in Figure 1, writing each acronym and its full meaning. `(4 marks)`
    (b) Name the component labelled **`E`** in the bottom pipeline of Figure 1 and state **one** Ghanaian example and **one** function it performs during checkout. `(3 marks)`

17. *(bank, `Q_bd7306e0ae51` adapted to Figure 2)* Study **Figure 2** showing Ghana's cashless payment ecosystem.
    (a) Identify the **five** cashless payment pillars labelled **`A`**, **`B`**, **`C`**, **`D`** and **`E`** in Figure 2. `(5 marks)`
    (b) Specifically looking at the square black-and-white matrix symbol drawn inside Pillar **`B`**, state what kind of code it illustrates (from *QR Code, barcode, biometric code, internet code*) and name the Ghanaian national standard that links banks and MoMo wallets through it. `(2 marks)`

18. Refer to the **four digital security shields (`S1–S4`)** along the bottom strip of **Figure 2**.
    (a) Name the **four** security shields labelled **`S1`**, **`S2`**, **`S3`** and **`S4`**. `(4 marks)`
    (b) Explain briefly why **`S3`** (*OTP*) still protects a cardholder's bank account even if a criminal secretly copied their card number. `(2 marks)`

19. Refer to the **5-stage Online Payment Gateway Flow** in the bottom half of **Figure 1**.
    (a) State what happens at **Stage 2 (Storefront)** and **Stage 4 (Bank / MoMo)** before Stage 5 (Merchant) dispatches the customer's goods. `(4 marks)`
    (b) Explain the purpose of the dashed green return arrow running from **Stage 5 (Merchant)** back to **Stage 1 (Buyer)**. `(2 marks)`

20. Draw a neat, simple labelled block diagram illustrating a **B2C Mobile Money checkout** showing four connected boxes (`Customer Phone` → `Online Storefront [HTTPS]` → `Payment Gateway` → `MoMo Network & Merchant`) and label **two** security checks along the arrows (`SSL Encryption` and `Secret PIN / OTP`). `(6 marks)`

---

### Section 5 — Paper 2: Structured Theory — Definitions and Enumerated Lists *(5 Questions)*

21. (a) Define **e-commerce** (electronic commerce). `(2 marks)`
    (b) State **four** benefits of e-commerce to Ghanaian consumers and small businesses. `(4 marks)`

22. *(bank, `Q_97814bd55706` part b(ii))*
    (a) What is a **cashless society**? `(2 marks)`
    (b) Mention **four** basic activities of **online banking**. `(4 marks)`

23. *(bank, `Q_d705c6e3e042` Official BECE 2025 core)*
    (a) Mention **three** telecom Mobile Money platforms currently operating in Ghana. `(3 marks)`
    (b) Describe how a customer uses **one** cashless mode of payment (either **Mobile Money** or **GhQR**) to pay for goods at a shop. `(3 marks)`

24. (a) What is **Bitcoin**, and what is the name of the distributed public ledger technology that records Bitcoin transactions? `(3 marks)`
    (b) State **three** challenges facing the rapid growth of e-commerce and cashless payments in Ghana. `(3 marks)`

25. (a) What is **phishing** in digital banking and e-commerce? `(2 marks)`
    (b) State **four** practical safety precautions a user must follow to avoid **Mobile Money (MoMo)** and online banking fraud. `(4 marks)`

---

### Section 6 — Paper 2: Comparisons, Differentiations and Table Completion *(5 Questions)*

26. Differentiate between:
    (a) **B2C (Business-to-Consumer)** and **C2C (Consumer-to-Consumer)** e-commerce, giving one Ghanaian example of each; `(3 marks)`
    (b) **online banking** and **traditional (branch) banking**. `(2 marks)`

27. Differentiate between:
    (a) a **Debit card** and a **Credit card**; `(2 marks)`
    (b) a **QR Code (2-D matrix)** and a traditional **1-D Barcode**. `(2 marks)`

28. Differentiate between:
    (a) **Mobile Money (MoMo)** and **Cryptocurrency (Bitcoin)** in terms of control and network backing; `(2 marks)`
    (b) a **PIN (Personal Identification Number)** and an **OTP (One-Time Password)**. `(2 marks)`

29. Copy and complete the table below by writing the correct **E-Commerce Model** (`B2B`, `B2C`, `C2C`, `C2B` or `B2G`) and **best Cashless Payment Method** for each Ghanaian transaction. `(8 marks)`

| Transaction Scenario | E-Commerce Model | Best Cashless Payment Method |
| :--- | :--- | :--- |
| (i) A student buys a textbook directly from **Jumia Ghana** | ……… | ……… |
| (ii) A graphic designer sells a logo to a bank via **Upwork** | ……… | ……… |
| (iii) A Tema wholesaler supplies 500 laptops online to a retail chain | ……… | ……… |
| (iv) A company pays corporate taxes online on the **Ghana.gov / GRA** portal | ……… | ……… |

30. *[Review — B9 Strand 2 L06]* An online store manager is compiling an annual Microsoft Word sales report showing (1) the step-by-step online checkout workflow and (2) monthly MoMo versus Card revenue figures in GH₵.
    (a) Differentiate between using a **SmartArt graphic** and inserting a **Chart** in Microsoft Word. `(2 marks)`
    (b) State which specific **SmartArt category** fits the 5-stage checkout workflow and which **Chart type** best compares monthly MoMo and Card sales side by side. `(2 marks)`

---

### Section 7 — Paper 2: Procedural Steps, Acronyms and Security Precautions *(5 Questions)*

31. Write **five** sequential procedural steps a customer should follow to purchase a school backpack safely from an online storefront using **Mobile Money** through a payment gateway. `(5 marks)`

32. Write **five** sequential procedural steps to inspect and verify whether an online shopping website is genuine and safe before typing your bank card or MoMo details. `(5 marks)`

33. Write the full meaning of each of the following **six** acronyms used in e-commerce and cashless payments:
    (a) **USSD**; `(1 mark)`
    (b) **POS**; `(1 mark)`
    (c) **EMV**; `(1 mark)`
    (d) **HTTPS**; `(1 mark)`
    (e) **OTP**; `(1 mark)`
    (f) **GhIPSS**. `(1 mark)`

34. *(bank, `Q_2688cc6bf0e1`)* An Internet banking user receives an unsolicited email claiming their account has been locked and urging them to sign in via the link `http://www.10thplanet.com/web=cr/login_submit`.
    (a) State **one** danger if the user clicks on that hyperlink and enters their login details. `(2 marks)`
    (b) Explain **how** the user should safely verify whether their bank account is truly locked. `(2 marks)`
    (c) State the **exact action** to take on that email inside the inbox. `(2 marks)`

35. *(bank, `Q_db5a891e1fda` adapted)* A friend sets their online banking password to `123456` and shares their MoMo PIN with a shop attendant to speed up payment.
    (a) State **one** major weakness of simple passwords like `123456`. `(1 mark)`
    (b) State **three** rules for creating a strong online banking password. `(3 marks)`
    (c) Explain **why** sharing a MoMo PIN with an attendant violates digital transaction security. `(2 marks)`

---

### Section 8 — Paper 2: Real-World BECE Case-Study Scenarios and Spiral Review *(5 Questions)*

36. **BECE Compulsory Shop & Cashless Payment Scenario (`10 marks`, modelled on Official BECE 2025 Q1 `Q_d705c6e3e042`):** Auntie Ama runs a busy stationery and school-uniform store in Cape Coast with **four cashiers** using networked desktop computers. She wants to stop relying purely on physical cash and also launch an online storefront to serve parents across the Central Region.
    (a) Suggest **three** cashless payment channels Auntie Ama should enable at her physical shop counter so parents can pay conveniently. `(3 marks)`
    (b) Identify the **e-commerce model** her new online storefront will follow when selling uniforms directly to parents, and name **one** Ghanaian payment gateway she could integrate. `(2 marks)`
    (c) State **two** practical benefits Auntie Ama's shop will gain from switching to digital payments and **one** local challenge she should plan for. `(3 marks)`
    (d) Name **one** suitable network topology (e.g. **Star topology**) for connecting her four cashiers' computers via a central switch and state **one** advantage of that topology. `(2 marks)`

37. **MoMo Fraud Prevention Scenario (`6 marks`):** Kweku receives a phone call from an unknown number claiming to be an *"MTN Mobile Money Supervisor"*. The caller says Kweku just won a GH₵ 2,000 promo bonus and asks him to approve a pop-up prompt on his screen and read out the 4-digit SMS code he just received.
    (a) Identify this type of attack (**social engineering / MoMo phishing**) and explain what will happen if Kweku approves the prompt and reads out the OTP. `(2 marks)`
    (b) State **four** exact protective actions Kweku must take immediately. `(4 marks)`

38. *[Review — B9 Strand 1 L01 & L04]*
    (a) Explain what a **device driver** is, and explain why Auntie Ama's cashier computer needs the correct **USB POS / magnetic card reader driver** installed before accepting card payments. `(3 marks)`
    (b) State **one** way a **next-generation quantum computer** (using **qubits**) could affect future financial encryption compared with a classical computer. `(2 marks)`

39. *[Review — B9 Strand 2 L06]* Auntie Ama is designing a one-page promotional notice in **Microsoft Word** and wants the words **"Shop Online"** to act as a clickable **hyperlink** leading straight to `https://www.auntieamashop.com.gh`. Outline **five** sequential steps to create this hyperlink in Microsoft Word. `(5 marks)`

40. *[Review — B9 Strand 1 L05]* An online store administrator spends four hours every afternoon processing customer orders, verifying payment receipts and uploading product photos at a dimly lit desk with her laptop perched low on her lap.
    (a) State **two** health hazards she risks developing from this workstation setup. `(2 marks)`
    (b) State **three** practical ergonomic adjustments — including the **20-20-20 visual rest rule** — she should apply to work safely. `(3 marks)`

---

<!-- pagebreak -->

## Complete Answers and Marking Scheme

### Paper 1 — Objective Answers (Sections 1–3)

1. **D** — **Bitcoin** is the foremost digital cryptocurrency used for decentralised blockchain transactions; MoMo, PayPal and credit cards handle traditional fiat currency.
2. **A** — **Bitcoin** operates on a decentralised, peer-to-peer computer network without a central bank or single controlling intermediary.
3. **B** — **Phishing** tricks users via fraudulent emails (such as fake lottery wins) into revealing sensitive bank credentials or passwords.
4. **A** — **Netiquette** (*Internet etiquette*) is the set of rules for using polite, respectful and appropriate language online.
5. **C** — **C2C (Consumer-to-Consumer)** covers private individuals buying and selling directly to one another via a shared classifieds platform like Jiji Ghana.
6. **A** — A **magnetic card reader** decodes the account data stored on the magnetic stripe on the back of a debit or credit card.
7. **A** — **Collaborative filtering** compares purchase histories across shoppers to generate *"Customers also bought…"* recommendations.
8. **D** — Protecting online learners requires all three layers together: online safety education, encryption protocols and strong access-control security.
9. **B** — A **payment gateway** (such as Hubtel or Paystack) encrypts payment credentials and securely routes checkout requests between the storefront and bank/MoMo network.
10. **B** — **E-zwich** is Ghana's GhIPSS biometric smart card verified by the cardholder's fingerprint and usable across banks even offline.
11. **C** — **Limited product variety** is NOT a benefit of e-commerce; online shopping actually offers wider variety, convenience, competitive pricing and 24/7 accessibility.
12. **A** — The primary purpose of a computer network is **sharing hardware/software resources and exchanging information** across connected devices.
13. **B** — `[Review]` Cloud computing depends on an active **Internet connection** to access hosted files, storefronts or services.
14. **A** — `[Review]` Using **strong, unique passwords** (mixing uppercase, lowercase, digits and symbols) protects computer files and online accounts from unauthorised access.
15. **A** — `[Review]` Holding down **`Ctrl`** while dragging a corner crop handle in Microsoft Word crops all four sides symmetrically towards the centre while keeping proportions intact.

---

### Paper 2 — Theory Marking Scheme (Sections 4–8)

16. **(a)** Four e-commerce models in Figure 1 (`1 mark each = 4 marks`):
    - **`A`:** **B2B** — Business-to-Business
    - **`B`:** **B2C** — Business-to-Consumer
    - **`C`:** **C2C** — Consumer-to-Consumer
    - **`D`:** **C2B** — Consumer-to-Business
    **(b)** **`E`:** **Payment Gateway** `(1 mark)`; *Ghanaian example:* **Hubtel**, **Paystack** or **ExpressPay** `(1 mark)`; *Function:* encrypts the buyer's card or MoMo details and securely routes the payment authorisation request to the bank or MoMo network `(1 mark)`. `(3 marks)`

17. **(a)** Five pillars in Figure 2 (`1 mark each = 5 marks`):
    - **`A`:** Mobile Money (MoMo)
    - **`B`:** QR Code (`GhQR`) Payment System
    - **`C`:** Transaction Cards (Debit / Credit / ATM / Prepaid / E-zwich)
    - **`D`:** Online Banking
    - **`E`:** Cryptocurrency (Bitcoin)
    **(b)** It illustrates a **QR Code** *(Quick Response Code)* `(1 mark)`; Ghana's national standard is **GhQR** *(operated by GhIPSS)* `(1 mark)`. `(2 marks)`

18. **(a)** Four security shields (`1 mark each = 4 marks`):
    - **`S1`:** HTTPS / SSL Padlock
    - **`S2`:** Secret Personal PIN
    - **`S3`:** OTP (One-Time Password)
    - **`S4`:** 2FA & Anti-Phishing
    **(b)** Because an **OTP** is a temporary, single-use code sent directly to the legitimate owner's mobile phone or authenticator app and expires within minutes, a thief who only stole the card number cannot complete the debit without possessing that live code `(2 marks)`.

19. **(a)** (`2 marks each = 4 marks`):
    - **Stage 2 (Storefront):** confirms secure `https://` padlock encryption and transmits the customer's encrypted order summary and total amount to the Payment Gateway.
    - **Stage 4 (Bank / MoMo):** verifies that the customer's account or wallet has sufficient balance, validates their secret **PIN** or **OTP**, and approves or declines the funds transfer.
    **(b)** The dashed green return arrow represents the **instant SMS/email payment receipt and order-tracking confirmation** sent back to the buyer once the merchant receives approved settlement `(2 marks)`.

20. Neat labelled sketch earning `6 marks`:
    - Four correctly ordered boxes connected by forward arrows (`Customer Phone` → `Online Storefront [HTTPS]` → `Payment Gateway` → `MoMo Network & Merchant`) `(4 marks)`;
    - Both security labels clearly marked on the arrows (`SSL Encryption` between phone/storefront/gateway, and `Secret PIN / OTP` at MoMo authorisation) `(2 marks)`.

21. **(a)** **E-commerce** is the buying and selling of goods and services, along with the electronic transfer of funds and order data, over computer networks — primarily the Internet `(2 marks)`.
    **(b)** Any **four** benefits (`1 mark each = 4 marks`): 24/7 convenience and accessibility; wider product variety and easy price comparison; reduced risk of cash theft or counterfeit notes; automatic digital receipts and clear accounting trails; wider nationwide/global customer reach with lower shop-rent overhead.

22. **(a)** A **cashless society** is an economy in which financial payments are settled electronically through mobile wallets, payment cards, QR codes, online banking and digital currencies rather than physical banknotes and coins `(2 marks)`.
    **(b)** Any **four** online banking activities (`1 mark each = 4 marks`): checking account balances; transferring money between accounts or to MoMo wallets; paying utility bills (ECG, Ghana Water, airtime, school fees); viewing/downloading e-statements; blocking lost cards or requesting banking services online.

23. **(a)** Three Ghanaian Mobile Money platforms (`1 mark each = 3 marks`): **MTN MoMo**, **Telecel Cash** *(formerly Vodafone Cash)*, and **AT Money** *(formerly AirtelTigo Money)*.
    **(b)** Clear 3-step description of **one** mode (`3 marks`), e.g. **GhQR**: open the bank or MoMo app (or dial the USSD scan code) `(1 mark)`; scan the shop's printed **GhQR** square code with the phone camera `(1 mark)`; enter the exact amount in GH₵, confirm the merchant name, and type the secret **PIN** to authorise instant settlement `(1 mark)`. *(Full credit equally for a 3-point Mobile Money description.)*

24. **(a)** **Bitcoin** is a decentralised peer-to-peer digital cryptocurrency used to transfer value online without a central bank `(2 marks)`; its distributed ledger technology is called the **Blockchain** `(1 mark)`. `(3 marks)`
    **(b)** Any **three** challenges (`1 mark each = 3 marks`): unreliable Internet connectivity or high data costs; cyber fraud, MoMo scams and phishing; low digital literacy among some users; transaction fees or network/POS downtime; street-addressing and delivery trust barriers.

25. **(a)** **Phishing** is a fraudulent cyber attack in which criminals use fake emails, SMS messages or counterfeit websites disguised as genuine banks or telecoms to trick victims into revealing passwords, PINs or card details `(2 marks)`.
    **(b)** Any **four** precautions (`1 mark each = 4 marks`): never share your secret PIN or OTP with anyone; verify mistaken-transfer claims on your official USSD menu (`*170#`) rather than trusting SMS alerts; check for `https://` and the browser padlock before paying; never click suspicious banking/lottery links; verify the recipient's registered name before entering your PIN; enable 2FA and report scammers promptly.

26. **(a)** In **B2C**, a registered business sells directly to individual consumers (e.g. **Jumia Ghana** or **Melcom Online**), whereas in **C2C**, private individuals buy and sell directly to one another via a shared marketplace (e.g. **Jiji Ghana** or **Tonaton**) `(3 marks — contrast 2, two valid Ghanaian examples 1)`.
    **(b)** **Online banking** lets customers conduct banking transactions 24/7 remotely over the Internet, whereas **traditional banking** requires visiting a physical bank branch in person during working hours `(2 marks)`.

27. **(a)** A **Debit card** deducts money immediately from funds you already hold in your bank account, whereas a **Credit card** spends borrowed money up to a bank limit that you repay later (with interest if overdue) `(2 marks)`.
    **(b)** A **QR code** encodes much larger data both horizontally and vertically in a 2-D square scannable by any smartphone camera, whereas a **1-D barcode** encodes shorter numeric codes horizontally only using parallel vertical lines `(2 marks)`.

28. **(a)** **Mobile Money (MoMo)** is a centralised telecom wallet backed by official national fiat currency (Ghana Cedis) and regulated by the Bank of Ghana, whereas **Bitcoin** is a decentralised peer-to-peer cryptocurrency maintained on a public blockchain without central-bank backing `(2 marks)`.
    **(b)** A **PIN** is a fixed personal 4-digit secret code chosen by the user for repeated authorisation, whereas an **OTP** is a temporary single-use code generated automatically by the bank or platform that expires after one transaction or a few minutes `(2 marks)`.

29. Completed table (`1 mark` per cell = `8 marks`):
    - (i) Model: **B2C** | Payment: **Mobile Money (MoMo)** *(or Debit/Credit Card / GhQR)*
    - (ii) Model: **C2B** | Payment: **Online Bank Transfer** *(or PayPal / International Debit Card)*
    - (iii) Model: **B2B** | Payment: **Online Bank Transfer** *(or Corporate Card / Invoice Gateway)*
    - (iv) Model: **B2G** | Payment: **Online Banking / MoMo / Card via Ghana.gov**

30. `[Review — B9 Strand 2 L06]`
    **(a)** A **SmartArt graphic** turns structured text concepts, workflows or hierarchies into auto-aligned visual diagrams, whereas a **Chart** plots numerical values from an embedded spreadsheet grid into mathematical graphs `(2 marks)`.
    **(b)** Checkout workflow: **Process** SmartArt `(1 mark)`; Monthly MoMo vs Card revenue comparison: **Column (or Bar) Chart** `(1 mark)`. `(2 marks)`

31. Five sequential steps (`1 mark each = 5 marks`):
    1. Open the genuine online storefront, verify `https://` and the browser padlock, and add the backpack to the **shopping cart**.
    2. Proceed to **Checkout**, enter delivery details and confirm the exact total in **GH₵**.
    3. Select **Mobile Money** as the payment option so the **Payment Gateway** sends a debit prompt to your phone.
    4. Check the merchant name and exact amount on the MoMo USSD prompt, then privately enter your secret **4-digit PIN** to authorise payment.
    5. Confirm approval and keep the **SMS/email e-receipt** and order-tracking number until delivery.

32. Five sequential verification steps (`1 mark each = 5 marks`):
    1. Check the browser address bar for **`https://`** and a closed **padlock icon** (never pay on plain `http://`).
    2. Inspect the **spelling of the domain name** carefully to spot look-alike spoofed URLs.
    3. Confirm that checkout routes through a **recognised payment gateway** (such as Hubtel, Paystack or ExpressPay) rather than asking you to send cash to a stranger's personal number.
    4. Check genuine **customer reviews**, verified physical contact details and clear return/refund policies.
    5. Avoid shopping over unsecured public Wi-Fi and verify that **OTP / 2FA** protection is active before confirming payment.

33. Full meanings (`1 mark each = 6 marks`):
    - (a) **USSD:** Unstructured Supplementary Service Data
    - (b) **POS:** Point of Sale
    - (c) **EMV:** Europay, Mastercard and Visa
    - (d) **HTTPS:** Hypertext Transfer Protocol Secure
    - (e) **OTP:** One-Time Password
    - (f) **GhIPSS:** Ghana Interbank Payment and Settlement Systems

34. **(a)** The user could be sent to a fraudulent **phishing website** where attackers harvest their banking username, password and account funds — or infect their computer with malware `(2 marks)`.
    **(b)** Open a fresh browser tab and **type the bank's official website URL manually** into the address bar (verifying `https://`), or call the official customer-service number printed on the back of their bank card `(2 marks)`.
    **(c)** Do not click the link; **mark/flag the email as spam or phishing** and **delete** it permanently `(2 marks)`.

35. **(a)** Simple sequential passwords like `123456` are **extremely easy to guess or crack** by attackers using automated brute-force tools `(1 mark)`.
    **(b)** Any **three** strong-password rules (`1 mark each = 3 marks`): make it at least 8–12 characters long; mix uppercase letters, lowercase letters, numbers and special symbols; avoid personal names, birthdays or `123456`; use a unique password for each account.
    **(c)** Because the **PIN** is the private key authorising debits from the wallet, anyone who knows it can secretly initiate unauthorised withdrawals or transfers whenever they gain brief access to the phone or SIM `(2 marks)`.

36. **(a)** Any **three** shop-counter cashless channels (`1 mark each = 3 marks`): **Mobile Money (MoMoPay)**, **GhQR** scan-to-pay code, **POS terminal** for Debit/Credit/Prepaid cards, or **E-zwich** biometric card reader.
    **(b)** E-commerce model: **B2C (Business-to-Consumer)** `(1 mark)`; Ghanaian payment gateway: **Hubtel**, **Paystack** or **ExpressPay** `(1 mark)`. `(2 marks)`
    **(c)** Any **two** benefits (`1 mark each = 2 marks`): reduced physical cash-handling/robbery risk, instant automatic sales records, wider regional customer reach, faster checkout without change shortages; plus any **one** realistic challenge (`1 mark`): Internet/network downtime, transaction fees, delivery logistics or defending against MoMo fraud. `(3 marks)`
    **(d)** Topology: **Star topology** `(1 mark)`; *Advantage:* if one cashier's cable or computer fails, the other three cashiers continue operating without bringing down the whole shop network (and faults are easy to isolate) `(1 mark)`. `(2 marks)`

37. **(a)** This is a **Mobile Money phishing / social engineering scam** `(1 mark)`. Approving the prompt and sharing the OTP will authorise the fraudster to **debit and empty Kweku's MoMo wallet** rather than crediting any bonus `(1 mark)`. `(2 marks)`
    **(b)** Any **four** immediate protective actions (`1 mark each = 4 marks`):
    - Cancel/reject the pop-up prompt and hang up the phone immediately.
    - Never share any PIN, OTP or verification code with the caller.
    - Check his actual wallet balance directly via the official `*170#` USSD menu.
    - Block the scammer's number and report the number to MTN's official fraud line (`100` / fraud short code).

38. `[Review — B9 Strand 1 L01 & L04]`
    **(a)** A **device driver** is specialised system software that translates commands between the operating system and a specific hardware peripheral `(2 marks)`. Without the proper USB POS/card-reader driver, the cashier's operating system cannot recognise the card reader or decode card swipe/chip data at checkout `(1 mark)`. `(3 marks)`
    **(b)** A quantum computer uses **qubits** (which hold 0 and 1 simultaneously via superposition) to solve complex mathematical factoring problems vastly faster than classical computers, meaning banks must adopt next-generation (*post-quantum*) encryption standards to keep digital payments secure `(2 marks)`.

39. `[Review — B9 Strand 2 L06]` Five sequential steps (`1 mark each = 5 marks`):
    1. Type the phrase **Shop Online** in Microsoft Word and **select (highlight)** it.
    2. Click the **Insert tab** on the Ribbon.
    3. In the **Links group**, click **Link** *(or Hyperlink; shortcut `Ctrl+K`)*.
    4. Ensure **Existing File or Web Page** is chosen, then type **`https://www.auntieamashop.com.gh`** inside the **Address** box.
    5. Click **OK** so **Shop Online** becomes a blue underlined clickable hyperlink.

40. `[Review — B9 Strand 1 L05]`
    **(a)** Any **two** health hazards (`1 mark each = 2 marks`): Computer Vision Syndrome (eyestrain, dry eyes and headaches), neck/lower-back pain, Repetitive Strain Injury (RSI / wrist strain), or heat discomfort from lap placement.
    **(b)** Any **three** practical ergonomic adjustments (`1 mark each = 3 marks`):
    - Follow the **20-20-20 visual rest rule** (every 20 minutes, look 20 feet / 6 metres away for 20 seconds).
    - Move the laptop onto a sturdy desk with a stand so the top of the screen sits at eye level, an arm's length away.
    - Improve room lighting without causing screen glare, keep back straight, elbows at 90°, and feet flat on the floor.
