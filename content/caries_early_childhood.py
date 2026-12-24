# -*- coding: utf-8 -*-
"""
Pedodontics Pro - Section 8: Cariology
Chapter 41: Early Childhood Caries
Sources: TPD4 Reference Ch 41 (PDF p546-556), merged with TOP Reference 5.4
Nursing Caries and Rampant Caries (PDF p208-216), the TOP appendix tables
(PDF p738-739) and the AAPD Policy on Early Childhood Caries (revision 2025).

Essay topics:

1. Definitions, Terminology, Classification and Clinical Stages
2. Primary Etiological Risk Factors
3. Secondary Etiological Risk Factors
4. Prevention and Barriers
5. Management of Nursing Caries / ECC
"""

CHAPTERS = [
    # ------------------------------------------------------------------
    # TOPIC 1: DEFINITIONS, CLASSIFICATION, STAGES
    # ------------------------------------------------------------------
    {
        "id": "caries_ch41_definition_classification_stages",
        "title": "Early Childhood Caries: Definitions, Classification and Stages",
        "badge": "Long Essay Model",
        "category": "Dental Caries",
        "reading_time": "13 min read",
        "key_points": [
            "ECC (AAPD): 1 or more decayed, missing (due to caries) or filled surfaces in any primary tooth in a child 71 months or younger (TPD4 Reference, p546).",
            "S-ECC: any smooth-surface caries under 3 years; or dmfs of 4 or more (age 3), 5 (age 4), 6 (age 5) (TPD4 p546).",
            "Fass 1962 gave the first comprehensive description, 'nursing bottle mouth' (TPD4 p546).",
            "Three types: I mild to moderate, II moderate to severe, III severe (TPD4 p547; TOP Reference, p210).",
            "Four stages: initial 10-18, damaged 18-24, deep 24-36, traumatic 36-48 months (TPD4 p547-548).",
            "Sequence: maxillary centrals, laterals, first molars, canines and second molars, then mandibular molars (TOP p212).",
            "Mandibular incisors are spared by the tongue and saliva (TOP p212)."
        ],
        "clinical_pearl": "Lift the lip: the first sign is a dull white band along the gum line of the maxillary incisors, which parents do not notice (TOP p212).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Define and classify early childhood caries and describe its developmental stages. (*TPD4 questionnaire, p556*)
* **Short Notes (5 Marks each):** (a) Stages of nursing caries (*TOP p215*); (b) Terminologies of nursing caries (*TOP p215*); (c) Severe early childhood caries; (d) Clinical features of nursing caries.
* **Brief Answers (2 Marks each):** (1) AAPD definition of ECC; (2) Why are mandibular incisors spared? (3) MDSMD; (4) Type II ECC; (5) Nursing bottle mouth; (6) AAPD definition as modified in 2014.

### Definitions (quote word for word)
> **ECC, Davies (1998):** "Complex disease involving maxillary primary incisors within a month after eruption and spreading rapidly to other primary teeth is called childhood caries." *(TPD4 Reference, p546)*

> **ECC, Abid Ismail (1998):** "ECC is defined as occurrence of any sign of dental caries on the tooth surface during first 3 years of life." *(TPD4 Reference, p546)*

> **ECC, AAPD:** "The disease of ECC is the presence of one or more decayed (noncavitated or cavitated lesions), missing (due to caries), or filled tooth surfaces in any primary tooth in a child 71 months of age or younger. In children younger than 3 years of age, any sign of smooth-surface caries is indicative of severe early childhood caries (S-ECC). From ages 3-5, one or more cavitated, missing (due to caries), or filled smooth surfaces in primary maxillary anterior teeth or a decayed, missing, or filled score of >= 4 (age 3), >= 5 (age 4), or >= 6 (age 5) surfaces constitutes S-ECC." *(TPD4 Reference, p546)*

> **ECC, AAPD as modified in 2014:** "ECC is defined as the presence of one or more decayed (noncavitated or cavitated lesions), missing (due to caries), or filled tooth surfaces in any primary tooth in a child under the age of six." *(TPD4 Reference, p547)* Its definition of S-ECC is unchanged.

> **Nursing caries (TOP):** "Nursing caries is an unique pattern of dental caries in very young children due to prolonged and improper feeding habits." *(TOP Reference, p208)*

The 2025 AAPD policy keeps the same definition, worded as a child 'less than 72 months of age' *(AAPD Policy, p1)*."""
            },
            {
                "title": "2. History and Terminology",
                "content": """* Recognized as a clinical syndrome for decades; described as early as the middle of the last century *(TPD4 p546)*.
* **Beltrami, 1930s:** les dents noire de tout-petits, 'black teeth of the very young' *(TPD4 Reference, p546)*.
* **Dr Elias Fass, 1962:** first comprehensive description, **nursing bottle mouth** *(TPD4 p546)*.
* **1978:** joint statement 'Nursing Bottle Caries' by the pedodontic and pediatric academies *(AAPD Policy, p1)*.
* **1994, Centers for Disease Control and Prevention conference:** recommended the less specific term **ECC**, since the link between bottle habits and caries was **not absolute** *(TPD4 p546)*.

### Table 5.8: Terminologies and Definitions *(TOP Reference, p209; read from page image)*
| Term | Author and year | Definition as given |
| :--- | :--- | :--- |
| **Nursing caries** | Winter et al, 1966 | An unique pattern of dental decay in young children due to prolonged nursing habit |
| **Nursing bottle mouth** | Kroll et al, 1967 | A syndrome characterized by a severe caries pattern beginning with the maxillary anterior teeth in a healthy bottle fed infant or toddler |
| **Nursing bottle syndrome; bottle-propping, labial, comforter caries** | Shelton et al, 1977 | A devastating condition that may render young children dentally crippled |
| **Night bottle syndrome; baby bottle caries; nursing mouth** | Dilley et al, 1980 | A unique pattern of dental caries in young children |
| **Baby bottle mouth; nursing mouth decay** | Croll, 1984 | A very destructive carious process which can affect infants and toddlers |
| **Nursing bottle caries** | Tsamtsouris, 1986 | Caries caused by a prolonged use of a bottle filled with any liquid other than the water |
| **Baby bottle tooth decay** | Mim Kelly et al, 1987 | A caries caused by bottle feeding only not by breast feeding |
| **Milk bottle syndrome; infancy, soother, circular caries** | Ripa, 1988 | A specific form of rampant decay of the primary teeth of infants |
| **Tooth cleaning neglect** | Moss, 1996 | Baby bottle decay is renamed to shift the emphasis away from the bottle to the need for cleaning |
| **RIECDD** (rampant infant and early childhood dental decay) | Horowitz, 1998 | It does define the age group affected by the disease and the usual rapidity of its development |
| **Early childhood caries** | Davies, 1998 | A complex disease involving maxillary primary incisors within a month after eruption and spread rapidly to involve other primary teeth |

**Newest term:** **MDSMD**, maternally derived Streptococcus mutans disease *(TPD4 p546, p555)*.

[NOTE: 'nursing bottle mouth' is credited to Fass 1962 on TPD4 p546 and to Kroll 1967 on TPD4 p557 and TOP p209. TPD4 p555 calls Winter's 'nursing caries' (1966) the first terminology.]"""
            },
            {
                "title": "3. Classification of ECC",
                "content": """Classification by **Wyne** (the 3rd edition printed Wayne H) *(TPD4 Reference, p547; TOP Reference, Table 5.9, p210; read from page images)*.

| Type | Teeth | Age | Cause |
| :--- | :--- | :--- | :--- |
| **Type I, mild to moderate** | **Isolated** lesions of molars and incisors; number increases as the cariogenic challenge persists | **2-5 years** | Cariogenic semi-solid (TOP: or solid) food and lack of oral hygiene |
| **Type II, moderate to severe** | **Labiolingual** lesions of maxillary incisors, with or without molar caries depending on age (TOP). **Mandibular incisors unaffected** | Soon after eruption of teeth | Feeding bottle or at will breastfeeding or both, with or without poor oral hygiene. Unless controlled, proceeds to an advanced stage (TOP) |
| **Type III, severe** | Almost **all teeth including lower incisors**; involves immune surfaces (TOP) | **3-5 years** (TOP) | Cariogenic food and poor oral hygiene (TPD4); a combination of factors (TOP). **Rampant** |"""
            },
            {
                "title": "4. Developmental Stages",
                "content": """### TPD4 Table *(TPD4 Reference, p547-548; read from page image)*
| Stage | Age | Features |
| :--- | :--- | :--- |
| **I. Initial reversible** | **10-18 months** | Chalky white demineralization cervically, occasionally interproximally. **No pain** |
| **II. Damaged carious** | **18-24 months** | Maxillary anterior lesions, may spread to dentin, **yellowish brown**. Pain with **cold food** |
| **III. Deep lesion** | **24-36 months** | Can be reached in **10-14 months** depending on eruption, sweetener and frequency. **Molars** affected; frequent pain; **pulpal involvement of maxillary incisors** |
| **IV. Traumatic** | **36-48 months** | Teeth so weak that **small forces fracture** them; parents may report trauma. Molars have pulpal problems; **maxillary incisors nonvital** |

### TOP Appendix *(TOP Reference, p738; read from page image)*
| Stage | Average age | Maxillary anterior teeth | First primary molars |
| :--- | :--- | :--- | :--- |
| **1. Initial** | 10-20 months | Opaque-white demineralization, cervical or interproximal | - |
| **2. Damaged** | 16-24 months | Yellow-brown discoloration, superficial defects | 54, 64: first stage |
| **3. Deep lesions** | 20-36 months | Marked enamel defects; pulpal irritation | 54, 64: second stage; 74, 84: first stage |
| **4. Traumatic** | 30-48 months | Loss of large enamel or dentin parts; crown fractures | 54, 64: third stage; 74, 84: second stage |

The two tables agree on the stages; TOP's age ranges overlap and start earlier from stage 2."""
            },
            {
                "title": "5. Clinical Features and Progression",
                "content": """The decay pattern is **characteristic and pathognomonic** *(TOP Reference, p212)*.

### Sequence of Involvement *(TOP p212)*
1. **Maxillary central incisors:** facial, lingual, mesial, distal.
2. **Maxillary lateral incisors:** facial, lingual, mesial, distal.
3. **Maxillary first molars:** facial, lingual, occlusal, proximal (printed 'prominent') surfaces.
4. **Maxillary canines and second molars:** facial, lingual, proximal.
5. **Mandibular molars:** at a later stage.

### Why Mandibular Anterior Teeth Are Spared *(TOP p212)*
* **Protection by the tongue.**
* **Cleansing by saliva:** the duct orifice of the **sublingual glands** is very close to the lower incisors. (TPD4 p557 names the **submandibular** glands.)

### Progression *(TOP p212)*
**Dull white area** along the gum line of maxillary incisors, undetected by parents -> cavities at the neck in a **ring-like lesion** -> whole crown destroyed, leaving **brown black root stumps**.

**Three factors for the unequal severity:** chronology of eruption; duration of the feeding habit; muscular pattern of the infant's sucking *(TOP p212)*. The central incisors are affected quickly while parents still wait for the laterals *(TOP p211)*.

### Implications *(TOP p213)*
Increased caries risk even in the **permanent dentition**; susceptibility to other health hazards; financial burden. The AAPD adds hospitalization and emergency visits, treatment cost, loss of school days, diminished ability to learn, nutritional deficiencies and reduced quality of life *(AAPD Policy, p1)*."""
            },
            {
                "title": "6. Prevalence",
                "content": """| Country *(TOP Reference, Table 5.10, p210; read from page image)* | Year | Prevalence |
| :--- | :--- | :--- |
| England | 1967-1982 | 3.1 to 12.0% |
| United States | 1976-1987 | 1.0 to 53.1% |
| Canada | 1982 | 3.2% |
| Australia | 1985 | 5.4% |
| South Africa | 1978 to 1981 | 3.1 to 12.2% |
| Indonesia | 1979 | 48.0% |
| **India (Manipal)** | 1996 | **65.5%** |

US survey 2013-2018: overall prevalence unchanged, but **severe ECC increased significantly**; highly prevalent in poor and near-poor children *(AAPD Policy, p1)*."""
            },
            {
                "title": "7. High-Yield Viva Pearls & Rapid Review",
                "content": """* S-ECC scores: **age plus one** (3 needs 4, 4 needs 5, 5 needs 6) *(TPD4 p546)*.
* Stage words: **white, brown, deep, broken** *(TPD4 p547-548)*.
* **Catch question:** lower incisors carious? Type III, not Type II *(TPD4 p547)*.
* **Catch question:** Is a white spot ECC? Yes, noncavitated lesions count; on a smooth surface under 3 years it is S-ECC *(TPD4 p546)*."""
            },
            {
                "title": "8. Must-Draw Diagram: Stages of ECC",
                "content": """Draw **four pairs of maxillary incisors**: white cervical band, brown ring lesion, deep lesion reaching the pulp, fractured root stumps, with ages below. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Type I, Type II and Type III ECC",
                "headers": ["Feature", "Type I", "Type II", "Type III"],
                "rows": [
                    ["Severity", "Mild to moderate", "Moderate to severe", "Severe"],
                    ["Teeth", "Isolated molars and incisors", "Maxillary incisors, labiolingual", "Almost all teeth"],
                    ["Lower incisors", "Not specified", "Unaffected", "Affected"],
                    ["Age", "2-5 years", "Soon after eruption", "3-5 years (TOP)"],
                    ["Cause", "Semi-solid food, poor hygiene", "Bottle or at will breastfeeding", "Food and poor hygiene"]
                ]
            },
            {
                "title": "Ages of the Stages: TPD4 versus TOP",
                "headers": ["Stage", "TPD4", "TOP"],
                "rows": [
                    ["Initial", "10-18 months", "10-20 months"],
                    ["Damaged", "18-24 months", "16-24 months"],
                    ["Deep", "24-36 months", "20-36 months"],
                    ["Traumatic", "36-48 months", "30-48 months"]
                ]
            }
        ],
        "must_draw": "Maxillary incisors in four stages of ECC (white, brown, deep, fractured) with ages, and an arch showing spared mandibular incisors.",
        "viva_questions": [
            "Define ECC according to AAPD. (Answer: 1 or more decayed, missing due to caries, or filled surfaces in any primary tooth in a child 71 months or younger [TPD4 p546].)",
            "What age limit did the AAPD use in its 2014 definition? (Answer: Under the age of six [TPD4 p547].)",
            "When is ECC severe under 3 years? (Answer: Any sign of smooth-surface caries [TPD4 p546].)",
            "What dmfs score is S-ECC at age 4? (Answer: 5 or more [TPD4 p546].)",
            "Who first comprehensively described infant caries? (Answer: Dr Elias Fass, 1962 [TPD4 p546].)",
            "Who coined nursing caries? (Answer: Winter, 1966 [TPD4 p546].)",
            "Expand MDSMD. (Answer: Maternally derived Streptococcus mutans disease [TPD4 p546].)",
            "Who used 'tooth cleaning neglect' and why? (Answer: Moss, 1996, to shift emphasis from the bottle to cleaning [TOP p209].)",
            "Which type spares the lower incisors? (Answer: Type II [TPD4 p547].)",
            "Which type is rampant? (Answer: Type III [TPD4 p547].)",
            "Age of the initial stage? (Answer: 10-18 months [TPD4 p547]; 10-20 months [TOP p738].)",
            "In which stage does cold cause pain? (Answer: Stage II, damaged carious stage [TPD4 p547].)",
            "In which stage do teeth fracture? (Answer: Stage IV, traumatic [TPD4 p548].)",
            "First teeth affected? (Answer: Maxillary central incisors [TOP p212].)",
            "Why are mandibular incisors spared? (Answer: Tongue protection and cleansing saliva near the duct orifice [TOP p212].)",
            "Prevalence in Manipal? (Answer: 65.5 percent, 1996 [TOP p210].)",
            "Three factors behind the unequal pattern? (Answer: Eruption chronology, duration of feeding habit, sucking muscle pattern [TOP p212].)"
        ]
    },
    # ------------------------------------------------------------------
    # TOPIC 2: PRIMARY ETIOLOGICAL FACTORS
    # ------------------------------------------------------------------
    {
        "id": "caries_ch41_primary_risk_factors",
        "title": "Primary Etiological Risk Factors of Early Childhood Caries",
        "badge": "Long Essay Model",
        "category": "Dental Caries",
        "reading_time": "14 min read",
        "key_points": [
            "Visible plaque alone classified 91 percent of children correctly into risk groups (Alaluusua and Malmivirta) (TPD4 Reference, p549).",
            "Mutans streptococci: insoluble glucans, intracellular polysaccharide, lactic acid, aciduricity, dextranase (TPD4 p549).",
            "They need a nonshedding surface, so appear as the first teeth erupt (TPD4 p549).",
            "Maternal count of 10^5 CFU: 52 percent infant infection; 10^3 or below: 6 percent (TPD4 p549).",
            "Bottle use beyond age 1 is a major risk factor, but the bottle is not the sole factor (TPD4 p550).",
            "Glucose clears slowest from labial maxillary incisors and buccal mandibular molars (Hanaki 1993) (TPD4 p550).",
            "Bovine milk is not cariogenic and may be cariostatic through casein (TPD4 p551)."
        ],
        "clinical_pearl": "At night salivary flow and swallowing fall: a sweet bottle in bed bathes the maxillary incisors, where clearance is already slowest (TPD4 p550; TOP Reference, p212).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Explain the primary and secondary etiological factors of ECC. (*TPD4 questionnaire, p556*)
* **Short Notes (5 Marks each):** (a) Role of mutans streptococci in ECC (*TPD4 p556*); (b) Infant feeding patterns and caries; (c) Bovine and human milk; (d) Oral clearance.
* **Brief Answers (2 Marks each):** (1) Virulence factors of S. mutans; (2) Transmission of mutans streptococci; (3) Casein; (4) Sucrose; (5) Role of saliva."""
            },
            {
                "title": "2. Overview of ECC",
                "content": """In infants the flora and host defence are still being established, and the teeth are newly erupted, immature and may be hypoplastic, so ECC may have **unique risk factors** *(TPD4 Reference, p547)*.

### Flowchart *(TPD4 p547; read from page image)*
Sugars (cariogenicity, frequency, oral clearance) -> **fermentable carbohydrates + cariogenic bacteria** -> **acids** -> **demineralization** -> **tooth surface** -> **ECC**.

| Influence | Acts on |
| :--- | :--- |
| Crevicular fluid | Cariogenic bacteria |
| Saliva: antibacterial activity | Cariogenic bacteria |
| Saliva: buffering activity | Acids |
| Saliva: remineralization activity | Remineralization, which exchanges with the tooth surface |
| Enamel hypoplasia | Tooth surface |

TOP applies the **caries tetralogy**: microorganism, substrate, host and time; the nursing bottle also **blocks salivary access** to the tooth surface *(TOP Reference, p208)*."""
            },
            {
                "title": "3. Dental Plaque",
                "content": """*(TPD4 Reference, p548-549)*
* **Pellicle:** lubrication, protection from acid, prevention of crystal growth, role in remineralization, modulation of flora.
* **Without** fermentable carbohydrate: **acetate, propionate, butyrate**. **With** it: mainly **lactate**, with a pH drop.
* **pH rise:** alkaline products; base-generating metabolism is a significant determinant of cariogenicity.
* **Visible plaque** and early accumulation relate to caries: **91 percent** of children correctly classified on this alone (**Alaluusua and Malmivirta**)."""
            },
            {
                "title": "4. Mutans Streptococci",
                "content": """**S. mutans and S. sobrinus** are most commonly isolated *(TPD4 Reference, p549)*.

### Virulence *(TPD4 p549)*
| Trait | Effect |
| :--- | :--- |
| **Alpha-1,3 rich water insoluble glucans** from sucrose (Tanzer et al. 1984) | Irreversible adhesion; thicker plaque; faster sugar diffusion and acid in deep layers (Van Houte et al. 1985) |
| **Intracellular polysaccharide** | Acid continues when substrate is low, as in sleep (Spatafora et al. 1995) |
| **Large amounts of acid**, mainly lactic | Drives demineralization (Johnson et al. 1980) |
| **Aciduricity** | Persists under cariogenic conditions |
| **Dextranase** | Replaces earlier dextran producers such as S. sanguis (Tanzer 1989) |

### Colonization *(p549)*
* **Initial attachment** is independent of sucrose: adhesins (printed 'adhesions') bind salivary proteins.
* Without sucrose S. sanguis has a higher affinity for pellicle. **With sucrose**, mutans streptococci adhere irreversibly through glucans made by **glucosyltransferases** (Bowen et al. 1991; Loesche 1986).

### Establishment in Infants *(p549)*
* Not usually cultured before teeth erupt: they need a **nonshedding surface**. First found with the first primary teeth or with **obturators for palatal clefts**.
* Infection rises with **age and number of teeth**.
* **Earlier colonization, higher caries risk** (Berkovitz et al. 1980; Caufield 1993). **Kohler 1988:** 89 percent of children colonized at age 2 had a higher DMFT at 4 years than noncolonized children.

### Transmission *(p549)*
| Maternal salivary count | Infection rate in children |
| :--- | :--- |
| **10^5 CFU** | **52 percent** |
| **10^3 CFU or below** | **6 percent** |

(Berkovitz et al. 1981; unit printed 'per mm', mL meant.) TOP: infection is **nine times greater** when the maternal count is over **100,000 CFU** *(TOP Reference, p208)*. The AAPD notes **vertical** (parent) and **horizontal** (others in the environment) transmission, and other organisms: **Scardovia wiggsiae, Veillonella, Candida** *(AAPD Policy, p1-2)*.

TOP adds: S. mutans is more evident in **rapid and smooth surface** caries, less in pit and fissure caries *(TOP p208)*."""
            },
            {
                "title": "5. Infant Feeding Patterns and Tooth Brushing",
                "content": """### Feeding *(TPD4 Reference, p550)*
* A baby bottle in bed is reported by **18 to 85 percent** of parents.
* The bottle is **not the sole factor**; **length of night contact** matters. It is common in children with and without anterior caries.
* **Bottle use beyond age 1** is a **major risk factor**; children with caries stop the bottle **4-7 months later** (Marino et al. 1989).
* Exclusively **breastfed** children also appear susceptible, so the role of the bottle needs clarification.

### Substrates Listed by TOP *(TOP Reference, p212)*
Bovine milk or formula; human milk at will or on demand; fruit juices and sweet liquids; sweet syrups such as vitamin preparations; pacifiers dipped in honey or sugar; chocolates and sweets.

### AAPD View *(AAPD Policy, p2)*
Night bottle with sweet drinks, continuous sippy or no-spill cup, and frequent sweet snacks increase risk. **On demand or nocturnal breastfeeding beyond the first year** is associated with ECC, though the benefits of breastfeeding are clear.

### Tooth Brushing *(TPD4 p550)*
ECC begins on surfaces easily reached by a brush. Frequent brushing and better hygiene go with lower caries; the difficulty in studies is measuring frequency and quality of plaque removal."""
            },
            {
                "title": "6. Saliva, Sugars and Oral Clearance",
                "content": """### Saliva *(TPD4 Reference, p550)*
Main host defence: clears food, buffers acid, mediates selective adhesion. Antimicrobials: **lysozyme, lactoferrin, agglutinins** (mucins, agglutinating glycoproteins, fibronectin, lysozyme, secretory immunoglobulins). All depend on **flow rate**.

### Sugars *(p550)*
* **Sucrose, glucose, fructose** in juices, vitamin C drinks and solids are the main sugars.
* **Sucrose** is most important: the only substrate for plaque **dextrans** (Newbrun 1982), needed for adherence.
* **High frequency**, from the bottle and from sweet solids: more acid plaque, dominance of aciduric mutans streptococci and too little time for remineralization.

### Oral Clearance *(p550)*
* Sugar at **sleep time**: low salivary flow prolongs contact.
* **Hanaki et al. 1993:** glucose clears slowest from the **labial maxillary incisors** and **buccal mandibular molars**, partly explaining lesion sites (maxillary incisors and first molars).
* TOP: in sleep both **salivary flow and the swallowing reflex** decrease *(TOP Reference, p212)*."""
            },
            {
                "title": "7. Milk and Fluorides",
                "content": """### Bovine Milk *(TPD4 Reference, p551)*
* Most studies: **not cariogenic**; may be **cariostatic**. In vitro it lowers enamel solubility; cheese extracts prevented softening by sucrose.
* **Mechanisms:** less demineralization, more remineralization, more calcium and phosphate in plaque, better plaque buffering.
* **Casein** (printed as mu-casein, sodium caseinate and alpha-casein) concentrates in pellicle and inhibits adherence of mutans streptococci and their glucosyltransferases (Reynolds et al. 1995).

### Human Milk *(p551)*
| Component | Human | Bovine |
| :--- | :--- | :--- |
| Lactose | **7%** | 3% |
| Protein per 100 mL | **1.2 g** | 3.3 g |
| Mineral | Lower | Higher |

Differences are probably insignificant for cariogenicity (1976). The link with caries is confounded by infection, hypoplasia, sugar, education and socioeconomic status.

[NOTE: TOP implicates bovine milk, formula and human milk in nursing caries because of their **lactose** *(TOP Reference, p208)*; TPD4 says milk is not cariogenic *(p551)*.]

### Fluorides *(p551)*
* Little information on topical fluoride in the early primary dentition for ECC.
* Even low levels reduce subsurface dissolution and deposit **fluoridated apatite** in the surface zone.
* In plaque, fluoride affects **proton extruding ATPases**: cytoplasm acidifies and glycolytic enzymes are inhibited, reducing acid tolerance."""
            },
            {
                "title": "8. High-Yield Viva Pearls & Rapid Review",
                "content": """* Maternal count: **10^5 gives 52 percent, 10^3 gives 6 percent** *(TPD4 p549)*.
* Virulence: **glucan, IPS, acid, aciduric, dextranase** *(TPD4 p549)*.
* **Catch question:** does S. mutans need sucrose to attach first? No, only for irreversible adhesion *(TPD4 p549)*.
* **Catch question:** is milk cariogenic? TPD4: no *(p551)*; TOP: implicated for its lactose *(p208)*."""
            },
            {
                "title": "9. Must-Draw Diagram: Overview of ECC",
                "content": """Draw the **flowchart** from sugars and bacteria through acids and demineralization to ECC, with the three salivary defences on the right and enamel hypoplasia on the left. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Human versus Bovine Milk",
                "headers": ["Feature", "Human", "Bovine"],
                "rows": [
                    ["Lactose", "7%", "3%"],
                    ["Protein per 100 mL", "1.2 g", "3.3 g"],
                    ["Mineral content", "Lower", "Higher"],
                    ["Evidence on caries", "Few studies, confounded", "Mostly not cariogenic"]
                ]
            },
            {
                "title": "S. mutans versus S. sanguis",
                "headers": ["Feature", "S. mutans", "S. sanguis"],
                "rows": [
                    ["Affinity for pellicle without sucrose", "Lower", "Higher"],
                    ["With sucrose", "Adheres irreversibly", "Replaced"],
                    ["Enzyme advantage", "Dextranase, glucosyltransferase", "Produces dextran"]
                ]
            }
        ],
        "must_draw": "Flowchart of ECC: sugars plus cariogenic bacteria to acids, demineralization, tooth surface and ECC, opposed by antibacterial, buffering and remineralizing saliva.",
        "viva_questions": [
            "What percentage of children did visible plaque classify correctly? (Answer: 91 percent, Alaluusua and Malmivirta [TPD4 p549].)",
            "Which acid predominates when carbohydrate is present? (Answer: Lactate [TPD4 p549].)",
            "Name five virulence traits of mutans streptococci. (Answer: Insoluble glucans, intracellular polysaccharide, lactic acid, aciduricity, dextranase [TPD4 p549].)",
            "Why are mutans streptococci absent before teeth erupt? (Answer: They need a nonshedding surface [TPD4 p549].)",
            "Where else can they colonize before teeth? (Answer: Obturators for palatal clefts [TPD4 p549].)",
            "Infant infection rate at a maternal count of 10^5 CFU? (Answer: 52 percent [TPD4 p549].)",
            "Infection rate at 10^3 or below? (Answer: 6 percent [TPD4 p549].)",
            "How much greater is infection above 100,000 CFU in TOP? (Answer: Nine times [TOP p208].)",
            "At what age does bottle use become a major risk factor? (Answer: Beyond 1 year [TPD4 p550].)",
            "Why is sucrose most important? (Answer: Only substrate for bacterial synthesis of plaque dextrans [TPD4 p550].)",
            "Where is glucose clearance slowest? (Answer: Labial of maxillary incisors and buccal of mandibular molars [TPD4 p550].)",
            "Which milk protein is protective? (Answer: Casein [TPD4 p551].)",
            "Lactose in human versus bovine milk? (Answer: 7 versus 3 percent [TPD4 p551].)",
            "How does fluoride reduce acid tolerance? (Answer: It affects proton extruding ATPases, acidifying the cytoplasm [TPD4 p551].)",
            "Which organisms besides mutans streptococci are linked with ECC? (Answer: Scardovia wiggsiae, Veillonella and Candida [AAPD p2].)"
        ]
    },
    # ------------------------------------------------------------------
    # TOPIC 3: SECONDARY FACTORS
    # ------------------------------------------------------------------
    {
        "id": "caries_ch41_secondary_risk_factors",
        "title": "Secondary Etiological Risk Factors of Early Childhood Caries",
        "badge": "Short Note Model",
        "category": "Dental Caries",
        "reading_time": "7 min read",
        "key_points": [
            "Host defence aims to prevent colonization, since hard tissues are immunologically inactive (TPD4 Reference, p551).",
            "sIgA from saliva; IgG from serum and crevicular fluid (TPD4 p551).",
            "Teeth are most susceptible just after eruption, before maturation (TPD4 p551).",
            "Some ethnic groups show ECC rates of 70 to 80 percent (TPD4 p551).",
            "Background factors include low income, mother with 10 or more decayed teeth, maternal age under 22 years and more than 4 snacks a day (TPD4 p552).",
            "Unexpected finding: higher caregiver knowledge, more caries (TPD4 p552).",
            "TOP adds over-indulgence, crowded homes, less sleep, malnutrition, iron deficiency, lead, birth weight under 2500 g (TOP Reference, p212)."
        ],
        "clinical_pearl": "Teaching alone does not prevent ECC: knowledge did not protect the children in the study quoted by TPD4, so behaviour and access must change too (TPD4 p552).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Discuss the secondary etiological factors of ECC. (*TPD4 questionnaire, p556*)
* **Short Notes (5 Marks each):** (a) Predisposing factors of nursing caries (*TOP p215*); (b) Immunological factors in ECC; (c) Socioeconomic status and ECC.
* **Brief Answers (2 Marks each):** (1) sIgA; (2) Enamel maturation; (3) Acid fruit drinks; (4) Stress and caries; (5) Low birth weight; (6) Maternal background factors in ECC."""
            },
            {
                "title": "2. Host Factors",
                "content": """| Factor | Points |
| :--- | :--- |
| **Immunological** *(TPD4 Reference, p551)* | Specific: **sIgA** (saliva), **IgG** (serum and gingival crevicular fluid); nonspecific salivary antimicrobials. sIgA inhibits adherence, agglutinates and neutralizes enzymes, but there is **little evidence** that natural sIgA protects against caries (Brandtzaeg 1979) |
| **Tooth maturation and defects** *(TPD4 p551)* | Most susceptible **immediately after eruption**, before final maturation; structural defects add risk |
| **Host in TOP** *(TOP Reference, p212)* | Hypomineralization or hypoplasia; **thin enamel** of primary teeth allows early spread; developmental grooves retain plaque |"""
            },
            {
                "title": "3. Social and Behavioral Factors",
                "content": """| Factor | Points *(TPD4 Reference, p551-552)* |
| :--- | :--- |
| **Race and ethnicity** | Rates of **70 to 80 percent** in some ethnic areas. **Milnes:** so pervasive that parents consider it a normal childhood disease. Postulated: cultural norms, prenatal diet causing hypoplasia, care of primary teeth, child rearing, access to care, cost and availability |
| **Socioeconomic status** | Financial, social and material disadvantage reduces self-care, professional care and a healthy environment |
| **Dental knowledge** | Thought necessary for prevention, but **the higher the caregiver's knowledge, the more the caries** in the group studied |
| **Stress** | Greater in families with financial and social instability. **Brown:** parents' dental anxiety relates positively to children's caries. Effect on immunity, coping or behavior needs study |
| **Acid fruit drink** | Acid lowers oral pH; with sugar it enhances fermentation and demineralization |

### Background Factors Associated with ECC *(TPD4 p552; read from page image)*
| Authors | Socioeconomic and maternal | Diet, feeding and hygiene |
| :--- | :--- | :--- |
| **Thitasomakul et al. (2009)** | Children aged 12-18 months; low income; mothers without a daily intake of milk; no calcium in pregnancy; mother's poor oral health; mothers with only primary school education; mothers with **10 or more decayed teeth** | Breastfed; not fed cooked rice or commercial cereal by 3 months; soft drinks at 9 months; local traditional desserts at 9 months; vegetables started later than 6 months; sweetened food; sugary food by 5 months; soft drinks; sugary snacks; teeth not brushed at 9 months |
| **Nunn et al. (2009)** | Race; parent's education; annual household income; history of a child's visit to the dentist | - |
| **Barnabe et al. (2010)** | **Gini coefficient** (extra: a measure of income inequality) | - |
| **Niji et al. (2010)** | Mother's age at childbirth **under 22 years** | Between meal snacks **more than 4 times a day**; caries activity test score at 1.5 years equal to or greater than +1.5 |
| **Tyagi (2008)** | - | Bottle fed; use of dummy or pacifier |
| **Tiberia et al. (2007)** | Being Caucasian | Leaving the bottle with the child; problems brushing; holding liquids in the mouth for a prolonged time |
| **Feldens et al. (2010)** | Maternal schooling; per capita income; teeth at 12 months | Duration and frequency of breastfeeding; night-time bottle of liquids other than milk; high density of sugar; high density of lipids |

[NOTE: the table groups these only by author; the split into two columns is ours.]"""
            },
            {
                "title": "4. Other Predisposing Factors in TOP and AAPD",
                "content": """* Over indulgence of parents; crowded homes; child who has less sleep; malnutrition *(TOP Reference, p212)*.
* **Iron deficiency and excess lead** impair salivary gland function *(TOP p212)*.
* **Low birth weight**, less than **2500 g** *(TOP p212)*.
* **AAPD grouping:** developmental (hypoplasia, hypomineralization), biological (microbiome, fungi), behavioral (hygiene, sugar frequency), with **social and structural** factors overarching *(AAPD Policy, p1)*. The microbiome is influenced by sex, taste gene variants, socioeconomic factors, diet and lifestyle *(p2)*."""
            },
            {
                "title": "5. High-Yield Viva Pearls & Rapid Review",
                "content": """* **sIgA from saliva, IgG from crevicular fluid** *(TPD4 p551)*.
* Birth weight cut-off **2500 g** *(TOP p212)*.
* **Catch question:** is the tooth safest just after eruption? No, it is most susceptible *(TPD4 p551)*.
* **Catch question:** does natural sIgA protect against caries? Little evidence *(TPD4 p551)*."""
            },
            {
                "title": "6. Must-Draw Diagram: Layers of Influence",
                "content": """Draw **three rings** around the tooth: host factors, family factors and society. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Primary versus Secondary Risk Factors of ECC",
                "headers": ["Feature", "Primary", "Secondary"],
                "rows": [
                    ["Nature", "Directly in the caries process", "Modify risk"],
                    ["Examples", "Plaque, mutans streptococci, feeding, sugars, clearance, saliva", "Immunity, tooth defects, ethnicity, socioeconomic status, knowledge, stress"],
                    ["TPD4 page", "p547-551", "p551-552"]
                ]
            },
            {
                "title": "sIgA versus IgG",
                "headers": ["Feature", "sIgA", "IgG"],
                "rows": [
                    ["Source", "Saliva", "Serum and gingival crevicular fluid"],
                    ["Type", "Specific immune factor", "Specific immune factor"],
                    ["Action given", "Inhibits adherence, agglutinates, neutralizes enzymes", "Not detailed in the source"]
                ]
            }
        ],
        "must_draw": "Tooth at the centre of three rings: host (immunity, immature or defective enamel), family (knowledge, stress, feeding) and society (status, ethnicity, access).",
        "viva_questions": [
            "Which immunoglobulin comes from saliva? (Answer: Secretory IgA [TPD4 p551].)",
            "Source of IgG in the mouth? (Answer: Serum and gingival crevicular fluid [TPD4 p551].)",
            "Does natural sIgA protect against caries? (Answer: There is little evidence [TPD4 p551].)",
            "When is a tooth most susceptible? (Answer: Immediately after eruption, before final maturation [TPD4 p551].)",
            "ECC rate in some ethnic areas? (Answer: 70 to 80 percent [TPD4 p551].)",
            "Who noted that parents see ECC as normal? (Answer: Milnes [TPD4 p552].)",
            "What surprising finding concerned dental knowledge? (Answer: More caregiver knowledge, more caries [TPD4 p552].)",
            "What did Brown show? (Answer: A positive relation between parents' dental anxiety and children's caries [TPD4 p552].)",
            "How do acid fruit drinks act? (Answer: They lower oral pH and, with sugar, enhance fermentation [TPD4 p552].)",
            "Name maternal factors linked with ECC by Thitasomakul. (Answer: Low income, poor oral health, primary education only, 10 or more decayed teeth, no calcium in pregnancy [TPD4 p552].)",
            "Snack frequency linked with ECC by Niji? (Answer: More than 4 between-meal snacks a day [TPD4 p552].)",
            "Low birth weight limit? (Answer: Less than 2500 g [TOP p212].)",
            "Which deficiency impairs salivary glands? (Answer: Iron deficiency [TOP p212].)",
            "Which metal excess impairs salivary glands? (Answer: Lead [TOP p212].)",
            "Why do lesions spread early in primary teeth? (Answer: Thin enamel [TOP p212].)"
        ]
    },
    # ------------------------------------------------------------------
    # TOPIC 4: PREVENTION
    # ------------------------------------------------------------------
    {
        "id": "caries_ch41_prevention_barriers",
        "title": "Prevention of Early Childhood Caries",
        "badge": "Long Essay Model",
        "category": "Dental Caries",
        "reading_time": "13 min read",
        "key_points": [
            "Three approaches: community education, clinic-based care, home dietary and self-care habits (TPD4 Reference, p553).",
            "RAPIDD scale: 38 items, 5 points, 4 constructs; stages precontemplative, contemplative, action (TPD4 p553).",
            "Stop BBTD: prevalence fell 33, 18 and 27 percent in high, medium and low intensity sites after 3 years (TPD4 p554).",
            "Mother and infant genotypes of mutans streptococci identical in 71 percent of pairs (TPD4 p554).",
            "Dental home within 6 months of the first tooth and no later than 12 months (AAPD Policy, p2).",
            "Toothpaste 1000 ppm: smear under 3 years (0.1 mg F), pea size 3-6 years (0.25 mg F) (AAPD p2).",
            "Varnish 5 percent NaF, 22,500 ppm, for children at risk (AAPD p2)."
        ],
        "clinical_pearl": "Treat the mother to protect the child: children of treated high-count mothers had a DMFT of 5.2 against 8.6 in controls (TPD4 p554).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Discuss the prevention of early childhood caries.
* **Short Notes (5 Marks each):** (a) RAPIDD scale; (b) Fluoride protocol for ECC patients (*TPD4 questionnaire, p556*); (c) Prevention of transmission of cariogenic bacteria; (d) Barriers in ECC (*TPD4 p556*).
* **Brief Answers (2 Marks each):** (1) Stop BBTD; (2) Smear versus pea-sized toothpaste; (3) Dental home; (4) Juice limits; (5) Risk-based treatment."""
            },
            {
                "title": "2. Strategy and Recommended Maneuvers",
                "content": """* **Screen from the first year of life**; target high-risk children with varnish, fluoridated dentifrice, supplements, sealants, diet counseling and chlorhexidine *(TPD4 Reference, p553)*.
* **Three approaches** *(p553)*: (1) community-based education of mothers; (2) examination and preventive care in clinics; (3) dietary and self-care habits at home.

| Target *(TPD4 p553; read from page image)* | Interventions |
| :--- | :--- |
| **All infants and babies** | Education; fluoride dentifrices; prenatal fluoride supplements (as printed) |
| **All infants before 1 year** | Early detection |
| **High-ECC risk groups** | Chlorhexidine varnish; dietary counseling; fluoride supplements; fluoride varnish; sealants; xylitol substitutes; control of mother-infant infection |
| **High-ECC risk communities** | Education |
| **Community** | Water fluoridation |

### Table 41.1: Risk-Based Treatment *(TPD4 p554; read from page image)*
| No signs or low risk | Signs or high risk |
| :--- | :--- |
| Fluoridated dentifrices; review of dietary and oral hygiene | Fluoride varnish; sealants; chlorhexidine varnish; xylitol pacifiers; fluoridated supplements and dentifrices; dietary counseling |"""
            },
            {
                "title": "3. RAPIDD Scale",
                "content": """**Readiness Assessment of Parents concerning Infant Dental Decay** *(TPD4 Reference, p553)*
* Finds the parent's **stage of change**: precontemplative, contemplative or action. Based on **Prochaska and DiClemente**.
* **38 items** on a **5-point scale** (strongly agree to strongly disagree), read to the caretaker in the native language.
* **Four constructs:** openness to health information; valuing dental health; convenience and change difficulty; child permissiveness.
* Responses are summed, ranked and converted to **percentiles**. Precontemplative parents score **low** on openness and health; action parents **high**.
* **Use:** the counselor then chooses the best approach to move the parent to the next stage."""
            },
            {
                "title": "4. Community Education and Prevention of Transmission",
                "content": """### Community Program *(TPD4 Reference, p553-554)*
* American Indian and Alaskan native communities; aim: **50 percent** reduction in **5 years**; logo **'Stop BBTD'** (baby bottle tooth decay); one-to-one counseling.

| Site | Training | ECC reduction after 3 years |
| :--- | :--- | :--- |
| **High intensity** | Coordinators and parent volunteers trained on site | **33 percent** |
| **Medium intensity** | Coordinators attended one session | **18 percent** |
| **Low intensity** | Material mailed, no training | **27 percent** |

Changes in feeding practice are **modest** even with community involvement *(p553)*.

### Preventing Transmission *(TPD4 p554)*
* Mother and infant genotypes identical in **71 percent** of pairs.
* Mothers with at least **10^6** mutans streptococci (printed 'per mm'): education, hygiene instruction, treatment, tooth cleaning, **2 percent sodium fluoride** and varnish, from child age **3-8 months to 3 years**. DMFT: **5.2** (test) versus **8.6** (control)."""
            },
            {
                "title": "5. Fluoride Schedule",
                "content": """### Table 41.2: Supplement Dosage, mg F per Day *(TPD4 Reference, p554; read from page image)*
| Age (years) | Water < 0.3 ppm | 0.3-0.7 ppm | > 0.7 ppm |
| :--- | :--- | :--- | :--- |
| **0-2** | 0.25 | 0.00 | 0.00 |
| **2-3** | 0.50 | 0.25 | 0.00 |
| **3-16** | 1.00 | 0.50 | 0.00 |

### AAPD 2025 *(AAPD Policy, p2)*
| Measure | Detail |
| :--- | :--- |
| **Toothpaste** | **1000 ppm twice daily** for all children; minimal or no rinsing; parent dispenses and brushes |
| **Under 3 years** | **Smear or rice-sized**, about **0.1 mg F** |
| **3 to 6 years** | **Pea-sized**, about **0.25 mg F** |
| **Varnish** | **5 percent NaF, 22,500 ppm**, for at-risk children under 6 years |
| **SDF** | **38 percent**, arrests cavitated lesions in primary teeth |
| **Water** | **0.7 ppm**; no credible evidence of harm apart from fluorosis |

[NOTE: the TOP appendix advises fluoride toothpaste once a day **only after four years of age** *(TOP Reference, p739)*. This differs from the AAPD advice, which is the current guideline.]"""
            },
            {
                "title": "6. Diet, Dental Home and Education",
                "content": """### AAPD *(AAPD Policy, p2-3)*
* **Dental home** within **6 months** of the first tooth and no later than **12 months**, with risk assessment and parental education.
* Avoid on-demand or nocturnal bottle and breastfeeding **beyond 12 months**.
* **6-12 months:** 4 to 8 ounces of water a day and **no juice**.
* **Under 2 years:** no added sugar. **1-3 years:** no more than **4 ounces** of 100 percent juice a day.
* Professional varnish for those at risk; work with medical professionals; support water fluoridation; educate policy makers; advocate reimbursement.

### TOP Prevention List *(TOP Reference, p213, p215)*
* Alert **prospective and new parents** through obstetricians, gynecologists, pediatricians, health workers and child health centers.
* **Seal** all caries-free pits and fissures; professional fluoride; topical antimicrobials; supervised home care; systemic fluoride where water is suboptimal.
* Teach how and when to feed and to introduce solids; **encourage breastfeeding**, as human milk is an almost complete source of nutrients.
* Governmental committees to address risk factors, early signs and early intervention."""
            },
            {
                "title": "7. Barriers and Research Needs",
                "content": """### Barriers *(TPD4 Reference, p554)*
1. Lack of involvement and commitment of dental and health organizations.
2. No shared vision of the problem, its prevention or who is responsible.
3. No integrated plan for social, economic and nutritional issues of low socioeconomic groups.
4. Weak direct support for research.
5. Dental health is not a priority of most programs and insurance packages.

### Model for Prevention: Consensus Needed *(TPD4 p554)*
Definition and applicable age; larger, representative studies; longitudinal natural history; role of the baby bottle; screening integrated with pediatricians; role of professional care and access."""
            },
            {
                "title": "8. High-Yield Viva Pearls & Rapid Review",
                "content": """* RAPIDD: **38 items, 5 points, 4 constructs, 3 stages** *(TPD4 p553)*.
* Smear **0.1 mg**, pea **0.25 mg** *(AAPD p2)*.
* **Catch question:** which site did worst in Stop BBTD? Medium intensity, 18 percent *(TPD4 p554)*.
* **Catch question:** supplement at 0.5 ppm water for a 1-year-old? None *(TPD4 p554)*."""
            },
            {
                "title": "9. Must-Draw Diagram: Prevention Timeline",
                "content": """Draw a **timeline from pregnancy to 6 years** with mother care, first tooth, dental home by 12 months, no bottle after 12 months, smear to 3 years and pea size to 6 years. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Smear versus Pea-Sized Toothpaste",
                "headers": ["Feature", "Smear", "Pea-sized"],
                "rows": [
                    ["Age", "Under 3 years", "3 to 6 years"],
                    ["Fluoride", "About 0.1 mg", "About 0.25 mg"],
                    ["Strength", "1000 ppm", "1000 ppm"]
                ]
            },
            {
                "title": "Low Risk versus High Risk Program",
                "headers": ["Feature", "Low risk", "High risk"],
                "rows": [
                    ["Fluoride", "Dentifrice", "Varnish, supplements, dentifrice"],
                    ["Diet", "Review", "Counseling"],
                    ["Extra", "None", "Sealants, chlorhexidine varnish, xylitol pacifiers"]
                ]
            }
        ],
        "must_draw": "Timeline of ECC prevention from the mother's treatment to age 6 with dental home, weaning, smear and pea-sized toothpaste and varnish.",
        "viva_questions": [
            "Name the three approaches to prevention of ECC. (Answer: Community education, clinic-based preventive care, home dietary and self-care habits [TPD4 p553].)",
            "Expand RAPIDD. (Answer: Readiness Assessment of Parents concerning Infant Dental Decay [TPD4 p553].)",
            "How many items are in RAPIDD? (Answer: 38 on a five-point scale [TPD4 p553].)",
            "Name the four RAPIDD constructs. (Answer: Openness to health information, valuing dental health, convenience and change difficulty, child permissiveness [TPD4 p553].)",
            "On whose work is RAPIDD based? (Answer: Prochaska and DiClemente [TPD4 p553].)",
            "What was Stop BBTD? (Answer: Logo of a community program against baby bottle tooth decay [TPD4 p554].)",
            "Percentage of identical mother-infant genotypes? (Answer: 71 percent [TPD4 p554].)",
            "DMFT in children of treated and control mothers? (Answer: 5.2 and 8.6 [TPD4 p554].)",
            "Supplement for a 4-year-old with water below 0.3 ppm? (Answer: 1.00 mg F daily [TPD4 p554].)",
            "When should a dental home be established? (Answer: Within 6 months of the first tooth, no later than 12 months [AAPD p2].)",
            "Toothpaste amount under 3 years? (Answer: Smear or rice size, about 0.1 mg F [AAPD p2].)",
            "Strength of varnish? (Answer: 5 percent NaF, 22,500 ppm [AAPD p2].)",
            "Juice limit at 1-3 years? (Answer: 4 ounces a day [AAPD p2].)",
            "Is juice allowed before 1 year? (Answer: No [AAPD p2].)",
            "Name two barriers in ECC. (Answer: No shared vision; dental health not a priority of programs and insurance [TPD4 p554].)"
        ]
    },
    # ------------------------------------------------------------------
    # TOPIC 5: MANAGEMENT
    # ------------------------------------------------------------------
    {
        "id": "caries_ch41_management",
        "title": "Management of Nursing Caries and Early Childhood Caries",
        "badge": "Long Essay Model",
        "category": "Dental Caries",
        "reading_time": "9 min read",
        "key_points": [
            "Aims: manage emergency, arrest and control, prevent, restore and rehabilitate (TOP Reference, p213).",
            "Factors: extent of lesion, age, behavior of the child (TOP p213).",
            "First visit: excavate and restore, drain abscess, radiographs, saliva, topical fluoride, counsel parents (TOP p213).",
            "Diet record for one week; second visit one week later (TOP p213).",
            "Third visit onward: endodontics, extraction with space maintenance, crowns; recall every 3 months (TOP p213).",
            "TPD4: GIC and composites, endodontic therapy, crowns, extraction and space maintainers (TPD4 Reference, p554).",
            "21st century model: restore only cavitated lesions; when in doubt seal, repair or remineralize (TOP p738)."
        ],
        "clinical_pearl": "If the child cannot sleep without the bottle, change what is in it first: plain or fluoridated water (TOP p213).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe the management of a child with ECC. (*TPD4 questionnaire, p556*)
* **Short Notes (5 Marks each):** (a) Parent counseling in nursing caries; (b) Treatment protocol for nursing caries; (c) Conventional and recent models of caries management.
* **Brief Answers (2 Marks each):** (1) Aims of management; (2) First visit; (3) Weaning from the bottle; (4) Diet record; (5) Recall interval."""
            },
            {
                "title": "2. Aims and Modifying Factors",
                "content": """**Aims** *(TOP Reference, p213)*
1. Management of the existing emergency.
2. Arrest and control of the carious process.
3. Institution of preventive procedures.
4. Restoration and rehabilitation.

**Factors affecting management** *(TOP p213)*: extent of the lesion; age of the patient; behavioral problems due to young age."""
            },
            {
                "title": "3. Treatment in Three Visits",
                "content": """| Visit *(TOP Reference, p213)* | Steps |
| :--- | :--- |
| **First** | 1. Excavate and restore **all lesions**. 2. Evaluate for **indirect pulp capping or pulp therapy**. 3. **Drain** an abscess. 4. **X-rays** for succedaneous teeth. 5. **Saliva** for flow and viscosity. 6. **Topical fluoride**. 7. Parent counseling |
| **Second** (one week later) | 1. Analyze the **diet chart**; explain the disease with a simple equation. 2. Isolate sugar factors and control exposure. 3. Reassess restorations. 4. **Caries activity tests**, repeated monthly |
| **Third and later** | 1. Restore all grossly decayed teeth. 2. **Endodontic treatment**. 3. Extract unrestorable teeth, then **space maintenance**. 4. **Crowns** for grossly decayed or endodontically treated teeth. 5. Review and recall **every 3 months** |

### Parent Counseling *(TOP p213)*
* Ask about **nocturnal bottles, demand breastfeeding, sweetened pacifiers**.
* Try **weaning** from the bottle in bed; if emotionally dependent, give **plain or fluoridated water**.
* **Clean the teeth after every feed.**
* **Diet record for one week:** time, amount, type of food and number of sugar exposures."""
            },
            {
                "title": "4. Treatment Protocol (TOP Appendix)",
                "content": """*(TOP Reference, p739; read from page image)*

| Part | Measures |
| :--- | :--- |
| **Home care by parents** | Eliminate cariogenic substrate; tooth friendly food; discourage night bottle; abandon fall-asleep pacifiers; gum pad cleaning in infancy; **'well baby' examination within 6 months of the first tooth**; digital or baby tooth brushing; rinsing after food or drinks; dental visit every six months |
| **Professional care** | Importance of deciduous teeth; diet counseling with the pediatrician; education on gum pad cleaning, brushing, rinsing; fluoride supplements if deficient and high risk; fluoride dentifrice once a day only after four years; varnish; sealants on first and second primary molars; recalls; motivation |
| **White spot lesions** | Topical fluoride and observation for reversal; sealant |
| **Lesions in enamel or dentin** | Preventive resin restoration; glass ionomer; composite crowns in anteriors; posterior composite; amalgam, preferably gallium alloy; nickel chrome stainless steel crowns; 'Fuk' crowns (as printed); polycarbonate crowns |
| **Pulp involvement** | Pulp therapy with full coverage; extraction with space management |

### TPD4 *(TPD4 Reference, p554-555)*
From diet counseling to prosthodontic rehabilitation: **GIC and composites**, endodontic therapy as indicated then **crowns**; grossly decayed teeth extracted, then **space maintainers**. Its illustrated case: compomer on central incisors; pulpectomy 54, 55 with a stainless steel crown on 55 (the 3rd edition, *TPD Reference, p517*, called this pulpotomy); pulpectomy 75, 85 with crown and **band and loop** on 75.

**SDF 38 percent** may arrest cavitated lesions within an ongoing plan *(AAPD Policy, p2)*."""
            },
            {
                "title": "5. Old and New Models of Caries Management",
                "content": """| 20th century conventional model *(TOP Reference, p738; read from page image)* | 21st century recent model |
| :--- | :--- |
| Develop treatment plan at first visit | Provisional diagnosis and risk assessment |
| Assume that all lesions are active | Determine caries activity over time |
| Restore lesions in inner half of enamel | Remineralize noncavitated enamel lesions |
| Restore all lesions in dentin | Restore only cavitated lesions |
| Assume that fillings control disease | Reduce infection risk; restore if necessary |
| When in doubt, intervene surgically | When in doubt, seal, repair, or remineralize |"""
            },
            {
                "title": "6. High-Yield Viva Pearls & Rapid Review",
                "content": """* Visits: **control, diet, rehabilitate** *(TOP p213)*.
* Diet record **one week** here; three days in TPD4's rampant caries chapter *(TOP p213; TPD4 p559)*.
* **Catch question:** does a filling cure ECC? No; the recent model reduces infection risk first *(TOP p738)*.
* **Catch question:** recall interval? Every **3 months** *(TOP p213)*."""
            },
            {
                "title": "7. Must-Draw Diagram: Three-Visit Plan",
                "content": """Draw **three columns** for the visits with their steps and a loop marked recall every 3 months. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "20th versus 21st Century Caries Management",
                "headers": ["Question", "20th century", "21st century"],
                "rows": [
                    ["Lesion activity", "All assumed active", "Determined over time"],
                    ["Enamel lesion", "Restore", "Remineralize if noncavitated"],
                    ["Dentin lesion", "Restore all", "Restore only if cavitated"],
                    ["Doubtful lesion", "Intervene surgically", "Seal, repair or remineralize"]
                ]
            },
            {
                "title": "First, Second and Third Visits",
                "headers": ["Feature", "First", "Second", "Third onward"],
                "rows": [
                    ["Main aim", "Control lesion and find cause", "Diet analysis", "Rehabilitation"],
                    ["Timing", "Presentation", "One week later", "Later; recall every 3 months"],
                    ["Example", "Excavate, drain, fluoride", "Isolate sugar factors", "Endodontics, crowns, space maintainer"]
                ]
            }
        ],
        "must_draw": "Three-column plan of the first, second and third visits in nursing caries with a 3-month recall loop.",
        "viva_questions": [
            "Aims of management of nursing caries? (Answer: Emergency care, arrest of caries, prevention, restoration and rehabilitation [TOP p213].)",
            "What factors affect management? (Answer: Extent of lesion, age and behavior [TOP p213].)",
            "What is done at the first visit? (Answer: Excavate and restore, drain abscess, radiographs, saliva test, topical fluoride, counseling [TOP p213].)",
            "How long is the diet record? (Answer: One week [TOP p213].)",
            "When is the second visit? (Answer: One week after the first [TOP p213].)",
            "How often are caries activity tests repeated? (Answer: Monthly [TOP p213].)",
            "What replaces the bottle content in a dependent child? (Answer: Plain or fluoridated water [TOP p213].)",
            "Recall interval? (Answer: Every 3 months [TOP p213].)",
            "What follows extraction of primary teeth? (Answer: Space maintenance [TOP p213; TPD4 p554].)",
            "When is the well baby examination? (Answer: Within 6 months of eruption of the first tooth [TOP p739].)",
            "Treatment of a white spot? (Answer: Topical fluoride and observation, or sealant [TOP p739].)",
            "Modern rule for a doubtful lesion? (Answer: Seal, repair or remineralize [TOP p738].)",
            "Which agent arrests cavitated primary lesions? (Answer: 38 percent silver diammine fluoride [AAPD p2].)"
        ]
    },
]
