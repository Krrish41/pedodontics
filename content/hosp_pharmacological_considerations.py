# -*- coding: utf-8 -*-
"""
Pedodontics Pro - Section 13: Hospital Dentistry
Chapter 69: Pharmacological Considerations in Pediatric Dentistry
Source: TPD4 Reference Ch 69 (PDF p883-885); TPD Reference Ch 69 (3rd edition, PDF p822 to 824) for the
AAPD analgesic and antibiotic guidelines, which the 4th edition dropped; TOP Reference 10.5, Commonly used Drugs in Children
(PDF p533-539). TOP p540-541 is the reading list of its Section 10.
Dose formulas and tables were read from the page images, not from the text layer.

Essay topics:

1. Principles of Pediatric Pharmacology
2. Drug Dosage Formulas and Calculation in Children
3. Pain and Analgesics in Children
4. Antibiotic Therapy, Resistance and Prophylaxis in Children
5. Commonly Used Antibiotics in Children: Doses, Forms and Side Effects
"""

CHAPTERS = [
    # ------------------------------------------------------------------
    # TOPIC 1
    # ------------------------------------------------------------------
    {
        "id": "hosp_ch69_principles_pediatric_pharmacology",
        "title": "Principles of Pediatric Pharmacology: How the Growing Body Handles Drugs",
        "badge": "15-Mark Essay Model",
        "category": "Hospital Dentistry and Drugs",
        "reading_time": "7 min read",
        "key_points": [
            "Absorption, distribution, metabolism and excretion are modified throughout infancy and childhood (TPD4 Reference, p883).",
            "Low gastric acidity in infants favors weakly acidic drugs such as penicillin and delays weakly basic drugs such as benzodiazepines (TPD4 Reference, p883).",
            "Low bile acids and lipase reduce the absorption of lipid soluble drugs (TPD4 Reference, p883).",
            "Infants are relatively deficient in hepatic enzymes, so the risk of toxicity is high (TPD4 Reference, p883).",
            "The young kidney is less competent to excrete drugs (TPD4 Reference, p883).",
            "The younger the patient, the more atypical the response to drugs and the signs of disease (TPD4 Reference, p883).",
            "Neonates need a lower antibiotic dose (TOP Reference, p535)."
        ],
        "clinical_pearl": "Fever, vomiting and diarrhea change the water content of a small child quickly, so a dose that was safe last week can give a dangerously high level today. Ask about them before prescribing (last sentence is extra).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** What are the principles of pediatric pharmacology? (questionnaire item 1, *TPD4 Reference, p885*).
* **Short Notes (5 Marks each):** (a) Drug absorption in infants; (b) Hepatic and renal immaturity and drug toxicity; (c) Why neonates need lower antibiotic doses.
* **Brief Answers (2 Marks each):** (1) Why are syrups avoided at night? (2) Minimum oxygen concentration during anesthesia; (3) Barbiturates and porphyria; (4) Effect of long steroid therapy on growth.

### Verbatim Lines *(TPD4 Reference, p883)*
> **The child and drugs:** "The body of the pediatric patient is not simply a miniaturized version of his adult counterpart but significantly differs from those of adults."

> **Drug disposition:** "The physiologic processes that determine drug disposition undergo radical changes during biological maturation. Thus, the process of drug absorption, distribution, metabolism, and excretion are modified throughout infancy and childhood."

The chapter gives no one-line definition of pediatric pharmacology.

### What the Physiology of Childhood Influences *(TPD4 Reference, p883)*
Route and rate of administration; dosage; onset and duration of action; possibility of toxicity."""
            },
            {
                "title": "2. Body Systems Most Affected",
                "content": """*(TPD4 Reference, p883)*

| System | What is different | Result |
| :--- | :--- | :--- |
| **Gastrointestinal: acidity** | Low acidity in the infant's gut | Favors absorption of **weakly acidic** drugs, e.g. penicillin and cephalosporin; absorption of **weakly basic** drugs such as the benzodiazepines is **delayed** |
| **Gastrointestinal: movement** | Lower secretion of gastric acid, prolonged gastric emptying, slower peristalsis in the first few days of life | May affect absorption of drugs |
| **Gastrointestinal: fat digestion** | Low concentration of bile acids and lipase | Decreased absorption of **lipid soluble** drugs |
| **Hepatic metabolism** | Relative deficiency of the enzymes that detoxify a drug or alter it into a more potent metabolite | **High risk of toxicity** if not dosed correctly |
| **Renal system** | Immature capacity; the vast majority of drugs undergo renal excretion (sweat, bile and feces are other routes) | The young kidney is **less competent** to excrete the drug |

The GIT undergoes continuous developmental change from birth to old age (the 4th edition prints "develop-system mental", a line-setting slip), and many drugs are absorbed and metabolized by the gut.

[NOTE] Basic pharmacology books explain acid drugs differently: a weak acid is less ionized, and so better absorbed, in an acid stomach. Penicillin does better in the infant mainly because less of it is destroyed by acid (extra). In the examination give the book's line first.

### The Neonate *(TOP Reference, p535)*
Antibiotic dosages for children are similar to those in adults when adjusted to body weight. The exceptions are **neonates**, who have:

* **Reduced:** gastric acid, plasma protein binding, blood flow to muscles, renal and hepatic activity, body fat.
* **Increased:** extracellular fluid.

Hence a **lower antibiotic dosing** is required in neonates."""
            },
            {
                "title": "3. General Principles of Pediatric Pharmacology",
                "content": """*(TPD4 Reference, p883-884)*

1. Use the **metric** rather than the Apothecary system to determine dosage.
2. The younger the patient, the more **atypical** is the therapeutic and toxicological response to drug therapy.
3. The younger the patient, the more atypical is the **disease manifestation**. Example: in infancy, motor seizures appear as limited tonic stiffening or partial movement of the face and limbs.
4. Prolonged therapy with agents that affect the **endocrine system** retards growth. Example: large doses of corticosteroids impair skeletal growth.
5. Childhood is a time of high **water turnover**; fever, vomiting and diarrhea contribute to variable and oftentimes dangerously high drug levels.
6. Avoid excessive use of **syrups**, especially at night. These vehicles have a high sugar content and are highly cariogenic.
7. Discuss **general anesthesia** with the parent as part of the hospital admission program.
8. During anesthesia, the concentration of **oxygen** for induction and maintenance should never be less than **20 percent**, because it can cause cerebral hypoxia and irreparable brain damage.
9. **Allergenicity** is greatest during childhood. More than half of all allergens appear first during childhood.
10. To obviate **tetracycline staining** of permanent incisors, canines and first premolars, the antibiotic should be administered sparingly.
11. **Genetic inheritance** can influence drug responsiveness. Hepatic porphyria, from overproduction of porphyrin precursors, is an autosomal dominant trait. **Barbiturates are contraindicated**: they increase porphyrin synthesis and provoke acute attacks."""
            },
            {
                "title": "4. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Three weak points of the infant:** gut, liver, kidney *(TPD4 p883)*.
* **Catch question:** is a child a small adult? No, the book says the body "is not simply a miniaturized version" *(TPD4 p883)*.
* **Catch question:** which drugs are absorbed less because of low lipase and bile acids? Lipid soluble drugs *(TPD4 p883)*.
* **Catch question:** which antibiotic stains permanent teeth? Tetracycline *(TPD4 p884)*.
* **Catch question:** which body fluid is increased in the neonate? Extracellular fluid *(TOP p535)*."""
            },
            {
                "title": "5. Must-Draw Diagram: Path of a Drug in an Infant",
                "content": """Draw an **infant outline** with three labelled organs: **gut** (low acid, slow emptying, low bile and lipase), **liver** (few enzymes) and **kidney** (slow excretion). Join them with arrows that show the path of the drug and write "drug level stays high" at the end. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Infant versus Adult Drug Handling (TPD4 p883; TOP p535)",
                "headers": ["Feature", "Infant", "Effect on the drug"],
                "rows": [
                    ["Gastric acid", "Low", "Acidic drugs favored, basic drugs delayed"],
                    ["Gastric emptying", "Prolonged", "Absorption altered"],
                    ["Bile acids and lipase", "Low", "Less lipid soluble drug absorbed"],
                    ["Liver enzymes", "Relatively deficient", "Risk of toxicity"],
                    ["Kidney", "Immature", "Slow excretion"],
                    ["Plasma protein binding (neonate)", "Reduced", "Lower antibiotic dosing"],
                    ["Extracellular fluid (neonate)", "Increased", "Lower antibiotic dosing (book's conclusion for all these changes together)"]
                ]
            }
        ],
        "must_draw": "Infant outline with gut, liver and kidney labelled with what is immature in each, and arrows showing the path of a drug.",
        "viva_questions": [
            "Which four processes change with maturation? (Answer: Absorption, distribution, metabolism and excretion [TPD4 p883].)",
            "Which drugs are favored by the low acidity of the infant gut? (Answer: Weakly acidic drugs, e.g. penicillin and cephalosporin [TPD4 p883].)",
            "Which drugs are delayed? (Answer: Weakly basic drugs such as benzodiazepines [TPD4 p883].)",
            "Why are lipid soluble drugs poorly absorbed in infants? (Answer: Low bile acids and lipase [TPD4 p883].)",
            "Why are infants at high risk of toxicity? (Answer: Relative deficiency of hepatic enzymes [TPD4 p883].)",
            "By which route are most drugs excreted? (Answer: Renal [TPD4 p883].)",
            "Which system of measurement is used for dosage? (Answer: The metric system, not the Apothecary system [TPD4 p883].)",
            "How do motor seizures appear in infancy? (Answer: Limited tonic stiffening or partial movement of the face and limbs [TPD4 p884].)",
            "Effect of large doses of corticosteroids in a child? (Answer: Impaired skeletal growth [TPD4 p884].)",
            "Why do drug levels vary in a sick child? (Answer: High water turnover with fever, vomiting and diarrhea [TPD4 p884].)",
            "Why avoid syrups at night? (Answer: High sugar content, highly cariogenic [TPD4 p884].)",
            "Minimum oxygen concentration during anesthesia? (Answer: 20 percent; less can cause cerebral hypoxia [TPD4 p884].)",
            "Which teeth does the book name in tetracycline staining? (Answer: Permanent incisors, canines and first premolars [TPD4 p884].)",
            "Which drugs are contraindicated in hepatic porphyria and why? (Answer: Barbiturates; they increase porphyrin synthesis and provoke acute attacks [TPD4 p884].)",
            "What is reduced in the neonate? (Answer: Gastric acid, protein binding, muscle blood flow, renal and hepatic activity, body fat [TOP p535].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 2
    # ------------------------------------------------------------------
    {
        "id": "hosp_ch69_drug_dosage_formulas",
        "title": "Drug Dosage Formulas and Calculation in Children",
        "badge": "15-Mark Essay Model",
        "category": "Hospital Dentistry and Drugs",
        "reading_time": "9 min read",
        "key_points": [
            "No rules guarantee efficacy and safety of drugs in children, especially the newborn (TPD4 Reference, p884).",
            "Clark's rule uses weight in pounds over 150 (TPD4 Reference, p884; TOP Reference, p536).",
            "Young's rule is age over age plus 12 (TPD4 Reference, p884; TOP Reference, p536).",
            "Cowling's rule is age at next birthday over 24; Dilling's rule is age over 20 (TPD4 Reference, p884).",
            "Fried's rule, age in months over 150, is for infants under one year (TPD4 Reference, p884).",
            "Body surface area method: child's BSA over 1.7 times the adult dose (TPD4 Reference, p884).",
            "The surface rule is better than weight alone (Anders 1992, TOP Reference, p536)."
        ],
        "clinical_pearl": "For the same child the age and weight rules usually give a smaller dose than the surface area rule. Use the formulary dose per kilogram for real prescriptions, and never exceed the adult dose (extra).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Enumerate the various drug dosage formulas and explain in detail about dosage calculation using body surface area (questionnaire item 2, *TPD4 Reference, p885*).
* **Short Notes (5 Marks each):** (a) Clark's and Young's rules; (b) Body surface area method; (c) Gabius' and Catzel's fractions.
* **Brief Answers (2 Marks each):** (1) Fried's rule; (2) Dilling's rule; (3) DuBois formula; (4) Augsberger's rule.

### Verbatim Lines *(TPD4 Reference, p884)*
> **Clark's rule:** "The rule is to divide the weight of the child in pounds, by the average weight of the adult, 150, and to take this fraction of the adult dose."

> **Young's rule:** "It is to divide the age of the child by the age plus 12, and the resulting fraction is the portion of the adult dose, which is to be used."

> **Dilling's rule:** "It consists of dividing the age by 20, to obtain the fraction of the adult dose, which is required."

### Basis of Dosage *(TPD4 Reference, p884)*
* No rules guarantee efficacy and safety of drugs in children, especially the newborn.
* The **most rational approach**: dosages based on pharmacokinetic data for a given age group, adjusted to the desired response and each person's drug-handling capability.
* Dosage requirements constantly change as a function of age.
* Dosage based on body weight or age is practical but **not an ideal concept**.
* Current recommendations are usually based on the **basal metabolism** of the child."""
            },
            {
                "title": "2. Rules Based on Weight or Age",
                "content": """*(TPD4 Reference, p884; formulas read from the page image)*

| Rule | Formula (fraction x adult dose = child dose) | Based on | Remark |
| :--- | :--- | :--- | :--- |
| **Clark** | Weight (pounds) / 150 | Weight | Average adult taken as 150 pounds |
| **Young** | Age / (Age + 12) | Age, regardless of weight | Accurate up to the 11th year (Dilling's analysis) |
| **Cowling** | Age at next birthday / 24 | Age | Accurate until the 15th year; very inaccurate after |
| **Dilling** | Age / 20 | Age | From extensive weight statistics of children |
| **Bastedo** | (Age + 3) / 30 | Age | |
| **Fried** | Age in **months** / 150 | Age | Infants **under one year** |
| **Augsberger, weight** | [(1.5 x weight in kg) + 10] / 100 | Weight | |
| **Augsberger, age** | [(4 x age in years) + 20] / 100 | Age | |

*TOP Reference (p536)* gives only **Clark's and Young's** rules, with the same formulas.

### Gabius' Rule: Fractions of the Adult Dose *(TPD4 Reference, p884)*
| Age | 1 year | 2 years | 3 years | 4 years | 7 years | 14 years | 20 years | 21 years |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Fraction** | 1/12 | 1/8 | 1/6 | 1/4 | 1/3 | 1/2 | 2/3 | Adult dose |

### Catzel's Rule: Percentage of the Adult Dose *(TPD4 Reference, p884)*
A safe guide **based on surface area**, expressed as a percentage of the adult dose.

| Age (years) | 1 | 3 | 7 | 12 |
| :--- | :--- | :--- | :--- | :--- |
| **Percent of adult dose** | 25 | 35 | 50 | 75 |"""
            },
            {
                "title": "3. Body Surface Area (BSA) Method",
                "content": """### Steps *(TPD4 Reference, p884)*
1. Find the child's BSA from a **nomogram** using height and weight, or calculate it with the **DuBois formula**:

> **DuBois formula:** BSA (square meters) = body weight (kg) to the power 0.425 x height (cm) to the power 0.725 x 0.007184

2. Calculate the dose:

> **Child dose** = (child's BSA / 1.7) x adult dose

The figure 1.7 is the surface area of the average adult in square meters (extra: the book does not name it).

### The Surface Rule from Weight Alone *(TOP Reference, p536)*
Anders in 1992 stated that giving a drug on the infant's weight alone is seldom appropriate, and that the surface rule is better:

* **By weight:** child dose = adult dose x (weight of child / weight of adult)
* **Surface rule (better):** child dose = adult dose x (weight of child / weight of adult) to the power **0.7**

[NOTE] The key under this formula on p536 prints the same symbol for "dose of child" and "dose of adult". The left side of the formula is the child's dose (correction added).

### Why the Surface Area Is Preferred (extra)
A small child has a large surface for the weight, and metabolism, water loss and kidney function follow the surface more closely than the weight."""
            },
            {
                "title": "4. Worked Example with Every Formula",
                "content": """**Extra, for practice: the numbers are invented.** Child 6 years old, 20 kg (44 pounds), 115 cm tall. Adult dose 500 mg, adult weight 70 kg.

| Rule | Working | Child dose |
| :--- | :--- | :--- |
| Clark | 44 / 150 x 500 | 147 mg |
| Young | 6 / 18 x 500 | 167 mg |
| Cowling | 7 / 24 x 500 | 146 mg |
| Dilling | 6 / 20 x 500 | 150 mg |
| Bastedo | 9 / 30 x 500 | 150 mg |
| Augsberger, weight | (30 + 10) / 100 x 500 | 200 mg |
| Augsberger, age | (24 + 20) / 100 x 500 | 220 mg |
| BSA (DuBois) | BSA 0.80; 0.80 / 1.7 x 500 | 235 mg |
| Surface rule, power 0.7 | (20 / 70) to the power 0.7 = 0.416; x 500 | 208 mg |

**Fried**, for a 10 month infant: 10 / 150 x 500 = 33 mg.

**What the example shows:** the older age and weight rules agree with each other at about 150 mg; the surface based methods give 200 to 235 mg."""
            },
            {
                "title": "5. What Else Changes the Dose",
                "content": """*(TOP Reference, p535-536)*

* Manufacturer recommended doses are based on extensive trials, usually for the average, healthy **adult male** of average weight and age.
* **Age, sex, weight** and chronic disease of the organs of metabolism (**liver**) and excretion (**kidney**) may affect the usual safe and effective dose.
* **Creatinine clearance, peak and trough** levels and the symptomatic response of the patient are often used to titrate doses for a given effect.
* Dentists seldom treat infants, but doses for pediatric patients require a **downward adjustment** from the usual adult dose, determined by body surface area and weight."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Denominators to remember:** Clark 150, Young age + 12, Cowling 24, Dilling 20, Bastedo 30, Fried 150 *(TPD4 p884)*.
* **Catch question:** Clark and Fried both have 150. What is the difference? Clark uses pounds of weight; Fried uses months of age *(TPD4 p884)*.
* **Catch question:** which list is based on surface area, Gabius or Catzel? Catzel *(TPD4 p884)*.
* **Catch question:** at 7 years, how do Gabius and Catzel differ? One third against 50 percent *(TPD4 p884)*.
* **Catch question:** which rule ignores weight completely? Young's *(TPD4 p884)*."""
            },
            {
                "title": "7. Must-Draw Diagram: Dose Formula Board",
                "content": """Draw a **board of formulas** in two groups: weight or age rules (Clark, Young, Cowling, Dilling, Bastedo, Fried) and surface rules (DuBois and BSA over 1.7). Beside it draw **bars** that compare the dose from each rule for one child. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Clark versus Young versus BSA (TPD4 p884)",
                "headers": ["Feature", "Clark", "Young", "Body surface area"],
                "rows": [
                    ["Needs", "Weight in pounds", "Age in years", "Height and weight"],
                    ["Formula", "Weight / 150", "Age / (Age + 12)", "BSA / 1.7"],
                    ["Limit", "Assumes a 150 pound adult", "Ignores weight; accurate up to the 11th year", "Needs a nomogram or a calculation"]
                ]
            },
            {
                "title": "Gabius versus Catzel (TPD4 p884)",
                "headers": ["Age", "Gabius", "Catzel"],
                "rows": [
                    ["1 year", "1/12 (8 percent)", "25 percent"],
                    ["3 years", "1/6 (17 percent)", "35 percent"],
                    ["7 years", "1/3 (33 percent)", "50 percent"],
                    ["12 years", "Not given (1/2 at 14 years)", "75 percent"]
                ]
            }
        ],
        "must_draw": "Board of dose formulas grouped into weight or age rules and surface area rules, with bars comparing the result of each rule for one child.",
        "viva_questions": [
            "State Clark's rule. (Answer: Weight in pounds divided by 150, times the adult dose [TPD4 p884].)",
            "State Young's rule. (Answer: Age divided by age plus 12, times the adult dose [TPD4 p884].)",
            "State Cowling's rule. (Answer: Age at next birthday divided by 24, times the adult dose [TPD4 p884].)",
            "State Dilling's rule. (Answer: Age divided by 20, times the adult dose [TPD4 p884].)",
            "State Bastedo's rule. (Answer: Age plus 3, divided by 30, of the adult dose [TPD4 p884].)",
            "Which rule is for infants under one year? (Answer: Fried's rule, age in months divided by 150 [TPD4 p884].)",
            "State Augsberger's rule by weight. (Answer: 1.5 times weight in kg plus 10, divided by 100, times the adult dose [TPD4 p884].)",
            "State Augsberger's rule by age. (Answer: 4 times age plus 20, divided by 100, times the adult dose [TPD4 p884].)",
            "Give the DuBois formula. (Answer: Weight in kg to the power 0.425, times height in cm to the power 0.725, times 0.007184 [TPD4 p884].)",
            "How is the child dose found from BSA? (Answer: Child's BSA divided by 1.7, times the adult dose [TPD4 p884].)",
            "Up to what ages are Young's and Cowling's rules accurate? (Answer: The 11th and the 15th year, according to Dilling [TPD4 p884].)",
            "Gabius fraction at 7 and at 14 years? (Answer: One third and one half [TPD4 p884].)",
            "Catzel percentages at 1, 3, 7 and 12 years? (Answer: 25, 35, 50 and 75 [TPD4 p884].)",
            "What is the surface rule of Anders? (Answer: Adult dose times the weight ratio to the power 0.7 [TOP p536].)",
            "What is the most rational basis of dosage? (Answer: Pharmacokinetic data for the age group, adjusted to response and the person's drug handling [TPD4 p884].)",
            "What is used to titrate a dose? (Answer: Creatinine clearance, peak and trough levels, and the patient's response [TOP p535].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 3
    # ------------------------------------------------------------------
    {
        "id": "hosp_ch69_analgesics",
        "title": "Pain and Analgesics in Children",
        "badge": "15-Mark Essay Model",
        "category": "Hospital Dentistry and Drugs",
        "reading_time": "10 min read",
        "key_points": [
            "Pain perception is objective and measurable; pain reaction depends on learned experience, age, emotion and fear (TOP Reference, p533).",
            "Most dental pain is inflammatory, so it responds to drugs with an anti-inflammatory component (TOP Reference, p533).",
            "For likely moderate to severe pain give analgesics by the clock for the first 36 to 48 hours, not as needed (TPD Reference, p822).",
            "NSAIDs are first line for acute mild to moderate postoperative pain (TPD Reference, p822).",
            "Opioids are added to nonopioids rather than given alone (TPD Reference, p822).",
            "Paracetamol 10-15 mg/kg/dose every 4-6 hours, maximum 2.6 g in 24 hours (TPD4 Reference, p885).",
            "Aspirin is contraindicated in children below 12 years (TOP Reference, p534)."
        ],
        "clinical_pearl": "Check whether a printed dose is per dose or per day before calculating. Ibuprofen is given per dose in one book and per day in the other, and mixing them up gives a three to four times error (extra).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Classify analgesics and discuss their use in children with dosages (self-assessment item 2, *TOP Reference, p536*).
* **Short Notes (5 Marks each):** (a) Pain perception and pain reaction; (b) AAPD guidelines on analgesics; (c) Combination therapy for pain; (d) Prescription after extraction of an infected tooth in a seven year old (self-assessment item 3, *TOP p536*).
* **Brief Answers (2 Marks each):** (1) Paracetamol dose; (2) Ibuprofen dose; (3) Why not aspirin below 12 years; (4) Three narcotic analgesics.

### Verbatim Lines
> **Pain perception:** "Pain perception is objective and measurable, with an anatomic and neurologic basis, initiated by physical and chemical stimuli." *(TOP Reference, p533)*

> **Pain reaction:** "pain reaction depends upon learned experience, ethnic background, age, suggestions of peers and friends, emotional status, and presence of fear and anxiety." *(TOP Reference, p533)*

> **Regular schedule:** "Analgesics should initially be administered on a regular time schedule if moderate to severe pain is considered likely during the first 36 to 48 hours and not "as needed" so as to create stable plasma levels of analgesics and decrease the chance of breakthrough pain." *(TPD Reference, p822)*"""
            },
            {
                "title": "2. Pain in Children",
                "content": """### Why Children Were Under-treated *(TOP Reference, p533)*
Management of dental pain in children has lagged behind that in adults because of **misconceptions** about the existence of pain sensation and its tolerance in children. The book lists these concepts:

1. Children have a higher tolerance to pain.
2. Pain perception is low because of biologic immaturity.
3. Little or no memory of a painful experience.
4. More sensitive to the side effects of analgesics.
5. Special risk of addiction to narcotics (printed "addition").

### Perception and Reaction *(TOP Reference, p533)*
| | Pain perception | Pain reaction |
| :--- | :--- | :--- |
| **Nature** | Objective and measurable; anatomic and neurologic basis | Depends on the person |
| **Decided by** | Physical and chemical stimuli | Learned experience, ethnic background, age, suggestions of peers and friends, emotional status, fear and anxiety |
| **Between patients** | May be similar in all | Differs |

### Origin of Pain *(TOP Reference, p533)*
Most dental pain is **inflammatory** in origin and hence responds well to drugs with anti-inflammatory components."""
            },
            {
                "title": "3. AAPD Guidelines on Analgesics",
                "content": """*(TPD Reference, p822; the 4th edition no longer prints this section)*

* Pain assessment should account for the intensity and duration of pain from the procedure and also the **psychological status** of the patient.
* If moderate to severe pain is likely, give analgesics on a **regular schedule for the first 36 to 48 hours**, not "as needed". This keeps plasma levels stable and reduces breakthrough pain.
* Most postoperative pain has an inflammatory component, so **NSAIDs are first line** for acute mild to moderate postoperative pain.
* **Opioids** relieve moderate to severe pain but cause sedation and respiratory depression; they are often **added to nonopioids** rather than given alone.
* Children experience pain and vary in how they express it. Inadequate pain management may have significant physical and psychological consequences.

### The AAPD Encourages Professionals To
1. Recognize and assess pain, documenting in the patient's chart.
2. Use nonpharmacologic and pharmacologic strategies to reduce pain experience **preoperatively**.
3. Be familiar with the medical history, to avoid a contraindicated drug.
4. Comprehend the consequences, morbidities and toxicities of specific therapeutics.
5. Consider **nonopioid** analgesics as first line agents for postoperative pain.
6. Utilize **drug formularies** to prescribe accurately.
7. Consider **combining NSAIDs with acetaminophen**, for a greater analgesic effect than the single agent alone."""
            },
            {
                "title": "4. Classification of Analgesics",
                "content": """*(TOP Reference, p533)*

| Feature | Centrally acting (narcotic) | Peripherally acting (non-narcotic) |
| :--- | :--- | :--- |
| **Pain** | More effective against severe and/or acute pain | Less effective against severe pain; used in chronic and low grade pain |
| **Adverse effects** | Greater incidence | Lower incidence |
| **Route** | Usually parenteral | Usually oral |
| **Anti-inflammatory, antipyretic** | Devoid of both | Some possess both |
| **Dependence and abuse** | Serious; has limited their use in pediatric dentistry | Low; has increased their scope in pediatric dentistry |
| **Combination** | Not stated | Frequently combined with other drugs |
| **Examples** | Morphine, codeine, pethidine, methadone, dextropropoxyphene | Ibuprofen, diclofenac, nimesulide, paracetamol |

### Combination Therapy for Pain *(TOP Reference, p535)*
Two drugs that act by **different mechanisms** (central and peripheral) might be expected to give additive effects. This may not be true for drugs acting by the same mechanism. Common combinations in practice:

* Ibuprofen and paracetamol
* Diclofenac sodium and paracetamol
* Nimesulide and paracetamol
* Mefenamic acid and paracetamol"""
            },
            {
                "title": "5. Doses: Both Books",
                "content": """| Drug | Adult dose *(TPD4 Reference, p885)* | Child dose *(TPD4 Reference, p885)* | Child dose *(TOP Reference, p534)* |
| :--- | :--- | :--- | :--- |
| **Paracetamol** | 0.5-1 g every 4-6 hours; maximum 4 g/day | Below 12 years: **10-15 mg/kg/dose** every 4-6 hours as needed; maximum 90 mg/kg/24 hours but not above 2.6 g/24 hours. 12 years and above: 325-650 mg every 4-6 hours or 1000 mg 3-4 times a day | **14 mg/kg/dose**, 6 hourly |
| **Ibuprofen** | 400-600 mg/dose every 6-8 hours; maximum 2400 mg/day | Below 12 years: **4-10 mg/kg/dose** every 6-8 hours as needed; maximum 40 mg/kg/24 hours. "Children 12 years": 200 mg every 4-6 hours, maximum 1.2 g/24 hours | **10-15 mg/kg/day** in divided doses |
| **Diclofenac sodium** | 75-150 mg/day in 2-4 divided doses; maximum 150 mg/day | **2-3 mg/kg/day** in 2-4 divided doses | **1-3 mg/kg/day** in divided doses |
| **Nimesulide** | 100 mg/dose every 12 hours | **5 mg/kg/day** divided every 8-12 hours | **5 mg/kg/day** in 2-3 divided doses (printed "203") |
| **Mefenamic acid** | 500 mg three times a day | Analgesic 10-25 mg/kg/day in 6 hourly doses; antipyretic 3 mg/kg/dose every 6 hours | Only named in a combination (p535) |
| **Aspirin** | Not in the table | Not in the table | **30-65 mg/kg** at 4 to 6 hour interval; contraindicated below 12 years |

[WARNING] The two ibuprofen figures use different units: TPD4 is **per dose**, TOP is **per day**.

[NOTE] "Children 12 years: 200 mg" probably means 12 years and above (unsure; the sign is missing in print). TOP does not say whether its aspirin figure is per dose or per day (unsure).

[WARNING] Extra: India has not allowed nimesulide for children below 12 years since 2011, because of liver toxicity; aspirin is avoided in children because of Reye's syndrome; many present day references limit paracetamol to 75 mg/kg/day. Check the current formulary."""
            },
            {
                "title": "6. Table 10.12: Action, Forms, Contraindications, Side Effects",
                "content": """*(TOP Reference, p534; read from the page image)*

| Drug | Action | Use | Forms | Contraindications | Side effects |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Ibuprofen** | Inhibits prostaglandin synthesis by interfering with cyclooxygenase | Mild to moderate pain | Tablets 200, 400, 600, 800 mg | Bronchial asthma, peptic ulcer, hypersensitivity, severe renal disease | Nausea, vomiting, cholestatic jaundice, nephrotoxicity, peptic ulcer, breathlessness |
| **Diclofenac** | Same, by interfering with cyclooxygenase | Moderate pain | Enteric coated tablets 25, 50, 75 mg | Hypersensitivity to other NSAIDs, bronchial asthma, peptic ulcer | Dry mouth, bitter taste, cholestatic jaundice, dysrhythmias, bronchospasm, nephrotoxicity, blood dyscrasias |
| **Nimesulide** | Selectively inhibits prostaglandin synthesis; also inhibits platelet activating factor, tumor necrosis factor, metalloprotease and histamine release | Mild to moderate pain | Chewable or dispersible tablets 100 mg, suspension (60 ml), gel | Hypersensitivity, impaired renal function, pregnancy, lactation | Allergy; gastric bleeding only in active peptic ulcer patients |
| **Paracetamol** | Inhibits prostaglandin synthesis through the cyclooxygenase pathway | Mild pain | Tablets 500, 650 mg | Analgesic nephropathy, jaundice | Nausea, epigastric distress; acute toxicity causes hepatic failure; methemoglobinuria |
| **Aspirin** | Inhibits prostaglandin synthesis | Somatic pain | Tablets 75, 325, 350 mg | Gastric and duodenal ulcers, hepatic and renal disease, bleeding diathesis, anticoagulant therapy, **children below 12 years**, bronchial asthma | Distress, nausea, vomiting, tinnitus, vertigo, hypersensitivity, breathlessness |"""
            },
            {
                "title": "7. Model Prescription: Seven Year Old after Extraction of an Infected Tooth",
                "content": """TOP asks for this in its self-assessment *(item 3, p536)* but prints no answer. **The answer below is extra**; the doses come from the tables, and the weight of 22 kg is an example.

* **Analgesic:** paracetamol 10-15 mg/kg/dose *(TPD4 p885)* = 220 to 330 mg. Write 250 mg by mouth every 6 hours, regularly for the first 36 to 48 hours *(TPD p822)*.
* **Antibiotic, only if infection is spreading** (swelling, fever): amoxicillin 20-40 mg/kg/day in 3 doses *(TPD4 p885)* = 440 to 880 mg/day. Write 250 mg by mouth every 8 hours, which is 34 mg/kg/day.
* **Ask first:** penicillin allergy, asthma, liver or kidney disease, other medicines.
* **Write on the paper:** name, age, **weight**, date, drug, strength, dose, frequency, days, instructions, signature.
* Infection limited to the pulp or the tissue just around it usually needs no antibiotic *(TPD p824)*."""
            },
            {
                "title": "8. High-Yield Viva Pearls & Rapid Review",
                "content": """* **By the clock, not as needed**, for 36 to 48 hours *(TPD p822)*.
* **Catch question:** do narcotics reduce inflammation? No, they are devoid of anti-inflammatory and antipyretic effects *(TOP p533)*.
* **Catch question:** what is similar in all patients, perception or reaction? Perception *(TOP p533)*.
* **Catch question:** which analgesic has the least use in a child below 12? Aspirin, it is contraindicated *(TOP p534)*.
* **Catch question:** which organ fails in acute paracetamol toxicity? The liver *(TOP p534)*."""
            },
            {
                "title": "9. Must-Draw Diagram: Pain Pathway and Analgesic Ladder",
                "content": """Draw a **tooth, nerve and brain**. Mark where **peripheral** drugs act (at the inflamed tooth, on cyclooxygenase) and where **central** drugs act (brain). Beside it draw **three steps**: paracetamol or NSAID, both together, opioid added. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Narcotic versus Non-narcotic Analgesics (TOP p533)",
                "headers": ["Feature", "Narcotic", "Non-narcotic"],
                "rows": [
                    ["Site", "Central", "Peripheral"],
                    ["Best for", "Severe, acute pain", "Chronic, low grade pain"],
                    ["Route", "Parenteral", "Oral"],
                    ["Anti-inflammatory", "No", "Some"],
                    ["Dependence", "Serious", "Low"]
                ]
            },
            {
                "title": "Paracetamol versus Ibuprofen in Children (TPD4 p885; TOP p534)",
                "headers": ["Feature", "Paracetamol", "Ibuprofen"],
                "rows": [
                    ["Child dose", "10-15 mg/kg/dose", "4-10 mg/kg/dose"],
                    ["Interval", "4-6 hours", "6-8 hours"],
                    ["Maximum in 24 hours", "90 mg/kg, not above 2.6 g", "40 mg/kg"],
                    ["Use", "Mild pain", "Mild to moderate pain"],
                    ["Avoid in", "Analgesic nephropathy, jaundice", "Asthma, peptic ulcer, severe renal disease"]
                ]
            }
        ],
        "must_draw": "Tooth, nerve and brain with the sites of action of peripheral and central analgesics, and three steps of pain control.",
        "viva_questions": [
            "What is pain perception? (Answer: The objective, measurable part of pain with an anatomic and neurologic basis, initiated by physical and chemical stimuli [TOP p533].)",
            "What decides pain reaction? (Answer: Learned experience, ethnic background, age, suggestions of peers, emotional status, fear and anxiety [TOP p533].)",
            "Why do NSAIDs work well in dental pain? (Answer: Most dental pain is inflammatory in origin [TOP p533].)",
            "Name four centrally acting analgesics. (Answer: Morphine, codeine, pethidine, methadone [TOP p533].)",
            "Why are narcotics limited in pediatric dentistry? (Answer: Serious drug dependence and abuse liability [TOP p533].)",
            "For how long are analgesics given by the clock? (Answer: The first 36 to 48 hours [TPD p822].)",
            "Why by the clock? (Answer: Stable plasma levels and less breakthrough pain [TPD p822].)",
            "First line drugs for mild to moderate postoperative pain? (Answer: NSAIDs [TPD p822].)",
            "Two side effects of opioids? (Answer: Sedation and respiratory depression [TPD p822].)",
            "Which combination does the AAPD advise? (Answer: An NSAID with acetaminophen [TPD p822].)",
            "Child dose of paracetamol? (Answer: 10-15 mg/kg/dose every 4-6 hours [TPD4 p885]; 14 mg/kg/dose 6 hourly [TOP p534].)",
            "Child dose of ibuprofen? (Answer: 4-10 mg/kg/dose every 6-8 hours, maximum 40 mg/kg/24 hours [TPD4 p885]; 10-15 mg/kg/day in divided doses [TOP p534].)",
            "Child dose of diclofenac? (Answer: 2-3 mg/kg/day [TPD4 p885]; 1-3 mg/kg/day [TOP p534].)",
            "How do NSAIDs act? (Answer: They inhibit prostaglandin synthesis by interfering with cyclooxygenase [TOP p534].)",
            "Which other mediators does nimesulide inhibit? (Answer: Platelet activating factor, tumor necrosis factor, metalloprotease and histamine release [TOP p534].)",
            "Below what age is aspirin contraindicated? (Answer: 12 years [TOP p534].)",
            "Antipyretic dose of mefenamic acid? (Answer: 3 mg/kg/dose every 6 hours [TPD4 p885].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 4
    # ------------------------------------------------------------------
    {
        "id": "hosp_ch69_antibiotic_therapy_prophylaxis",
        "title": "Antibiotic Therapy, Resistance and Prophylaxis in Children",
        "badge": "15-Mark Essay Model",
        "category": "Hospital Dentistry and Drugs",
        "reading_time": "10 min read",
        "key_points": [
            "Antibiotics give time for the normal host defenses; they do not cure the patient (TOP Reference, p535).",
            "Antibiotics are not a substitute for surgical drainage (TOP Reference, p535).",
            "Pulpitis or infection contained in the pulp or adjacent tissue usually needs no antibiotic (TPD Reference, p824).",
            "Acute facial swelling: immediate treatment and antibiotic cover for seven days (TPD Reference, p824).",
            "Viral gingivostomatitis is not treated with antibiotics unless secondary bacterial infection is evident (TPD Reference, p824).",
            "Endocarditis prophylaxis in TOP: amoxicillin 50 mg/kg 1 hour before and 25 mg/kg 6 hours after (TOP Reference, p537).",
            "Resistance is delayed only by proper indication, dosage and duration (TOP Reference, p536)."
        ],
        "clinical_pearl": "First ask what can be drained, opened or extracted. The antibiotic question comes second, and in localized infection the answer is usually no.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Principles of antibiotic therapy in children, with the AAPD guidelines for dental conditions.
* **Short Notes (5 Marks each):** (a) Antibiotic prophylaxis: which cases need it? (self-assessment item 4, *TOP Reference, p536*); (b) Development of oral microflora; (c) Antibiotic resistance; (d) Complications of antibiotic therapy (item 5, *TOP p536*).
* **Brief Answers (2 Marks each):** (1) Define antibiotic prophylaxis; (2) First oral streptococcus; (3) Antibiotic for an avulsed tooth; (4) Amoxicillin dose for prophylaxis.

### Formal Verbatim Definitions
> **Antibiotic prophylaxis:** "It is the administration of antibiotics to the patients without the evidence of infection to prevent bacterial colonization to reduce subsequent post operative complications." *(TOP Reference, p536)*

> **What antibiotics do:** "Antibiotics do not cure the patient, but function to provide time for the normal host defenses, initially overwhelmed by microbes, to gain control and eliminate the infectious process" *(TOP Reference, p535)*"""
            },
            {
                "title": "2. Development of Oral Microflora",
                "content": """The choice of antibiotic begins with the likely microorganisms *(TOP Reference, p535)*.

| Age | Oral flora |
| :--- | :--- |
| **Birth** | Usually sterile |
| **6 to 8 hours after birth** | The number of microorganisms begins to increase |
| **12 months** | Most children have *Streptococcus*, *Staphylococcus*, *Veillonella*, *Actinomyces*, *Lactobacilli*, *Nocardia*, *Fusobacterium* |
| **Preschool** | Resembles the adult, except that *Bacteroides melanogenicus* and spirochetes are uncommon |

### Streptococci *(TOP Reference, p535)*
* ***S. salivarius*** is the **first** oral streptococcus.
* ***S. mutans* and *S. sanguis*** are not established until teeth erupt.
* *S. mutans* disappears when a full mouth extraction is done and reappears with dentures.

[NOTE] The page prints the other genera after the words "reappears with dentures along with following micro-organisms". The heading above them is the flora at 12 months, and they are listed there in this table."""
            },
            {
                "title": "3. Principles of Antibiotic Therapy",
                "content": """### Use Only When Indicated *(TOP Reference, p535)*
* Presence of **infection confirmed** by clinical signs and symptoms and/or laboratory tests.
* Antibiotic **prophylaxis** in a well defined situation.
* At optimal usage (printed "optional"): proper choice, dose and duration, with minimum attendant harm to the patient.

### Main Points *(TOP Reference, p535)*
1. Antibiotics **provide time** for the host defenses to eliminate the infection.
2. They are **not a substitute for surgical drainage**; drainage of pus increases their efficacy.
3. Doses for children are similar to those in adults, adjusted to body weight. **Neonates** need a lower dose.

### Antibiotic Resistance
* Sooner or later microorganisms may develop resistance to any antimicrobial agent (**Archer 1991**) *(TOP Reference, p536)*.
* Causes: improper use, dose or duration *(TOP p536)*.
* The only practical way to delay it: limit antibiotics to the proper indication, dosage and duration, and follow the manufacturer's and physician's instructions *(TOP p536)*.
* Widespread use, even in minimally required scenarios, has led to resistance, so the use of antibiotics has now been made **conservative** *(TPD Reference, p822)*."""
            },
            {
                "title": "4. AAPD Guidelines by Dental Condition",
                "content": """*(TPD Reference, p822 and p824; the 4th edition no longer prints this section)*

| Condition | Antibiotic? | Details |
| :--- | :--- | :--- |
| **Oral wounds** | Depends | Evaluate host risk and type of wound. Facial lacerations may require **topical** antibiotic agents |
| **Open fractures, joint injuries** | **Yes** | Give as soon as possible; limit to **five days beyond** substantial improvement or resolution of signs and symptoms |
| **Pulpitis, apical periodontitis, draining sinus tract, localized intraoral swelling** | **Usually no** | Give treatment: pulpotomy, pulpectomy or extraction. Not indicated if infection is contained within the pulp or the immediately surrounding tissue |
| **Acute facial swelling of dental origin** | **Yes** | Immediate dental attention; antibiotic cover for **seven days** to contain the spread |
| **Avulsed tooth, open apex, less than 60 minutes dry** | **Local** | Antibiotic applied to the **root surface** |
| **Dental trauma, systemic** | Adjunctive | **Tetracycline** is the drug of choice; because it can discolor developing permanent teeth, **penicillin V** is an alternative |
| **Pediatric periodontal diseases** | After testing | Culture and susceptibility testing of isolates from the involved sites |
| **Viral diseases** (acute primary herpetic gingivostomatitis) | **No** | Only if there is strong evidence of secondary bacterial infection |

**How bacteria reach the pulp** *(TPD p824)*: caries, exposed pulp or dentinal tubules, cracks into the dentin, defective restorations."""
            },
            {
                "title": "5. Antibiotic Prophylaxis",
                "content": """### Who Needs It *(TOP Reference, p536)*
* Rheumatic heart disease, to prevent infective endocarditis.
* Immunosuppressed patients: blood dyscrasias, cancer chemotherapy, graft recipients.

### Table 10.13: Prophylaxis for Infective Endocarditis in Children *(TOP Reference, p537; credited there to the American Heart Association)*
| Drug (oral) | 1 hour before the procedure | 6 hours after the first dose |
| :--- | :--- | :--- |
| **Amoxicillin** | 50 mg/kg | 25 mg/kg |
| **Erythromycin** (used if resistant to amoxicillin) | 20 mg/kg | 10 mg/kg |
| **Clindamycin** (used if resistant to erythromycin) | 10 mg/kg | 5 mg/kg |

[NOTE] In practice the change is made for **allergy** to penicillin, not resistance (extra).

[WARNING] Extra, not in either book's text: this is an old regimen. The American Heart Association guideline of **2007**, which the textbook lists in its bibliography (TPD4 p885), uses a **single** dose 30 to 60 minutes before the procedure (amoxicillin 50 mg/kg, not above 2 g), has no second dose and no erythromycin, and limits prophylaxis to the highest risk heart conditions. The 2021 update no longer recommends clindamycin. In an examination give the table and add this line.

### Table 10.14: Patients at Risk from Bacteremia Induced Infections *(TOP Reference, p537)*
**Prophylaxis indicated**

| Group | Conditions |
| :--- | :--- |
| **Very high risk** | Previous infective endocarditis; heart valve prosthesis; coarctation of aorta; indwelling catheter in the left side of the heart |
| **High risk** | Rheumatic heart disease; acquired valvular heart disease; congenital heart disease; ventricular septal defect; patent ductus arteriosus; tetralogy of Fallot; complex cyanotic heart disease; systemic pulmonary artery shunt; indwelling catheter in the right side of the heart; mitral valve prolapse **with** a murmur |
| **Intermediate risk** | Tricuspid valve disease; asymmetric septal hypertrophy |
| **Others at risk** | Orthopedic prosthetic devices; immunosuppression; hemodialysis |

**Prophylaxis usually not indicated**

| Group | Conditions |
| :--- | :--- |
| **Low risk** | Mitral valve prolapse **without** a murmur; coronary artery disease; atherosclerotic plaque; previous myocardial infarction (printed "infection") |
| **Coronary bypass** (printed as a heading) | Indwelling cardiac pacemakers; congenital pulmonary stenosis; six months or longer after surgery for ligated ductus arteriosus; autogenous vascular grafts; surgically closed atrial or septal defects |"""
            },
            {
                "title": "6. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Numbers:** facial swelling 7 days; open fracture 5 days beyond improvement; avulsion under 60 minutes *(TPD p824)*.
* **Catch question:** a child has a draining sinus on a primary molar. Antibiotic? Usually not; treat the tooth *(TPD p824)*.
* **Catch question:** murmur or no murmur in mitral valve prolapse? With a murmur is high risk; without is low risk *(TOP p537)*.
* **Catch question:** first streptococcus in the mouth? *S. salivarius*, not *S. mutans* *(TOP p535)*.
* **Catch question:** does herpetic gingivostomatitis need amoxicillin? No *(TPD p824)*."""
            },
            {
                "title": "7. Must-Draw Diagram: Does This Child Need an Antibiotic?",
                "content": """Draw a **flow chart** from "child with a dental problem" to three columns: **No** (pulpitis, localized swelling, sinus tract, viral), **Yes** (facial swelling 7 days, open fracture, risk of endocarditis) and **Local or after a test** (avulsed tooth, laceration, periodontal disease). View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Localized Dental Infection versus Acute Facial Swelling (TPD p824)",
                "headers": ["Feature", "Localized infection", "Acute facial swelling"],
                "rows": [
                    ["Extent", "Pulp or immediately surrounding tissue", "Spread to the face"],
                    ["Dental treatment", "Pulpotomy, pulpectomy or extraction", "Immediate"],
                    ["Antibiotic", "Usually not indicated", "Yes, seven days"]
                ]
            },
            {
                "title": "Therapy versus Prophylaxis (TOP p535-537)",
                "headers": ["Feature", "Therapy", "Prophylaxis"],
                "rows": [
                    ["Infection", "Present and confirmed", "No evidence of infection"],
                    ["Aim", "Time for the host defenses", "Prevent bacterial colonization"],
                    ["Amoxicillin", "20-40 mg/kg/day in 3 doses", "50 mg/kg before, 25 mg/kg after 6 hours"]
                ]
            }
        ],
        "must_draw": "Flow chart for the use of antibiotics in a child: conditions that do not need one, those that do, and those that need a local agent or a culture first.",
        "viva_questions": [
            "Define antibiotic prophylaxis. (Answer: Administration of antibiotics to patients without evidence of infection to prevent bacterial colonization and reduce subsequent postoperative complications [TOP p536].)",
            "Do antibiotics cure the patient? (Answer: No, they provide time for the normal host defenses to gain control [TOP p535].)",
            "What increases the efficacy of an antibiotic in an abscess? (Answer: Surgical drainage of the pus [TOP p535].)",
            "Is the mouth sterile at birth? (Answer: Usually yes; organisms increase after 6 to 8 hours [TOP p535].)",
            "First oral streptococcus? (Answer: S. salivarius [TOP p535].)",
            "When does S. mutans become established? (Answer: When teeth erupt [TOP p535].)",
            "How does preschool flora differ from the adult? (Answer: Bacteroides melanogenicus and spirochetes are uncommon [TOP p535].)",
            "Are antibiotics needed for pulpitis? (Answer: Usually not, if infection is contained in the pulp or the immediately surrounding tissue [TPD p824].)",
            "For how long are they given in acute facial swelling? (Answer: Seven days [TPD p824].)",
            "For how long in open fractures? (Answer: Up to five days beyond substantial improvement or resolution [TPD p824].)",
            "When is a local antibiotic used on an avulsed tooth? (Answer: Open apex and less than 60 minutes extraoral dry time [TPD p824].)",
            "Systemic drug of choice in dental trauma, and the alternative? (Answer: Tetracycline; penicillin V because of the risk of discoloration [TPD p824].)",
            "What is done before antibiotics in periodontal disease? (Answer: Culture and susceptibility testing [TPD p824].)",
            "Prophylactic dose of amoxicillin in TOP? (Answer: 50 mg/kg 1 hour before and 25 mg/kg 6 hours after the initial dose [TOP p537].)",
            "Name the very high risk group. (Answer: Previous endocarditis, prosthetic valve, coarctation of aorta, catheter in the left side of the heart [TOP p537].)",
            "How is resistance delayed? (Answer: Proper indication, dosage and duration [TOP p536].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 5
    # ------------------------------------------------------------------
    {
        "id": "hosp_ch69_common_antibiotics",
        "title": "Commonly Used Antibiotics in Children: Doses, Actions, Forms and Side Effects",
        "badge": "Short Note Model",
        "category": "Hospital Dentistry and Drugs",
        "reading_time": "9 min read",
        "key_points": [
            "Amoxicillin 20-40 mg/kg/day in divided doses every 8 hours, in both books (TPD4 Reference, p885; TOP Reference, p538).",
            "Erythromycin 30-50 mg/kg/day every 6 hours, in both books (TPD4 Reference, p885; TOP Reference, p539).",
            "Azithromycin 5-12 mg/kg once a day, maximum 500 mg/day (TPD Reference, p823; the 4th edition prints this line in the ciprofloxacin row by mistake, p885).",
            "Doxycycline and tetracycline are only for age 8 years or older (TPD4 Reference, p885).",
            "Ciprofloxacin is to be avoided below 18 years (TPD4 Reference, p885).",
            "Penicillins and cephalexin attack the cell wall; erythromycin the ribosome; metronidazole the DNA (TOP Reference, p538-539).",
            "Metronidazole gives a disulfiram like reaction with alcohol (TOP Reference, p539)."
        ],
        "clinical_pearl": "Work out the daily dose from the weight, divide it by the number of doses, choose the nearest syrup strength, and check the adult maximum (extra).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Which are the antibiotics commonly prescribed in pediatric dentistry? Give doses, actions and side effects (self-assessment item 1, *TOP Reference, p536*).
* **Short Notes (5 Marks each):** (a) Amoxicillin; (b) Metronidazole; (c) Cotrimoxazole; (d) Complications of antibiotic therapy (item 5, *TOP p536*).
* **Brief Answers (2 Marks each):** (1) Child dose of amoxicillin; (2) Age limit of tetracycline; (3) Mode of action of erythromycin; (4) Drug for anaerobes.

### Verbatim Lines: Modes of Action *(TOP Reference, p538-539)*
> **Penicillins:** "Interferes with cell wall replication of susceptible organisms, the cell wall rendered osmotically unstable, swells and bursts from osmotic pressure."

> **Cephalexin:** "Inhibits bacterial cell wall synthesis, rendering cell wall osmotically unstable"

The chapters give a mode of action, not a one-line definition, for each drug."""
            },
            {
                "title": "2. Doses in Children: Both Books",
                "content": """| Drug | Adult dose *(TPD4 Reference, p885)* | Child dose *(TPD4 Reference, p885)* | Child dose, oral *(TOP Reference, p538-539)* |
| :--- | :--- | :--- | :--- |
| **Amoxicillin** | 250-500 mg 3 times a day | Above 3 months, up to 40 kg: **20-40 mg/kg/day** every 8 hours. Above 40 kg: 250-500 mg every 8 hours | **20-40 mg/kg/day** in 3 doses |
| **Amoxicillin + clavulanic acid** | 250-500 mg + 125-250 mg, 3 times a day | Above 3 months, up to 40 kg: **25-45 mg/kg/day** every **12** hours. Above 40 kg: 500-875 mg every 12 hours | **20-40 mg/kg/day** in 3 doses, **8** hourly |
| **Amoxicillin + cloxacillin** | Not in the table | Not in the table | 50-100 mg/kg of the combination daily in 3 doses |
| **Ampicillin** | Not in the table | Not in the table | 50-100 mg/kg/day in 4 doses |
| **Ciprofloxacin** | 250-500 mg every 12 hours | 25 mg/kg/day in 2 doses; **to be avoided below 18 years** | Not in the table |
| **Azithromycin** | 500 mg once a day | 6 months to 16 years: **5-12 mg/kg once a day** (maximum 500 mg/day) or 30 mg/kg as a single dose (maximum 1500 mg) *(TPD Reference, p823)*. 16 years and above *(both editions)*: 250-600 mg once a day or 1-2 g as a single dose | Not in the table |
| **Cephalexin** | 250-1000 mg every 6 hours (maximum 4 g/day) | Above 1 year: **25-100 mg/kg/day** every 6-8 hours (maximum 4 g/day) | **50-100 mg/kg/day** in 4 doses |
| **Cefixime** | 200 mg twice a day for 7-10 days | 8 mg/kg/day in 2 doses | Not in the table |
| **Erythromycin** | 250-500 mg (stearate or estolate) or 400 mg ethylsuccinate every 6 hours | **30-50 mg/kg/day** every 6 hours | **30-50 mg/kg/day** in 4 doses |
| **Doxycycline** | 200 mg on day 1 (100 mg every 12 hours), then 100 mg daily | **8 years or older:** 4.4 mg/kg in 2 doses on day 1, then 2.2 mg/kg/day | Not in the table |
| **Tetracycline** | 250-500 mg every 6 hours | **8 years or older:** 25-50 mg/kg/day in 6 hourly doses | Not in the table |
| **Cotrimoxazole** | Not in the table | Not in the table | 8 mg/kg TMP with 40 mg/kg SMZ in 2 doses, 12 hourly |
| **Metronidazole** | 250-750 mg every 8 hours, not above 4 g in 24 hours | See below | **5 mg/kg** three times a day |

### Metronidazole in Detail *(TPD4 Reference, p885)*
* **Anaerobic skin and bone infections:** children "30/mg/day" in divided doses every 6 hours; adolescents and adults 7.5 mg/kg every 6 hours.
* **Periodontal disease, including necrotizing ulcerative gingivitis:** adolescents and adults 250 mg every 6-8 hours for 10 days.
* **Aggressive oral infections:** 250 mg 3 times a day **with amoxicillin** (250-375 mg 3 times a day) for 7-10 days.

[WARNING] **Row slip in the 4th edition (p885).** The line "Children 6 months up to 16 years: 5-12 mg/kg one time/day (maximum 500 mg/day) or 30 mg/kg as a single dose (maximum 1,500 mg)" is printed at the end of the **ciprofloxacin** row. In the 3rd edition *(TPD Reference, p823)* it is the first line of the **azithromycin** row, and that is where it belongs: ciprofloxacin is "to be avoided in children below 18 years" in the same box. Do not quote it as a ciprofloxacin dose.

[NOTE] "30/mg/day" is a misprint in both editions. It is probably 30 mg/kg/day (unsure); TOP gives 5 mg/kg three times a day, which is 15 mg/kg/day."""
            },
            {
                "title": "3. Table 10.15: Actions",
                "content": """*(TOP Reference, p538-539; read from the page images)*

| Drug | Action | Site |
| :--- | :--- | :--- |
| **Amoxicillin, amoxicillin + clavulanate, amoxicillin + cloxacillin, ampicillin** | Interferes with cell wall replication; the wall becomes osmotically unstable, swells and bursts | Cell wall |
| **Cephalexin** | Inhibits bacterial cell wall synthesis; wall osmotically unstable | Cell wall |
| **Cotrimoxazole** | Sulfamethoxazole: competitive antagonism of PABA. Trimethoprim: blocks synthesis of tetrahydrofolic acid. Together they block **two consecutive steps** in the synthesis of essential nucleic acids and proteins | Folic acid |
| **Erythromycin** | Binds to **50S** ribosomal subunits (printed "SDS") and suppresses protein synthesis | Ribosome |
| **Metronidazole** | In anaerobes it is converted to the active form by reduction of its **nitro group**; this binds to DNA and prevents nucleic acid formation | DNA |"""
            },
            {
                "title": "4. Table 10.15: Forms, Side Effects and Contraindications",
                "content": """*(TOP Reference, p538-539)*

| Drug | Available forms | Side effects and adverse reactions | Contraindications |
| :--- | :--- | :--- | :--- |
| **Amoxicillin** | Capsules 250, 500 mg; tablets 125, 250 mg; suspension 50 mg/ml and 125, 250 mg/5 ml | Increased thirst, nausea, vomiting, diarrhea, pruritus, urticaria, angioneurotic edema, bronchospasm, anaphylaxis | Hypersensitivity to penicillin; neonates |
| **Amoxicillin + clavulanate potassium** | Capsules 250, 500 mg; chewable tablets 125, 250 mg; suspension 125, 250 mg/5 ml | Discolored tongue, glossitis, increased thirst, nausea, vomiting, diarrhea, **hyperkalemia**, pruritus, urticaria, bronchospasm, anaphylaxis | Hypersensitivity to penicillins; neonates (printed "in neonates") |
| **Amoxicillin + cloxacillin** | Tablets 250, 500 mg; capsules 250, 500 mg; suspension 125 and 250 mg/15 ml | Increased thirst, nausea, vomiting, hyperkalemia, pruritus, urticaria, bronchospasm, anaphylaxis | Hypersensitivity to penicillin |
| **Ampicillin** | Capsules 250, 500 mg; suspension 100 mg/ml and 125, 250, 500 mg/5 ml | Discolored tongue, glossitis, rash, urticaria, glomerulonephritis, pruritus, angioneurotic edema, bronchospasm, anaphylaxis, nausea, vomiting, diarrhea | Hypersensitivity to penicillins |
| **Cephalexin** | Capsules 250, 500 mg; tablets 250, 500 mg; suspension 125 and "25" mg/5 ml and 100 mg/ml | Candidiasis, glossitis, nausea, vomiting, diarrhea, anorexia, pseudomembranous colitis, nephrotoxicity, urticaria, rash, anaphylaxis | Hypersensitivity to penicillin; pregnancy; infants below 1 month |
| **Cotrimoxazole** | Tablets 80 mg TMP/400 mg SMZ; double strength 160/800 mg; suspension 40 mg/200 mg per 5 ml | Candidiasis, **Stevens-Johnson syndrome**, anaphylaxis, SLE, nausea, vomiting, diarrhea, hepatitis, enterocolitis, leukopenia, agranulocytosis, renal failure | Hypersensitivity to either drug; megaloblastic anemia; infants below 2 months; pregnancy and lactation |
| **Erythromycin** | Tablets 250, 500 mg; capsules 250 mg; suspension 125, 250 mg/5 ml | Candidiasis, rash, urticaria, pruritus, hypersensitivity, nausea, vomiting, diarrhea, **hepatotoxicity**, abdominal pain, pseudomembranous colitis (word incomplete in print), tinnitus | Hypersensitivity; pre-existing hepatic disease |
| **Metronidazole** | Tablets 400, 800 mg | Dry mouth, furry tongue, bitter and **metallic taste**, leukopenia, bone marrow aplasia, rash, urticaria, nausea, vomiting, diarrhea, abdominal pain, nephrotoxicity | Hypersensitivity; renal disease; pregnancy; lactation; hepatic disease; alcoholic patients (disulfiram like reaction) |

[NOTE] The cephalexin suspension "25 mg/5 ml" is probably 250 mg/5 ml (unsure)."""
            },
            {
                "title": "5. Complications of Antibiotic Therapy",
                "content": """TOP asks this in its self-assessment *(item 5, p536)*. This answer groups the reactions already listed in Table 10.15 *(TOP p538-539)* and the rules of TPD.

1. **Allergy:** rash, urticaria, angioneurotic edema, bronchospasm, anaphylaxis; Stevens-Johnson syndrome with cotrimoxazole.
2. **Gut:** nausea, vomiting, diarrhea, pseudomembranous colitis.
3. **Superinfection:** candidiasis.
4. **Organ toxicity:** liver (erythromycin), kidney (cephalexin, metronidazole), blood (cotrimoxazole, metronidazole).
5. **Electrolytes:** hyperkalemia with amoxicillin and clavulanate potassium.
6. **Teeth:** staining by tetracycline *(TPD4 Reference, p884)*.
7. **Resistance** *(TOP p536; TPD p822)*."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Every 8 hours:** amoxicillin. **Every 6 hours:** erythromycin. **Once a day:** azithromycin *(TPD4 p885; child line TPD p823)*.
* **Catch question:** co-amoxiclav 8 hourly or 12 hourly? TPD4 gives 12 hours at 25-45 mg/kg/day, TOP gives 8 hours at 20-40 *(TPD4 p885; TOP p538)*.
* **Catch question:** why does metronidazole act only on anaerobes? They reduce its nitro group to the active form *(TOP p539)*.
* **Catch question:** which antibiotic is dangerous with alcohol? Metronidazole *(TOP p539)*.
* **Catch question:** cephalexin in a penicillin allergic child? TOP lists it as a contraindication *(TOP p539)*."""
            },
            {
                "title": "7. Must-Draw Diagram: Where Antibiotics Act on a Bacterium",
                "content": """Draw **one bacterial cell** with a wall, ribosomes, folic acid pathway and DNA. Point four arrows: **penicillins and cephalexin** to the wall, **erythromycin** to the 50S ribosome, **cotrimoxazole** to folic acid, **metronidazole** to the DNA. Write the child dose beside each. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Amoxicillin versus Erythromycin versus Metronidazole (TPD4 p885; TOP p538-539)",
                "headers": ["Feature", "Amoxicillin", "Erythromycin", "Metronidazole"],
                "rows": [
                    ["Acts on", "Cell wall", "50S ribosome", "DNA of anaerobes"],
                    ["Child dose", "20-40 mg/kg/day", "30-50 mg/kg/day", "5 mg/kg three times a day (TOP)"],
                    ["Interval", "8 hours", "6 hours", "8 hours"],
                    ["Avoid in", "Penicillin allergy", "Liver disease", "Liver or kidney disease, alcohol"]
                ]
            },
            {
                "title": "Where the Two Books Differ on Doses (TPD4 p885; TOP p538-539)",
                "headers": ["Drug", "TPD4 Reference", "TOP Reference"],
                "rows": [
                    ["Amoxicillin + clavulanate", "25-45 mg/kg/day, 12 hourly", "20-40 mg/kg/day, 8 hourly"],
                    ["Cephalexin", "25-100 mg/kg/day, 6-8 hourly", "50-100 mg/kg/day, 6 hourly"],
                    ["Metronidazole", "\"30/mg/day\" (misprint), 6 hourly", "5 mg/kg three times a day"]
                ]
            }
        ],
        "must_draw": "One bacterial cell with arrows for the site of action of penicillins and cephalexin, erythromycin, cotrimoxazole and metronidazole, with the child dose of each.",
        "viva_questions": [
            "Child dose of amoxicillin? (Answer: 20-40 mg/kg/day in divided doses every 8 hours [TPD4 p885; TOP p538].)",
            "Child dose of co-amoxiclav? (Answer: 25-45 mg/kg/day every 12 hours [TPD4 p885]; 20-40 mg/kg/day every 8 hours [TOP p538].)",
            "Child dose of azithromycin? (Answer: 5-12 mg/kg once a day, maximum 500 mg/day [TPD p823]; the 4th edition prints this line in the ciprofloxacin row [TPD4 p885].)",
            "Child dose of erythromycin? (Answer: 30-50 mg/kg/day every 6 hours [TPD4 p885; TOP p539].)",
            "Child dose of cefixime? (Answer: 8 mg/kg/day in 2 divided doses [TPD4 p885].)",
            "From what age may doxycycline be given? (Answer: 8 years or older [TPD4 p885].)",
            "Below what age is ciprofloxacin avoided? (Answer: 18 years [TPD4 p885].)",
            "Dose of metronidazole with amoxicillin in aggressive oral infections? (Answer: 250 mg three times a day for 7-10 days [TPD4 p885].)",
            "How do penicillins act? (Answer: They interfere with cell wall replication, so the cell swells and bursts [TOP p538].)",
            "How does erythromycin act? (Answer: It binds to the 50S ribosomal subunit and suppresses protein synthesis [TOP p539].)",
            "How does cotrimoxazole act? (Answer: It blocks two consecutive steps of folic acid dependent synthesis: PABA antagonism and tetrahydrofolic acid [TOP p539].)",
            "How is metronidazole activated? (Answer: By reduction of its nitro group in anaerobes [TOP p539].)",
            "Which antibiotic causes a metallic taste? (Answer: Metronidazole [TOP p539].)",
            "Which antibiotic is avoided in liver disease? (Answer: Erythromycin [TOP p539].)",
            "Which syndrome can follow cotrimoxazole? (Answer: Stevens-Johnson syndrome [TOP p539].)",
            "Strengths of amoxicillin suspension? (Answer: 125 and 250 mg per 5 ml [TOP p538].)"
        ]
    }
]
