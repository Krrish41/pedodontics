# -*- coding: utf-8 -*-
"""
Pedodontics Pro - Section 8: Cariology
Chapter 38: Dental Caries
Sources: TPD4 Reference (4th edition) Ch 38 (PDF p501-524; the 3rd edition, TPD Reference
p466-489, has the same figures), merged with TOP Reference 5.1
Introduction to dental caries in early childhood (PDF p185-191).

Essay topics:

1. Dental Caries: Definitions and Classification
2. Epidemiology of Dental Caries and the Global Decline
3. Theories of Dental Caries
4. Current Concept of Caries and the Stephan Curve
5. Histopathology of Enamel and Dentinal Caries
6. Saliva and Dental Caries
7. Diet and Dental Caries: Constituents and Landmark Studies
8. Food Sugar Substitutes
9. Caries Vaccine and Replacement Therapy
"""

CHAPTERS = [
    # ------------------------------------------------------------------
    # TOPIC 1: DEFINITIONS AND CLASSIFICATION
    # ------------------------------------------------------------------
    {
        "id": "caries_ch38_definition_classification",
        "title": "Dental Caries: Definitions and Classification",
        "badge": "Long Essay Model",
        "category": "Dental Caries",
        "reading_time": "11 min read",
        "key_points": [
            "Caries: from the Latin word for rot or decay, akin to the Greek 'ker' meaning death (TPD4 Reference, p501; TOP Reference, p185).",
            "Definitions to quote: Newbrun 1989, Shafer 1993 (TPD4 p501); Ostrom 1980, Hume 1993 (TOP p185).",
            "TPD4 classifies by occurrence, speed, location, direction, age, number of surfaces and type of surface (TPD4 p501-503).",
            "TOP classifies by anatomic site, severity, progression and chronology (TOP p186-188).",
            "Incipient caries is a white spot with an intact surface over subsurface demineralization; it can remineralize and is not itself an indication for restoration (TOP p186).",
            "Occult (hidden) caries is seen only on radiographs: 0.8% in premolars at 14-15 years to 50% at 20 years (Seow 2000, TOP p186).",
            "Three lifetime peaks of caries incidence: 4-8, 11-19 and 55-65 years (TOP p187)."
        ],
        "clinical_pearl": "Wet a white spot and look again: an incipient carious lesion disappears on wetting, a developmental enamel defect persists (TOP p186).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Define and classify dental caries. (*TPD4 questionnaire, p523*)
* **Short Notes (5 Marks each):** (a) Incipient caries and its differentiation from enamel hypoplasia (*TOP p191*); (b) Occult caries; (c) Root caries grading by Billings.
* **Brief Answers (2 Marks each):** (1) What is odontoclasia or linear enamel caries? (*TOP p191*); (2) What are recurrent and arrested caries? (*TOP p191*); (3) Forward and backward caries; (4) Fluoride bombs; (5) Three peaks of caries incidence.

### Origin of the Word
Derived from the **Latin** word meaning **'rot' or 'decay'**; akin to the **Greek** word **'ker'** meaning **death** *(TPD4 p501; TOP p185)*.

### Definitions (quote word for word)
> **General definition (TPD4):** "Caries is defined as microbial disease of the calcified tissues of teeth that leads to demineralization of the inorganic components and the subsequent breakdown of the organic moieties of enamel and dentin." *(TPD4 Reference, p501)*

> **Ernest Newbrun (1989):** "Dental caries is defined as a pathological process of localized destruction of tooth tissues by microorganisms." *(TPD4 Reference, p501)*

> **Shafer (1993):** "Dental caries is an irreversible microbial disease of the calcified tissues of the teeth, characterized by demineralization of the inorganic portion and destruction of the organic substance of the tooth, which often leads to cavitation." *(TPD4 Reference, p501)*

> **Ostrom (1980):** "a process of enamel or dentin dissolution that is caused by microbial action at the tooth surface and is mediated by physiochemical flow of water dissolved ions." *(TOP Reference, p185; read from page image)*

> **Hume (1993):** "caries is essentially a progressive loss by acid dissolution of the apatite [mineral] component of the enamel then the dentin, or of the cementum then dentin." *(TOP Reference, p185; read from page image)*

### Interpretation of the Carious Process *(TOP Reference, p185-186)*
| Specialist | Sees caries as |
| :--- | :--- |
| **Histopathologist** | Stages of the lesion viewed microscopically |
| **Chemist** | Interrelationship between pH, mineral flux and solubility at the tooth-saliva interface |
| **Microbiologist** | Interactions involving oral bacteria and the dental tissues |
| **Broad view** | A **multifactorial disease**: interaction between the tooth (host) and its environment, including bacteria, saliva and diet |

### Why It Matters *(TOP Reference, p185)*
* **Most prevalent chronic disease** affecting the human race; affects both sexes, all races, all socioeconomic strata and every age group. Once it occurs the scars persist throughout life even though the lesion is treated.
* Not life threatening, but the sequelae are far reaching: cost in manpower and hours, excruciating pain, esthetic problem, difficulty in mastication and deglutition.
* Systemic complications such as **subacute bacterial endocarditis** have been documented."""
            },
            {
                "title": "2. Classification I: TPD4 Reference",
                "content": """### Seven Bases of Classification *(TPD4 Reference, p501-503)*
| Basis | Types | What each means |
| :--- | :--- | :--- |
| **1. Occurrence** | Incipient | Initial primary caries, often reversible |
| | Recurrent | Secondary caries |
| | Residual | Caries left due to mistake of the dentist |
| **2. Speed** | Acute | Fast spreading |
| | Chronic | Slow spreading |
| **3. Location** | Pit and fissure; smooth surface; root surface | Site of the lesion |
| **4. Direction** | Forward caries | Caries in enamel is V-shaped, i.e. base pointed towards the DEJ |
| | Backward caries | The more extensive destruction is towards the DEJ with a small apex |
| **5. Age** | Early childhood; adolescent; senile | Age at which it is seen |
| **6. Number of surfaces** | Simple | One surface |
| | Compound | Two surfaces |
| | Complex | More than two surfaces |
| **7. Type of surface** | Occlusal; proximal | Surface involved |

> **Linear enamel caries (odontoclasia) (TPD4):** "An atypical form of dental caries, called linear enamel caries, has been observed in the primary dentition of children, in Latin America and Asian Countries." *(TPD4 Reference, p503)*

[NOTE: the wording for forward caries is as printed in TPD4 p503.]"""
            },
            {
                "title": "3. Classification II: TOP Reference by Site and Severity",
                "content": """TOP states three factors but describes four headings, A to D *(TOP Reference, p186-187)*.

### A. Based on Anatomic Site *(p186)*
1. **Occlusal** (pit and fissure).
2. **Smooth surface caries** (proximal and cervical). Occlusal and smooth surface caries can be classed together as **crown caries**.
3. **Root caries** in older age groups; the predisposing factor appears to be **recession of the gingival margin**.

### Table 5.1: Root Caries Based on the Extent of Lesion - Billings (1986) *(TOP p187; read from page image)*
| Grade | Surface texture | Defect | Pigmentation |
| :--- | :--- | :--- | :--- |
| **1 Initial** | Soft, can be penetrated with a dental explorer | No surface defect | Variable, light tan to brown |
| **2 Shallow** | Soft, irregular, rough, can be penetrated with a dental explorer | Surface defect **less than 0.50 mm** in depth | Variable, tan to dark brown |
| **3 Cavitation** | Soft, can be penetrated by dental explorer | Penetrating lesion, cavitation **greater than 0.50 mm** in depth, no pulp involvement | Variable, light brown to dark brown |
| **4 Pulpal** | - | Deeply penetrating lesion with pulpal or root canal involvement | Variable, brown to dark brown |

### B. Based on Severity *(p186)*
**1. Incipient caries**

* Best seen on smooth surfaces as a **'white spot'**. Histologically an apparently **intact surface layer** overlies **subsurface demineralization**.
* Many such lesions remineralize, so the lesion per se is **not an indication for restorative treatment**.

| Feature | Incipient caries (white spot) | Developmental enamel defect |
| :--- | :--- | :--- |
| Position | Near the gingival margin, where plaque collects | Away from the gingival margin |
| Shape | Related to plaque accumulation | Unrelated to plaque accumulation |
| Symmetry | Not necessarily symmetrical | Usually affects the contralateral tooth |
| On wetting | **Disappears** | **Persists** |

[NOTE: TOP p186 states the defect column and the wetting test; the first three entries of the caries column are the implied opposites.]

**2. Occult (hidden) caries**

* A lesion **not clinically diagnosed but detected only on radiographs**; nature, etiology and why it eludes clinical diagnosis are still unclear.
* Prevalence **0.8% in premolars at 14-15 years to 50% in 20 year olds (Seow 2000)**; increases with age.
* Aids: bitewing and OPG radiographs, fiber optic transillumination (FOTI), laser luminescence, electrical resistance method (ERM).
* Not associated with microorganisms different from those of other carious lesions.
* Usually seen with a **low caries rate**, suggesting increased fluoride exposure: fluoride encourages remineralization of the pit and fissure enamel while cavitation continues in dentin, so the lesion is masked by a relatively intact enamel surface. Hence **'fluoride bombs' or 'fluoride syndrome'**.
* Occult caries may originate as **pre-emptive defects** detectable only on radiographs (term as printed).

**3. Cavitation**

* At the dentinoenamel junction the process can spread to the pulp along the **dentinal tubules** and also laterally. Some sensitivity may be present; generally accompanied by cavitation detectable on the radiograph."""
            },
            {
                "title": "4. Classification II: TOP Reference by Progression and Chronology",
                "content": """### C. Based on Progression *(TOP Reference, p187; read from page image)*
| Type | Features |
| :--- | :--- |
| **Arrested caries** | With a shift in oral conditions even advanced lesions may arrest. Dentin shows marked **brown pigmentation and induration**: the so-called **'eburnation of dentin'** |
| **Recurrent / secondary caries** | Occurs **immediately next to a restoration**: poor adaptation allowing marginal leakage, or inadequate extension. Incomplete excavation may later appear as residual or recurrent caries |
| **Radiation caries** | Radiotherapy is frequently associated with **xerostomia**; decreased salivary secretion may lead to a **rampant form** of caries, showing the importance of saliva |

### D. Based on Chronology *(TOP Reference, p187-188)*
Caries incidence (new lesions occurring in a year) shows **three peaks: 4-8, 11-19 and 55-65 years**.

| Stage | Features |
| :--- | :--- |
| **Early childhood caries** | Two variants: **nursing caries** and **rampant caries**; the difference is primarily the involvement of the **mandibular incisors** in rampant caries |
| **Linear enamel caries (odontoclasia)** | Region of the **neonatal line of the maxillary anterior primary teeth**; the line is a metabolic defect due to the trauma of birth and may predispose to caries, with gross destruction of the labial surfaces |
| **Teenage (adolescent) caries** | Variant of rampant caries; teeth generally considered **immune** are involved. **Rapidly burrowing** type with a **small enamel opening**; a large pulp chamber causes early pulp involvement |
| **Adult caries** | Gingival recession and sometimes decreased salivary function due to atrophy; third peak at **55-60 years** (p188; the peak is given as 55-65 on p187). **Root and cervical caries** are more common |"""
            },
            {
                "title": "5. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Shafer calls caries irreversible**, yet incipient caries is often reversible *(TPD4 p501)*: say both.
* Simple = one, compound = two, complex = **more than two** surfaces *(TPD4 p503)*.
* Residual caries = left by mistake of the dentist; recurrent = next to a restoration *(TPD4 p501; TOP p187)*.
* **0.50 mm** separates Billings grade 2 from grade 3 *(TOP p187)*.
* Eburnation of dentin = **arrested caries** *(TOP p187)*.
* Fluoride bombs = **occult caries** *(TOP p186)*.
* Odontoclasia = neonatal line, maxillary primary anteriors *(TOP p187)*; an atypical form seen in Latin America and Asian countries *(TPD4 p503)*."""
            },
            {
                "title": "6. Must-Draw Diagram: Classification Tree",
                "content": """Draw a **classification tree** with 'Dental caries' at the top, the seven TPD4 bases on one side and the four TOP bases (site, severity, progression, chronology) on the other. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Incipient Caries versus Developmental Enamel Defect",
                "headers": ["Feature", "Incipient caries", "Enamel defect"],
                "rows": [
                    ["Position", "At plaque sites", "Away from the gingival margin"],
                    ["Shape", "Follows plaque accumulation", "Unrelated to plaque"],
                    ["Symmetry", "Not a feature", "Contralateral tooth usually affected"],
                    ["On wetting", "Disappears", "Persists"]
                ]
            },
            {
                "title": "Recurrent versus Residual versus Arrested Caries",
                "headers": ["Type", "Where or why", "Key sign"],
                "rows": [
                    ["Recurrent", "Next to a restoration; leakage or inadequate extension", "Secondary lesion"],
                    ["Residual", "Left by mistake or incomplete excavation", "Under the restoration"],
                    ["Arrested", "Shift in oral conditions", "Brown, indurated: eburnation"]
                ]
            }
        ],
        "must_draw": "Classification tree of dental caries showing the TPD4 bases (occurrence, speed, location, direction, age, surfaces) and the TOP bases (site, severity, progression, chronology).",
        "viva_questions": [
            "What does the word caries mean? (Answer: Latin for rot or decay; akin to the Greek 'ker', death [TPD4 p501].)",
            "Give Newbrun's definition. (Answer: A pathological process of localized destruction of tooth tissues by microorganisms, 1989 [TPD4 p501].)",
            "Give Shafer's definition. (Answer: An irreversible microbial disease of the calcified tissues of the teeth, characterized by demineralization of the inorganic portion and destruction of the organic substance of the tooth, which often leads to cavitation, 1993 [TPD4 p501].)",
            "Who defined caries through a flow of water dissolved ions? (Answer: Ostrom, 1980 [TOP p185].)",
            "What is residual caries? (Answer: Caries left due to mistake of the dentist [TPD4 p501].)",
            "Classify caries by number of surfaces. (Answer: Simple one, compound two, complex more than two [TPD4 p503].)",
            "What is backward caries? (Answer: The more extensive destruction is towards the DEJ with a small apex [TPD4 p503].)",
            "How do you differentiate incipient caries from hypoplasia clinically? (Answer: Position, shape, symmetry and wetting; the carious lesion disappears when wet [TOP p186].)",
            "Is a white spot an indication for restoration? (Answer: No, many remineralize [TOP p186].)",
            "What is occult caries? (Answer: A lesion not diagnosed clinically but detected only on radiographs [TOP p186].)",
            "Why the name fluoride bombs? (Answer: Fluoride remineralizes the fissure enamel while cavitation continues in dentin beneath it [TOP p186].)",
            "Who graded root caries? (Answer: Billings, 1986, four grades [TOP p187].)",
            "Difference between Billings grades 2 and 3? (Answer: Defect less than 0.50 mm versus cavitation greater than 0.50 mm [TOP p187].)",
            "What is eburnation of dentin? (Answer: Brown pigmentation and induration of arrested dentin caries [TOP p187].)",
            "What is odontoclasia? (Answer: Linear enamel caries at the neonatal line of maxillary primary anterior teeth [TOP p187].)",
            "Where is linear enamel caries reported? (Answer: In the primary dentition of children in Latin America and Asian countries [TPD4 p503].)",
            "Three peaks of caries incidence? (Answer: 4-8, 11-19 and 55-65 years [TOP p187].)"
        ]
    },
    # ------------------------------------------------------------------
    # TOPIC 2: EPIDEMIOLOGY AND DECLINE
    # ------------------------------------------------------------------
    {
        "id": "caries_ch38_epidemiology_decline",
        "title": "Epidemiology of Dental Caries and the Global Decline",
        "badge": "Short Note Model",
        "category": "Dental Caries",
        "reading_time": "11 min read",
        "key_points": [
            "Prehistoric DMF: lowest in Asiatic man (2.0), highest in Europeans (7.2) (TPD4 Reference, p503).",
            "Iron age to Medieval period: low caries, mostly occlusal; modern man at or just below the interproximal contacts (TPD4 p503).",
            "Prevalence lowest in Asian and African countries (0.5-1.7 DMF), highest in Americans and other Western countries (12-18 DMF) (TPD4 p504).",
            "Three global patterns: underdeveloped, newly industrialized or developing (rising), developed (falling) (TOP Reference, p188, p191).",
            "India: 70-80% affected; DMFT at 15-16 years about 4 rural and 5 urban (TOP p191).",
            "Earliest Indian study: Day et al 1940, Lahore, 750 subjects, 94.04% (TOP p191).",
            "Decline: fluoride toothpastes rated significant by 95%, water fluoridation 85%, better brushing 80% (TPD4 p522)."
        ],
        "clinical_pearl": "When asked why caries has declined, start with fluoride toothpaste: it carries the highest rating in the textbook table (95 significant, 5 non-significant), ahead of water fluoridation at 85 (TPD4 p522).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Short Notes (5 Marks each):** (a) Epidemiology of caries in India (*TPD4 questionnaire, p523*); (b) Reasons for the decline in dental caries (*TPD4 p523*); (c) Global patterns of caries.
* **Brief Answers (2 Marks each):** (1) What is the trend of caries in India? (*TOP p191*); (2) Average number of DMF teeth in rural India (*TOP p191*); (3) First national oral health survey; (4) Name four factors in the caries decline; (5) Caries site in ancient versus modern man."""
            },
            {
                "title": "2. History and World Pattern",
                "content": """### Caries Through History
* **TPD4 (p503):** no evidence of caries in the relatively few teeth found in skull fragments of **Pithecanthropus**. **TOP (p188):** a carious lesion **has been described** in Pithecanthropus, the Java man. *Keep both.*
* Fairly extensive decay in **Rhodesian man** (Neanderthal age) and the prehistoric European **Ofnet** race *(TPD4 p503)*; TOP reports only **occasional** caries in Neanderthal skulls *(p188)*.
* Prehistoric DMF: least in **Asiatic man 2.0**, most in **Europeans 7.2** *(TPD4 p503)*.
* Caries is linked with **progress of civilization** *(TPD4 p503)*; found in skulls of humans adopting **agriculture** *(TOP p188)*.
* For 2,000 years or more, from the beginning of the **Iron age to the Medieval period (1066-1500 AD)**, the level was very low and the commonest site was the **occlusal** surface; in modern man lesions are **at or just below the interproximal contact areas** *(TPD4 p503)*.
* **Sugar:** Nearchos, admiral of Alexander the Great, found in the Indus valley a rare and costly 'Indian salt' that tasted like honey; sugar spread from India to Persia and Arabia and is now the dental **arch criminal** *(TOP p188)*. Urban settlement with refined carbohydrates made caries highly prevalent.

### Prevalence by Region *(TPD4 p504)*
* Lowest **0.5-1.7 DMF** in Asian and African countries; highest **12-18 DMF** in the Americans and other Western countries. It varies greatly among and even within countries.

### Three Global Patterns *(TOP p188, p191)*
| Pattern | Where | Picture |
| :--- | :--- | :--- |
| **1. Underdeveloped** | Rural China, Africa, South America, underdeveloped Asian countries | Poor infrastructure, high mortality, almost no dental care; caries **higher in cities** than rural areas |
| **2. Newly industrialized or developing** | Taiwan, India, Chile, Uganda, Thailand | **Increasing** caries in children and adults: consumerism, urbanization, refined carbohydrates; care is urban, curative and palliative |
| **3. Developed** | Developed countries | Services plus a preventive and maintenance approach: **decreased DMFT**, more retained teeth |

### DMFT at 12 Years *(TOP p191)*
* DMFT declined remarkably at age 12 in most industrialized countries.
* **1.8-3.0:** Hong Kong, Thailand, USA, Australia, Singapore, Nigeria, United Kingdom.
* **3.3-4.8:** New Zealand, France, Sweden, Netherlands, Ireland, Finland, Norway, Denmark.
* Wall (1984): Australia rapidly approaching the **WHO target of 3 DMFT in the 12 year age group**.

### Table 5.2: Prevalence of Caries in Children Aged 12 *(TOP p189; Annual Statistics Mond 1987; read from page image)*
| Country | Year | DMF | Decayed | Missing | Filled |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Argentina | 1961 / 1985 | 4.5 / 3.2 | 3.2 / 2.0 | 1.0 / 0.2 | 0.3 / 1.0 |
| Australia | 1954-55 / 1981 | 0.3 / 2.9 | 4.8 / - | 1.1 / - | 3.4 / - |
| Bangladesh | 1979 / 1984 | 3.0 / 1.5 | 3.0 / 1.4 | 0.1 / 0.1 | 0.0 / 0.0 |
| Brazil | 1965 / 1980 | 7.2 / 7.3 | 5.6 / 4.7 | 0.5 / 0.8 | 0.0 / 0.8 |
| Canada | 1966-70 / 1984 | 11.1 / 3.3 | 3.2 / 0.5 | 1.0 / 0.5 | 1.0 / 1.6 |
| China | 1965 / 1985 | 0.1 / 0.4 | - / 0.4 | - / 0.0 | - / 0.0 |
| Ethiopia | 1983 / 1985 | 0.7 / 0.4 | 0.7 / - | - / - | - / - |
| India | 1965 / 1982 | 2.4 / 3.2 | 2.3 / - | 0.1 / - | 0.0 / - |
| Kenya | 1973 / 1985 | 1.7 / 0.2 | 1.4 / 0.2 | 0.3 / - | 0.0 / - |
| Nepal | 1983-84 / 1986 | 0.2 / 0.5 | 0.2 / 0.5 | 0.9 / 0.0 | 0.0 / 0.0 |
| South Africa | 1978-79 / 1982 | 3.6 / 3.2 | 2.5 / 1.9 | 1.0 / 0.7 | 0.0 / 0.6 |
| Sri Lanka | 1978 / 1983 | 2.1 / 1.9 | - / 1.7 | - / 0.1 | - / 0.1 |

[NOTE: values are as printed. Australia 1954-55 (DMF 0.3 against parts that add to 9.3) and Nepal 1983-84 (missing 0.9 against DMF 0.2) do not add up and are probably misprints.]"""
            },
            {
                "title": "3. Caries in India",
                "content": """### Overview *(TOP Reference, p191)*
* Consistently **increasing in prevalence and severity**, especially in children; **70-80%** suffer from it.
* Average decayed, missing and filled teeth at **15-16 years: about 4 rural, 5 urban**.
* Studies used point prevalence with no uniform criteria, so cross comparison is difficult.
* Earliest study: **Day et al (1940)**, 750 subjects from **Lahore**, 5-18 years, **94.04%**.
* **First national oral health survey planned in 1984** by the **Indian Dental Association**, to achieve WHO goals.

| Region | Trend |
| :--- | :--- |
| **North** | Increase at 5-6 years **except Punjab** (fluoride toothpastes and preventive programs); permanent dentition at 15 years declined |
| **East** | Urban Calcutta: increase in both dentitions |
| **South** | Increase in both dentitions; declining trend at **Manipal** (organized school health programs) |
| **West** | Urban Bombay: slight decrease but well above the WHO goal |

### Prevalence in Indian Children by Age *(TPD4 Reference, p504)*
| Age | Investigators, year, place: prevalence |
| :--- | :--- |
| **Below 5 years** | Sarkar and Chaudhary 1992 West Bengal 20.2; Sethi and Tandon 1996 Karnataka 65.5; Goyal et al 1997 Punjab 28.5 |
| **5-6 years** | Shourie 1941 Delhi 50.8; Chaudhary 1967 Lucknow 52.3; Tiwari and Chawla 1977 Chandigarh 70.6; Damle et al 1982 Haryana 74.0; Chopra 1985 Delhi 34.1; Gupta et al 1987 Karnataka 50.8; Sharma et al 1988 Shillong 88.33; Norboo et al 1998 Leh 74.6; Menon and Indushekhar 1999 Karnataka 2.56 |
| **12 years** | Shourie 1941 Delhi 54.8; Gill 1968 Lucknow 43.8; Damle et al 1982 Haryana 89.5; Tiwari et al 1985 Orissa 63.8; Sahoo et al 1986 Orissa 67.9; Chawla et al 1993 Chandigarh 31.4; Damle and Patel 1994 Bombay 80.1; Norboo et al 1998 Leh 47.7; Rodriguez and Damle 1998 Bombay 63.4; Menon and Indushekhar 1999 Karnataka 31.0; Singh et al 1999 Haryana 33.1 |

### Table 5.3: Prevalence in India *(TOP p190; read from page image)*
| Author, year | Age | Place | Prevalence (%) |
| :--- | :--- | :--- | :--- |
| Shourie K L 1941 | 7-13 | India | 55.50 |
| Kokil et al 1951 | - | Gujarat | 68.7 |
| Shegal 1960 | 4-18 | Bombay | 90 |
| Shiek 1960 | 5-19 | Bombay | 30.9 |
| Antia et al 1962 | 5-16 | Bombay | 2.57 (DMFT) |
| Dutta 1965 | - | Calcutta | 43.9 |
| Tewari 1977 | 6-16 | Chandigarh | 72.35 |
| Mishra et al 1979 | 5-16 | Behrampur | 60.4 |
| Sarkar 1979 | 6-16 | Calcutta | 99 |
| Dhar et al 1979 | - | Hazratbal | 30.62 |
| Nagaraja Rao 1980 | 5-15 | Udupi | 1.7 (DMF) |
| Kapoor 1980 | - | - | 49.1 |
| Singh et al 1981 | 5-13 | Patna | 50.3 |
| Saimbi et al 1983 | - | Lucknow | 60.4 |
| Chopra et al 1983 | 6-14 | Bombay | 63.27 |
| Vaish 1983 | - | Orissa | 48.60 |
| Gauba 1986 | 7-17 | Punjab | 87.5 |
| Navin and Tandon 1986 | 7-17 / 5-6 / 15-16 | Manipal | 82 / 71.11 / 67.11 |
| Jawadekar et al 1989 | 12 | Sirur | 52.4 |
| Borle et al 1990 | 4-20 | Wardha | 6.9 |
| Gangawar et al 1990 | 5-14 | Lucknow | 38.3 |
| Tandon and Paul 1992 | 6-11 | Manipal | 90.66 |
| Gaikwad et al 1993 | 5-15 | - | 57.89 boys, 45.2 girls |
| Damle 1994 | 12-16 | Bombay | 78.83 |
| Ramesh et al 1995 | 6-10 | Nashik | 64.0 |
| Singh et al 1997 | 12-16 | Haryana | 78-83 |
| Gopinath et al 1999 | 3-12 | Thiruvallur | 59.1 |

[NOTE: the first age printed for Navin and Tandon is smudged on the scan and appears to read 7-17.]

### Table 5.4: Preschool Children *(TOP p190; read from page image)*
| Author, year | Age | Place | Prevalence |
| :--- | :--- | :--- | :--- |
| Navin and Tandon 1986 | 5 years | Manipal | 71.11% |
| Virjee et al 1987 | 4-5 years | - | 65.0% |
| Ibrahim A 1992 | 3-5 years | - | 50% |
| Sethi and Tandon 1996 | 24-60 months | Udupi | 65.5% (19.44% nursing caries, 3.96% rampant caries) |"""
            },
            {
                "title": "4. Global Decline in Dental Caries",
                "content": """A marked reduction has occurred among children in most **industrialized countries**, with **and without** water fluoridation *(TPD4 Reference, p521)*. The full picture is hard to read because the background is multifactorial *(TPD4 p501)*.

### Reasons *(TPD4 p521-522)*
Widespread use of fluoride toothpastes; fluoride tablets and gels; fluoride rinsing programs; dietary fluoride supplements; increased dental awareness; availability of dental resources; decrease in sugar consumption; dental health education programs; oral prophylaxis; fissure sealants; preventive approach in practice; widespread use of antibiotics; changes in diagnostic criteria; herd immunity; as-yet-unknown factors.

### Rating of Each Factor *(TPD4 p522)*
| Factor | Significant | Non-significant |
| :--- | :--- | :--- |
| **Diet** | | |
| Change in diet leading to improved nutrition | 35 | 65 |
| Decrease in amount of sugar consumption | 20 | 80 |
| Reduced frequency of sugar consumption | 55 | 45 |
| Antimicrobial effects of diet additives | 0 | 100 |
| Use of sugar substitutes | 30 | 70 |
| **Fluorides** | | |
| Water fluoridation | 85 | 15 |
| Salt or milk fluoridation | 10 | 90 |
| **Fluoride toothpastes** | **95** | 5 |
| Fluoride tablets | 50 | 50 |
| Fluoride school programs | 40 | 60 |
| Fluoride applications by dentists | 35 | 65 |
| **Plaque** | | |
| Better brushing habits | 80 | 20 |
| Better professional removal | 50 | 50 |
| Better chemical plaque control | 10 | 90 |
| Use of antibiotics or other medicines | 5 | 95 |
| Change in composition or virulence of the oral microflora | 10 | 90 |
| **Miscellaneous** | | |
| Pit and fissure sealants | 25 | 75 |
| Better dental materials | 40 | 60 |
| Better training of dentists | 10 | 90 |
| Better instrumentation | 30 | 70 |

### Five Groups of Reasons *(TOP Fig. 5.2, p188; read from page image)*
| Group | Items |
| :--- | :--- |
| **Fluoride** | In water, toothpaste, varnish, gels, foods, in school |
| **Diet** | Improved nutrition, decreased amount and frequency of sugar, antimicrobial additives |
| **Plaque control** | Better home care, better professional care, chemical control, antibiotics, changes in microflora |
| **Saliva** | Changes in properties, secretion rate, buffer capacity, immunoglobulin content, agglutinins, volume |
| **Dentist / dental materials** | Better dentists, better dental materials, fissure sealants |"""
            },
            {
                "title": "5. High-Yield Viva Pearls & Rapid Review",
                "content": """* Ancient man: **occlusal** caries; modern man: **interproximal** *(TPD4 p503)*.
* WHO target quoted: **3 DMFT at 12 years** *(TOP p191)*.
* The two exceptions to the rise in India: **Punjab** and **Manipal** *(TOP p191)*.
* **Catch question:** did caries fall only where water was fluoridated? No, also in countries without such programs *(TPD4 p521)*.
* **Catch question:** frequency or amount of sugar? Frequency was rated 55, amount only 20 *(TPD4 p522)*."""
            },
            {
                "title": "6. Must-Draw Diagram: Reasons for the Caries Decline",
                "content": """Draw a **horizontal bar chart** of the leading factors with their significance ratings, grouped as fluoride, plaque, diet and miscellaneous. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Ancient versus Modern Caries",
                "headers": ["Feature", "Iron age to Medieval", "Modern man"],
                "rows": [
                    ["Level", "Very low", "High with civilization"],
                    ["Commonest site", "Occlusal surface", "At or just below the interproximal contacts"]
                ]
            },
            {
                "title": "Developing versus Developed Countries",
                "headers": ["Feature", "Developing", "Developed"],
                "rows": [
                    ["Trend", "Increasing", "Decreasing DMFT"],
                    ["Diet", "Rising refined carbohydrates", "Reduced sugar frequency"],
                    ["Care", "Urban, curative and palliative", "Preventive and maintenance"]
                ]
            }
        ],
        "must_draw": "Bar chart of the factors behind the global caries decline with their significance ratings: fluoride toothpaste 95, water fluoridation 85, better brushing 80, sugar frequency 55.",
        "viva_questions": [
            "Prehistoric DMF range? (Answer: Asiatic man 2.0 to Europeans 7.2 [TPD4 p503].)",
            "Commonest caries site before the modern era? (Answer: Occlusal surface [TPD4 p503].)",
            "Which countries have the lowest prevalence? (Answer: Asian and African, 0.5-1.7 DMF [TPD4 p504].)",
            "Highest prevalence? (Answer: Americans and other Western countries, 12-18 DMF [TPD4 p504].)",
            "How many global patterns of caries? (Answer: Three [TOP p188].)",
            "What proportion of Indians suffer from caries? (Answer: 70-80% [TOP p191].)",
            "Average DMFT at 15-16 years in India? (Answer: About 4 rural and 5 urban [TOP p191].)",
            "Earliest Indian caries study? (Answer: Day et al 1940, Lahore, 94.04% [TOP p191].)",
            "When and by whom was the first national oral health survey planned? (Answer: 1984, Indian Dental Association [TOP p191].)",
            "WHO target quoted for 12 year olds? (Answer: 3 DMFT [TOP p191].)",
            "Factor rated highest for the decline? (Answer: Fluoride toothpastes, 95 [TPD4 p522].)",
            "Rating of water fluoridation? (Answer: 85 significant, 15 non-significant [TPD4 p522].)",
            "Factor rated zero? (Answer: Antimicrobial effects of diet additives [TPD4 p522].)",
            "What did Nearchos find? (Answer: Indian salt that tasted like honey, i.e. sugar [TOP p188].)"
        ]
    },
    # ------------------------------------------------------------------
    # TOPIC 3: THEORIES
    # ------------------------------------------------------------------
    {
        "id": "caries_ch38_theories",
        "title": "Theories of Dental Caries",
        "badge": "Long Essay Model",
        "category": "Dental Caries",
        "reading_time": "9 min read",
        "key_points": [
            "Twelve theories: worm, humoral, vital, chemical, parasitic, chemoparasitic, proteolytic, proteolysis-chelation, sulfatase, complexing and phosphorylation, sucrose-chelation, autoimmunity (TPD4 Reference, p504-506).",
            "Legend of the Worm: Sumerian text, about 5000 BC (TPD4 p504).",
            "Chemical theory: Robertson 1835, acid from fermentation of food, no organisms (TPD4 p504).",
            "Miller 1889, Berlin: chemoparasitic theory, two stages, decalcification then dissolution of the softened residue (TPD4 p505).",
            "Proteolytic theory: Gottlieb 1947, Frisbie and Nuckolls 1947, Pincus 1950; slightly alkaline pH (TPD4 p505).",
            "Proteolysis-chelation: Schatz et al 1955 (TPD4 p505).",
            "Sulfatase theory: Pincus 1950, sulfuric acid (TPD4 p506).",
            "Sucrose-chelation: Egglers-Lura 1967, ionized calcium saccharate; autoimmunity: Burch and Jackson, odontoblasts as target cells (TPD4 p506).",
            "Miller's theory cannot explain specific sites, smooth surface initiation, caries-free populations or arrested caries (TPD4 p505)."
        ],
        "clinical_pearl": "One question separates the theories: which goes first, mineral or matrix? Miller says acid removes mineral first; the proteolytic group says the organic matrix goes first; Schatz says both together through chelation.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe the theories of dental caries. (*TPD4 questionnaire, p523*)
* **Short Notes (5 Marks each):** (a) Miller's chemoparasitic theory; (b) Proteolysis-chelation theory; (c) Proteolytic theory.
* **Brief Answers (2 Marks each):** (1) Legend of the Worm; (2) Humoral theory; (3) Vital theory; (4) Sulfatase theory; (5) Miller's summary of dental decay; (6) Sucrose-chelation theory; (7) Autoimmunity theory; (8) Drawbacks of Miller's theory."""
            },
            {
                "title": "2. Early Theories",
                "content": """Evidence of caries in Homo sapiens exists since **Paleolithic** times *(TPD4 Reference, p504)*.

### 1. Legend of the Worm *(p504)*
* Earliest reference to tooth decay and toothache: an ancient **Sumerian** text from a city in the Euphrates Valley of the lower Mesopotamian era, about **5000 BC**.
* Remedy: "Mix beer, the plant sa-kil-bir and oil together, repeat thereon the incantation thrice and put it on the tooth."
* Chinese and Egyptians used **fumigation**, burning leeks, onions and hyoscyamus.

### 2. Humoral Theory *(p504)*
* Greek physicians. Four elemental humors: **blood, phlegm, black bile, yellow bile**; imbalance results in disease.
* **Galen:** 'dental caries was produced by internal action of acid and corroding humors'.
* Cure: local or general medicaments, and strengthening of the teeth with astringents and tonic remedies.

### 3. Vital Theory *(p504)*
* Hippocrates, Celsius (as printed), Galen and physicians of the middle ages saw teeth as an integral part of the body.
* Advanced towards the **end of the 18th century**: tooth decay originated, **like bone gangrene, from within the tooth itself**.

### 4. Chemical Theory *(p504)*
* **Robertson (1835):** decay is caused by **acid formed by fermentation of food particles** around teeth. Fermentation was considered nonvital, so microorganisms were not recognized.

### 5. Parasitic Theory *(p504-505)*
* Ended the vital theory. **Erdl (1843)** described **filamentous parasites** in the membrane removed from teeth.
* **Antonie van Leeuwenhoek:** early microscopy of scrapings; saw in the white matter between his molars, mixed with rain-water, "many small living animalcules in the said matter, which moved very prettily"."""
            },
            {
                "title": "3. Miller's Chemoparasitic Theory (1889)",
                "content": """**Miller**, an American at the **University of Berlin**, published "Die Mikroorganismen der Mundhohle" in **1889**, joining the acid and microorganism ideas. **Pasteur** had discovered that microorganisms convert sucrose to **lactic acid** *(TPD4 Reference, p505)*.

### Steps
1. Microorganisms of the mouth, by secretion of enzymes or by their own metabolism, **degrade fermentable carbohydrate to form acids**.
2. Carbohydrate lodged between and on tooth surfaces is the **source of the acid**, which demineralizes the lime salts of the tooth.
3. **Enamel** is destroyed by the acid; the disintegrated enamel is then **mechanically removed by mastication**.
4. After penetration of enamel, **dentin** dissolves in the same manner, organisms penetrating along the **dentinal tubules**.
5. Final breakdown of dentin results from **proteolytic enzymes** that digest the organic part and form a cavity.

### Conclusions
* Caries is **not caused by a single species** but by multiple microbial activities: acid production and protein degradation.

> **Miller's summary:** "Dental decay is a chemoparasitic process consisting of two stages: decalcification or softening of the tissues and dissolution of softened residue." *(TPD4 Reference, p505)*

### Critique of the Theory *(TPD4 Reference, p505)*
1. Unable to explain the **predilection of specific sites** on the tooth.
2. The initiation of caries on **smooth surfaces** is not accounted for.
3. Does not explain why **some populations are caries free**.
4. The phenomenon of **arrested caries** is not explained.
5. The concept of **tooth resistance**, while logical, did not have any experimental support."""
            },
            {
                "title": "4. Later Theories",
                "content": """### 7. Proteolytic Theory *(TPD4 Reference, p505)*
* **Gottlieb (1947), Frisbie, Nuckolls (1947), Pincus (1950).**
* Basis: surface coverings in grooves and pits are organic; enamel contains a small but significant organic part; lesions are **pigmented**, interpreted **without evidence** as proteolysis.
* Lesions start by proteolytic activity at a **slightly alkaline pH**, with depolymerization and liquefaction of the organic matrix of enamel.
* **Gottlieb:** microorganisms invade the **organic pathways** of enamel; subsequently the inorganic salts are dissolved by **acidogenic bacteria**.

### 8. Proteolysis-Chelation Theory *(p505)*
* **Schatz et al (1955).** Simultaneous microbial degradation of organic components (**proteolysis**) and dissolution of minerals by **chelation**.
* Initial bacterial and enzymatic proteolytic action on the organic matter **without preliminary demineralization**, releasing **complexing agents**: amino acids, polyphosphates, organic acids. These dissolve the crystalline apatite.

**Critique of the theory** *(TPD4 Reference, p505-506)*

1. The infecting streptococcus **could not hydrolyze gelatin, casein, collagen or chondritin** (as printed). Proteolysis of the organic matrix of dentin may occur **after** demineralization, but there is no satisfactory evidence that the **initial attack on enamel** is proteolytic.
2. **Gnotobiotic studies:** caries can occur in the **absence of proteolytic organisms**.
3. Chemical analysis of early enamel lesions shows a **rise in nitrogen content** and a **fall in specific gravity**, indicating persistence or increase in organic matter.

### 9. Sulfatase Theory *(p506)*
* **Pincus (1950):** bacterial **sulfatase** hydrolyzes the 'mucoitinsulfate' of enamel and the **chondroitin sulfate** of dentin producing **sulfuric acid**, which decalcifies.

### 10. Complexing and Phosphorylation Theory *(p506)*
* Plaque bacteria take up phosphate during aerobic and anaerobic glycolysis and polyphosphate synthesis.
* High phosphate use disturbs the local phosphate equilibrium: **loss of inorganic phosphate from enamel**. Soluble calcium complexing compounds cause further disintegration.

### 11. Sucrose-Chelation Theory *(TPD4 Reference, p506)*
* **Egglers-Lura (1967):** **sucrose itself**, not the acid derived from it, can dissolve enamel by forming an **ionized calcium saccharate**.
* Calcium saccharate and calcium complexing intermediaries require **inorganic phosphate**, which is subsequently removed from the enamel by **phosphorylating enzymes**.

### 12. Autoimmunity Theory *(TPD4 Reference, p506)*
* **Burch and Jackson** analyzed caries epidemiologic data: **genes, partly inherited and partly mutational**, determine whether a site on a tooth is at risk.
* **Odontoblasts** may be the target cells, which would change the resistance of the enamel to acid attack.

[NOTE: these two theories and both critiques are only in the 4th edition; the list in its own 'Points to Remember' (p522) still stops at the first ten.]"""
            },
            {
                "title": "5. High-Yield Viva Pearls & Rapid Review",
                "content": """* Dates in order: 5000 BC worm, 1835 Robertson, 1843 Erdl, 1889 Miller, 1947 Gottlieb, 1950 Pincus, 1955 Schatz, 1967 Egglers-Lura *(TPD4 p504-506)*.
* **Pincus appears twice:** proteolytic and sulfatase *(TPD4 p505-506)*.
* Miller's final breakdown of dentin is by **proteolytic enzymes**, not acid *(TPD4 p505)*.
* **Catch question:** which theory needs no acid pH to start? Proteolytic, slightly alkaline *(TPD4 p505)*.
* **Catch question:** which theory blames sucrose without acid? Sucrose-chelation, Egglers-Lura *(TPD4 p506)*.
* Best argument against a proteolytic start: gnotobiotic caries without proteolytic organisms *(TPD4 p506)*."""
            },
            {
                "title": "6. Must-Draw Diagram: Timeline of Theories",
                "content": """Draw a **timeline** from the Legend of the Worm to Schatz with author, year and a two-word mechanism, and a three-step strip of Miller's theory. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Chemoparasitic versus Proteolytic versus Proteolysis-Chelation",
                "headers": ["Feature", "Chemoparasitic", "Proteolytic", "Proteolysis-chelation"],
                "rows": [
                    ["Author", "Miller 1889", "Gottlieb 1947 and others", "Schatz et al 1955"],
                    ["First attacked", "Inorganic part", "Organic matrix", "Both simultaneously"],
                    ["Agent", "Acid from carbohydrate", "Proteolytic enzymes", "Proteolysis plus chelating agents"],
                    ["pH", "Acid", "Slightly alkaline", "No preliminary demineralization"]
                ]
            }
        ],
        "must_draw": "Timeline of the twelve theories of caries with author and year, and a three-step strip of Miller's chemoparasitic theory (carbohydrate, acid, decalcification then dissolution).",
        "viva_questions": [
            "Earliest reference to toothache? (Answer: Sumerian Legend of the Worm, about 5000 BC [TPD4 p504].)",
            "Name the four humors. (Answer: Blood, phlegm, black bile, yellow bile [TPD4 p504].)",
            "What does the vital theory state? (Answer: Decay originates from within the tooth itself, like bone gangrene [TPD4 p504].)",
            "Who proposed the chemical theory? (Answer: Robertson, 1835 [TPD4 p504].)",
            "Who described filamentous parasites on teeth? (Answer: Erdl, 1843 [TPD4 p504].)",
            "Who saw animalcules in tooth scrapings? (Answer: Antonie van Leeuwenhoek [TPD4 p504-505].)",
            "Year and place of Miller's work? (Answer: 1889, University of Berlin [TPD4 p505].)",
            "Two stages of Miller's theory? (Answer: Decalcification or softening of the tissues, and dissolution of the softened residue [TPD4 p505].)",
            "What did Pasteur contribute? (Answer: Microorganisms mediate conversion of sucrose to lactic acid [TPD4 p505].)",
            "Does Miller blame one organism? (Answer: No, multiple microbial activities [TPD4 p505].)",
            "Who proposed the proteolytic theory? (Answer: Gottlieb 1947, Frisbie and Nuckolls 1947, Pincus 1950 [TPD4 p505].)",
            "Who proposed proteolysis-chelation? (Answer: Schatz et al, 1955 [TPD4 p505].)",
            "Name the complexing agents. (Answer: Amino acids, polyphosphates and organic acids [TPD4 p505].)",
            "Which acid is formed in the sulfatase theory? (Answer: Sulfuric acid [TPD4 p506].)",
            "Give the drawbacks of Miller's theory. (Answer: It does not explain specific sites, smooth surface caries, caries-free populations or arrested caries, and tooth resistance lacked experimental support [TPD4 p505].)",
            "Evidence against proteolysis-chelation? (Answer: The streptococcus cannot hydrolyze gelatin, casein or collagen; gnotobiotic caries occurs without proteolytic organisms; nitrogen rises in early lesions [TPD4 p505-506].)",
            "What is the sucrose-chelation theory? (Answer: Egglers-Lura 1967: sucrose itself dissolves enamel as ionized calcium saccharate [TPD4 p506].)",
            "Who proposed the autoimmunity theory? (Answer: Burch and Jackson: genes decide the site at risk, odontoblasts may be the target cells [TPD4 p506].)",
            "What is lost in the complexing and phosphorylation theory? (Answer: Inorganic phosphate from enamel [TPD4 p506].)"
        ]
    },
    # ------------------------------------------------------------------
    # TOPIC 4: CURRENT CONCEPT AND STEPHAN CURVE
    # ------------------------------------------------------------------
    {
        "id": "caries_ch38_current_concept_stephan",
        "title": "Current Concept of Dental Caries and the Stephan Curve",
        "badge": "Long Essay Model",
        "category": "Dental Caries",
        "reading_time": "10 min read",
        "key_points": [
            "Keyes and Jordan 1960: host, agent and environmental influences (TPD4 Reference, p506).",
            "Newbrun 1982 added the secondary factors that influence the rate of progression (TPD4 p506).",
            "Orland 1954: 22 germ-free rats caries free; 38 of 39 control rats developed caries (TPD4 p507).",
            "Fitzgerald 1968: four conclusions; organisms are a prerequisite (TPD4 p507).",
            "Caries is an imbalance of the demineralization-remineralization cycle (TPD4 p507).",
            "Stephan curve (Stephan and Miller 1944): resting pH 6-7, rapid fall, critical pH about 5.5, recovery in 30-60 minutes (TPD4 p508)."
        ],
        "clinical_pearl": "Tell parents that every snack restarts the clock: the plaque needs 30 to 60 minutes to recover, so a snack taken before the pH climbs back above 5.5 cancels the repair period (TPD4 p508-509).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Explain the current concept of dental caries. (*TPD4 questionnaire, p523*)
* **Short Notes (5 Marks each):** (a) Stephan's curve with its applicability in daily routine (*TPD4 p523*); (b) Demineralization-remineralization cycle (*TPD4 p523*); (c) Keyes model.
* **Brief Answers (2 Marks each):** (1) Critical pH; (2) Resting plaque pH; (3) Orland's experiment; (4) Fitzgerald's conclusions; (5) Four landmarks of the Stephan curve."""
            },
            {
                "title": "2. Epidemiological Model and Determinants",
                "content": """### Keyes Model *(TPD4 Reference, p506-507)*
Disease is due to interplay of **three primary factors (Keyes and Jordan, 1960)**: the **host**, the **agent** or recruiting factor, and **environmental influences**.

| Factor | In caries | Role |
| :--- | :--- | :--- |
| **Host** | The tooth, a susceptible tissue | Target tissue; its resistance determines the overall effect of the attack |
| **Agent** | Cariogenic microflora, localized to specific sites | Produces the substances that destroy the inorganic part and then break down the organic moieties |
| **Substrate** | Suitable local substrate | Nutrition and energy that let the flora colonize, grow and metabolize |

**Newbrun (1982):** many **secondary factors** also influence the **rate of progression** *(p506)*. In Fig. 38.12 the three circles sit inside a ring of **saliva**: flow rate, pH, buffering capacity and composition *(read from page image)*.

### Determinants of Dental Caries *(TPD4 p509; read from page image)*
| Primary factor | Secondary factors | Bacterial metabolite | Mechanism | Role |
| :--- | :--- | :--- | :--- | :--- |
| **Plaque** | Oral hygiene; oral flora; saliva (pH, composition, flow, buffer); fluoride in plaque; diet; transmissibility | Organic acids | Dissolve ... organic phase (as printed) | Major |
| **Substrate** | Type of carbohydrates; chemical composition of food; physical characteristics of food; oral clearance; frequency of eating; sugar intake and frequency | Chelators | Bind calcium ions | Minor |
| | | Proteolytic enzymes | Breakdown of organic matrix | Major in dentinal caries |
| **Tooth** | Fluoride concentration; carbonate and citrate level; age; morphology; trace elements; nutrition; saliva; composition of enamel | - | - | Major |

[NOTE: 'dissolve organic phase' for organic acids is as printed; the chapter text elsewhere says acids dissolve the inorganic components.]

### Proof That Bacteria Are Essential *(TPD4 p507)*
**Orland (1954), University of Chicago:** germ-free animals (cesarean delivery, sterile isolator, sterile food).

* **22 germ-free rats** on a cariogenic diet: **caries free**.
* **39 control rats** on the same diet in a conventional environment: **38 developed lesions**.

**Fitzgerald (1968) concluded:**

1. Microorganisms are a **prerequisite** for caries initiation.
2. A **single type** of organism is capable of inducing caries.
3. Ability to produce acid is a prerequisite, but **not all acid-producing organisms are cariogenic**.
4. Organisms **vary greatly in their capacity (virulence)** to induce caries."""
            },
            {
                "title": "3. Demineralization-Remineralization Concept",
                "content": """* Caries is **not the result of a single acid attack**; it is the outcome of an **imbalance in the demineralization-remineralization cycle** operating continuously in the oral cavity *(TPD4 Reference, p507)*.
* Factors are either **caries promoting** (demineralization) or **caries inhibiting** (remineralization). All are present in every mouth in **different proportions**, which sets the direction of the cycle.

### The Caries Evolution *(Fig. 38.13, TPD4 p507; read from page image)*
Caries process plotted against time:

**Adhesion -> colonization -> de- and remineralization -> white spot -> enamel lesion -> dentin lesion -> pulpal lesion**

| Stage of action | Applies to |
| :--- | :--- |
| **Prevention** | Colonization and de/remineralization, before a cavity |
| **Diagnosis** | De/remineralization, white spot and enamel lesion |
| **Restoration** | Once a cavity exists: dentin and pulpal lesions |"""
            },
            {
                "title": "4. Stephan Curve",
                "content": """### Background *(TPD4 Reference, p507-508)*
* 1940s: **Dr Robert Stephan**, US Public Health Service, suggested a continuous change in salivary pH after foods and beverages, especially fermentable carbohydrates.
* The curve was published by **Stephan and Miller in 1944**: the fall in pH following a glucose rinse.

### Method
1. Subjects: caries-free, caries-inactive, or various degrees of caries activity.
2. No brushing for **3 to 4 days**; plaque pH measured on the **labial surfaces of anterior teeth**.
3. Rinse with **10 mL of 10 percent glucose for 10 seconds**.
4. pH read at intervals until it returned to the original value.

### Four Landmarks *(p508)*
| Landmark | Value | Explanation |
| :--- | :--- | :--- |
| **1. Resting plaque pH** | **6 to 7** | Plaque not exposed to fermentable carbohydrate for about **2 hours**; stable for long periods, but antibiotics may alter it |
| **2. Rapid fall** | - | Faster with more acidogenic, aciduric bacteria; sucrose is metabolized quickly, starch diffuses slowly and must be broken down; buffering capacity of unstimulated saliva; **less dense plaque** falls more slowly since saliva and oxygen penetrate it |
| **3. Critical pH** | **About 5.5 for enamel** | See definition below |
| **4. Recovery** | **30 to 60 minutes** to about **6.3-7.0** | Depends on salivary buffering, whether carbohydrate remains, and diffusion of acids from plaque into saliva or teeth |

> **Critical pH:** "The critical pH is the pH at which saliva no longer remains saturated with calcium and phosphate, thereby permitting the hydroxyapatite in dental enamel to dissolve. It is the highest pH at which there is a net loss of enamel from the teeth, which is generally accepted to be about 5.5 for enamel." *(TPD4 Reference, p508)*

* The **caries-active** group had a **significantly lower** plaque pH than the caries-free group. On the graph (Fig. 38.14) the active group stays **below 5.5 throughout** the hour (about 4.6 at 10 min to 5.3 at 50 min), while sound and inactive groups recover above 6.

### Application in Daily Life *(Fig. 38.15, p508-509)*
1. **Flat part** = resting pH.
2. **First dip** = after breakfast; more fermentable carbohydrate gives a steeper and lower fall.
3. Below the critical pH, saliva is unsaturated and the balance shifts to **demineralization**; buffering and the washing action of saliva raise the pH, and above critical pH **remineralization** starts.
4. **Snacks between lunch and dinner**, before recovery, drop the pH again and prevent repair: the harm of **frequent snacking**.
5. **Rinsing or brushing after dinner** flushes acid, lowers the microbial load and removes food reservoirs: **steeper rise**, shorter acid attack.
6. Conclusion: factors keeping pH **above** critical are caries protective; those lowering it below are caries promoting."""
            },
            {
                "title": "5. High-Yield Viva Pearls & Rapid Review",
                "content": """* Keyes = three circles; Newbrun = secondary factors *(TPD4 p506-507)*.
* Numbers: **22 / 0**, **39 / 38** in Orland's rats *(TPD4 p507)*.
* 10 mL, 10 percent, 10 seconds: the three tens of the Stephan rinse *(TPD4 p508)*.
* **Catch question:** salivary or plaque pH? The text says the curve reflects the fall in salivary pH, but the measurement was of **plaque** pH on labial surfaces *(TPD4 p507-508)*.
* **Catch question:** are all acid producers cariogenic? No *(TPD4 p507)*."""
            },
            {
                "title": "6. Must-Draw Diagram: Keyes Circles and Stephan Curve",
                "content": """Draw the **three overlapping circles** (host, agent, substrate) with caries at the centre, and beside it the **Stephan curve** with resting pH, rapid fall, the critical pH line at 5.5 and recovery at 30-60 minutes. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Keyes versus Newbrun",
                "headers": ["Feature", "Keyes and Jordan 1960", "Newbrun 1982"],
                "rows": [
                    ["Factors", "Three primary: host, agent, environment", "Adds many secondary factors"],
                    ["Explains", "Initiation and progression", "Rate of progression"]
                ]
            },
            {
                "title": "Caries-Free versus Caries-Active Stephan Response",
                "headers": ["Feature", "Caries free", "Caries active"],
                "rows": [
                    ["Plaque pH after glucose", "Higher", "Significantly lower"],
                    ["Position against 5.5", "Recovers above it", "Stays below it for the hour on the graph"]
                ]
            }
        ],
        "must_draw": "Keyes' three overlapping circles with caries at the centre, and the Stephan curve labelled with resting pH, rapid fall, critical pH 5.5 and recovery at 30-60 minutes.",
        "viva_questions": [
            "Three primary factors of the Keyes model? (Answer: Host, agent and environmental influences [TPD4 p506].)",
            "What did Newbrun add? (Answer: Secondary factors influencing the rate of progression, 1982 [TPD4 p506].)",
            "Who proved bacteria are necessary for caries? (Answer: Orland, 1954, germ-free rats [TPD4 p507].)",
            "Orland's results? (Answer: 22 germ-free rats caries free; 38 of 39 controls had caries [TPD4 p507].)",
            "Name Fitzgerald's four conclusions. (Answer: Organisms are a prerequisite; one type can induce caries; acid production is needed but not all acid producers are cariogenic; virulence varies [TPD4 p507].)",
            "Who published the Stephan curve and when? (Answer: Stephan and Miller, 1944 [TPD4 p507].)",
            "What rinse was used? (Answer: 10 mL of 10 percent glucose for 10 seconds [TPD4 p508].)",
            "Resting plaque pH? (Answer: Between 6 and 7, about 2 hours after carbohydrate [TPD4 p508].)",
            "Critical pH of enamel? (Answer: About 5.5 [TPD4 p508].)",
            "Time to recover? (Answer: 30 to 60 minutes [TPD4 p508].)",
            "Why does starch lower pH slowly? (Answer: Large molecules diffuse slowly and must be broken down first [TPD4 p508].)",
            "Why is dense plaque worse? (Answer: Buffering saliva and oxygen cannot penetrate it [TPD4 p508].)",
            "Why is frequent snacking harmful? (Answer: pH falls again before rising above critical, so remineralization is prevented [TPD4 p509].)",
            "Sequence of caries evolution? (Answer: Adhesion, colonization, de- and remineralization, white spot, enamel, dentin and pulpal lesion [TPD4 p507].)"
        ]
    },
    # ------------------------------------------------------------------
    # TOPIC 5: HISTOPATHOLOGY
    # ------------------------------------------------------------------
    {
        "id": "caries_ch38_histopathology",
        "title": "Histopathology of Enamel and Dentinal Caries",
        "badge": "Long Essay Model",
        "category": "Dental Caries",
        "reading_time": "8 min read",
        "key_points": [
            "Smooth surface enamel lesion: cone with its base on the enamel surface and apex toward the dentin (TPD4 Reference, p509).",
            "Enamel zones from the advancing front: translucent, dark, body, surface (TPD4 p510).",
            "Pore volumes: normal 0.1%, translucent 1%, dark 2-4%, body 5% at the periphery to 25% (TPD4 p510).",
            "Dark zone is the positive zone, due to micropores that stay filled with air (TPD4 p510).",
            "Surface zone: 1-10% mineral loss, negative birefringence (TPD4 p510).",
            "Dentin zones: decomposed dentin, bacterial invasion, demineralization, dentinal sclerosis, fatty degeneration (TPD4 p511)."
        ],
        "clinical_pearl": "A radiographically detectable initial enamel lesion already shows the process penetrating to the underlying dentin, though bacteria have not yet invaded it (TPD4 p509).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Histopathology of enamel and dentinal caries. (*TPD4 questionnaire, p523*)
* **Short Notes (5 Marks each):** (a) Zones of enamel caries; (b) Zones of dentinal caries.
* **Brief Answers (2 Marks each):** (1) Translucent zone; (2) Dark zone; (3) Surface zone; (4) Liquefaction foci; (5) Dentinal sclerosis.

**Why learn it?** Histopathology helps in detecting and diagnosing the lesion; the **shape of the lesion** is fundamental to the **design of cavity preparations** *(TPD4 Reference, p509)*."""
            },
            {
                "title": "2. Enamel Caries: Shape and Zones",
                "content": """### Shape *(TPD4 Reference, p509)*
* Smooth surface lesion is **conical**: broad **base on the enamel** surface, **apex toward the dentin**.
* At the enamel-dentin junction it **spreads laterally**, undermining normal enamel.

### Four Zones, from the Advancing Front *(p510)*
| Zone | Position | Pore volume or mineral loss | Key features |
| :--- | :--- | :--- | :--- |
| **1. Translucent** | Advancing front | About **1%** (normal **0.1%**) | First discernible breakdown; **not a consistent feature**, seen only in longitudinal ground sections; pores at junction sites such as prism boundaries; preferential loss of **acid-labile carbonate and magnesium** with calcium and phosphate; no evidence that organic material is removed |
| **2. Dark** | Deep to the body, just superficial to the translucent zone | **2-4%** | **Molecular sieving**: micropores remain filled with air; brown discoloration; birefringence reverses from negative to **positive: the 'positive zone'** |
| **3. Body** | Deep to the surface layer | Minimum **5% at the periphery**; **25%** even in a small subclinical lesion | Markedly **radiolucent**; enhanced **striae of Retzius** and cross-striations; positively birefringent, i.e. significant mineral loss |
| **4. Surface** | Outermost | Mineral loss about **1-10%** | Apparently **intact** enamel over subsurface demineralization; zone of **negative birefringence** superficial to the positively birefringent body |

### Birefringence, X-ray Appearance and Mineral Loss *(TPD4 Reference, p511)*
| Zone | Birefringence | X-ray | Mineral loss (%) |
| :--- | :--- | :--- | :--- |
| **Translucent** | Negative | Opaque | **1.2** |
| **Dark** | Positive | Opaque | **6** |
| **Body of lesion** | Positive | Lucent | **24** |
| **Surface layer** | Negative | Opaque | **10** |

[NOTE: this table gives mineral loss; the zone table above it gives pore volume. The text puts surface zone loss at 1-10%, the table at 10%.]

[NOTE: the thickness of the surface zone is printed as "20 to 100 mm"; micrometres are almost certainly meant (TPD4 p510).]"""
            },
            {
                "title": "3. Dentinal Caries: Five Zones",
                "content": """From the lesion **inward to normal dentin** *(TPD4 Reference, p510-511)*:

| Zone | Features |
| :--- | :--- |
| **1. Decomposed dentin** | Outermost; formed when liquefaction foci **coalesce** |
| **2. Bacterial invasion** | **Most noticeable change**; tubule lumen distended, ballooned or dilated: **liquefaction foci** |
| **3. Demineralization** | Narrow zone next to the sclerosed dentin, affecting the **intertubular matrix** |
| **4. Dentinal sclerosis** | Identical to the **translucent zone**; presumably an attempt to **block** the advancing lesion |
| **5. Fatty degeneration** | Innermost |

### Points to Add
* Zones are discrete only in **slowly advancing** lesions; probably **passive changes** imparted by the invading microorganisms and demineralization.
* **Acute** lesion: rapid decomposition and demineralization. **Chronic** lesion: typical changes in the degree of mineralization beneath the demineralized zone.
* Occlusion of tubules in the demineralized and sclerotic zones is probably **reprecipitation of crystalline material** dissolved during caries.
* Also seen: **clefts** at right angles to tubules or following the **contour lines of Owen**, and **dead tracts**."""
            },
            {
                "title": "4. High-Yield Viva Pearls & Rapid Review",
                "content": """* Pore volume ladder: **0.1, 1, 2-4, 5-25 percent** *(TPD4 p510)*.
* Positive birefringence: **dark zone and body**; negative: **surface zone** (and normal enamel) *(TPD4 p510)*.
* Mineral loss ladder: translucent **1.2**, dark **6**, surface **10**, body **24** percent; only the body is radiolucent *(TPD4 p511)*.
* Order in dentin: "**D**ecomposed, **B**acteria, **D**emineralized, **S**clerosed, **F**atty" *(TPD4 p511)*.
* **Catch question:** which enamel zone may be absent? Translucent *(TPD4 p510)*.
* **Catch question:** is translucent zone of dentin the same as that of enamel? No: in dentin it is **sclerosis** (zone 4), in enamel the first breakdown *(TPD4 p510-511)*."""
            },
            {
                "title": "5. Must-Draw Diagram: Zones of Enamel and Dentin Caries",
                "content": """Draw the **enamel cone** with the four zones and their pore volumes, and the **dentin cone** below with the five zones from decomposed dentin to fatty degeneration. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Translucent versus Dark versus Body versus Surface Zone",
                "headers": ["Zone", "Pore volume", "Birefringence", "Hallmark"],
                "rows": [
                    ["Translucent", "1%", "Negative", "Advancing front, inconsistent"],
                    ["Dark", "2-4%", "Positive", "Air-filled micropores"],
                    ["Body", "5-25%", "Positive", "Striae of Retzius enhanced, radiolucent"],
                    ["Surface", "1-10% mineral loss", "Negative", "Apparently intact"]
                ]
            }
        ],
        "must_draw": "Enamel cone with translucent, dark, body and surface zones and pore volumes, and dentin with decomposed, bacterial invasion, demineralization, sclerosis and fatty degeneration zones.",
        "viva_questions": [
            "Shape of a smooth surface enamel lesion? (Answer: Cone, base on the enamel surface and apex toward the dentin [TPD4 p509].)",
            "Name the four zones of enamel caries. (Answer: Translucent, dark, body, surface [TPD4 p510].)",
            "Which zone is the advancing front? (Answer: Translucent zone [TPD4 p510].)",
            "Pore volume of the translucent zone? (Answer: About 1 percent against 0.1 percent in normal enamel [TPD4 p510].)",
            "Which ions go first? (Answer: Acid-labile carbonate and magnesium, with calcium and phosphate [TPD4 p510].)",
            "Why is the dark zone dark? (Answer: Its micropores remain filled with air, a molecular sieving effect [TPD4 p510].)",
            "What is the positive zone? (Answer: The dark zone, whose birefringence reverses to positive [TPD4 p510].)",
            "Pore volume of the body? (Answer: Minimum 5 percent at the periphery, 25 percent even in a small subclinical lesion [TPD4 p510].)",
            "Mineral loss in the surface zone? (Answer: About 1 to 10 percent [TPD4 p510].)",
            "Mineral loss in the four enamel zones? (Answer: Translucent 1.2, dark 6, body 24, surface 10 percent [TPD4 p511].)",
            "Which enamel zone is radiolucent? (Answer: The body of the lesion; the others are opaque on X-ray [TPD4 p511].)",
            "Name the five zones of dentinal caries. (Answer: Decomposed dentin, bacterial invasion, demineralization, dentinal sclerosis, fatty degeneration [TPD4 p511].)",
            "What are liquefaction foci? (Answer: Ballooned dilations of dentinal tubules in the zone of bacterial invasion [TPD4 p511].)",
            "Purpose of dentinal sclerosis? (Answer: Presumably to block the advancing lesion [TPD4 p511].)",
            "When are the dentin zones discrete? (Answer: Only in slowly advancing lesions [TPD4 p511].)",
            "Along which lines may dentin clefts run? (Answer: At right angles to the tubules or along contour lines of Owen [TPD4 p511].)"
        ]
    },
    # ------------------------------------------------------------------
    # TOPIC 6: SALIVA
    # ------------------------------------------------------------------
    {
        "id": "caries_ch38_saliva",
        "title": "Saliva and Dental Caries",
        "badge": "Short Note Model",
        "category": "Dental Caries",
        "reading_time": "7 min read",
        "key_points": [
            "Average unstimulated flow about 0.3 mL/min; clearance is faster than bacterial generation time (TPD4 Reference, p511).",
            "Fluoride in ductal saliva 0.01-0.03 ppm, independent of flow; 3-10 mg daily raises it (TPD4 p511).",
            "Antibacterial: lysozyme, lactoperoxidase, lactoferrin, IgA (TPD4 p511).",
            "Statherin: molecular weight 5,380, 43 amino acids; keeps saliva supersaturated without precipitation (TPD4 p512).",
            "Proline-rich proteins: 25-40% proline (TPD4 p512).",
            "Bicarbonate is the most powerful of three buffer systems (TPD4 p512)."
        ],
        "clinical_pearl": "Radiation or any cause of reduced salivary flow can produce a rampant form of caries: loss of saliva removes clearance, buffering, minerals and antibacterial factors all at once (TOP p187; TPD4 p511-512).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay or Short Note:** Role of saliva in dental caries. (*TPD4 questionnaire, p523*)
* **Short Notes (5 Marks each):** (a) Salivary antibacterial substances; (b) Buffering capacity of saliva.
* **Brief Answers (2 Marks each):** (1) Statherin; (2) Lactoferrin; (3) Lactoperoxidase system; (4) Unstimulated salivary flow rate; (5) Salivary agglutinins."""
            },
            {
                "title": "2. Clearance, Ions and Digestive Proteins",
                "content": """### Clearance from the Oral Cavity *(TPD4 Reference, p511)*
* One of the most important functions: removal of **bacteria and food debris**, swallowed into the stomach.
* Average **unstimulated flow about 0.3 mL/min**; half-life of inert material is only a few minutes, **much less than the mean generation time** of oral microorganisms.

### Inorganic Constituents *(p511)*
* **Sodium, chloride, bicarbonate, potassium, fluoride, calcium, magnesium, phosphorus, glucose, ammonia, iodine**, etc.
* **Fluoride:** ductal saliva **0.01 to 0.03 ppm**; largely **independent of flow rate**, determined by the amount ingested; **3.0 to 10.0 mg daily** significantly increases it in the major gland secretions.
* **Calcium and phosphate** help in **remineralization**.

### Digestive Proteins *(p511)*
* **Alpha-amylase** increases the rate of dissolution and removal of **starch-containing food debris** on teeth and mucosa.
* Small amounts of acid phosphatase, ribonuclease, esterase, aminopeptidase and glucoronidase (as printed)."""
            },
            {
                "title": "3. Antibacterial and Protective Proteins",
                "content": """### Antibacterial Substances *(TPD4 Reference, p511)*
Their role in oral ecology is largely unknown; possibly they prevent establishment of more pathogenic **transient invaders**.

| Factor | What it is | Why it matters |
| :--- | :--- | :--- |
| **Lysozyme** | Enzyme that cleaves cell walls of certain organisms | Causes lysis |
| **Lactoperoxidase** | Enzyme in milk, tears and saliva; **oxidizes thiocyanate (SCN)** in the presence of **hydrogen peroxide** formed by oral organisms | Inhibits growth and acid formation; acts on **lactobacilli** and some **streptococci** |
| **Lactoferrin** | Strong **iron-binding** protein | Removes iron, an essential nutrient; antagonistic to **S. mutans** |
| **Immunoglobulin A** | Salivary antibody | See the caries vaccine topic |

### Proteins with Protective Functions *(p512)*
* **Glycoproteins:** covalent complexes of protein and carbohydrate; classified by the linkage of the carbohydrate side chain; the most important protective ones are the **mucinous type**.
* **Salivary agglutinins (Gibbons and Spinell, 1970):** glycoproteins aggregate oral microorganisms. Two outcomes: **rapid removal** on swallowing, or, if the agglutinated organisms are more adherent, **promotion of colonization**.

### Proteins That Inhibit Hydroxyapatite Formation *(p512)*
| Protein | What it is | Why it matters |
| :--- | :--- | :--- |
| **Statherin** | Polypeptide, molecular weight **5,380**, **43 amino acids** | Prevents precipitation of calcium phosphate, so saliva can be **supersaturated** with hydroxyapatite and **remineralize early lesions** |
| **Proline-rich proteins** | **25 to 40 percent** proline of the amino acid residues | Inhibit hydroxyapatite formation; a substantial amount of the salivary protein |"""
            },
            {
                "title": "4. Buffering Capacity",
                "content": """* Saliva has **three buffering systems**; **bicarbonate is the most powerful** *(TPD4 Reference, p512)*.
* Bicarbonate **diffuses into plaque** and neutralizes the acid formed by microorganisms: a very important property affecting the caries process.
* Rapidly flowing saliva is **more alkaline** than resting saliva and more supersaturated with calcium and phosphate, hence more caries inhibitory *(TPD4 p512)*."""
            },
            {
                "title": "5. High-Yield Viva Pearls & Rapid Review",
                "content": """* 0.3 mL/min; 0.01-0.03 ppm; 5,380 and 43; 25-40 percent: the four sets of numbers *(TPD4 p511-512)*.
* **Lactoferrin** starves, **lysozyme** lyses, **lactoperoxidase** oxidizes *(TPD4 p511)*.
* **Catch question:** can agglutinins harm? Yes, if the clumps are more adherent *(TPD4 p512)*.
* **Catch question:** does salivary fluoride change with flow rate? Largely not *(TPD4 p511)*."""
            },
            {
                "title": "6. Must-Draw Diagram: Protective Functions of Saliva",
                "content": """Draw a **salivary drop in the centre** with six arms: clearance, minerals and fluoride, antibacterial factors, agglutinins, statherin and proline-rich proteins, and bicarbonate buffer. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Lysozyme versus Lactoperoxidase versus Lactoferrin",
                "headers": ["Factor", "Action", "Target named"],
                "rows": [
                    ["Lysozyme", "Cleaves cell walls", "Certain microorganisms"],
                    ["Lactoperoxidase", "Oxidizes thiocyanate with hydrogen peroxide", "Lactobacilli, some streptococci"],
                    ["Lactoferrin", "Binds iron", "S. mutans"]
                ]
            }
        ],
        "must_draw": "Salivary drop with six protective functions: clearance, minerals and fluoride, antibacterial factors, agglutinins, statherin and proline-rich proteins, bicarbonate buffering.",
        "viva_questions": [
            "Average unstimulated salivary flow rate? (Answer: About 0.3 mL/min [TPD4 p511].)",
            "Fluoride level in ductal saliva? (Answer: 0.01 to 0.03 ppm [TPD4 p511].)",
            "How much daily fluoride raises salivary fluoride? (Answer: 3.0 to 10.0 mg [TPD4 p511].)",
            "Name four antibacterial factors of saliva. (Answer: Lysozyme, lactoperoxidase, lactoferrin, immunoglobulin A [TPD4 p511].)",
            "How does lactoperoxidase work? (Answer: Oxidizes thiocyanate in the presence of hydrogen peroxide [TPD4 p511].)",
            "How does lactoferrin act? (Answer: Binds iron, an essential bacterial nutrient [TPD4 p511].)",
            "Which protective glycoproteins are most important? (Answer: The mucinous type [TPD4 p512].)",
            "Who showed salivary agglutination of bacteria? (Answer: Gibbons and Spinell, 1970 [TPD4 p512].)",
            "Structure of statherin? (Answer: Polypeptide of molecular weight 5,380 with 43 amino acids [TPD4 p512].)",
            "Advantage of statherin? (Answer: Saliva stays supersaturated without spontaneous precipitation, aiding remineralization [TPD4 p512].)",
            "Proline content of proline-rich proteins? (Answer: About 25 to 40 percent [TPD4 p512].)",
            "Most powerful salivary buffer? (Answer: Bicarbonate [TPD4 p512].)",
            "Role of amylase in caries? (Answer: Helps dissolve and remove starch debris around teeth [TPD4 p511].)"
        ]
    },
    # ------------------------------------------------------------------
    # TOPIC 7: DIET
    # ------------------------------------------------------------------
    {
        "id": "caries_ch38_diet_studies",
        "title": "Diet and Dental Caries: Constituents and Landmark Studies",
        "badge": "Long Essay Model",
        "category": "Dental Caries",
        "reading_time": "10 min read",
        "key_points": [
            "Sucrose is the most common dietary sugar and the most cariogenic; starch is not highly cariogenic (TPD4 Reference, p512).",
            "Hopewood House 1942, Australia: DMF 1.6 versus 10.7; 53% versus 0.4% caries free at 13 years (TPD4 p513).",
            "Vipeholm 1939, Lund, Sweden: 436 patients, control and 6 experimental groups; between-meal sticky sugar is worst (TPD4 p513-514).",
            "Turku, Finland, Scheinin and Makinen 1975: 125 subjects; xylitol almost no caries (TPD4 p514).",
            "Experimental caries: von der Fehr 1970 and Edgar 1978; nine daily rinses of 50% sucrose; white spots in 3 weeks (TPD4 p514).",
            "Hereditary fructose intolerance: Froesch 1959, autosomal recessive, fructose-1-phosphate aldolase deficiency, low caries (TPD4 p514)."
        ],
        "clinical_pearl": "Form and timing beat quantity: the Vipeholm study found the risk greatest when sugar is retained on the teeth and eaten between meals (TPD4 p514).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Explain the relation of diet and dental caries. (*TPD4 questionnaire, p523*)
* **Short Notes (5 Marks each):** (a) Vipeholm study; (b) Hopewood House study; (c) Turku sugar study.
* **Brief Answers (2 Marks each):** (1) Hereditary fructose intolerance; (2) Experimental caries in man; (3) Why is sucrose called cariogenic; (4) Role of fats in caries; (5) Vitamin deficiencies and teeth."""
            },
            {
                "title": "2. Dietary Constituents",
                "content": """**Two-fold effect of food:** nutrition acts **systemically**, diet acts **locally**. Microorganisms cannot cause caries without a suitable substrate. Occurrence depends on **pre-eruptive** (blood, saliva) and **post-eruptive** factors (maturation, mineralization, chelation, plaque, bacteria) *(TPD4 Reference, p512)*.

| Constituent | Effect *(TPD4 p512-513)* |
| :--- | :--- |
| **Polysaccharides and sugars** | Starch, sucrose, fructose and glucose form most of the food. Starch is **not highly cariogenic**, at least in some circumstances. Excessive and **frequent** use of highly fermentable mono- and disaccharides correlates with high caries. Glucose, fructose, lactose, mannose are cariogenic in animals but minor constituents (dried fruits, honey, milk). **Sucrose is the most common and most cariogenic** |
| **Physical properties** | Texture: **mechanical** (hardness, cohesiveness, viscosity), **geometric** (particle size and shape), **others** (moisture, fat). They affect retention, clearance, solubility and oral hygiene: **sticky food** gives more chance of caries |
| **Texture and salivary flow** | Rapidly flowing saliva is more alkaline and more supersaturated with calcium and phosphate: may inhibit caries |
| **Cleansing foods** | Foods that cleanse, reduce retention and increase flow are encouraged, but clinical evidence that they significantly reduce caries is **lacking** |
| **Acidity** | Lemons, apples, fruit juices, carbonated beverages can demineralize enamel in prolonged contact. Of no consequence in normal use; habitual use may **etch enamel with cavitation** |
| **Vitamins** | **D** deficiency: calcium and phosphate derangement, **hypoplasia**. **A** deficiency: ameloblast changes, altered morphology, harm to salivary glands |
| **Lipids** | Somewhat **anticariogenic**, possibly a **fatty film** in proximal areas |"""
            },
            {
                "title": "3. Hopewood House and Vipeholm Studies",
                "content": """The single most important determinant of cariogenicity is the **availability of a suitable local substrate** *(TPD4 Reference, p513)*.

### Hopewood House Study *(p513)*
* **1942**, NSW, **Australia**: a wealthy businessman turned a country mansion into a home for young children raised on a **natural diet without refined carbohydrates**.
* Vegetarian, 'spartan': porridge, biscuits, wheat gram, fresh and dried fruit, vegetables, butter, cheese, eggs, milk, fruit juices; vitamin concentrates, occasional nuts, honey. Uncooked as far as possible. **Notable absence of sugar.**
* Water and food **fluoride insignificant**, no tea; meals very regular.

| At 13 years, after 10 years | Hopewood | State of NSW |
| :--- | :--- | :--- |
| Mean DMF per child | **1.6** | **10.7** |
| Caries free | **53%** | **0.4%** |

* Oral hygiene was **poor**, calculus uncommon, gingivitis in about **75%**.
* **Shows:** a spartan diet can reduce caries to insignificant levels **without fluoride and with poor oral hygiene**.

### Vipeholm Study *(p513-514)*
* **1939** request of the Swedish Government to the Royal Medical Board; Vipeholm Hospital, **Lund**, an institution for mentally disabled individuals.
* Questions: does more carbohydrate (mostly sugar) increase caries, and does less decrease it?
* **436 patients**: control and **6 experimental groups**. All first had 1 year of a diet low in sugar with none between meals.

| Group | Diet |
| :--- | :--- |
| **Control** | Low carbohydrate (mostly starch), high fat, practically no refined sugar: caries almost completely suppressed. After 2 years, ordinary diet plus **100 g sugar a day at meals**: small but significant rise |
| **Sucrose** | **300 g** sucrose in solution at meals |
| **Bread** | **345 g** sweet bread containing **50 g** sugar |
| **Chocolate** | 300 g sugar with meals, reduced to **100 g** plus **65 g milk chocolate between meals** in the second 2 years |
| **Caramel** | **22 caramels** daily in 2 portions **between meals** |
| **8-toffee** | 8 toffees in two portions |
| **24-toffee** | 24 toffees **between meals** |

**Conclusions**

1. Risk is **great** if sugar is consumed in a form with a strong tendency to be **retained** on the teeth.
2. Risk is **greatest** if sugar is consumed **between meals**.
3. The increase in caries activity **disappears on withdrawal** of such foods.
4. Lesions **may continue to appear** despite avoidance of refined sugar and maximum restriction of natural sugars and total carbohydrates.
5. Risk is intensified with longer **sugar clearance time** from saliva."""
            },
            {
                "title": "4. Turku Study, Experimental Caries and Fructose Intolerance",
                "content": """### Turku Study *(TPD4 Reference, p514)*
* **Turku, Finland; Scheinin and Makinen, 1975.** Aim: compare cariogenicity of **sucrose, fructose and xylitol**.
* **125 subjects**, three groups by **their own preference**.

| Time | Sucrose | Fructose | Xylitol |
| :--- | :--- | :--- | :--- |
| Year 1 | Equal to fructose | Equal to sucrose | Almost no caries |
| Year 2 | **Continued to increase** | Unchanged | Some early white spots **remineralized** until they could not be scored |

### Experimental Production of Caries in Man *(p514)*
* **Denmark, von der Fehr 1970** (printed Vonder Fehr); **Britain, Edgar 1978**.
* **9 daily rinses with 10 mL of 50 percent sucrose** and no active oral hygiene: **white spots in 3 weeks**.
* Oral hygiene restarted with a daily **0.2 percent NaF** rinse: white spots **remineralized**, index scores returned to control values.

### Hereditary Fructose Intolerance *(p514)*
* **Froesch (1959):** inborn error, **autosomal recessive**.
* Deficiency of hepatic **fructose-1-phosphate aldolase**: fructose-1-phosphate accumulates in cells and inhibits fructose phosphorylation.
* Pallor, nausea, vomiting, coma and convulsion after fruit containing fructose or cane sugar.
* **Strikingly reduced caries** compared with controls of the same age."""
            },
            {
                "title": "5. High-Yield Viva Pearls & Rapid Review",
                "content": """* Hopewood = **no sugar**; Vipeholm = **form and frequency**; Turku = **xylitol** *(TPD4 p513-514)*.
* 1.6 versus 10.7; 53 versus 0.4 percent *(TPD4 p513)*.
* **Catch question:** did Hopewood children have good oral hygiene? No, poor, with gingivitis in 75 percent *(TPD4 p513)*.
* **Catch question:** did stopping sugar stop all caries at Vipeholm? No, lesions may continue to appear *(TPD4 p514)*."""
            },
            {
                "title": "6. Must-Draw Diagram: Landmark Diet Studies",
                "content": """Draw **three columns** (Hopewood House, Vipeholm, Turku) with place, year, subjects, design and one-line result, and a strip for experimental caries and fructose intolerance. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Hopewood House versus Vipeholm versus Turku",
                "headers": ["Feature", "Hopewood House", "Vipeholm", "Turku"],
                "rows": [
                    ["Place", "NSW, Australia", "Lund, Sweden", "Finland"],
                    ["Year", "1942", "1939 (request)", "1975 (report)"],
                    ["Subjects", "Children of the home", "436 institutionalized patients", "125 subjects"],
                    ["Design", "Natural diet, no refined sugar", "Control and 6 sugar groups", "Sucrose, fructose, xylitol"],
                    ["Result", "DMF 1.6 vs 10.7", "Sticky, between-meal sugar is worst", "Xylitol: almost no caries"]
                ]
            }
        ],
        "must_draw": "Three-column panel of the Hopewood House, Vipeholm and Turku studies with place, year, design and result, plus experimental caries and hereditary fructose intolerance.",
        "viva_questions": [
            "Most cariogenic sugar? (Answer: Sucrose [TPD4 p512].)",
            "Is starch highly cariogenic? (Answer: No, at least in some circumstances [TPD4 p512].)",
            "How may fats protect? (Answer: By a fatty film in proximal areas [TPD4 p513].)",
            "Effect of vitamin D deficiency on teeth? (Answer: Calcium and phosphate derangement and hypoplasia [TPD4 p513].)",
            "Where and when was the Hopewood House study? (Answer: NSW, Australia, 1942 [TPD4 p513].)",
            "DMF at 13 years in Hopewood and NSW children? (Answer: 1.6 and 10.7 [TPD4 p513].)",
            "Percent caries free at Hopewood? (Answer: 53 percent against 0.4 percent [TPD4 p513].)",
            "How many patients were in the Vipeholm study? (Answer: 436, in control and 6 experimental groups [TPD4 p513].)",
            "Main conclusion of Vipeholm? (Answer: Risk is greatest when retentive sugar is eaten between meals [TPD4 p514].)",
            "How many caramels did the caramel group get? (Answer: 22 daily in 2 portions between meals [TPD4 p513].)",
            "Who did the Turku study? (Answer: Scheinin and Makinen, 1975 [TPD4 p514].)",
            "Turku result for xylitol? (Answer: Almost no caries, and some white spots remineralized [TPD4 p514].)",
            "How was experimental caries produced? (Answer: 9 daily rinses with 10 mL of 50 percent sucrose without oral hygiene, white spots in 3 weeks [TPD4 p514].)",
            "Enzyme deficient in hereditary fructose intolerance? (Answer: Hepatic fructose-1-phosphate aldolase [TPD4 p514].)",
            "Inheritance of HFI? (Answer: Autosomal recessive, Froesch 1959 [TPD4 p514].)"
        ]
    },
    # ------------------------------------------------------------------
    # TOPIC 8: SUGAR SUBSTITUTES
    # ------------------------------------------------------------------
    {
        "id": "caries_ch38_sugar_substitutes",
        "title": "Food Sugar Substitutes",
        "badge": "Short Note Model",
        "category": "Dental Caries",
        "reading_time": "7 min read",
        "key_points": [
            "Sucrose consumption in developed countries: 40 to 60 kg/person/year (TPD4 Reference, p514).",
            "No marketed agent has all the ideal properties (TPD4 p514).",
            "Aspartame: dipeptide methyl ester, 1965, about 200 times sweeter, approved 1981 (TPD4 p514).",
            "Saccharin: oldest, 200-500 times sweeter, bitter after-taste, bladder carcinogen concern 1970 (TPD4 p515).",
            "Sorbitol: half as sweet, diarrhea in large quantities; xylitol: as sweet as sucrose, bactericidal (TPD4 p515).",
            "Stevia: 100-300 times; neotame: 6000-9000 times sweeter (TPD4 p515-516)."
        ],
        "clinical_pearl": "Xylitol is the one to name for a pregnant or nursing mother: it is credited with reducing transmission of cariogenic bacteria from mother to infant (TPD4 p515).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Ideal Requirements",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Short Note (5 Marks):** Food sugar substitutes. (*TPD4 questionnaire, p523*)
* **Short Note (5 Marks):** Xylitol.
* **Brief Answers (2 Marks each):** (1) Ideal requirements of a sugar substitute; (2) Aspartame; (3) Saccharin; (4) Stevia; (5) Sorbitol versus xylitol.

### Need
Sucrose is the most common sugar added to food, **40 to 60 kg/person/year** in developed countries *(TPD4 Reference, p514)*.

### Ideal Agent *(p514)*
1. Provides sweetness with **no unpleasant after-taste**.
2. **Little or no calories**.
3. **Not carcinogenic or mutagenic**.
4. **Economical** to produce.
5. **Not degraded by heat** when cooked.

None of the marketed agents possesses all of these."""
            },
            {
                "title": "2. The Eight Agents",
                "content": """The book introduces these as agents approved by the FDA, but its own text says stevia is approved only as a dietary supplement and neotame was **not yet approved** *(TPD4 Reference, p514-516)*.

| Agent | Nature | Sweetness against sucrose | Approval | Uses | Cautions |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Aspartame** (Nutrasweet, Equal) | Dipeptide methyl ester, discovered **1965** | About **200 times** | **1981** limited, extended **1983** | Diet soft drinks, yogurt, puddings, gelatin, snacks. **Most widely used** non-cariogenic artificial sweetener; protects against some mycotoxins; claimed safe in type II diabetics | Listed: reduced number of sickle cells in homozygous sickle cell anemia; relative toxic effects on growth, glucose homeostasis and liver function with long-term use |
| **Acesulfame potassium** | Non-nutritive | - | FDA **1988** dry foods; **1994** yogurt, refrigerated desserts, syrups, baked foods | Foods, beverages, cosmetics, pharmaceuticals in more than **30 countries** | Dose-dependent **cytogenetic toxicity** issues raised |
| **Saccharin** | **Oldest** artificial sweetener; noncaloric | **200 to 500 times** | - | Liquid and tablet table sweetener | Slightly **bitter after-taste**; **1970** potential **bladder carcinogen**, use limited |
| **Sucralose** | Trichlorinated derivative of sucrose; non-nutritive, noncaloric | - | - | Tea and coffee sweetener, beverages, baked goods, chewing gum, frozen desserts | **No health concerns** reported |
| **Sorbitol** | Sugar alcohol in fruits and berries; made from glucose; expensive to manufacture | **Half** as sweet | - | **Bulk** sweetener: chewing gum, chocolates, confectionery | **Diarrhea** in large quantities |
| **Xylitol** | Polyol from the pentose sugar xylose; found in wood chips **1890**, wheat **1891**; nonfermentable | **Same** as sucrose | Safe for human use **1986** | Primarily **chewing gum** | Relatively expensive; FDA had not approved additional uses |
| **Stevia** | From **Stevia rebaudiana Bertoni** (chrysanthemum family); **stevioside** = three glucose molecules and steviol; heat stable, calorie-free | **100 to 300 times** | FDA **1995** as **dietary supplement**, not sweetener | Paraguay for centuries; Brazil, Japan, China, Germany | - |
| **Neotame** | Similar to aspartame; Nutrasweet Company; heat stable in baking | **6000 to 9000** times | Submitted, **not yet approved** at the time of the book | Soft drinks, powdered drinks, yellow cake, yogurt | Potency varies with the food |

### Special Points on Xylitol *(p515)*
* Reduces **transmission of cariogenic bacteria from mother to infant**.
* **Bactericidal** qualities."""
            },
            {
                "title": "3. High-Yield Viva Pearls & Rapid Review",
                "content": """* Sweetness ladder: sorbitol 0.5, xylitol 1, stevia 100-300, aspartame 200, saccharin 200-500, neotame 6000-9000 *(TPD4 p514-516)*.
* Oldest: **saccharin**. Most used: **aspartame**. No reported health concern: **sucralose** *(TPD4 p514-515)*.
* **Catch question:** which two are sugar alcohols (polyols)? Sorbitol and xylitol *(TPD4 p515)*.
* **Catch question:** which substitute remineralized white spots in the Turku study? Xylitol *(TPD4 p514)*."""
            },
            {
                "title": "4. Must-Draw Diagram: Sweetness Ladder",
                "content": """Draw a **ladder** from sorbitol (half) to neotame (6000-9000 times) with one caution or advantage beside each agent. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Sorbitol versus Xylitol",
                "headers": ["Feature", "Sorbitol", "Xylitol"],
                "rows": [
                    ["Source", "Glucose; fruits and berries", "Xylose; wood chips and wheat"],
                    ["Sweetness", "Half of sucrose", "Equal to sucrose"],
                    ["Caries", "Non-cariogenic", "Noncariogenic and bactericidal"],
                    ["Drawback", "Diarrhea in large quantities", "Relatively expensive"]
                ]
            }
        ],
        "must_draw": "Sweetness ladder of sugar substitutes from sorbitol (0.5) and xylitol (1) through stevia, aspartame and saccharin to neotame (6000-9000), each with one key point.",
        "viva_questions": [
            "Ideal properties of a sugar substitute? (Answer: Sweet with no after-taste, few or no calories, not carcinogenic or mutagenic, economical, heat stable [TPD4 p514].)",
            "What is aspartame chemically? (Answer: A dipeptide methyl ester [TPD4 p514].)",
            "How sweet is aspartame? (Answer: About 200 times sucrose [TPD4 p514].)",
            "Which is the oldest artificial sweetener? (Answer: Saccharin [TPD4 p515].)",
            "Why was saccharin limited? (Answer: Potential bladder carcinogen, 1970 [TPD4 p515].)",
            "What is sucralose? (Answer: A trichlorinated derivative of sucrose [TPD4 p515].)",
            "Side effect of sorbitol? (Answer: Diarrhea in large quantities [TPD4 p515].)",
            "Origin of xylitol? (Answer: Polyol from the pentose sugar xylose [TPD4 p515].)",
            "Two dental benefits of xylitol? (Answer: Less mother to infant transmission of cariogenic bacteria, and bactericidal action [TPD4 p515].)",
            "Active ingredient of stevia? (Answer: Stevioside [TPD4 p515].)",
            "Status of stevia with the FDA? (Answer: Dietary supplement since 1995, not a sweetener [TPD4 p515].)",
            "Potency of neotame? (Answer: 6000 to 9000 times sucrose [TPD4 p515-516].)",
            "Concern with acesulfame potassium? (Answer: Dose-dependent cytogenetic toxicity [TPD4 p515].)"
        ]
    },
    # ------------------------------------------------------------------
    # TOPIC 9: VACCINE
    # ------------------------------------------------------------------
    {
        "id": "caries_ch38_vaccine_replacement",
        "title": "Caries Vaccine and Replacement Therapy",
        "badge": "Long Essay Model",
        "category": "Dental Caries",
        "reading_time": "11 min read",
        "key_points": [
            "Three phases: attachment by adhesins, accumulation by glucosyltransferase and glucans, lactic acid formation (TPD4 Reference, p516, p520).",
            "Targets: adhesins (antigen I/II, Pac, P1), GTF (B, C, D, I, S), glucan binding proteins (A, B, C) (TPD4 p517).",
            "Vaccine types: subunit, recombinant, conjugate (TPD4 p517).",
            "Active routes: oral, intranasal, tonsillar, minor salivary gland, rectal (TPD4 p518).",
            "Salivary S-IgA 100-300 ug/mL in adults is the main defense (TPD4 p518).",
            "Passive: bovine milk, egg yolk IgY, monoclonals, transgenic tobacco antibodies protecting for at least 4 months (TPD4 p518-519).",
            "Advantages: prevents the disease in children, fits the universal immunization program, cost effective, life-long immunity; risks: hypersensitivity, microbial resistance, cross-reactivity with heart tissue (TPD4 p519-520).",
            "Newer: p1025 protein; fusion DNA vaccine pGJA-P/VAX (Pac and GLU), weak against S. sobrinus (TPD4 p520).",
            "Replacement therapy: BCS3-L1, a modified S. mutans making mutacin 1140 (TPD4 p521)."
        ],
        "clinical_pearl": "Timing decides both strategies: replacement therapy is best given immediately after the onset of tooth eruption, before the child acquires a disease strain (TPD4 p521).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Rationale",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay or Short Note:** Write a note on caries vaccine. (*TPD4 questionnaire, p523*)
* **Short Notes (5 Marks each):** (a) Molecular targets for a caries vaccine; (b) Passive immunization; (c) Replacement therapy; (d) Advantages, disadvantages and risks of a caries vaccine; (e) Newer caries vaccines.
* **Brief Answers (2 Marks each):** (1) Routes of immunization; (2) Adjuvants; (3) Mutacin 1140; (4) Glucosyltransferase; (5) Secretory IgA; (6) p1025; (7) pGJA-P/VAX.

### Rationale *(TPD4 Reference, p516)*
* Surgeon General's **2000** report: a majority of children aged 5 to 9 have at least one lesion; **84.7 percent** of adults at least 18 years of age.
* Experiments of the **1960s** established **mutans streptococci** as the primary etiologic agents and that the infection is **transmissible**. Lactobacilli are also implicated."""
            },
            {
                "title": "2. Molecular Pathogenesis and Targets",
                "content": """### Pathogenesis *(TPD4 Reference, p516)*
1. **Attachment:** bacterial adhesins, **antigen I/II or Pac** in S. mutans, bind salivary components of the **dental pellicle**. Teeth are the hard surfaces needed for sustained colonization.
2. **Accumulation:** **glucosyltransferases (GTF)** make insoluble **glucans** (GTF-B and GTF-C most closely associated with pathogenicity), a scaffold for aggregation through cell-associated **glucan-binding proteins**.
3. **Acid:** substantial accumulation gives destructive concentrations of **lactic acid**.

### Where Antibody Can Intervene *(p517)*
Antibody mediated aggregation and clearance, blocking of colonization, inactivation of GTF enzymes.

| Target | Members |
| :--- | :--- |
| **Adhesins** | Antigen I/II, Pac, P1 |
| **Glucosyltransferases** | gtfB, gtfC, gtfD, gtfI, gtfS |
| **Glucan binding proteins** | GbpA, GbpB, GbpC |

### Possible Mechanisms of Antibody-Mediated Intervention *(p519; read from page image)*
| Isotype | Step in pathogenesis | Mode of action | Antibody specificity |
| :--- | :--- | :--- | :--- |
| **IgA** (printed HgA) | Adherence to salivary pellicle | Blocking of adhesin-receptor interaction | AgI/II |
| | | Reduction of hydrophobicity | Surface antigens |
| | | Agglutination and clearance | Surface antigens |
| | Binding to early colonizers | Blocking of adhesin-receptor interaction | AgI/II |
| | Sucrose dependent accumulation | Inhibition of glucan production: substrate binding / polymer synthesis | GTF: catalytic region / glucan-binding region |
| | | Blocking of adhesion | GTF |
| | Acid production and other metabolic activities | Blocking of glucose uptake | GBP |
| | | Synergism with peroxidase (inhibits acid production) | Not known |
| | | Synergism with lactoferrin (inhibits iron acquisition) | Iron-uptake molecules |
| **IgG** (printed IG) | Colonization at cervical tooth sites | Opsonization and phagocytosis | AgI/II; other surface antigens |
| | Invasion of dentinal tubules | Inhibition of collagen binding | AgI/II |"""
            },
            {
                "title": "3. Types of Vaccine, Routes and Secretory Immunity",
                "content": """### Types of Vaccine *(TPD4 Reference, p517)*
| Type | What it is | Why it matters |
| :--- | :--- | :--- |
| **Subunit** | Structural elements of adhesins, GTF or GBP; single or multiple copies of epitopes | Eliminates unwanted antibody specificities |
| **Recombinant** | Attenuated expression vectors | Express **larger portions** of functional domains; target lymphoid tissue for mucosal response |
| **Conjugate** | Peptide components chemically conjugated with bacterial polysaccharides | Intercepts **more than one** aspect of pathogenesis |

### Active Immunization: Routes *(p518)*
Mucosal application is preferred because it induces **secretory IgA**, the main immune component of the salivary glands.

| Route | Tissue | Points |
| :--- | :--- | :--- |
| **Oral** | Gut-associated lymphoid tissue (**GALT**) | Smith and Taubman 1987: not ideal, but showed mucosal immunity alone can change the course of mutans infection |
| **Intranasal** | Nasal-associated lymphoid tissue (**NALT**) | Close relation to the oral cavity |
| **Tonsillar** | Palatine and nasopharyngeal tonsils | Good response with the help of **IgG**; supplies precursor cells to mucosal sites (Van Kempen, Boyoka et al 2000) |
| **Minor salivary gland** | Ducts allow retrograde access of bacteria and their products (Crawford, Nair, Schroder 1983) | Antigen in the lips: lower streptococcal proportion over **6 weeks** than placebo (Smith and Taubman) |
| **Rectal** | Colorectal inductive tissue | Lam et al 2001: could induce IgA to streptococcal antigens |

### Secretory Immunity *(p518)*
* Defense against **S. mutans and S. sobrinus** depends on salivary S-IgA generated by the mucosal system.
* Concentration **100 to 300 ug/mL** in adults. **Plasma cells** secrete polymeric IgA; the **secretory component** on glandular epithelial cells takes it up, transports it and releases it as **S-IgA** (Mestecky et al 1991).

### Adjuvants and Delivery Systems *(p519)*
| System | Action |
| :--- | :--- |
| **Heat labile enterotoxins** (cholera, E. coli) | Enhance mucosal immunity |
| **Microcapsules and microparticles** (PLGA) | Particularize antigen; increase association with **M-cells** |
| **Liposomes** | Phospholipid vesicles; enhance response to mutans carbohydrate and GTF |
| **Monophosphoryl lipid A** with GTF | Induces primary and secondary IgA responses |"""
            },
            {
                "title": "4. Passive Immunization and Panel Report",
                "content": """### Passive Immunization *(TPD4 Reference, p518-519)*
* Sources: **bovine milk** and **hen egg yolk (IgY)**. They reduced caries activity in animals (Michalek and Childers 1990; Smith and Taubman 1997) and recoverable S. mutans in humans (Filler et al 1991; Hatta et al 1997).
* Bovine milk IgG against S. mutans and S. sobrinus inhibits **glucose uptake, GTF and fructosyltransferase** (Loimaranta et al 1997).
* Mouse **monoclonal antibody to AgI/II** inhibits recolonization after thorough cleaning and **chlorhexidine** (Ma et al 1990; Ma and Lehner 1990).
* **Transgenic tobacco plants** produce S-IgA to AgI/II (Ma et al 1995): protection in humans for **at least 4 months**.

### NIDCR Panel, January 28, 2003 *(p519)*
**Discussion:** different safety issues in small children; public concern over the number of vaccines; a subset of infants not colonized; no accurate information on the real burden; lack of longitudinal studies; fluoride **cannot be the sole solution**, since some children in fluoridated communities have high decay; elements of successful vaccine development.

**Recommendations:** more bioimmunology research; overcome real world barriers; possible advantage of passive immunity; relation with other vaccines; more longitudinal epidemiology; study people not colonized despite exposure.

### Current Status *(p520)*
| Group | Work |
| :--- | :--- |
| **Taubman and Smith**, Forsyth Institute | Target **GTF and GbP**; subunit vaccines; subcutaneous, intragastric, oral capsular, topical; recently **intranasal** in aluminum phosphate or PLGA |
| **Noel Childers**, University of Alabama | Antigen I/II and GTF; **liposomes of 100 nm**; oral, nasal and tonsillar safe; **nasal spray gave the best IgA response**, dose-specific |
| **Michael Russel**, SUNY Buffalo | Saliva-binding region of antigen I/II: anti-adherence |
| **Debra Trantolo**, Cambridge Scientific | **PLGA matrix** (non-encapsulation) delivery for GTF: aqueous solution sucked under vacuum into polymer foam, lyophilized, compressed to a rod and ground; better oral and nasal uptake with an adhesive |
| **James Larrick**, Planet Biotechnology | **Cario treatment** (Cario Rx in the 3rd edition): secretory IgA made in plants; reduces adherence and blocks repopulation; no adverse effect |"""
            },
            {
                "title": "5. Risks, Advantages, Disadvantages and Newer Vaccines",
                "content": """### Risks of Using a Caries Vaccine *(TPD4 Reference, p519-520)*
* The sera of some patients with **rheumatic fever** may show **serological cross-reactivity between heart tissue antigen** and certain antigen from **hemolytic streptococci**.
* Because streptococcal **whole cells** have the potential to induce **heart reactive antibody**, the development of a **subunit vaccine** has been the focus of intense research interest.

### Advantages and Disadvantages *(TPD4 Reference, p520)*
| Advantages | Disadvantages |
| :--- | :--- |
| Prevents the disease in children | Risk of **hypersensitivity** |
| Can be incorporated in the **universal immunization program** | Risk of **microbial resistance** |
| **Cost effective** in the long run | **Cross-reactivity** of certain antigenic components of S. mutans with **heart tissue** |
| Provides **life-long immunity** | |

### Recent Advance: p1025 *(TPD4 Reference, p520)*
* A **protein called p1025** tricks S. mutans into a belief that there are **no vacant sites on the tooth** for it to attack. The bacteria carry a surface protein that adheres to the enamel.

### New Types of Caries Vaccine *(TPD4 Reference, p520)*
| Type | What it is | Result |
| :--- | :--- | :--- |
| **Fusion anticaries DNA vaccine** | **pGJA-P/VAX**, Wuhan Institute of Virology, China; encodes two antigenic domains, **PAc and GLU**, of S. mutans, whose two virulence factors are cell surface protein **Pac** and **GTFs** | Reduced S. mutans caries in **gnotobiotic animals**; protection against **S. sobrinus** proved **weak** |
| **Synthetic peptides** | **Alanine rich repeat region of Ag I/II** is immunogenic; the peptide used is derived from the **GTF** enzyme | Antibodies in **gingival crevicular fluid and saliva** |
| **Liposomes** | Facilitate **M-cell uptake** and delivery of antigen to the lymphoid elements of inductive tissue | Increased **IgA** antibodies found in humans |
| **Microcapsules and microparticles** | **PLGA** microspheres: control the rate of release, evade pre-existent antibody clearance, degrade slowly without an inflammatory response to the polymer | Oral immunization released antigen in the **GALT**: disseminated mucosal **IgA antitoxin** response |"""
            },
            {
                "title": "6. Replacement Therapy (Genetically Modified S. mutans)",
                "content": """### Concept *(TPD4 Reference, p521)*
A harmless **effector strain** occupies the niche of the pathogen, blocking attachment sites or competing for nutrients: **'replacement therapy' or 'probiotics'**. First attempted by **Cantani** with 'Bacto-Termo' for tuberculosis (reviewed by Florey 1946).

### Prerequisites of the Strain: BCS3-L1 *(p521; Hillman et al 2000)*
1. **Significantly reduced pathogenic potential**.
2. **Persistently and preemptively colonizes** the S. mutans niche.
3. **Aggressively displaces** indigenous strains, so already infected subjects can be treated.
4. **Generally safe**; does not predispose to other disease.

### Why It Works *(p521)*
* A natural strain produces the bacteriocin **mutacin 1140**, killing virtually all other mutans streptococci tested (Hillman et al 1984). Mutacin 1140 and strain **JH1140** were used to construct BCS3-L1.
* A single **3 minute** application by brushing and flossing: **three years later** all subjects remained colonized by the mutant producing **3-fold** mutacin, with no other mutans strains (Hillman et al 2000; the 3rd edition cites Hillman et al 1989, TPD Reference p486).
* **Best time:** immediately after onset of tooth eruption, before acquisition of a disease strain.

### Advantages *(p521)*
1. **Single** colonization regimen.
2. **Life-long** protection.
3. Reapplication possible without added safety concern.
4. **No patient compliance** needed."""
            },
            {
                "title": "7. High-Yield Viva Pearls & Rapid Review",
                "content": """* Pioneers named by the book: **Martin Taubman and Daniel Smith** *(TPD4 p522)*.
* **Tobacco** plants give plantibodies: 4 months of protection *(TPD4 p519)*.
* Why a **subunit** and not a whole cell vaccine? Whole cells may induce heart reactive antibody *(TPD4 p520)*.
* Best mucosal IgA response: **nasal spray** *(TPD4 p520)*.
* **Catch question:** vaccine or replacement therapy, which uses live S. mutans? Replacement therapy *(TPD4 p521)*.
* **Catch question:** which immunoglobulin acts at the cervical margin? IgG, by opsonization *(TPD4 p519)*."""
            },
            {
                "title": "8. Must-Draw Diagram: Vaccine Targets",
                "content": """Draw the **three stages** (attachment, accumulation, acid) with the antigen for each (AgI/II, GTF, GBP) and an antibody block at each step, and a strip of immunization routes. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Active versus Passive Immunization versus Replacement Therapy",
                "headers": ["Feature", "Active", "Passive", "Replacement therapy"],
                "rows": [
                    ["Agent", "Antigen (AgI/II, GTF, GBP)", "Ready antibody (milk, egg yolk, plants)", "BCS3-L1 effector strain"],
                    ["Effect", "Induces S-IgA", "Blocks recolonization", "Displaces S. mutans"],
                    ["Duration", "Not stated", "At least 4 months (plant S-IgA)", "Life-long (claimed)"]
                ]
            }
        ],
        "must_draw": "Three-stage diagram of mutans pathogenesis (attachment AgI/II, accumulation GTF and GBP, lactic acid) with antibody blocks, and the five immunization routes.",
        "viva_questions": [
            "Name the three groups of vaccine targets. (Answer: Adhesins, glucosyltransferases, glucan binding proteins [TPD4 p517].)",
            "Which adhesin does S. mutans use? (Answer: Antigen I/II or Pac [TPD4 p516].)",
            "Which GTFs are most linked to pathogenicity? (Answer: GTF-B and GTF-C [TPD4 p516].)",
            "Types of caries vaccine? (Answer: Subunit, recombinant and conjugate [TPD4 p517].)",
            "Five routes of active immunization? (Answer: Oral, intranasal, tonsillar, minor salivary gland, rectal [TPD4 p518].)",
            "Which tissue does the oral route use? (Answer: Gut-associated lymphoid tissue [TPD4 p518].)",
            "S-IgA concentration in adult saliva? (Answer: 100 to 300 ug/mL [TPD4 p518].)",
            "Two sources of passive antibodies? (Answer: Bovine milk and hen egg yolk [TPD4 p518].)",
            "How long did plant S-IgA protect humans? (Answer: At least 4 months [TPD4 p519].)",
            "Name two adjuvants or delivery systems. (Answer: Heat labile enterotoxins, PLGA microparticles, liposomes [TPD4 p519].)",
            "When did the NIDCR panel convene? (Answer: January 28, 2003 [TPD4 p519].)",
            "Main safety fear of a caries vaccine? (Answer: Cross-reactivity between streptococcal antigen and heart tissue, as in rheumatic fever sera [TPD4 p519-520].)",
            "Four advantages of a caries vaccine? (Answer: Prevents the disease in children, fits universal immunization, cost effective, life-long immunity [TPD4 p520].)",
            "What is p1025? (Answer: A protein that makes S. mutans behave as if there were no vacant sites on the tooth [TPD4 p520].)",
            "What is pGJA-P/VAX? (Answer: A fusion anticaries DNA vaccine encoding PAc and GLU of S. mutans; weak against S. sobrinus [TPD4 p520].)",
            "What is mutacin 1140? (Answer: A bacteriocin that kills virtually all other mutans strains tested [TPD4 p521].)",
            "What is BCS3-L1? (Answer: A genetically modified S. mutans effector strain for replacement therapy [TPD4 p521].)",
            "Best time for replacement therapy? (Answer: Immediately after the onset of tooth eruption [TPD4 p521].)",
            "Advantages of replacement therapy? (Answer: Single regimen, life-long protection, safe reapplication, no compliance needed [TPD4 p521].)"
        ]
    }
]
