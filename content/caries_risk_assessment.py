# -*- coding: utf-8 -*-
"""
Pedodontics Pro - Section 8: Cariology
Chapter 39: Caries Risk Assessment
Sources: TPD4 Reference Ch 39 (PDF p525-533), merged with TOP Reference 5.2
Caries Risk Factors (PDF p192-202) and the AAPD Guideline on caries-risk
assessment and management (latest revision 2022, 8 pages).

Essay topics:

1. Etiology and Risk Factors of Dental Caries
2. Caries Risk Assessment: Definitions, Uses and the High Risk Child
3. Microbial Tests: Mutans Streptococci and Lactobacilli
4. Caries Activity Tests and Salivary Buffer Capacity
5. Cariogram
6. Caries-Risk Assessment Tool (CAT) and AAPD Care Pathways
"""

CHAPTERS = [
    # ------------------------------------------------------------------
    # TOPIC 1: ETIOLOGY
    # ------------------------------------------------------------------
    {
        "id": "caries_ch39_etiology_risk_factors",
        "title": "Etiology and Risk Factors of Dental Caries",
        "badge": "Long Essay Model",
        "category": "Dental Caries",
        "reading_time": "13 min read",
        "key_points": [
            "TOP groups the theories as early, endogenous (humoral, vital) and exogenous (chemical, parasitic, Miller, proteolytic, chelation) (TOP Reference, p192-193).",
            "Caries tetralogy (Newbrun 1982): Keyes' three factors plus time (TOP p194).",
            "Fluoride content: sound enamel 410 ppm, dentin 873 ppm; carious 139 and 223 ppm (TOP p194).",
            "S. mutans takes about 5-6 years to penetrate 2.7 mm of enamel (TOP p196).",
            "Window of infectivity (printed Carfield 1993): 7-24 months; second window 6-12 years (TOP p196).",
            "Critical pH 5.2 to 5.5 depending on salivary calcium and phosphate (TOP p197).",
            "Even 1.25% sucrose taken frequently drops pH to between 4 and 5 (TOP p197)."
        ],
        "clinical_pearl": "Treat the mother before the baby's teeth erupt: mutans streptococci establish between 7 and 24 months, on the virgin surfaces of newly erupted primary teeth (TOP p196, p202).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Discuss the etiology of dental caries. (*TOP self-assessment, p202*)
* **Short Notes (5 Marks each):** (a) Caries tetralogy (*TOP p202*); (b) Window of infectivity; (c) Secondary factors of caries (*TOP p202*); (d) Role of the tooth in caries.
* **Brief Answers (2 Marks each):** (1) Concept of critical pH (*TOP p202*); (2) Organisms responsible for initiation and progression (*TOP p202*); (3) Post-eruptive maturation; (4) Burch and Jackson hypothesis; (5) Heredity and caries."""
            },
            {
                "title": "2. Theories as Given in TOP Reference",
                "content": """TPD4's account is in the Chapter 38 topic 'Theories of Dental Caries'. TOP groups them differently and adds details *(TOP Reference, p192-193; read from page image)*.

| Group | Theory | What TOP adds |
| :--- | :--- | :--- |
| **Early** | Legend of the worm | Marshes created the worm; equivalents in Japanese and Chinese literature; accepted in India and Egypt; remedies: fumigation, acupuncture |
| **Endogenous** | Humoral | Imbalance of blood, phlegm, black bile, yellow bile |
| | Vital | Process started from the tooth within |
| **Exogenous** | Chemical (acid) | Inorganic acids; fermentation thought non-vital |
| | Parasitic (septic) | Leeuwenhoek's 'animalcules' despite meticulous oral hygiene; mechanism not clear |
| | Miller's chemico-parasitic (**acidogenic**) | See the quotation below |
| | Proteolytic | Gottlieb 1947: organic pathways are invaded first |
| | Proteolysis-chelation | Schatz et al 1955: **keratinolytic** organisms break down protein, chiefly **keratin**; soluble chelates decalcify enamel at a **neutral or even alkaline pH** |

**Other theories**

| Theory | What TOP adds |
| :--- | :--- |
| Sulfatase | Pincus 1950; **highly unlikely**, since sulfated polysaccharides in enamel are few and not accessible |
| Complexing and phosphorylating | **Lura 1967**; **improbable**, since saliva is an abundant source of phosphate |
| **Burch and Jackson hypothesis (1970)** | From Burch's auto-aggressive theory: **genes**, partly inherited and partly mutated, decide whether a site is at risk; an abnormal **mitotic control protein** disorders the odontoblasts and changes enamel resistance |

> **Miller's summary (TOP):** "Dental decay is a chemico parasitic process consisting of 2 stages, the decalcification of enamel, which results in its total destruction & the decalcification of dentin, as a preliminary stage, followed by desolution of softened residue. The acid which affects this primary decalcification is derived from the fermentation of starches & sugar lodged in the retaining centers of the teeth". *(TOP Reference, p192; spelling as printed)*

**Three factors Miller made essential:** oral microorganisms (acid production and proteolysis), carbohydrate substrate, and the acid that dissolves tooth mineral. Accepted by the majority in essentially unchanged form *(p192-193)*."""
            },
            {
                "title": "3. Current Concept: De- and Remineralization, Tetralogy",
                "content": """Caries is a **prolonged imbalance** in which factors favouring demineralization overwhelm those favouring remineralization *(TOP Reference, p193)*.

### Demineralization *(p193)*
* Tooth mineral is **hydroxyapatite**, in equilibrium in a neutral environment saturated with calcium and phosphate; reactive to hydrogen ions at the **critical pH of 5.5 and below**.
* Hydrogen ions convert **phosphate to hypophosphate** beside the crystal; hypophosphate cannot take part in the equilibrium, so the crystal dissolves. [NOTE: 'hypophosphate' and the formula Ca(PO4)6(OH)2 are as printed.]

### Remineralization *(p194)*
* Reversal if the pH is **neutral** with enough calcium and phosphate: neutrality is reached by **buffering**, or calcium and phosphate inhibit dissolution through the **common ion effect**. Partly dissolved crystals are rebuilt.

### Cycle by pH *(McIntyre et al 1998; TOP p194; read from page image)*
| pH | Event |
| :--- | :--- |
| **6.8 to 6.0** | Hydrogen ions react with phosphate ions in saliva and plaque |
| **5.5 to 5.0** (critical) | **Hydroxyapatite dissolves**; **fluorapatite forms** in the presence of fluoride. On the way back, fluorapatite reforms |
| **4.5 to 3.5** | **Both** fluorapatite and hydroxyapatite dissolve; recovery if hydrogen ions are exhausted or neutralized and all ions retained |

### Primary Factors *(p194)*
* **Keyes (1960):** susceptible host tissue (tooth), microflora with cariogenic potential, suitable local substrate.
* **Caries tetralogy (Newbrun 1982):** adds a fourth factor, **time**.

### Secondary Factors *(Fig. 5.4, Newbrun 1982, p195)*
| Tooth | Flora | Substrate | Saliva (surrounds all) |
| :--- | :--- | :--- | :--- |
| Age, fluorides, morphology, nutrition, trace elements, carbonate level | Strep. mutans (substrate), oral hygiene, fluoride in plaque | Oral clearance, oral hygiene, detergency of food, frequency of eating, carbohydrate (type, concentration) | Flow rate, pH, buffering capacity, composition |

### Primary Mechanism in Three Equations *(p194)*
1. **Cariogenic bacterial plaque + suitable local substrate = organic acids.**
2. **Organic acids (in plaque) + tooth mineral = loss of enamel.**
3. **Demineralized tooth (dentin) + bacterial proteolytic enzymes = cavitation.**"""
            },
            {
                "title": "4. Factor 1 - The Tooth; Factor 2 - Oral Bacteria",
                "content": """### The Tooth *(TOP Reference, p194, p196)*
| Aspect | Points |
| :--- | :--- |
| **Composition** | Surface enamel is **more resistant** than subsurface: highly mineralized, more fluoride, zinc, lead, iron and organic material; less carbonate and water. Fluoride: sound enamel **410 ppm**, dentin **873 ppm**; carious teeth **139** and **223 ppm** |
| **Morphology** | **Hypoplasia** predisposes; the more severe, the more extensive the caries (linear enamel hypoplasia, LEH). Deep narrow occlusal fissures and buccal or lingual pits trap food and bacteria; defects are common at the base of fissures |
| **Position** | Malaligned, rotated or out of position teeth are difficult to cleanse. Certain teeth and surfaces are more susceptible |

### Essentiality of Bacteria *(p196)*
* Caries is an **infectious disease**; a shift in the microbial community changes the ecosystem at the tooth surface.
* A newborn's sterile mouth is invaded within hours by Streptococcus, Neisseria, Actinomyces, Veillonella and Lactobacillus. They must stick to receptor sites or hide in interdental areas to resist salivary flow.
* **Streptococcus mutans** is the important pathogen in **initiation**; about **5-6 years** to penetrate **2.7 mm** enamel.
* Lactobacillus acidophilus, L. casei, Actinomyces and some S. sanguis can also cause caries, less than S. mutans.
* All produce **extracellular polysaccharide** from glucose or sucrose.
* **Lactobacilli increase only after a lesion has developed.**
* Dentin destroyers must make acid, be **aciduric**, and break down dentin protein.

### Window of Infectivity *(p196)*
| Window | Age | Why |
| :--- | :--- | :--- |
| **First** (printed Carfield 1993; followed from birth to 5 years) | **7-24 months** | Erupting primary teeth are a virgin habitat; MS avoid competition. Later they must compete with indigenous bacteria |
| **Less susceptible** | **2-6 years** | Krass et al 1967, Edrman et al 1975 (names as printed) |
| **Second** | **6-12 years** | Permanent teeth erupt (Klock and Kroske 1977, as printed) |

* 90% of teenagers have MS colonization, while others found only 3% of adults (mothers) (as printed). Davey and Rogers (1984): children acquire additional strains as new teeth emerge, undetected because few."""
            },
            {
                "title": "5. Factor 3 - Substrate; Factor 4 - Environment and Plaque",
                "content": """### Substrate *(TOP Reference, p196-197)*
Cariogenicity varies with **frequency of ingestion, physical form, chemical composition, route of administration and other food constituents**.

1. **Frequency** of sugar-containing food is directly proportional to caries experience.
2. **In-between meal snacks** (candies, cookies, chewing gum, carbonated beverages) increase caries.
3. Frequent sucrose, even at **1.25%**, drops pH to **between 4 and 5**.
4. High salivary sugar with **prolonged clearance time** correlates with caries activity.
5. **Retentive, sticky, sweet** foods with little detergent property are potentially highly cariogenic.
6. **Mono- and disaccharides** are more harmful than polysaccharides, being easily fermentable.

### Saliva *(p197)*
* Normally **supersaturated** with calcium and phosphorus, so hydroxyapatite does not dissolve while pH is maintained.
* Bicarbonates and phosphates buffer a pH drop; **stimulated saliva** has more bicarbonate and buffers better.
* Critical pH **5.2 to 5.5**, depending on calcium and phosphate of the mixed saliva (TPD4 p508: about 5.5).
* **Post-eruptive maturation:** the erupted tooth is not fully mature; saliva helps it become less prone to caries.
* Calcium and phosphate exist as **ultrafilterable** (can precipitate) and **non-ultrafilterable** (bound to statherin and proline-rich proteins, which block crystal growth).

### Table 5.5: Mechanisms of Salivary Factors *(p198; read from page image)*
| Factor | Mineralization | Bacteria | Aggregation or adherence | pH |
| :--- | :--- | :--- | :--- | :--- |
| **Bicarbonate** | - | - | - | Main buffer in saliva |
| **Urea; arginine-rich proteins** | - | - | - | Release NH3 |
| **Lactoferrin** | - | Binds iron; also inhibits independently of iron | - | - |
| **Lysozyme** | - | Hydrolyzes cell wall polysaccharides | May promote clearance through aggregation | - |
| **Peroxidase** | - | Produces OSCN, inhibits glycolysis | - | - |
| **Secretory IgA** | - | Neutralizes toxins and enzymes | Binds bacterial surface, prevents adherence | - |
| **Alpha amylase** | - | Produces glucose and maltose | Indirectly produces glucans | - |
| **Histatins** | Bind hydroxyapatite, aid supersaturation | Some inhibition of mutans streptococci | - | - |
| **Proline-rich proteins** | Bind hydroxyapatite, aid supersaturation | - | Promote adherence in some cases | - |
| **Cystatins** | Bind hydroxyapatite, aid supersaturation | - | - | - |
| **Statherin** | Bind hydroxyapatite, aid supersaturation | - | Promote adherence in some cases | - |
| **Mucins** | Physical and chemical barrier in pellicle | - | Aggregation and clearance (MG2) | - |

### Plaque *(p197, p199)*
* The **plaque-tooth interface** is what matters: acid **localized** on the tooth, held by plaque as a reservoir for long periods.
* Two factors: (a) **buffering ability** of plaque and the diffusion or concentration of lactic acid; (b) **quantity and quality** of the flora: high S. mutans versus benign Actinomyces and Veillonella."""
            },
            {
                "title": "6. Other Factors",
                "content": """| Factor *(TOP Reference, p199)* | Points |
| :--- | :--- |
| **Heredity** | Racial tendency follows hereditary patterns; Black children showed less caries than a comparable group of white children; high DMF parents have high DMF offspring; **identical twins** resemble each other more than fraternal twins |
| **Systemic conditions** | **Xerostomia** (drugs, irradiation, diabetes mellitus); cystic fibrosis and phenylketonuria through special diets and life style |
| **Medicated syrups** | Chronic **sucrose-sweetened syrups** increase caries in both dentitions |
| **Prenatal deficiency** | Protein, minerals and vitamins: predispose the infant |
| **Vitamins** | High caries in hypoplasia from vitamin deficiency; infants with rampant caries and no nursing bottle were strongly associated with **vitamin deficiency** |
| **Protein** | Deficiency delays eruption and increases susceptibility; protein also protects against demineralization |
| **Trace elements** | **Selenium, cadmium, lead, manganese, barium** increase caries experience |"""
            },
            {
                "title": "7. High-Yield Viva Pearls & Rapid Review",
                "content": """* Triad + time = **tetralogy** *(TOP p194)*.
* **S. mutans starts, lactobacillus follows** *(TOP p196)*.
* First window **7-24 months**, second **6-12 years** *(TOP p196)*.
* Fluorapatite survives pH 5.0-5.5; below **4.5** nothing survives *(TOP p194)*.
* **Catch question:** which has more fluoride, enamel or dentin? In this table dentin, 873 against 410 ppm *(TOP p194)*.
* **Catch question:** complexing theory, whose? Lura 1967 *(TOP p193)*; TPD4 names no author *(p506)*; it gives Egglers-Lura 1967 only for sucrose-chelation *(p506)*."""
            },
            {
                "title": "8. Must-Draw Diagram: Caries Tetralogy with Secondary Factors",
                "content": """Draw **four overlapping circles** (tooth, flora, substrate, time) with caries at the centre, a saliva ring, and the secondary factors listed beside each; below, the pH strip of the de- and remineralization cycle. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "First versus Second Window of Infectivity",
                "headers": ["Feature", "First window", "Second window"],
                "rows": [
                    ["Age", "7-24 months", "6-12 years"],
                    ["Teeth erupting", "Primary", "Permanent"],
                    ["Reason", "Virgin habitat without competition", "New surfaces emerge"]
                ]
            },
            {
                "title": "Surface versus Subsurface Enamel",
                "headers": ["Feature", "Surface", "Subsurface"],
                "rows": [
                    ["Caries resistance", "More", "Less"],
                    ["Fluoride, zinc, lead, iron", "More", "Less"],
                    ["Carbonate and water", "Less", "More"],
                    ["Organic material", "More", "Less"]
                ]
            }
        ],
        "must_draw": "Four overlapping circles of the caries tetralogy (tooth, flora, substrate, time) with secondary factors, a saliva ring, and the pH strip showing hydroxyapatite and fluorapatite dissolving.",
        "viva_questions": [
            "What is the caries tetralogy? (Answer: Newbrun 1982: tooth, microflora, substrate and time [TOP p194].)",
            "Name the endogenous theories. (Answer: Humoral and vital [TOP p192].)",
            "What is the Burch and Jackson hypothesis? (Answer: Genes decide whether a tooth site is at risk through an abnormal mitotic control protein affecting odontoblasts, 1970 [TOP p193].)",
            "Who proposed the complexing and phosphorylating theory? (Answer: Lura, 1967 [TOP p193].)",
            "What happens at pH 5.5 to 5.0? (Answer: Hydroxyapatite dissolves and fluorapatite forms if fluoride is present [TOP p194].)",
            "At what pH do both apatites dissolve? (Answer: 4.5 and below [TOP p194].)",
            "Fluoride content of sound enamel and dentin? (Answer: 410 and 873 ppm [TOP p194].)",
            "Time for S. mutans to penetrate enamel? (Answer: 5-6 years for 2.7 mm [TOP p196].)",
            "When do lactobacilli increase? (Answer: Only after a carious lesion has developed [TOP p196].)",
            "What is the window of infectivity? (Answer: The period of initial acquisition of mutans streptococci, 7-24 months [TOP p196].)",
            "What is the second window? (Answer: 6-12 years, in the permanent dentition [TOP p196].)",
            "What is post-eruptive maturation? (Answer: Maturation of the erupted tooth, aided by saliva, making it less prone to caries [TOP p197].)",
            "Critical pH according to TOP? (Answer: 5.2 to 5.5, depending on salivary calcium and phosphate [TOP p197].)",
            "Which trace elements increase caries? (Answer: Selenium, cadmium, lead, manganese and barium [TOP p199].)",
            "Which salivary mucin clears bacteria? (Answer: MG2 [TOP p198].)"
        ]
    },
    # ------------------------------------------------------------------
    # TOPIC 2: DEFINITIONS AND HIGH RISK CHILD
    # ------------------------------------------------------------------
    {
        "id": "caries_ch39_risk_definitions_high_risk",
        "title": "Caries Risk Assessment: Definitions, Uses and the High Risk Child",
        "badge": "Long Essay Model",
        "category": "Dental Caries",
        "reading_time": "9 min read",
        "key_points": [
            "Caries risk assessment predicts future caries before clinical onset; an activity test estimates the present state (TPD4 Reference, p525).",
            "Risk factor is directly involved (plaque, saliva, diet); risk indicator is indirectly associated (socioeconomic) (TPD4 p525).",
            "Beck: a risk model excludes predictors like past disease; a prediction model includes any good predictor (TPD4 p525).",
            "Three approaches: past caries experience, socioeconomic factors, biological factors (TPD4 p525).",
            "Snyder listed the ideal requirements of a caries activity test (TPD4 p525).",
            "High risk child: solid sugar exposure over 3, liquid over 5, S. mutans above 10^5 (TOP Reference, p200).",
            "Most susceptible: primary second molar; permanent first molar. Least: primary central; lower cuspid (TOP p201)."
        ],
        "clinical_pearl": "No single, simple caries test exists because caries is a complex disease: test the factors, then treat the main ones, 'not only to fill the cavity' (TPD4 p526).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Define and explain caries risk assessment. (*TPD4 questionnaire, p533*)
* **Short Notes (5 Marks each):** (a) High risk versus low risk child (*TOP p202*); (b) Uses of caries risk assessment; (c) Ideal requirements of a caries activity test.
* **Brief Answers (2 Marks each):** (1) Caries activity versus caries susceptibility; (2) Risk factor versus risk indicator; (3) Most and least susceptible teeth (*TOP p202*); (4) Beck's risk model; (5) Prediction model.

### Definitions (quote word for word)
> **Caries risk assessment:** "Caries risk assessment can be defined as a procedure to predict future caries development before the clinical onset of the disease." *(TPD4 Reference, p525)*

> **Caries activity test:** "Caries activity test are defined as tests that estimate the actual state of disease activity (progression/regression)." *(TPD4 Reference, p525)*

> **Risk factor:** "Risk factor is defined as factor which plays an essential role in the etiology and occurrence of the disease, like the lifestyle and biochemical determinants to which the tooth is directly exposed and which contribute to the development or progression of the lesion (plaque, saliva, diet, etc.)." *(TPD4 Reference, p525)*

> **Risk indicator:** "Risk indicator is a factor or circumstance that is indirectly associated with the disease like socioeconomic factors and epidemiologic factors." *(TPD4 Reference, p525)*

> **Caries susceptibility and activity (TOP):** "Caries susceptibility refers to the number of new lesions that may develop in an individual over a period of time while caries activity suggests the number of lesions that an individual has at the time of recording (new and old)." *(TOP Reference, p201; read from page image)*

> **Caries-risk assessment (AAPD):** "Caries-risk assessment is the determination of the likelihood of the increased incidence of caries (ie, new cavitated or incipient lesions) during a certain time period or the likelihood that there will be a change in the size or activity of lesions already present." *(AAPD Guideline, p2)*"""
            },
            {
                "title": "2. Concept, Models and Uses",
                "content": """### The Idea *(TPD4 Reference, p525)*
(a) **Identify** those most likely to develop caries; (b) **provide** them proper preventive and treatment measures.

### Beck's Models *(p525)*
| Model | Used when | Rule |
| :--- | :--- | :--- |
| **Risk model** | One wants risk factors as points for intervention | **Excludes** risk predictors such as past disease and number of teeth, as they do not cause further disease |
| **Prediction model** | One wants to know **who** is at high risk | Maximizes **sensitivity and specificity**; any good predictor may be included |

### Three Approaches *(p525)*
1. Past caries experience. 2. Socioeconomic factors. 3. Biological factors.

### Uses *(p526)*
1. Determine need and extent of personalized preventive measures.
2. Motivation of the patient.
3. Monitor the effectiveness of programs.
4. Criteria for success of therapeutic measures.
5. Identify high-risk groups.
6. Determine need for caries control measures.
7. Aid in recall appointments.
8. Aid in selection of patients for caries study.

### Two Situations Where Tests Matter *(p525-526)*
* **Individual treatment:** shows which etiological factors are present; repeated tests check the effect.
* **Prediction:** finds the group that develops much more caries, before irreversible lesions are established.

### Ideal Caries Activity Test (Snyder) *(p525)*
Sound theoretical basis; simple; easy to perform; inexpensive; little time for test and result; adaptable for chair-side; accurate and reproducible; maximal correlation with clinical status; good validity, reliability and feasibility."""
            },
            {
                "title": "3. Risk Factors in Children",
                "content": """### Fig. 39.1: 'Nonexclusive' Contributory Disease Model *(TPD4 Reference, p526; read from page image)*
| Branch | Factors |
| :--- | :--- |
| **Infectious agent** | S. mutans (serotype, quantity); others: lactobacilli, Actinomyces, other streptococci |
| **Genetics** | Immune system (IgA, IgG); saliva (flow, composition); tooth morphology (formation disorders, pits and fissures) |
| **Environment** | **Teeth present:** number, type (primary, permanent), caries history (current or restored; occlusal or interproximal), sealants |
| | **Family caries history:** mother's flora and caries history, siblings |
| | **Sugar:** frequency, amount, timing (bedtime) |
| | **Socioeconomic status, fluoride exposures, dental visit frequency, cultural practices** |
| | **Other:** xerostomia, antibiotics, orthodontic appliances |

### Table 5.6: High and Low Risk Child *(TOP Reference, p200; read from page image)*
| History | High risk child | Low risk child |
| :--- | :--- | :--- |
| **Social** | Low socioeconomic status; high caries in siblings; poor dental awareness; low motivation | Middle or upper class; low caries in siblings; conscious of dental health; high motivation |
| **Medical** | Handicapped (poor manual control); conditions predisposing to xerostomia; long term cariogenic medicines (syrups); **traumatic delivery** | No medical problem, handicap or salivary deficiency; normal birth |
| **Dietary** | Frequent sugar: **solid exposure > 3, liquid exposure > 5**; refined carbohydrate; pacifier habits, prolonged breast feeding | Sugar in limits; less refined carbohydrate; no such history |
| **Fluoride** | Deficient; no supplements or toothpaste | Optimum water fluoride; supplements if indicated; toothpaste used |
| **Oral hygiene** | Poor, excessive plaque | Fair |
| **Saliva** | Low buffering; S. mutans **more than 10^5**; lactobacillus 'less than 10,000/ml' (as printed) | High buffering; S. mutans **less than 10^5**; lactobacillus **less than 1000/ml** |

[NOTE: the high-risk lactobacillus entry is printed 'less than 10,000/ml'. TOP p201 states that **more** than 10,000 CFU/ml is high, so 'more than' is almost certainly meant.]"""
            },
            {
                "title": "4. Caries Susceptibility of Teeth and Surfaces",
                "content": """Descending order *(TOP Reference, p201; read from page image)*:

| Dentition | Most to least susceptible |
| :--- | :--- |
| **Primary teeth** | Second molar, first molar, canine, lateral, central |
| **Permanent teeth** | First molars; second molars; upper second bicuspids; upper first and lower second bicuspids; upper central and lateral; upper cuspids and lower first bicuspids; lower central and lateral incisors and lower cuspids |
| **Surfaces in primary teeth** | Occlusal; molar interproximal; incisor interproximal |

Susceptibility varies between individuals, between teeth and between surfaces."""
            },
            {
                "title": "5. High-Yield Viva Pearls & Rapid Review",
                "content": """* Risk = **future**; activity = **present** *(TPD4 p525)*.
* Past caries belongs in a **prediction** model, not a **risk** model *(TPD4 p525)*.
* **3 solid, 5 liquid** exposures mark high risk *(TOP p200)*.
* First tooth to look at: **primary second molar, permanent first molar** *(TOP p201)*.
* **Catch question:** socioeconomic status, factor or indicator? Indicator *(TPD4 p525)*."""
            },
            {
                "title": "6. Must-Draw Diagram: High and Low Risk Child",
                "content": """Draw a **balance**: high risk factors on one pan and protective ones on the other, with the six histories (social, medical, dietary, fluoride, oral hygiene, saliva). View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Risk Factor versus Risk Indicator",
                "headers": ["Feature", "Risk factor", "Risk indicator"],
                "rows": [
                    ["Link with caries", "Essential role in etiology, direct exposure", "Indirect association"],
                    ["Examples", "Plaque, saliva, diet", "Socioeconomic, epidemiologic factors"]
                ]
            },
            {
                "title": "Caries Susceptibility versus Caries Activity",
                "headers": ["Feature", "Susceptibility", "Activity"],
                "rows": [
                    ["Meaning", "New lesions that may develop", "Lesions present now, new and old"],
                    ["Time", "Over a period", "At the time of recording"]
                ]
            }
        ],
        "must_draw": "A balance with high-risk features (low socioeconomic status, xerostomia, solid sugar over 3, liquid over 5, no fluoride, plaque, S. mutans above 10^5) against low-risk features.",
        "viva_questions": [
            "Define caries risk assessment. (Answer: A procedure to predict future caries development before the clinical onset of the disease [TPD4 p525].)",
            "Define a caries activity test. (Answer: A test that estimates the actual state of disease activity, progression or regression [TPD4 p525].)",
            "Risk factor or indicator: diet? (Answer: Risk factor [TPD4 p525].)",
            "Why does a risk model exclude past caries? (Answer: Past disease does not cause further disease [TPD4 p525].)",
            "Three approaches to risk assessment? (Answer: Past caries experience, socioeconomic, biological [TPD4 p525].)",
            "Who summarized the ideal requirements of an activity test? (Answer: Snyder [TPD4 p525].)",
            "Give four uses of risk assessment. (Answer: Personalized prevention, motivation, monitoring programs, identifying high-risk groups [TPD4 p526].)",
            "Is there a single test for caries? (Answer: No, because caries is a complex disease [TPD4 p526].)",
            "S. mutans count in a high risk child? (Answer: More than 10^5 [TOP p200].)",
            "Sugar exposures in a high risk child? (Answer: Solid more than 3, liquid more than 5 [TOP p200].)",
            "Most susceptible primary tooth? (Answer: Second molar [TOP p201].)",
            "Most susceptible permanent tooth? (Answer: First molar [TOP p201].)",
            "Least susceptible permanent teeth? (Answer: Lower incisors and lower cuspids [TOP p201].)",
            "Most susceptible surface in primary teeth? (Answer: Occlusal [TOP p201].)"
        ]
    },
    # ------------------------------------------------------------------
    # TOPIC 3: MICROBIAL TESTS
    # ------------------------------------------------------------------
    {
        "id": "caries_ch39_microbial_tests",
        "title": "Microbial Tests: Mutans Streptococci and Lactobacilli",
        "badge": "Long Essay Model",
        "category": "Dental Caries",
        "reading_time": "10 min read",
        "key_points": [
            "Mutans tests: laboratory (MSB agar), chair-side (Strip Mutans), survey, selective and adherence methods (TPD4 Reference, p526-528).",
            "Strip Mutans: chew paraffin 1 min, incubate 48 hours at 35-37 C, score 0 to 3; class 3 = 10^6 CFU/mL (TPD4 p527).",
            "Bacitracin inhibits all other oral streptococci except mutans on mitis salivarius medium (TOP Reference, p202).",
            "Adherence method: 0.1 mL saliva, tube at 60 degrees, 37 C, 24 hours (TPD4 p527).",
            "Lactobacillus count: Hadley 1933; highest before breakfast; over 10,000 = marked activity (TPD4 p528).",
            "Dentocult LB: Larmas 1975, dip slide with modified Rogosa agar (TOP p201)."
        ],
        "clinical_pearl": "A raised mutans count does not prove caries: many infected people have no caries and some with abundant caries have no mutans, so its diagnostic value is only relative (TOP p201).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** What are the microbial tests for mutans streptococci detection? (*TPD4 questionnaire, p533*)
* **Short Notes (5 Marks each):** (a) Strip mutans test; (b) Lactobacillus count test; (c) Dentocult LB.
* **Brief Answers (2 Marks each):** (1) MSB agar; (2) Adherence method; (3) Role of bacitracin; (4) Uses of the S. mutans test; (5) Interpretation of the lactobacillus count."""
            },
            {
                "title": "2. Mutans Streptococci: Laboratory, Chair-side and Survey Methods",
                "content": """### 1. Laboratory Method *(TPD4 Reference, p526)*
1. Collect saliva or plaque.
2. Mix with transport medium and send to a laboratory.
3. Incubate on a selective medium, commonly **mitis-salivarius-bacitracin (MSB) agar**.
4. Count colonies: **CFU per mL saliva**.

**Screening variant:** wooden spatulas contaminated with saliva are pressed directly on selective agar; colonies on a set area are counted. No transport, dilution or plating.

### 2. Chair-side Method: Strip Mutans (Dentocult SM) *(p527; flowchart read from page image)*
**Basis:** mutans streptococci grow on **hard surfaces**, in a selective broth of **high sucrose with bacitracin**.
**Kit:** test strips, bacitracin discs, tubes with broth, paraffin, standard chart.

1. Add bacitracin discs to the broth **at least 15 min** before use.
2. Chew paraffin for **1 min**.
3. Turn the plastic strip around in the mouth.
4. Withdraw it through **closed lips**, leaving a thin layer of saliva.
5. Incubate in the broth **48 hours at 35-37 C**.
6. Compare with the chart: **class 0 (low) to 3 (high, 10^6 CFU per mL)**. Colonies are small dots, dark to pale blue.

### 3. Survey Method *(p527)*
* Field studies: plates in plastic bags of **expired air**, sealed (**Seal-a-Meal**), incubated at **37 C**.
* More than **100 CFU** is proportional to more than **10^8 CFU per mL** of saliva by conventional methods (printed 108)."""
            },
            {
                "title": "3. Mutans Streptococci: Selective and Adherence Methods",
                "content": """### 4. Selective Method (Kristoffersson and Bratthall) *(TPD4 Reference, p527; flowchart read from page image)*
Shows mutans at **specific sites**. Equipment: sterile toothpicks, Ringer solution, platinum loop, mitis-salivarius agar with **sulphadimetine**, incubator.

1. Collect plaque from the **gingival third of the buccal** surface; insert toothpicks into the approximal spaces.
2. Place in **Ringer's solution**; shake to homogeneity.
3. Press contaminated sides on selective agar.
4. Incubate at **37 C for 72 hours**; identify sites with or without mutans.

### 5. Adherence Method *(p527-528)*
Grades saliva by the ability of S. mutans to **adhere to glass** when grown in **sucrose-containing broth**. MSB broth (Showa Yakuhin Kako, Tokyo) receives a paper strip with **bacitracin, tellurite and crystal violet**, eluted within **10 minutes**.

1. Inoculate **0.1 mL unstimulated saliva** in MSB broth.
2. Set tubes at **60 degrees**; incubate aerobically at **37 C for 24 hours**.
3. Remove the supernatant; examine cells adhering to the glass microscopically and score.

| Score | Growth on glass |
| :--- | :--- |
| **-** | No growth; S. mutans less than **10^4** CFU per mL |
| **+** | A few deposits, 1-10 |
| **++** | Scattered deposits of smaller size |
| **+++** | Numerous minute deposits with more than 20 large ones; S. mutans above **10^5** CFU per mL |

### Commercial Systems *(TOP Reference, p202)*
| System | Author | Maker |
| :--- | :--- | :--- |
| **MSBB method** | Matsukubo et al 1981 | Showa Yakuhin, Tokyo |
| **Caries Screen SM** | Jordan et al 1987 | Apo Diagnostics, Toronto |
| **Strip mutans test** | Jensen and Bratthall 1989 | Orion Diagnostica, Espoo, Finland |

All rest on one fact: **bacitracin inhibits all other oral streptococci except mutans** on mitis salivarius medium.

### Uses of the S. mutans Test *(TOP p202)*
1. Preselection for dental examination (not accurate enough for final diagnosis).
2. Demonstration of cariogenic infection.
3. Objective evaluation of a **mouthrinse** medication.
4. Didactic purposes in health education.
5. Finding **mutans bearing parents before eruption** of the child's deciduous teeth."""
            },
            {
                "title": "4. Lactobacillus Count Test",
                "content": """### Background
* Introduced by **Hadley in 1933** *(TPD4 Reference, p528)*. One of the earliest and most used tests; in the 1920s lactobacilli were thought to be the cause of caries *(TOP Reference, p201)*.
* Estimates **acidogenic and aciduric** bacteria by colonies on **LBS agar (Rogosa)**. Count is higher in the **early morning before breakfast and brushing** *(TPD4 p528)*.
* **Equipment:** saliva-collecting bottles, paraffin, two 9-mL tubes of saline, two agar plates, two bent glass rods, incubating facilities, Quebec counter, pipettes.

### Laboratory Method *(TPD4 p528; flowchart read from page image)*
1. Obtain saliva by chewing paraffin.
2. Shake with **glass beads** to break up aggregates.
3. Mix with buffer; **1 mL** of the **10^-2 and 10^-3** dilutions with **10 mL melted SL-agar**.
4. Pour 10 mL into the Petri dish.
5. Incubate at **37 C for 4 days**.
6. Count the **whitish dots**.

### Chair-side Method: Dentocult LB
* **Larmas (1975):** undiluted saliva is run over a **dip slide** coated with slightly modified **Rogosa agar** *(TOP p201)*; aerobic incubation **4 days at 37 C**; compare with the maker's chart *(TPD4 p528)*.
* Correlation with caries experience **65-90%** *(TOP p201)*.

| Lactobacilli per mL *(TPD4 p528)* | Caries activity |
| :--- | :--- |
| **0-1000** | Little or none |
| **1000-5000** | Slight |
| **5000-10,000** | Moderate |
| **More than 10,000** | Marked |

TOP: more than **10,000 CFU/ml high**, less than **1000 low** *(p201)*.

### Indications for Dentocult LB *(TOP p201)*
1. Pre-selection for yearly or half yearly check-ups.
2. Educational aid for motivation and dietary counseling; show and explain the results.
3. Control of the efficacy of dietary counseling.
4. A high, steady count may indicate a **medically compromised** patient, e.g. **diabetes mellitus**.
5. An **unchanged** value is a **contraindication** for expensive bridges, implants or orthodontic treatment; an insurance for the dentist against accusations of malpractice."""
            },
            {
                "title": "5. High-Yield Viva Pearls & Rapid Review",
                "content": """* SM = strep mutans, **2 days**; LB = lactobacillus, **4 days** *(TPD4 p527-528)*.
* Hadley 1933; Larmas 1975; Jensen and Bratthall 1989 *(TPD4 p528; TOP p201-202)*.
* **Catch question:** which count tells about diet? Lactobacillus: used in dietary counseling *(TOP p201)*.
* **Catch question:** why sucrose in the broth? Mutans adheres to hard surfaces when grown in sucrose *(TPD4 p527)*."""
            },
            {
                "title": "6. Must-Draw Diagram: Strip Mutans and Dentocult LB",
                "content": """Draw two **flow strips**: Strip Mutans (discs 15 min, chew 1 min, strip, closed lips, 48 hours, score 0-3) and Dentocult LB (saliva over dip slide, 4 days, count bands). View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Strip Mutans versus Dentocult LB",
                "headers": ["Feature", "Strip Mutans (SM)", "Dentocult LB"],
                "rows": [
                    ["Organism", "Mutans streptococci", "Lactobacilli"],
                    ["Carrier", "Plastic strip in selective broth", "Dip slide with modified Rogosa agar"],
                    ["Incubation", "48 hours at 35-37 C", "4 days at 37 C"],
                    ["Result", "Class 0-3", "Count compared with chart; over 10,000 high"],
                    ["Best use", "Cariogenic infection, mothers", "Dietary counseling"]
                ]
            }
        ],
        "must_draw": "Two flow strips: Strip Mutans (15 min, 1 min, 48 hours, class 0-3) and Dentocult LB (dip slide, 4 days, bands of 1000, 5000 and 10,000 per mL).",
        "viva_questions": [
            "Name the five methods of detecting mutans streptococci. (Answer: Laboratory, chair-side, survey, selective, adherence [TPD4 p526-527].)",
            "What is MSB agar? (Answer: Mitis-salivarius-bacitracin agar, selective for mutans [TPD4 p526].)",
            "Why is bacitracin added? (Answer: It inhibits other oral streptococci except mutans [TOP p202].)",
            "How long is the Strip Mutans test incubated? (Answer: 48 hours at 35-37 C [TPD4 p527].)",
            "What does class 3 mean? (Answer: High count, equivalent to 10^6 CFU per mL [TPD4 p527].)",
            "At what angle are the adherence tubes set? (Answer: 60 degrees, 37 C, 24 hours [TPD4 p527].)",
            "Who described the site-specific toothpick method? (Answer: Kristoffersson and Bratthall [TPD4 p527].)",
            "Who introduced the lactobacillus count? (Answer: Hadley, 1933 [TPD4 p528].)",
            "Medium for lactobacilli? (Answer: LBS agar, Rogosa [TPD4 p528].)",
            "When are lactobacilli highest in saliva? (Answer: Early morning before breakfast and brushing [TPD4 p528].)",
            "Count for marked caries activity? (Answer: More than 10,000 per mL [TPD4 p528].)",
            "Who developed Dentocult? (Answer: Larmas, 1975 [TOP p201].)",
            "Which systemic disease raises lactobacilli? (Answer: Diabetes mellitus [TOP p201].)",
            "What does an unchanged Dentocult-LB value contraindicate? (Answer: Expensive bridges, implants or orthodontic treatment [TOP p201].)"
        ]
    },
    # ------------------------------------------------------------------
    # TOPIC 4: ACTIVITY TESTS
    # ------------------------------------------------------------------
    {
        "id": "caries_ch39_activity_tests_buffer",
        "title": "Caries Activity Tests and Salivary Buffer Capacity",
        "badge": "Long Essay Model",
        "category": "Dental Caries",
        "reading_time": "9 min read",
        "key_points": [
            "Snyder test: rate of acid formation in glucose agar at pH 4.7-5 with bromcresol green; read at 24, 48, 72 hours (TPD4 Reference, p528).",
            "Yellow at 24 h marked, 48 h definite, 72 h limited; green at 72 h inactive (TPD4 p529).",
            "Alban test: simplified Snyder, 4 days at 98.6 F, blue to yellow (TPD4 p529).",
            "Swab test: Grainger 1965, no saliva needed, 48 hours; pH 4.1 marked, over 4.6 inactive (TPD4 p529).",
            "Reductase test: diazoresorcinol, blue to red to colorless; Treatex kit; 15 minutes (TPD4 p529).",
            "Buffer capacity: acid needed from pH 7 to 6; Dentobuff strip yellow low, green intermediate, blue normal (TPD4 p530)."
        ],
        "clinical_pearl": "For a very young or uncooperative child choose the swab test: it samples the buccal surfaces with a cotton applicator and needs no saliva collection (TPD4 p529).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Enumerate the caries activity tests and describe the Snyder test.
* **Short Notes (5 Marks each):** (a) Snyder test (*TPD4 questionnaire, p533*); (b) Reductase test and its color changes (*TPD4 p533*); (c) Salivary buffer capacity test (*TPD4 p533*).
* **Brief Answers (2 Marks each):** (1) Alban test; (2) Swab test; (3) Dentobuff; (4) Bromcresol green; (5) Diazoresorcinol.

The best evaluated caries activity tests are **Snyder, Alban, Reductase and Swab** *(TPD4 Reference, p533)*."""
            },
            {
                "title": "2. Snyder Test",
                "content": """### Principle *(TPD4 Reference, p528)*
Measures the ability of salivary microorganisms to form **organic acids** from carbohydrate: the **rapidity of acid formation** when stimulated saliva is inoculated into **glucose agar at pH 4.7 to 5** with **bromcresol green**.

**Equipment:** saliva-collecting bottles, paraffin, tube of Snyder glucose agar with bromcresol green, pipettes, incubator.

### Procedure *(flowchart read from page image)*
1. Collect saliva **before breakfast** by chewing paraffin.
2. Melt a tube of Snyder glucose agar and cool to **50 C**.
3. Shake the saliva vigorously for **3 minutes**.
4. Pipette **0.2 mL** saliva into the agar; mix immediately by rotating.
5. Let it solidify; incubate at **37 C**.
6. Observe the color after **24, 48 and 72 hours** against an uninoculated tube on a white background.

| Color | 24 hours | 48 hours | 72 hours |
| :--- | :--- | :--- | :--- |
| **Yellow** | Marked | Definite | Limited |
| **Green** | Continue to incubate | Continue to incubate | **Caries inactive** |

**Advantages:** simple equipment and procedure, only some training, cost effective. **High correlation** with the lactobacillus plate count."""
            },
            {
                "title": "3. Alban, Swab and Reductase Tests",
                "content": """### Alban Test *(TPD4 Reference, p529; flowchart read from page image)*
A **simplified substitute for the Snyder test**: simple, cost effective, motivational.

1. **60 g** of Snyder test agar in **1 liter** of water.
2. Bring to a boil over a low flame.
3. Distribute about **5 mL per tube**.
4. Autoclave **15 minutes**; cool; store in a refrigerator.
5. The patient expectorates a small amount of saliva directly into **2 tubes**.
6. Label; incubate at **98.6 F for 4 days**.
7. Observe daily for change from **blue to green to definite yellow** with falling pH.

| Depth of color change | Score |
| :--- | :--- |
| No change | - (printed as '3/4', a symbol error) |
| Beginning change | + |
| One half | ++ |
| Three fourths | +++ |
| Total change to yellow | ++++ |

### Swab Test (Grainger et al, 1965) *(p529)*
* For **young and uncooperative** patients: no saliva collection.
* Swab the **buccal surfaces** with a cotton applicator; incubate **48 hours**; read the pH.

| pH | Caries activity |
| :--- | :--- |
| **4.1** | Marked |
| **4.2-4.4** | Active |
| **4.5-4.6** | Slightly active |
| **Over 4.6** | Inactive |

### Reductase Test *(p529; flowchart read from page image)*
Measures the activity of the **reductase enzyme** of salivary bacteria: the rate at which **diazoresorcinol** changes from **blue to red to colorless**. Kit: **Treatex** (CW Erwin and Co.).

1. Chew flavored paraffin; expectorate into the calibrated tube.
2. At the **5 mL** mark, replace the reagent cap.
3. Saliva mixes with a fixed amount of diazoresorcinol.
4. Read the color after **30 seconds** and after **15 minutes**.

| Color | Time | Score | Caries activity |
| :--- | :--- | :--- | :--- |
| **Blue** | 15 min | 1 | Non-conducive |
| **Orchid** | 15 min | 2 | Slightly conducive |
| **Red** | 15 min | 3 | Moderately conducive |
| **Red** | Immediate | 4 | Highly conducive |
| **White** | Immediate | 5 | Extremely conducive |"""
            },
            {
                "title": "4. Salivary Buffer Capacity Test",
                "content": """### Significance *(TPD4 Reference, p529-530)*
* Maintains pH in saliva and plaque. **Inverse trend** with caries activity: mouths with many lesions often have lower buffering.
* **Weakly** correlated with caries increment and does **not correlate adequately** with activity; but below a threshold, caries is facilitated.
* **Measures** the milliliters of acid needed to lower saliva through an arbitrary interval such as **pH 7.0 to 6.0**, or acid or base to bring color indicators to their end point.
* **Equipment:** pH meter and titration equipment, **0.05 N lactic acid, 0.05 N base**, paraffin, sterile glass jars with a small amount of **oil**.

### Laboratory Method *(p530; flowchart read from page image)*
1. Collect **10 mL** (printed 10 mm) of stimulated saliva **under oil**, at least **1 hour after eating**.
2. Measure **5 mL** into a beaker.
3. Correct the pH meter to room temperature; adjust saliva to **pH 7.0** with lactic acid or base.
4. Re-record the level of lactic acid in the graduated cylinder.
5. Add lactic acid until **pH 6.0**.
6. The milliliters needed from 7.0 to 6.0 (printed '70 to 60') measure the buffer capacity; convertible to milliequivalents per liter.

### Chair-side Method: Dentobuff Strip *(p530)*
1. One **drop** of stimulated saliva on a strip containing acid and a pH indicator.
2. After reaction, compare the pad with the chart.
3. Read within **5 minutes**.

| Color | Buffer capacity |
| :--- | :--- |
| **Yellow** | Low |
| **Green** | Intermediate |
| **Blue** | Normal |"""
            },
            {
                "title": "5. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Yellow is bad** in Snyder, Alban and Dentobuff *(TPD4 p528-530)*.
* Snyder reads at 24, 48, 72 hours; Alban up to 4 days; swab 48 hours; reductase 15 minutes *(TPD4 p528-529)*.
* The fastest is **reductase**; the one without saliva is **swab** *(TPD4 p529)*.
* **Catch question:** Snyder green at 24 hours, caries inactive? No, continue to incubate *(TPD4 p529)*.
* **Catch question:** which test counts bacteria? None of these four: they measure acid or enzyme activity *(TPD4 p528-529)*."""
            },
            {
                "title": "6. Must-Draw Diagram: Color Changes of Activity Tests",
                "content": """Draw **colored tubes** for the Snyder test at 24, 48 and 72 hours, the reductase color row with scores 1-5, the swab pH scale and the Dentobuff strip. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Snyder versus Alban versus Swab versus Reductase",
                "headers": ["Feature", "Snyder", "Alban", "Swab", "Reductase"],
                "rows": [
                    ["Measures", "Rate of acid formation", "Depth of acid color change", "pH after incubation", "Reductase enzyme"],
                    ["Sample", "0.2 mL stimulated saliva", "Expectorated saliva", "Swab of buccal surfaces", "5 mL stimulated saliva"],
                    ["Indicator", "Bromcresol green", "Snyder agar, blue to yellow", "pH reading", "Diazoresorcinol"],
                    ["Time", "24-72 hours", "4 days", "48 hours", "15 minutes"]
                ]
            }
        ],
        "must_draw": "Color chart: Snyder tubes yellow at 24, 48, 72 hours; reductase blue, orchid, red, red, white scored 1-5; swab pH 4.1 to over 4.6; Dentobuff yellow, green, blue.",
        "viva_questions": [
            "Principle of the Snyder test? (Answer: Rapidity of acid formation by salivary organisms in glucose agar with bromcresol green [TPD4 p528].)",
            "pH of Snyder agar? (Answer: 4.7 to 5 [TPD4 p528].)",
            "Volume of saliva in the Snyder test? (Answer: 0.2 mL [TPD4 p528].)",
            "Snyder yellow at 48 hours? (Answer: Definite caries activity [TPD4 p529].)",
            "Green at 72 hours? (Answer: Caries inactive [TPD4 p529].)",
            "What is the Alban test? (Answer: A simplified substitute for the Snyder test [TPD4 p529].)",
            "Incubation of the Alban test? (Answer: 98.6 F for 4 days [TPD4 p529].)",
            "Who developed the swab test? (Answer: Grainger et al, 1965 [TPD4 p529].)",
            "Swab pH of 4.1? (Answer: Marked caries activity [TPD4 p529].)",
            "Indicator in the reductase test? (Answer: Diazoresorcinol [TPD4 p529].)",
            "Reductase score for immediate white? (Answer: 5, extremely conducive [TPD4 p529].)",
            "What is Treatex? (Answer: The reductase test kit [TPD4 p529].)",
            "What does buffer capacity measure? (Answer: Acid needed to lower saliva from pH 7.0 to 6.0 [TPD4 p530].)",
            "Dentobuff strip turning yellow? (Answer: Low buffer capacity [TPD4 p530].)",
            "When and how is saliva collected for the laboratory buffer test? (Answer: Under oil, at least one hour after eating [TPD4 p530].)"
        ]
    },
    # ------------------------------------------------------------------
    # TOPIC 5: CARIOGRAM
    # ------------------------------------------------------------------
    {
        "id": "caries_ch39_cariogram",
        "title": "Cariogram",
        "badge": "Short Note Model",
        "category": "Dental Caries",
        "reading_time": "6 min read",
        "key_points": [
            "Computer-based caries risk model; foundation by Bo Krasse (Goteborg), developed by Douglas Bratthall 1997 (Malmo) (TPD4 Reference, p530); Bratthall et al 1999 in TOP (p202).",
            "Five sectors: green, dark blue, red, light blue, yellow (TPD4 p531; TOP p202).",
            "Green = chance of avoiding caries; the bigger the better (TPD4 p531).",
            "Dark blue diet; red bacteria; light blue susceptibility; yellow circumstances (TPD4 p531).",
            "Ten factors are scored, clinical judgement preset at 1 (TPD4 p532).",
            "It expresses caries risk only (TPD4 p531)."
        ],
        "clinical_pearl": "Show the patient the pie: 'the green slice is your chance of staying cavity free'. The largest colored slice tells you where preventive effort will work best (TPD4 p531).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Short Note (5 Marks):** Describe the Cariogram. (*TPD4 questionnaire, p533; TOP p202*)
* **Brief Answers (2 Marks each):** (1) Green sector; (2) Factors in the light blue sector; (3) Who developed the Cariogram? (4) Advantages; (5) Preset value of clinical judgement."""
            },
            {
                "title": "2. What It Is and How It Is Made",
                "content": """### Development *(TPD4 Reference, p530)*
* **Bo Krasse** and team at **Goteborg** laid the foundation; **Douglas Bratthall (1997)** and coworkers at **Malmo** developed the computer model. TOP credits **Bratthall et al (1999)** *(TOP Reference, p202)*.
* A program whose algorithm gives a **'weighted' analysis**, mainly of biological factors, showing to what extent each etiological factor affects caries risk, with examples of preventive and treatment strategies.

### Steps *(p530)*
1. Examine the patient; collect data on bacteria, diet and susceptibility.
2. Score each factor on a predetermined scale and enter it.
3. The built-in formula draws a **pie diagram**; what the four risk sectors leave is the **green** sector.

### The Five Sectors *(TPD4 p531; TOP p202)*
| Color | Sector | Based on |
| :--- | :--- | :--- |
| **Dark blue** | Diet | Diet contents and diet frequency |
| **Red** | Bacteria | Amount of plaque and mutans streptococci |
| **Light blue** | Susceptibility | Fluoride program, saliva secretion and saliva buffer capacity |
| **Yellow** | Circumstances | Past caries experience and related diseases |
| **Green** | **Chance of avoiding caries** | What is left |

**Reading it:** bigger green is better; small green = low chance of avoiding caries = **high risk**. For the other sectors, smaller is better. It shows high, intermediate or low risk, the responsible factors, and where action will have the best effect. It **expresses caries risk only**.

### Example in the Book *(Fig. 39.2, p531; read from page image)*
Green 56%, diet 9%, bacteria 18%, susceptibility 9%, circumstances 9%."""
            },
            {
                "title": "3. The Ten Factors Scored",
                "content": """*(TPD4 Reference, p531-532)*

| Factor | What is judged | Data needed |
| :--- | :--- | :--- |
| **Caries experience** | Cavities, fillings, missing teeth; several new cavities in the preceding year score **3** even if fillings are few | DMFT, DMFS, new caries in the past year |
| **Related general diseases** | Diseases associated with caries | Medical history, medications |
| **Diet, contents** | Cariogenicity, fermentable carbohydrate | Diet history (lactobacillus count) |
| **Diet, frequency** | Meals and snacks per day, mean for a normal day | 24 hour or 3 day recall |
| **Plaque amount** | Hygiene, e.g. Silness-Loe index; allow for crowding | Plaque index |
| **Mutans streptococci** | S. mutans and S. sobrinus in saliva | Strip mutans or similar |
| **Fluoride program** | Fluoride available over the coming period | Interview |
| **Saliva secretion** | Paraffin-stimulated flow, mL per minute | Stimulated saliva test |
| **Saliva buffer capacity** | Capacity to buffer acids | Dentobuff or similar |
| **Clinical judgement** | Examiner's 'clinical feeling' | Preset score of **1** |

### Advantages *(p531)*
Affordable; user-friendly; easy to understand; motivates the patient; supports clinical decisions when selecting preventive strategies.

**Evidence:** the Cariogram and **CAMBRA** are the two tools validated in clinical trials and outcome studies *(AAPD Guideline, p1)*."""
            },
            {
                "title": "4. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Green good, everything else small** *(TPD4 p531)*.
* Light blue has **three** factors, all others two *(TPD4 p531)*.
* **Catch question:** does it plan the treatment? It gives examples of strategies but expresses risk only *(TPD4 p530)*.
* **Catch question:** 1997 or 1999? **1997** in TPD4, the newer book; TOP prints 1999 *(TPD4 p530; TOP p202)*."""
            },
            {
                "title": "5. Must-Draw Diagram: Cariogram Pie",
                "content": """Draw the **pie** with the five colored sectors, and write beside each the factors it combines. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Risk Sectors versus Green Sector",
                "headers": ["Feature", "Green sector", "Other four sectors"],
                "rows": [
                    ["Meaning", "Chance of avoiding caries", "Contribution to caries risk"],
                    ["Desired size", "Large", "Small"],
                    ["If small", "High caries risk", "Low contribution"]
                ]
            }
        ],
        "must_draw": "Cariogram pie with green (chance to avoid caries), dark blue (diet), red (bacteria), light blue (susceptibility) and yellow (circumstances) sectors and the factors in each.",
        "viva_questions": [
            "What is a Cariogram? (Answer: A computer program that shows a pie diagram of a possible overall caries risk scenario [TPD4 p530].)",
            "Who pioneered and who developed it? (Answer: Bo Krasse; Douglas Bratthall 1997 [TPD4 p530].)",
            "How many sectors? (Answer: Five [TOP p202].)",
            "What does green show? (Answer: Chance of avoiding caries [TPD4 p531].)",
            "What is the dark blue sector? (Answer: Diet: contents and frequency [TPD4 p531].)",
            "What is the red sector? (Answer: Bacteria: plaque amount and mutans streptococci [TPD4 p531].)",
            "What is the light blue sector? (Answer: Susceptibility: fluoride program, saliva secretion, buffer capacity [TPD4 p531].)",
            "What is the yellow sector? (Answer: Circumstances: caries experience and related diseases [TPD4 p531].)",
            "A small green sector means? (Answer: High caries risk [TPD4 p531].)",
            "Preset score of clinical judgement? (Answer: 1 [TPD4 p532].)",
            "Which test supplies the mutans score? (Answer: Strip mutans test [TPD4 p532].)",
            "Which test supplies buffer capacity? (Answer: Dentobuff [TPD4 p532].)",
            "Which plaque index is used as the example? (Answer: Silness-Loe [TPD4 p532].)"
        ]
    },
    # ------------------------------------------------------------------
    # TOPIC 6: CAT AND AAPD
    # ------------------------------------------------------------------
    {
        "id": "caries_ch39_cat_aapd_pathways",
        "title": "Caries-Risk Assessment Tool (CAT) and AAPD Care Pathways",
        "badge": "Long Essay Model",
        "category": "Dental Caries",
        "reading_time": "11 min read",
        "key_points": [
            "CAT classifies risk as low, moderate or high from clinical, environmental and general health factors (TPD4 Reference, p532).",
            "CAT is applied periodically, by dental and nondental personnel, and gives no diagnosis (TPD4 p533).",
            "No decay in 24 months is low; decay in 24 months moderate; in 12 months high (TPD4 p532).",
            "Current AAPD forms are by age: 0-5 and 6 years or older, with risk, protective and disease indicator factors (AAPD Guideline, p2-3).",
            "Recall: low 6-12 months, moderate 6, high 3 (AAPD Guideline, p4-5).",
            "Radiographs: low 12-24 months, moderate 6-12, high 6 (AAPD Guideline, p4-5)."
        ],
        "clinical_pearl": "Lesions and recent fillings are disease indicators, not causes: they do not produce caries, but they show that the factors that do are present (AAPD Guideline, p2).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Describe the caries-risk assessment tool and risk-based management of caries in children.
* **Short Notes (5 Marks each):** (a) CAT of the AAPD; (b) Management of a high caries risk child; (c) Active surveillance.
* **Brief Answers (2 Marks each):** (1) Caveats of CAT; (2) Disease indicators; (3) Protective factors; (4) Recall interval by risk; (5) CAMBRA."""
            },
            {
                "title": "2. CAT as Given in the Textbook",
                "content": """A first step to bring evidence into a concise, practical tool for dental and nondental providers, based on physical, environmental and general health factors *(TPD4 Reference, p532)*.

| | Low risk | Moderate risk | High risk |
| :--- | :--- | :--- | :--- |
| **Clinical conditions** | No decayed teeth in past **24 months**; no enamel demineralization (white-spot lesions); no visible plaque; no gingivitis | Decayed teeth in the past **24 months**; **one** area of enamel demineralization; gingivitis | Decayed teeth in the past **12 months**; **more than one** area of demineralization; radiographic enamel caries; visible plaque on anterior teeth; **high titers of mutans streptococci**; dental or orthodontic appliances; enamel hypoplasia |
| **Environmental characteristics** | Optimal systemic and topical fluoride; simple sugars primarily **at mealtimes**; regular care in an established **dental home** | Suboptimal systemic with optimal topical fluoride; **occasional (1-2)** between meal exposures; mid-level caregiver socioeconomics; irregular dental services | Suboptimal topical fluoride; **frequent (3 or more)** between meal exposures; low caregiver socioeconomic status; no usual source of care; **active decay in the mother** of a preschool child |
| **General health** | - | - | Special health care needs; conditions impairing saliva composition or flow |

[NOTE: enamel hypoplasia is printed within the high-risk list under environmental characteristics; it is placed here with the clinical conditions.]

### Caveats for Users *(p533)*
1. Classifies risk **at a point in time**, so apply it periodically.
2. Use when clinical guidelines call for caries risk assessment.
3. Any clinical setting with reliable clinical, environmental and general health information.
4. Dental and nondental personnel can use it; it does **not render a diagnosis**; users must know the presentation of caries and its factors.
5. Radiographs and microbiologic tests are included but **not essential**."""
            },
            {
                "title": "3. Current AAPD Forms (2022 Revision)",
                "content": """Supplement to the textbooks *(AAPD Guideline, p1-3; forms read from page image)*. Assessment starts with the **age 1 visit**.

**Why assess?** It treats the **disease process** instead of its outcome; explains the factors for the patient; individualizes preventive and restorative treatment and its frequency; anticipates progression or stabilization *(p1)*.

### Form for 0-5 Years *(p2)*
| Group | High risk | Moderate risk | Low risk |
| :--- | :--- | :--- | :--- |
| **Social, behavioral, medical** | Mother or caregiver has active caries; life-time of poverty or low health literacy; between-meal sugar **more than 3 times a day**; bottle or nonspill cup with sugar between meals or at bedtime | Recent immigrant; special health care needs | - |
| **Clinical** | Visible plaque; enamel defects | - | - |
| **Protective** | - | - | Fluoridated water or supplements; daily fluoridated toothpaste; professional topical fluoride; dental home |
| **Disease indicators** | White spot lesions; visible lesions; recent restorations or teeth missing due to caries | - | - |

### Form for 6 Years and Older *(p3)*
| Group | High risk | Moderate risk | Low risk |
| :--- | :--- | :--- | :--- |
| **Social, behavioral, medical** | Poverty or low health literacy; between-meal sugar more than 3 times a day | Recent immigrant; **hyposalivatory medication**; special health care needs | - |
| **Clinical** | Low salivary flow; visible plaque; enamel defects | Intraoral appliance; defective restorations | - |
| **Protective** | - | - | Fluoridated water; daily fluoridated toothpaste; professional topical fluoride; dental home |
| **Disease indicators** | Interproximal lesion; new white spot lesions; new cavitated lesions or lesions into dentin on radiograph; restorations in the last **3 years** (new patient) or **12 months** (patient of record) | - | - |

**Scoring:** no points; the level is set by the **preponderance** of factors with clinical judgment.

### Limitations *(p3)*
Past caries is not particularly useful in young children, activity matters more than number; salivary flow is difficult to measure; sugar frequency is hard to quantitate; sociodemographic factors are only a proxy; predictive ability across the life span is not determined; genome-level factors may account for substantial variation."""
            },
            {
                "title": "4. Risk-Based Management Pathways",
                "content": """Modern management is conservative: early detection, individual risk, **active surveillance**. Surgical treatment alone does not stop the disease, many lesions do not progress, and restorations have a finite life *(AAPD Guideline, p4)*.

| Item *(p4-5)* | Low risk | Moderate risk | High risk |
| :--- | :--- | :--- | :--- |
| **Recall** | 6-12 months | 6 months | **3 months** |
| **Radiographs** | 12-24 months | 6-12 months | **6 months** |
| **Water** | Fluoridated | Fluoridated, or supplements if deficient | Same as moderate |
| **Brushing** | Twice daily, fluoridated toothpaste | Same | 0-5 years: same. **6 years and over: 0.5% fluoride gel or paste** |
| **Professional topical fluoride** | - | Every 6 months | **Every 3 months** |
| **Silver diammine fluoride** | - | - | **38%** on cavitated lesions; consent for staining |
| **Diet counseling; sealants** | Yes | Yes | Yes |
| **Restorative** | Surveillance | Active surveillance of white spots; restore cavitated or enlarging lesions | Same, plus **interim therapeutic restorations** until permanent ones can be placed |

### Notes *(p4-5)*
* **Toothpaste:** a **smear** under 3 years, **pea-size** for 3-5 years and at 6 years, with parental supervision.
* **Surveillance:** periodic monitoring for progression. **Active surveillance:** active measures by parents and professionals to reduce the cariogenic environment and monitor progression.
* **Sealants:** decide on both individual and tooth-level risk.

### Recommendations *(p5-6)*
1. Risk assessment should be **routine** in new and periodic examinations.
2. Estimate low, moderate or high risk by a preponderance of factors.
3. Use **care pathways** based on age and risk."""
            },
            {
                "title": "5. High-Yield Viva Pearls & Rapid Review",
                "content": """* Decay-free 24 months low; decay within 24 moderate; within 12 high *(TPD4 p532)*.
* Between-meal sugar: textbook high risk is **3 or more**; current AAPD form **more than 3** a day *(TPD4 p532; AAPD p2)*.
* **3, 6, 6-12** months: recall for high, moderate, low *(AAPD p4)*.
* Validated tools: **Cariogram and CAMBRA** *(AAPD p1)*.
* **Catch question:** can a nurse use CAT? Yes, nondental personnel can; it is not a diagnosis *(TPD4 p533)*."""
            },
            {
                "title": "6. Must-Draw Diagram: Risk Ladder and Pathway",
                "content": """Draw a **three-step ladder** (low, moderate, high) with the textbook criteria on the left and recall, radiograph and fluoride intervals on the right. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Low versus Moderate versus High Risk (CAT)",
                "headers": ["Feature", "Low", "Moderate", "High"],
                "rows": [
                    ["Decay", "None in 24 months", "Within 24 months", "Within 12 months"],
                    ["White spots", "None", "One area", "More than one area"],
                    ["Between-meal sugar", "At mealtimes", "1-2", "3 or more"],
                    ["Recall (AAPD)", "6-12 months", "6 months", "3 months"]
                ]
            },
            {
                "title": "Risk Factor versus Disease Indicator",
                "headers": ["Feature", "Risk factor", "Disease indicator"],
                "rows": [
                    ["Causes caries?", "Thought to cause or predict it", "No"],
                    ["Example", "Plaque, sugar frequency", "White spot, recent restoration"]
                ]
            }
        ],
        "must_draw": "Three-step ladder of low, moderate and high caries risk with CAT criteria on one side and AAPD recall, radiograph and topical fluoride intervals on the other.",
        "viva_questions": [
            "What is CAT? (Answer: The AAPD Caries-Risk Assessment Tool, classifying risk as low, moderate or high [TPD4 p532].)",
            "Does CAT give a diagnosis? (Answer: No [TPD4 p533].)",
            "Why repeat CAT? (Answer: It classifies risk only at a point in time [TPD4 p533].)",
            "How many white spot areas make high risk? (Answer: More than one [TPD4 p532].)",
            "Between-meal sugar in moderate risk? (Answer: Occasional, 1-2 [TPD4 p532].)",
            "Which maternal finding makes high risk? (Answer: Active decay in the mother of a preschool child [TPD4 p532].)",
            "When should risk assessment begin? (Answer: At the age 1 visit [AAPD p2].)",
            "Name the two validated tools. (Answer: Cariogram and CAMBRA [AAPD p1].)",
            "What are disease indicators? (Answer: Lesions or recent restorations that show the causes are present but do not cause caries [AAPD p2].)",
            "Name three protective factors. (Answer: Fluoridated water, daily fluoridated toothpaste, professional topical fluoride, dental home [AAPD p2].)",
            "Recall for a high risk child? (Answer: Every 3 months [AAPD p4].)",
            "Radiographs for a high risk child? (Answer: Every 6 months [AAPD p4].)",
            "Concentration of silver diammine fluoride? (Answer: 38 percent [AAPD p4].)",
            "Toothpaste amount under 3 years? (Answer: A smear [AAPD p4].)"
        ]
    }
]
