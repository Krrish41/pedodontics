# -*- coding: utf-8 -*-
"""
Pedodontics Pro - Section 8: Cariology
Chapter 42: Rampant Caries
Sources: TPD4 Reference Ch 42 (PDF p557-562), merged with TOP Reference 5.4
Nursing Caries and Rampant Caries (Table 5.11, PDF p214).

Essay topics:

1. Rampant Caries: Definition, Clinical Features and Nursing Caries Compared
2. Treatment and Prevention of Rampant Caries
"""

CHAPTERS = [
    # ------------------------------------------------------------------
    # TOPIC 1: DEFINITION AND CLINICAL FEATURES
    # ------------------------------------------------------------------
    {
        "id": "caries_ch42_definition_clinical_features",
        "title": "Rampant Caries: Definition and Clinical Features",
        "badge": "Long Essay Model",
        "category": "Dental Caries",
        "reading_time": "9 min read",
        "key_points": [
            "Rampant caries: more than 5 new lesions in a year at any age (TPD4 Reference, p557).",
            "Massler 1945: suddenly appearing, widespread, rapidly spreading, burrowing, early pulp involvement, immune teeth affected (TPD4 p557).",
            "Nursing caries is a type of rampant caries (TPD4 p557; TOP Reference, p214).",
            "First lesion: labial surface of maxillary incisors near the gingival margin (TPD4 p557).",
            "Adolescents: buccal and lingual of premolars and molars, proximal and labial of mandibular incisors (TPD4 p558).",
            "Radiation caries follows reduced saliva after head and neck radiotherapy or tumor surgery (TPD4 p558).",
            "Mandibular incisors: spared in nursing caries, affected in rampant caries (TOP p214)."
        ],
        "clinical_pearl": "Look at the lower incisors: sound ones point to nursing caries, decayed ones to generalized rampant caries (TOP p214).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Define rampant caries. Give its clinical features and treatment options. (*TPD4 questionnaire, p562*)
* **Short Notes (5 Marks each):** (a) Nursing versus rampant caries (*TOP self-assessment, p215*); (b) Clinical appearance of rampant caries; (c) Radiation caries.
* **Brief Answers (2 Marks each):** (1) Define rampant caries (*TPD4 p562; TOP p215*); (2) Massler's definition; (3) Winter's definition; (4) Rampant caries in adolescents.

### Definitions (quote word for word)
> **Rampant caries, Massler (1945):** "Suddenly appearing widespread, rapidly spreading, burrowing type of caries, resulting in early involvement of pulp and affecting those teeth, which are usually regarded as immune to decay." *(TPD4 Reference, p557)*

> **Rampant caries, Winter et al. (1966):** "Caries of acute onset involving many or all the teeth in areas that are usually not susceptible." *(TPD4 Reference, p557)* They associated it with rapid destruction of crowns and frequent involvement of the pulp. (TPD4 prints the year as 1996; the 3rd edition and the terminology list give 1966.)

> **Rampant caries by number:** "Rampant caries is the appearance of more than five new lesions in an individual of any age group in a year." *(TPD4 Reference, p557)*

> **Rampant caries (TOP):** "Acute, widespread caries with early pulpal involvement of teeth which are usually immune to decay." *(TOP Reference, p214)*"""
            },
            {
                "title": "2. Nursing Caries as a Type of Rampant Caries",
                "content": """* Nursing caries occurs in children and may be attributed to the **bottle feeding habit**; it is a **type of rampant caries** *(TPD4 Reference, p557)*.
* Maxillary anterior teeth are affected first, then posteriors; mandibular anteriors are usually spared. Cause: frequent, prolonged contact with a bottle of sweet beverage or milk *(p557)*.

### Terminologies for Nursing Caries *(TPD4 p557)*
Nursing caries, Winter (1966); nursing bottle mouth, Kroll (1967); nursing bottle syndrome, Shelton (1977); night bottle syndrome, Dilley (1980); nursing bottle caries, Tsamtsouris (1986; printed 'Tsintaosaurus'); baby bottle tooth decay, Min Kelly (1987); milk bottle syndrome, Ripa (1988). The full table with definitions is in the Chapter 41 topic on ECC definitions."""
            },
            {
                "title": "3. Clinical Appearance in the Primary Dentition",
                "content": """| Step *(TPD4 Reference, p557-558)* | Appearance |
| :--- | :--- |
| **1. Initial** | Whitish decalcification or pitting on the **labial surface of maxillary incisors**, close to the gingival margin, shortly after eruption |
| **2. Pigmented** | Light yellow; extends **laterally** to proximal surfaces and **downward** to the incisal edge |
| **Less common start** | Palatal surface, or the incisal edge in extreme cases |
| **3. Advanced** | Extends around the **circumference**; **pathologic fracture** on minimal trauma |
| **4. Other teeth** | First primary molars, then second primary molars, eventually canines |

* The pattern follows **eruption order, except the mandibular incisors**: they are near the **submandibular** secretions (TOP p212 says sublingual) and cleansed by the **tongue** during suckling *(p557)*.

### Causes *(TPD4 p558)*
* Infant falls asleep with a bottle of milk or sugar-containing fluid: **vitamin C syrup, sweetened fruit juice, carbonated drinks**.
* Prolonged **breastfeeding**; **pacifiers** dipped in honey, sugar or syrup.
* **Low salivary flow in sleep** and pooling of sweet fluid make a highly cariogenic environment."""
            },
            {
                "title": "4. Adolescents and Radiation Caries",
                "content": """### Teenagers *(TPD4 Reference, p558)*
* **Cause:** frequent cariogenic snacks and sweet drinks between meals.
* **Pattern:** **buccal and lingual** caries of premolars and molars; **proximal and labial** caries of **mandibular incisors**.

### Radiation Caries *(p558)*
Rampant caries in children and adolescents with **greatly reduced salivary flow** from **radiotherapy** for head and neck cancer, or **surgical removal of neoplasm** in the oral cavity."""
            },
            {
                "title": "5. Nursing versus Rampant Caries",
                "content": """### Table 5.11 *(TOP Reference, p214; read from page image)*
| Feature | Nursing caries | Rampant caries |
| :--- | :--- | :--- |
| **Nature** | Specific form of rampant caries | Acute, widespread caries with early pulpal involvement of teeth usually immune |
| **Age** | Infants and toddlers | All ages, including adolescence |
| **Dentition** | Primary | Primary and permanent |
| **Features** | Specific pattern: maxillary incisors, then molars. **Mandibular incisors not involved** | Immune surfaces involved, thus **mandibular incisors affected**; rapid new lesions, not just years of neglect |
| **Etiology** | Improper feeding: bottle before sleep, sweetened pacifiers, prolonged at will breastfeeding | More multifactorial: frequent snacks, sticky refined carbohydrate, decreased salivary flow, genetic background |
| **Treatment** | Early: topical fluoride and education; maintain teeth till transition | Multiple pulp exposures need pulp therapy; long-term treatment if permanent teeth are involved |
| **Prevention** | Educate prospective and new mothers | Mass dental health education at all ages |"""
            },
            {
                "title": "6. High-Yield Viva Pearls & Rapid Review",
                "content": """* Number to say: **more than 5 new lesions a year** *(TPD4 p557)*.
* Massler's words: **sudden, widespread, rapid, burrowing, early pulp, immune teeth** *(TPD4 p557)*.
* **Catch question:** is all nursing caries rampant caries? Yes, a type of it; the reverse is not true *(TPD4 p557)*.
* **Catch question:** which lower teeth decay in teenage rampant caries? Mandibular incisors, proximal and labial *(TPD4 p558)*."""
            },
            {
                "title": "7. Must-Draw Diagram: Two Patterns",
                "content": """Draw **two charts of upper and lower teeth**: nursing caries with sound lower incisors, and rampant caries with all teeth affected. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Nursing Caries versus Rampant Caries",
                "headers": ["Feature", "Nursing caries", "Rampant caries"],
                "rows": [
                    ["Age", "Infants and toddlers", "All ages"],
                    ["Dentition", "Primary", "Primary and permanent"],
                    ["Mandibular incisors", "Spared", "Affected"],
                    ["Main cause", "Improper feeding", "Multifactorial"],
                    ["Prevention", "Educate mothers", "Mass education"]
                ]
            },
            {
                "title": "Rampant Caries in Infants versus Adolescents",
                "headers": ["Feature", "Infants", "Adolescents"],
                "rows": [
                    ["Cause", "Bottle, pacifier, prolonged breastfeeding", "Snacks and sweet drinks between meals"],
                    ["First or typical site", "Labial of maxillary incisors", "Buccal and lingual of posteriors; mandibular incisors"],
                    ["Lower incisors", "Spared", "Proximal and labial caries"]
                ]
            }
        ],
        "must_draw": "Two tooth charts comparing nursing caries (sound mandibular incisors) with rampant caries (all teeth affected).",
        "viva_questions": [
            "Define rampant caries by Massler. (Answer: Suddenly appearing, widespread, rapidly spreading, burrowing caries with early pulp involvement, affecting teeth usually immune [TPD4 p557].)",
            "How many new lesions a year make rampant caries? (Answer: More than 5 [TPD4 p557].)",
            "Winter's definition? (Answer: Caries of acute onset involving many or all teeth in areas usually not susceptible [TPD4 p557].)",
            "Relation of nursing and rampant caries? (Answer: Nursing caries is a type of rampant caries [TPD4 p557].)",
            "Where does the first lesion appear? (Answer: Labial surface of maxillary incisors near the gingival margin [TPD4 p557].)",
            "What color follows the white stage? (Answer: Light yellow [TPD4 p558].)",
            "Order of spread after the incisors? (Answer: First primary molars, second primary molars, canines [TPD4 p558].)",
            "Which glands protect the lower incisors in TPD4? (Answer: Submandibular [TPD4 p557].)",
            "Typical rampant caries in teenagers? (Answer: Buccal and lingual of premolars and molars, proximal and labial of mandibular incisors [TPD4 p558].)",
            "What is radiation caries? (Answer: Rampant caries from greatly reduced saliva after radiotherapy or tumor surgery [TPD4 p558].)",
            "Dentition involved in rampant caries? (Answer: Primary and permanent [TOP p214].)",
            "Key tooth that separates the two? (Answer: Mandibular incisor [TOP p214].)",
            "Etiology of rampant caries in TOP? (Answer: Multifactorial: snacks, sticky refined carbohydrate, low saliva, genetic background [TOP p214].)"
        ]
    },
    # ------------------------------------------------------------------
    # TOPIC 2: TREATMENT AND PREVENTION
    # ------------------------------------------------------------------
    {
        "id": "caries_ch42_treatment_prevention",
        "title": "Rampant Caries: Treatment and Prevention",
        "badge": "Long Essay Model",
        "category": "Dental Caries",
        "reading_time": "10 min read",
        "key_points": [
            "Treatment depends on motivation, extent of decay, age and cooperation (TPD4 Reference, p558).",
            "Control first: provisional restorations, diet, hygiene, fluoride; then comprehensive restoration (TPD4 p558).",
            "Diet record: 3 consecutive days (TPD4 p559).",
            "Stop the night bottle by dilution over 2 or 3 weeks, then a feeding cup (TPD4 p559).",
            "Brushing: circular scrub under 8 years, Bass technique after 11 to 12 years (TPD4 p559).",
            "APF 1.23 percent four times a year at all ages (TPD4 p559).",
            "First dental visit before 12 months of age (TPD4 p561).",
            "Rampant Caries Control Program (RCCP), University of Iowa, January 2003: emergency, operative, and chemotherapeutic with preventive care (TPD4 p561)."
        ],
        "clinical_pearl": "Do not start crowns in an active mouth: stabilize with provisional restorations, diet change and fluoride first, unless pain, abscess, sinus or swelling demands immediate care (TPD4 p558).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Discuss the treatment and prevention of rampant caries. (*TPD4 questionnaire, p562*)
* **Short Notes (5 Marks each):** (a) Fluoride regimen for children with rampant caries (*TPD4 p562*); (b) Dietary management; (c) Age specific prevention; (d) Rampant Caries Control Program.
* **Brief Answers (2 Marks each):** (1) Weaning from the bottle; (2) Tooth brushing by age; (3) Strip crowns; (4) Provisional restorations; (5) Chewing a fluoride tablet."""
            },
            {
                "title": "2. Initial Phase",
                "content": """**Decides the plan:** motivation of patient and parents, extent of decay, age and cooperation; assess in the first few visits *(TPD4 Reference, p558)*.

| Step *(TPD4 p558-559)* | Detail |
| :--- | :--- |
| **Emergency** | Immediate treatment for gross caries with **pain, abscess, sinus or facial swelling** |
| **Stabilize** | Provisional restorations in symptom-free teeth with dentinal caries: less risk of pulpal exposure, better function |
| **Diet** | Record amount and quantity at and between meals for **3 consecutive days**; include vitamin supplements and oral medicines. Sugar only at **meal times** |
| **Bottle** | Gradually **dilute with water** and cut added sugar over **2 or 3 weeks**, then replace with a **feeding cup** |
| **Oral hygiene** | See below |
| **Fluoride** | Home and professional |

### Tooth Brushing *(TPD4 p559)*
* Young adults brush for **less than 40 seconds**, only **30 percent** of it on caries-susceptible surfaces.
* **Under 8 years:** circular scrub technique, parental supervision. **After 11 to 12 years:** Bass technique."""
            },
            {
                "title": "3. Fluoride Regimen",
                "content": """Choice depends on fluoride in drinking water and stage of the dentition *(TPD4 Reference, p559)*.

### Table 42.1: Water Fluoride 0.3 to 0.7 ppm *(TPD4 p559; read from page image)*
| Type | 0-2 years | 2-3 years | 3-13 years | > 13 years |
| :--- | :--- | :--- | :--- | :--- |
| **Dietary supplement** | Not indicated | **0.25 mg F daily** | **0.5 mg F daily** | Not indicated |
| **Operator-applied** | APF solution or gel **1.23% F, four times a year** | Same | Same | Same |
| **Self-applied** | Not indicated | Not indicated | Gel-tray daily for about **4 weeks**, then daily rinse (**0.05% NaF**) | Same as 3-13 |
| **Dentifrice** | Fluoride dentifrice | Same | Same | Same |

* **Tablets:** chew or suck, preferably at **bedtime**: a **topical** effect on erupted teeth, then a **systemic** effect on developing enamel after swallowing *(p559)*. Primary dentition benefits from tablets and a small amount of fluoride toothpaste *(p559)*."""
            },
            {
                "title": "4. Comprehensive Restorative Phase",
                "content": """Begins once rampant caries is **under control** *(TPD4 Reference, p559)*.

| Situation *(TPD4 p559)* | Treatment |
| :--- | :--- |
| **White spot, surface intact** | Better hygiene, diet change, **weekly** topical fluoride; restorations may be avoided |
| **Anterior cavities** | Acid-etched **composite resin** |
| **Anterior gross destruction** | **Pedo-form strip crowns**: more esthetic, functional and durable |
| **Alternative** | **Glass-ionomer cement**: adheres to enamel and dentin, releases fluoride; less esthetic |
| **Posterior teeth** | Composite, **glass-ionomer-silver cermet**, **stainless steel crowns** |
| **Pulp involvement** | Pulpotomy, pulpectomy or extraction |
| **After extraction** | Prosthesis for maintenance (of space), function and esthetics |"""
            },
            {
                "title": "5. Age Specific Prevention",
                "content": """*(TPD4 Reference, p561; read from page image)*

| Age | Advice | Therapy | Control |
| :--- | :--- | :--- | :--- |
| **0-5 years** | Counsel parents on good nursing techniques | Toothpaste; fluoride tablets if water is not fluoridated; professional topical fluoride every 6 months | Hygiene instructions to **parents**; brushing **with** supervision; 6-month recall |
| **5-12 years** | Counsel parents and patients | Toothpaste; tablets **up to 8 years**; **mouth rinse**; topical fluoride every 6 months | Instructions to **patient**; brushing **without** supervision; **sealants**; 6-month recall |
| **12 years onward** | Counsel parents and patients | Toothpaste; mouth rinse; topical fluoride every 6 months | Instructions; brushing; **floss**; sealants |

### Team Approach *(TPD4 p561)*
**Pediatrician, pediatric dentist, parents and child.** The pediatrician, often the first to see the baby, teaches nursing, diet and hygiene and sends the child for screening **before 12 months**. Reinforce education where prevalence is high.

[NOTE: professional fluoride is every 6 months in this table but four times a year in Table 42.1, which is for children who already have rampant caries.]

### Rampant Caries Control Program (RCCP) *(TPD4 p561; read from page image)*
Established in **January 2003** at the **University of Iowa College of Dentistry** for patients with high caries activity, to help them **control the disease throughout life** (Guzman-Armstrong and Warren 2007).

| Component of disease control | Content |
| :--- | :--- |
| **1. Acute or emergency treatment** | Such as root canal therapy, only if necessary for emergency needs; extraction of any tooth that cannot be restored |
| **2. Operative treatment** | Based on **caries management by individual risk assessment**: risk assessment, caries removal with **transitional restorations**, and **sealants** |
| **3. Chemotherapeutic agents and preventive treatment** | Individualized prevention at the dental visit and through home care |

[NOTE: the book says the program 'has three phases', but the three items it lists are the three components of Phase I, disease control. Phases II and III are not described.]"""
            },
            {
                "title": "6. High-Yield Viva Pearls & Rapid Review",
                "content": """* **3-day** diet record, **2-3 week** weaning, **4-week** gel tray *(TPD4 p559)*.
* APF **1.23 percent, four times a year** *(TPD4 p559)*.
* **Catch question:** supplement for a 1-year-old at 0.5 ppm? Not indicated *(TPD4 p559)*.
* **Catch question:** brushing technique at 6 years? Circular scrub, not Bass *(TPD4 p559)*."""
            },
            {
                "title": "7. Must-Draw Diagram: Treatment Ladder",
                "content": """Draw a **flowchart**: assess, emergency or stabilize, control phase (diet, hygiene, fluoride), then restorative choices, then recall. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Strip Crown versus Glass-Ionomer in Anterior Teeth",
                "headers": ["Feature", "Strip crown (composite)", "Glass-ionomer"],
                "rows": [
                    ["Use", "Gross coronal destruction", "Alternative restoration"],
                    ["Esthetics", "Better", "Less pleasing"],
                    ["Special benefit", "Functional and durable", "Adheres and releases fluoride"]
                ]
            },
            {
                "title": "Prevention at 0-5 versus 5-12 Years",
                "headers": ["Feature", "0-5 years", "5-12 years"],
                "rows": [
                    ["Counsel", "Parents", "Parents and patients"],
                    ["Brushing", "With parental supervision", "Without parental supervision"],
                    ["Mouth rinse", "No", "Yes"],
                    ["Sealants", "Not listed", "Yes"]
                ]
            }
        ],
        "must_draw": "Flowchart of rampant caries care: assessment, emergency or stabilization, control phase, restorative phase by severity, recall.",
        "viva_questions": [
            "What decides the treatment of rampant caries? (Answer: Motivation, extent of decay, age and cooperation [TPD4 p558].)",
            "Why place provisional restorations? (Answer: To reduce risk of pulpal exposure and improve function [TPD4 p558].)",
            "How long is the diet record? (Answer: 3 consecutive days [TPD4 p559].)",
            "How is the bottle stopped? (Answer: Dilute with water and reduce sugar over 2 or 3 weeks, then use a feeding cup [TPD4 p559].)",
            "Brushing technique below 8 years? (Answer: Circular scrub with parental supervision [TPD4 p559].)",
            "When is the Bass technique taught? (Answer: After 11 to 12 years [TPD4 p559].)",
            "Strength and frequency of APF? (Answer: 1.23 percent F, four times a year [TPD4 p559].)",
            "Supplement at 2-3 years with 0.3-0.7 ppm water? (Answer: 0.25 mg F daily [TPD4 p559].)",
            "Self-applied fluoride at 3-13 years? (Answer: Gel-tray daily for about 4 weeks, then 0.05 percent NaF rinse [TPD4 p559].)",
            "Why chew the fluoride tablet at bedtime? (Answer: Topical effect on erupted teeth, then systemic effect on developing enamel [TPD4 p559].)",
            "Crown for grossly decayed anteriors? (Answer: Pedo-form strip crown [TPD4 p559].)",
            "Up to what age are tablets given? (Answer: 8 years, where water is not fluoridated [TPD4 p561].)",
            "By what age should the first dental visit be? (Answer: Before 12 months [TPD4 p561].)",
            "Where and when was the RCCP set up? (Answer: University of Iowa College of Dentistry, January 2003 [TPD4 p561].)",
            "Three components of RCCP disease control? (Answer: Acute or emergency treatment, operative treatment, chemotherapeutic agents with preventive treatment [TPD4 p561].)",
            "Who is in the team? (Answer: Pediatrician, pediatric dentist, parents and child [TPD4 p561].)"
        ]
    },
]
