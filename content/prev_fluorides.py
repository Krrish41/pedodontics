# -*- coding: utf-8 -*-
"""
Pedodontics Pro - Section 6: Preventive Pedodontics
Chapter 29: Fluorides
Sources: TPD4 Reference Ch 29 (PDF p351-376), checked against the 3rd edition,
TPD Reference Ch 29 (PDF p323-348), merged with TOP Reference 6.5 and 6.6
(PDF p247-279, appendix p743-744) and three AAPD documents: Fluoride Therapy
(2023), Policy on Use of Fluoride (2023) and the Silver Diamine Fluoride
guideline (2017), all cited as AAPD Guideline.

Essay topics:
1. Fluoride in the Environment, Foods and Metabolism
2. History of Fluorides and Milestone Studies
3. Mechanism of Action
4. Water and School Water Fluoridation
5. Salt, Milk, Sugar and Dietary Supplements
6. Professional Topical Fluorides: NaF, SnF2 and APF
7. Varnish, Foam, Silver Diamine Fluoride and Other Professional Methods
8. Self-Applied and Slow-Release Fluorides
9. Fluoride Toxicity and Fluorosis
10. Defluoridation and the Nalgonda Technique
11. Methods on the Horizon and Caries Vaccine
"""

CHAPTERS = [
    # ------------------------------------------------------------------
    # TOPIC 1: ENVIRONMENT, FOODS, METABOLISM
    # ------------------------------------------------------------------
    {
        "id": "prev_ch29_environment_foods_metabolism",
        "title": "Fluoride in the Environment and Foods, and the Metabolism of Fluoride",
        "badge": "Long Essay Model",
        "category": "Preventive Dentistry",
        "reading_time": "16 min read",
        "key_points": [
            "Fluoride: Latin Fluore, to flow; atomic weight 19, atomic number 9; most electronegative element, never found free (TPD4 Reference p351).",
            "Essential nutrient: US FDA Federal Register 1973; one of 14 essential elements of WHO (TPD4 p351).",
            "Lake Nakuru, Kenya: 2800 ppm, the highest water fluoride; tea 56.640 ppm, the highest common food (TPD4 p351-352).",
            "Absorbed mainly from the stomach by passive diffusion, inversely related to pH (TPD4 p354).",
            "Plasma half-life 4 to 10 hours (TPD p326); renal clearance 30 to 50 mL/min (TPD4 p354).",
            "Renal excretion: 30 percent in 3 hours, 40 to 60 percent in 24 hours (TPD4 p354).",
            "99 percent of body fluoride is in bone; in the tooth, cementum is highest at 4500 ppm (TPD4 p354)."
        ],
        "clinical_pearl": "Fluoride is absorbed faster from an acid stomach and slower with calcium or aluminum. That is why milk and antacids are the first aid for a swallowed overdose (TPD4 p354, p367; TOP p255, p268).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Discuss the distribution of fluoride in the environment (*TPD4 questionnaire, p374*) and describe the metabolism of fluoride (*TPD4 questionnaire, p374*).
* **Short Notes (5 Marks each):** (a) Absorption and excretion of fluoride; (b) Sources of fluoride (*TOP self-assessment, p272*); (c) Endemic fluoride areas in India (*TOP p273*).
* **Brief Answers (2 Marks each):** (1) What is fluoride? (*TOP p272*); (2) Plasma half-life of fluoride (*TOP p272*); (3) Lake Nakuru; (4) Fluoride content of cementum; (5) Best index of fluoride intake."""
            },
            {
                "title": "2. What Is Fluoride",
                "content": """| Point | Fact | Source |
| :--- | :--- | :--- |
| **Origin of the word** | "The term fluoride is derived from a Latin word Fluore, which means to flow." | TPD4 p351 |
| **Origin of the word** | From Russian **flor**, from Greek **floris** (destruction), and Latin **fluor**, to flow, since it was used as a **flux** | TOP p247 |
| **Atomic weight, number** | **19** and **9** | TPD4 p351; TOP p247 |
| **Nature** | Most electronegative and reactive element; never found in elemental form, only as a salt | TPD4 p351; TOP p247 |
| **Abundance** | **13th** among the trace elements in the earth's crust | TOP p247 |
| **Essential nutrient** | **US FDA, Federal Register, 1973**; WHO expert committee lists it among **14 elements** essential for normal growth and development | TPD4 p351 |
| **Chief compounds** | **Fluorspar** CaF2, **fluorapatite** Ca10(PO4)6F2, **cryolite** Na3AlF6 | TOP p252 |

**Berndt and Stearns (1972):** the unit cell of apatite holds **10 calcium, 6 phosphate and 2 fluoride** ions. Its ionic structure readily permits substitution by ions of the same charge; as sizes are similar, the unit cell keeps its size *(TOP p252, p255)*."""
            },
            {
                "title": "3. Fluoride in the Environment",
                "content": """### Lithosphere *(TPD4 Reference, p351-352)*
* Minerals: **fluorspar, cryolite, apatite, mica, hornblende**. High in the pegmatites **topaz and tourmaline**, in volcanic and hypabyssal rocks, and in salt deposits of marine origin.
* Abundant, but **little is biologically available** because it is bound firmly to minerals.
* Free ions in soil depend on: natural **solubility** of the compound, **acidity** of the soil, **other minerals** or compounds, and the **amount of water**. Concentration **rises with depth**.

### Hydrosphere *(TPD4 p352)*
* All water contains some fluoride. Rain: negligible. Sea: **0.8-1.4 mg/L**. River: **0.5 mg/L**. High in lakes and wells. **Lake Nakuru, Kenya: 2800 ppm**.

### Atmosphere *(TPD4 p352)*
* From dust of fluoride-containing soil, gaseous industrial waste, coal fires and volcanic gases. Air in some factories: up to **1.4 mg/m** (printed so; a volume unit is expected, *extra*).

### Cycle *(TOP Reference, p247)*
Enters the air by **volcanic action** and by wind lifting soil and water; returns as **dust, rain, snow and fog**; reaches water by **leaching** from soil and minerals.

### Concentrations in TOP Fig. 6.8a *(p248; read from page image)*
| Lithosphere | Biosphere | Hydrosphere | Atmosphere |
| :--- | :--- | :--- | :--- |
| Rocks, minerals: > 50 | Plants: 2-20 mg/g | Ground water | Ambient air: 0.16 mg/m3 (as printed) |
| Earth's crust: 300 ppm | Leafy vegetables: 11-26 mg | Lake water: 150 mg/kg | Through technology: 0.05-1.8 micrograms/m3 |
| Soil: 500 ppm | Animal feed | Sea water: 15-18 mg | Ground lofty mountains |
| Volcano | - | Rain water | - |

**Answer: about 1 mg/L** (0.8-1.4). The books: sea water is 0.8-1.4 mg/L in TPD4 and 15-18 mg in TOP (no volume printed).

[NOTE] Extra: the ambient air figure is probably a slip in the unit. Fluoride in ordinary air is usually below 1 **microgram**/m3, in line with the "through technology" figure beside it."""
            },
            {
                "title": "4. Fluorosis Belts: India and the World",
                "content": """### India (Susheela; range in drinking water, ppm) *(TPD4 p353; read from page image)*
| Districts affected | States |
| :--- | :--- |
| **70-100 percent** | **Rajasthan** 0.10-10.0; **Gujarat** 1.5-13.0; **Andhra Pradesh** 0.4-29.0 |
| **40-70 percent** | Punjab 0.4-42.5; Haryana 0.23-48.0; Delhi 0.2-32.46; Uttar Pradesh 0.2-25.0; Uttaranchal (no figure); Bihar 0.2-8.12; Jharkhand 0.5-14.0; Madhya Pradesh 1.5-4.20; Chhattisgarh (no figure); Maharashtra 0.11-10.0; Karnataka 0.2-7.79; Tamil Nadu 0.1-7.0; Assam 1.6-23.4 |
| **1-40 percent** | Jammu and Kashmir 0.5-4.21; West Bengal 1.1-14.47; Odisha 0.60-9.20; Kerala 0.2-5.40 |
| **Not known** | Himachal Pradesh, Sikkim, Arunachal Pradesh, Nagaland, Manipur, Mizoram, Tripura, Meghalaya, Goa |

### Fluoride belts in TOP Fig. 6.11 *(p269; read from page image)*
| State | Districts affected | Maximum fluoride |
| :--- | :--- | :--- |
| Rajasthan | 27 | 40 |
| Andhra Pradesh | 21 | 25 |
| Maharashtra | 10 | 11 |
| Gujarat | 7 | 9.9 |
| Haryana | 7 | 38.5 |
| Karnataka | 4 | 15 |
| Tamil Nadu | 4 | Survey under progress |
| Uttar Pradesh | 2 | 10-15 |
| Madhya Pradesh | 2 | Survey under progress |
| Punjab, Bihar, Orissa | - | Survey under progress |

Endemic belts have ground water with **more than 4.00 ppm** *(TOP p268)*.

### Countries with endemic fluorosis (UNICEF) *(TPD4 p353; read from page image)*
Mexico, Argentina, Algeria, Libya, Morocco, Egypt, Senegal, Palestine, Jordan, Syria, Turkey, Iraq, Iran, United Arab Emirates, Ethiopia, Uganda, Kenya, Tanzania, Pakistan, India, Sri Lanka, Bangladesh, Thailand, China, Japan, Australia, New Zealand."""
            },
            {
                "title": "5. Fluoride Content of Foods: TPD4 Reference",
                "content": """Mean content in ppm of common Indian foods; Lakdawala and Punekar, 1973 *(TPD4 p352)*.

| Group | Foods (ppm) |
| :--- | :--- |
| **Cereals** | Whole wheat 2.920; milled wheat flour 5.402; rice 7.720; bajra 1.885 |
| **Pulses, legumes** | Bengal gram flour, milled 8.065; Bengal whole gram 4.215; green gram dal 2.965; green gram whole 5.882; red gram dal 3.590 |
| **Leafy vegetables** | Spinach 2.113; fenugreek 3.011; cabbage 1.880; colocasia 4.959; amaranth 6.154 |
| **Roots, tubers** | Potatoes 1.856; onions 2.088; carrots 3.425 |
| **Other vegetables** | Cucumber 2.457; French beans 1.530; tomato 1.366; brinjal 2.024; ladies finger 2.730 |
| **Fruits** | Banana 1.096; chikoo 1.238; grapes 1.360; oranges 1.745; mango 1.320; water melon 0.739; apple 1.744; guava 0.392 |
| **Animal foods** | Milk 0.499; eggs 1.531; mutton 3.083; beef 4.416; pork 3.533; fish 0.933-3.149; prawns 2.749 |
| **Beverages** | **Tea 56.640**; Coca cola 10.393; sugar cane juice 1.198; coconut water 0.508 |
| **Miscellaneous** | Ground nuts 2.088; fresh coconut 2.148; sugar 0.420; betel leaves 2.680-9.320 |

**Tea leaves** hold **82-371 ppm** in the facts file, after Wei et al. 1989 *(TPD4 p351)*.

**Answers:** coconut water is low, about 0.5 ppm; tea is **56.64 ppm**. The book: coconut water is "negligible" in the facts file *(p351)* and 0.508 in the table *(p352)*. Tea is 56.640 ppm in the table *(p352)*, but the summary prints "56,640 ppm" for tea leaves *(p373)*; a slip for the decimal point is likely *(extra)*."""
            },
            {
                "title": "6. Fluoride Content of Foods: TOP Reference",
                "content": """**Principal source is water.** Also plants, marine animals and dust. Dried mackerel and dried salmon **84.5 ppm**; potatoes **6.4 ppm**; tea average **97 ppm** *(TOP p252)*. Tandon and Thomas 1989 *(p253-255; tables read from page images)*:

### Cold beverages (Table 6.12)
| Drink | ppm | In 200 ml (micrograms, *extra: unit not printed*) |
| :--- | :--- | :--- |
| Thums up | 0.233 | 46 |
| Frooti (mango, orange, appy) | 0.165-0.202 | 33-40 |
| Orange juice | 0.100 | 20 |
| Sugar cane juice | 0.085 | 17 |
| Tender coconut water | 0.083 | 17 |
| Butter milk | 0.108 | 22 |

### Hot beverages, 1 tsp (Table 6.13)
| Brand | Without milk, sugar (ppm) | With milk, sugar (ppm) | One 200 ml cup (micrograms) |
| :--- | :--- | :--- | :--- |
| Local coffee (Panduranga) | 0.192 | 0.174 | 34 |
| Commercial coffee (Nescafe, Bru) | 0.175-0.185 | 0.164-0.171 | 32-34 |
| Local Kelagur CTC tea | 1.710 | 1.54 | 200 |
| Commercial tea (Brooke Bond, Lipton green label, Taj Mahal) | 1.00-1.19 | 0.928-1.11 | 190-222 |

### Foods (Table 6.14): dry weight in g / fluoride ppm of dry weight / micrograms in a 100 g sample
| Group | Items |
| :--- | :--- |
| **Cereals** | Raw rice 9.00/0.42/38; wheat 8.90/0.53/47; rava 8.80/0.51/45; jowar 8.90/0.64/57; ragi 9.10/0.79/72; corn flour 9.00/1.52/137 |
| **Pulses** | Black gram dhal 9.20/1.17/107; sambar dhal 9.20/0.89/82; green gram flour 8.60/0.77/67; green peas 8.90/0.72/64 |
| **Roots, tubers** | Onion 2.70/1.34/36; potato 2.80/1.55; carrot 1.50/3.04; beetroot 0.70/1.59; radish 0.75/1.83; ginger 4.20/0.91 (last column blank after onion) |
| **Vegetables** | Beans 2.50/2.38/59; tomato 1.80/1.56/28; brinjal 2.70/2.21/60; cucumber 1.40/0.98/14; ladies finger 1.03/0.86/9; green chillies 1.30/1.14/15; pumpkin 1.10/0.54/6 |
| **Leafy** | Cabbage 2.10/2.14/45; spinach 1.50/3.84/58; coriander 1.50/2.40/36 |
| **Fruits** | Orange 0.86/1.03/9; pineapple 1.40/1.03/14; green grapes 1.04/0.55/6; banana 2.46/0.39/10; apple 1.30/0.32/4; guava 1.70/0.43/7 |
| **Animal** | Chicken 4.60/0.92/42; whole egg 4.10/4.62/189; pork 3.80/1.17/45; mutton 2.20/1.80/40 |
| **Sea foods** | Fresh water fish 2.10/0.58/12; **dried sea fish 8.20/165.44/135.70** |
| **Miscellaneous** | Coconut 2.60/0.86/22; common salt 9.30/1.52/142; jaggery 8.00/0.73/58; sugar 9.60/0.43/41; tamarind 0.75/0.75/54 |"""
            },
            {
                "title": "7. Absorption",
                "content": """* Primarily from the **stomach**, by **passive diffusion**; no active transport *(TPD4 p354; TOP p255)*.
* **Inversely related to pH:** anything that promotes gastric acid gives earlier and higher peak plasma levels, and vice versa *(TPD4 p354)*.
* **Lungs:** inhaled fluoride dust and gases *(TOP p255)*.
* **Skin:** very rare, with hydrogen fluoride; the burn is more serious than the fluoride absorbed *(TOP p255)*.
* Soluble fluoride in drinking water is absorbed **nearly completely**. From food it depends on the **solubility** of the inorganic fluorides and the **calcium content**; added **calcium or aluminum compounds reduce absorption** *(TOP p255)*."""
            },
            {
                "title": "8. Transport and Distribution",
                "content": """### In plasma *(TPD4 p354)*
* Two forms: **ionic** (inorganic, free) and **nonionic** (bound). Almost all is **ionic**, not bound to plasma proteins or macromolecules, so interstitial fluid and plasma have virtually the same composition.
* **Half-life: 4 to 10 hours** *(TPD p326)*. The 4th edition prints "–10 hours", with the first figure missing *(TPD4 p354)*. The level varies with intake and physiological factors.
* **Plasma peak** is proportional to the **dose**, the **rate of absorption** and **body weight**: the larger the body, the lower the peak.
* About **three-quarters of blood fluoride is in plasma, one-quarter in red cells**. Plasma level is regulated by dilution in extracellular fluid, deposition in the skeleton and excretion in urine *(TOP p256)*.

### In soft tissues *(TPD4 p354)*
* Distributed **within minutes**. Most soft tissues hold less than plasma, **except the healthy kidney**, where urine production may cause accumulation.
* **Placenta:** fetal level is about **75 percent** of maternal blood. **Gedalia:** at low intake fluoride passes freely; at high intake the placenta **regulates and protects** the fetus. TOP calls the evidence **conflicting**; levels are higher in maternal blood and placenta where water has 1 ppm *(p256-257)*.
* **Breast milk:** lower than maternal plasma, so breastfed infants have an unusually low intake.
* **Saliva:** about **1 micromol/L** (printed 1 µM/L) on a normal diet. In children, oral fluid ranges **0.01-0.1 ppm**, average **0.02-0.03 ppm**; a difference of only **0.02 ppm** may separate a caries-active from a caries-resistant child *(TOP p257)*.
* **Plaque** is the **main storage source in the mouth**, many times higher than saliva; gingival crevicular fluid is **10-20 percent more than plasma** *(TOP p256)*.

### In the body *(TPD4 p354)*
Depends on the physical form of the dose, food in the stomach, gastric pH, gastric motility and concurrent oral administration.

| Tissue | Level |
| :--- | :--- |
| Plasma | 0.7 to 2.4 "µm" (micromolar meant, *extra*) |
| Kidney | 4.16 ppm |
| **Bone** | **99 percent** |
| Enamel | 2200 to 3200 ppm |
| Dentin | 200 to 300 ppm |
| **Cementum** | **4500 ppm, the highest in the tooth** *(p373)* |
| Pulp | 100 to 650 ppm |"""
            },
            {
                "title": "9. Storage and Uptake in Hard Tissues",
                "content": """*(TOP Reference, p256)*
* Stored in **hard tissue**. Uptake depends on the amount ingested and absorbed, duration of exposure, and the type, region and metabolic activity of the tissue.
* **Carbonate and citrate fall; magnesium is unchanged.**

### Three-stage entry into the apatite lattice
1. Exchange with an ion or polarized molecule in the **loosely integrated (hydration) shell**.
2. Exchange in the hydration shell with an **anion at the crystal surface** (hydroxyl, bicarbonate, or fluoride already present).
3. Slow **migration into vacant spaces** in the crystal interior during recrystallization.

### Tissue by tissue
* **Bone:** builds up slowly with age; not uniform; highest in areas of most active growth.
* **Enamel and dentin:** rise with age and water fluoride; considerably lower than in bone of the same person. After the tooth has formed, uptake is chiefly at the surface. Highest dentin level is **next to the odontoblastic layer**.
* **Mahajan and Sidhu (1981)** (name partly unclear in print): **less root resorption** in teeth treated with fluoride."""
            },
            {
                "title": "10. Excretion",
                "content": """| Route | Amount *(TPD4 p354)* |
| :--- | :--- |
| **Renal (main route)** | **30 percent within 3 hours; 40 to 60 percent in 24 hours** |
| Gut | 10 percent in faeces |
| Breast milk | 0.01 to 0.05 ppm |
| Sweat | 10 to 25 percent in 1 hour |

* Ionic fluoride is unbound, so its level in the glomerular filtrate equals plasma; plasma and urine run parallel, a **steady state** *(TPD4 p354)*.
* **Renal clearance 30 to 50 mL/min** in adults; other halogens about **1.0 mL/min or less** *(TPD4 p354)*.
* **Urinary fluoride is one of the best indices of fluoride intake**; rapid excretion protects in severe poisoning *(TOP p256)*.
* **Spencer et al. (1978):** average intake 3.9 mg/day; urine carries **50-60 percent** in normal persons and **30 percent** in renal patients. Faecal fluoride is low *(TOP p256)*.
* Traces in milk, saliva, hair and tears. **Aluminum hydroxide** antacid inhibits absorption *(TOP p256)*."""
            },
            {
                "title": "11. High-Yield Viva Pearls & Rapid Review",
                "content": """* Weight **19**, number **9**, abundance **13th** *(TPD4 p351; TOP p247)*.
* **Catch question:** tissue with the highest concentration in the tooth? **Cementum**, not enamel *(TPD4 p373)*.
* **Catch question:** organ with more fluoride than plasma? **Kidney** *(TPD4 p354)*.
* **Catch question:** does fluoride cross the placenta? Yes, about 75 percent of the maternal level *(TPD4 p354)*.
* **Catch question:** which states have 70-100 percent of districts affected? Rajasthan, Gujarat, Andhra Pradesh *(TPD4 p353)*."""
            },
            {
                "title": "12. Must-Draw Diagram: Path of Fluoride Through the Body",
                "content": """Draw a flow chart: **intake, stomach (passive diffusion), plasma (half-life 4-10 h)**, then branches to **bone and teeth, soft tissue, placenta** and out through **kidney, faeces, sweat**, with the numbers on each arrow. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Fluoride Level in the Parts of a Tooth (TPD4 p354)",
                "headers": ["Tissue", "Level (ppm)", "Remark"],
                "rows": [
                    ["Cementum", "4500", "Highest in the tooth"],
                    ["Enamel", "2200 to 3200", "Highest at or near the surface (TOP p250)"],
                    ["Pulp", "100 to 650", "-"],
                    ["Dentin", "200 to 300", "Highest next to odontoblasts (TOP p256)"]
                ]
            }
        ],
        "must_draw": "Flow chart of fluoride metabolism: stomach, plasma, bone and teeth, soft tissues, placenta, and excretion with percentages.",
        "viva_questions": [
            "What does the word fluoride mean? (Answer: Latin Fluore, to flow [TPD4 p351].)",
            "Atomic weight and number of fluorine? (Answer: 19 and 9 [TPD4 p351].)",
            "When did the FDA call it an essential nutrient? (Answer: 1973, Federal Register [TPD4 p351].)",
            "Water body with the highest fluoride? (Answer: Lake Nakuru, Kenya, 2800 ppm [TPD4 p352].)",
            "Food with the most fluoride in the TPD4 table? (Answer: Tea, 56.640 ppm [TPD4 p352].)",
            "Fluoride in dried sea fish? (Answer: 165.44 ppm of dry weight [TOP p255].)",
            "Where and how is fluoride absorbed? (Answer: Stomach, by passive diffusion [TPD4 p354].)",
            "Effect of gastric acid? (Answer: Faster absorption and an earlier, higher plasma peak [TPD4 p354].)",
            "Plasma half-life? (Answer: 4 to 10 hours [TPD p326].)",
            "Fetal level compared with the mother? (Answer: About 75 percent [TPD4 p354].)",
            "Main route of excretion? (Answer: Kidney; 40 to 60 percent in 24 hours [TPD4 p354].)",
            "Renal clearance of fluoride? (Answer: 30 to 50 mL/min [TPD4 p354].)",
            "Main oral store of fluoride? (Answer: Dental plaque [TOP p256].)",
            "Best index of fluoride intake? (Answer: Urinary fluoride [TOP p256].)"
        ]
    },
    # ------------------------------------------------------------------
    # TOPIC 2: HISTORY AND MILESTONES
    # ------------------------------------------------------------------
    {
        "id": "prev_ch29_history_milestone_studies",
        "title": "History of Fluorides, Shoe Leather Survey and Milestone Fluoridation Studies",
        "badge": "Long Essay Model",
        "category": "Preventive Dentistry",
        "reading_time": "12 min read",
        "key_points": [
            "1901 McKay: Colorado stains, named mottled enamel (TPD4 Reference p354).",
            "1902 Eager: denti di chiaie in Italians from Naples (TPD4 p354; TOP p248).",
            "1916 McKay and Black: 6,873 individuals in 26 communities (TPD4 p354).",
            "1931 Churchill: 13.7 ppm fluoride in Bauxite water (TPD4 p355; TOP p249).",
            "Shoe Leather Survey by Dean: 1197 questionnaires, 632 replies, 97 localities (TPD4 p355).",
            "1939 four Illinois cities: caries at 0.2 ppm more than twice that at 1.7-1.8 ppm (TPD4 p355).",
            "25 January 1945: Grand Rapids, first community water fluoridation (TPD4 p357)."
        ],
        "clinical_pearl": "Fluoride was found through its harm. The search for the cause of brown stains showed that the stained teeth had fewer cavities, and 1 ppm is the level that keeps the benefit without the blemish (TPD4 p355).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Give a brief description of the history of fluoride (*TPD4 questionnaire, p374*) with the milestone studies of water fluoridation (*TOP self-assessment, p273*).
* **Short Notes (5 Marks each):** (a) What is the Shoe Leather Survey? (*TPD4 p374*); (b) Grand Rapids-Muskegon study; (c) Tiel-Culemborg study.
* **Brief Answers (2 Marks each):** (1) Colorado stains (*TOP p272*); (2) Mottling (*TOP p272*); (3) Who was HV Churchill? (*TOP p272*); (4) McKay and Martin (*TOP p272*); (5) Denti di chiaie."""
            },
            {
                "title": "2. Timeline of Discovery",
                "content": """| Year | Person | Contribution | Source |
| :--- | :--- | :--- | :--- |
| **1892** | Sir James Crichton-Browne | First hint: caries blamed on bread without the **bran or husk** of wheat, which holds fluorine | TOP p247 |
| **1901** | Frederick McKay | Permanent stains in Colorado Springs, "**Colorado stains**"; named **mottled enamel**; could not find the cause | TPD4 p354; TOP p248 |
| **1902** | JM Eager, US Marine Hospital surgeon | Brown stains in Italians of **Naples**: "**denti di chiaie**" (TPD4 prints "Chiaie"; the 3rd edition "chiae", TPD p327) | TPD4 p354; TOP p248 |
| **1908** | McKay | Case at the State Dental Association, **Boulder**: not confined to Colorado | TPD4 p354 |
| **1912** | McKay | Came across Eager's article | TPD4 p354 |
| **1916** | McKay and Black | **6,873 individuals, 26 communities**: an unknown factor in water during tooth calcification. Black: "an endemic imperfection of the enamel of the teeth" | TPD4 p354; TOP p248 |
| **1918** | McKay (with OE Martin, TOP) | **Britton** changed in **1898** from shallow wells to deep artesian wells: those reared after had mottling, those before had normal teeth | TPD4 p354; TOP p248 |
| **1925** | McKay | **Oakley, Idaho** changed its supply; no brown stains in **24 children** born later, seen seven and a half years on. TPD4: from deep artesian wells to a shallow supply; TOP: change from the spring water of the Great Salt Lake | TPD4 p355; TOP p248 |
| **1928** | McKay and Kempf (TOP prints "Gromer Kempt") | **Bauxite** changed supply in **1909**: badly stained teeth after, none in those reared before | TOP p248 |
| **1931** | HV Churchill | Method to measure fluoride; spectrographic analysis: **13.7 ppm in Bauxite** | TPD4 p355; TOP p249 |
| **1931** | Smith | Produced similar lesions in **animals** with endemic and fluoride-added water | TPD4 p355 |
| **1934** (TPD4) / **1933** (TOP) | H Trendley Dean | **Shoe Leather Survey**; classification and **mottling index** | TPD4 p355; TOP p249 |
| **1938** | Klein and US Public Health Service | **Amarillo and Wichita Falls, Texas**: fluorosis goes with low decay | TPD4 p359 |
| **1939** | Dean and McKay | Most conclusive proof that fluoride in water is the primary cause of mottling | TOP p249 |
| **1939** | Dean | **Four Illinois cities**; inverse relation of fluorosis and caries | TPD4 p355; TOP p249 |
| **1942** | Dean | At **1 ppm**, near maximal reduction, **60 percent**, with only sporadic mildest fluorosis | TPD4 p355 |
| **1943** | David Ast | Monograph on the benefits of adding fluoride to water | TPD4 p359 |
| **1945** | Grand Rapids, USA | **First community water fluoridation**, 25 January | TPD4 p355, p357 |
| **1950s** | USA | Florida, Illinois, California (1952), Ohio (1955), Missouri (1957) | TPD4 p355 |
| **1964** | WHO and Pan American Health Organization | Endorsed water fluoridation | TPD4 p355 |
| **1969** | WHO | First recommended **1 ppm** as a practicable and effective public health measure (also resolution of 1975) | TOP p249, p257 |

**Mottled enamel** *(TOP p248):* minute white flecks, yellow or brown spots scattered all over the tooth surface; "most obviously and unmistakably defective enamel"."""
            },
            {
                "title": "3. Shoe Leather Survey",
                "content": """*(TPD4 Reference, p355)*
* **Start:** in **1931** Clinton T Messner, Head of the US Public Health Service, assigned a young dental officer, **H Trendley Dean**, to full-time research on mottled enamel.
* **First task:** continue McKay's work and find the extent and geographical distribution of mottling in the USA.
* **Method:** questionnaire to the secretary of every local and state dental society: does mottling exist, how extensive, what is the water source? **1197 sent, 632 replies, 97 localities** with mottling.
* **Aim:** the **minimal threshold** of fluoride, the level at which it began to blemish the teeth.

| Water fluoride | Finding |
| :--- | :--- |
| **4 ppm or more** | Signs of **discrete pitting** |
| **3 ppm or more** | Mottling **widespread** |
| **2 to 3 ppm** | **Dull chalky** appearance |
| **1 ppm or less** | **No mottling of any esthetic significance** |

* Severity rises with fluoride in water. Caries was **less** in these teeth than in nonfluoridated teeth."""
            },
            {
                "title": "4. Four Illinois Cities, 1939",
                "content": """*(TPD4 Reference, p355)*

| City | Fluoride (ppm) | Caries |
| :--- | :--- | :--- |
| **Galesburg** | 1.8 | Low |
| **Monmouth** | 1.7 | Low |
| **MaComb** | 0.2 | More than twice as high |
| **Quincy** | 0.2 | More than twice as high |"""
            },
            {
                "title": "5. Milestone Studies of Artificial Water Fluoridation",
                "content": """| Study | Years, workers | Design and result | Source |
| :--- | :--- | :--- | :--- |
| **Grand Rapids-Muskegon** | 1944-1959; Arnold, Jay, Knutson | Grand Rapids: NaF at 1 ppm; Muskegon: control. DMF **12.48 to 6.22**: a **cause and effect** relation | TOP p249 |
| **Newburgh-Kingston** | 1945-1955; David Ast et al. | 10-year study; caries **23.5 to 13.9 percent** | TOP p249; TPD4 p359 |
| **Evanston-Oak Park** | 1946-1960 (reported 1967); Blayney, Hill, Zimmerman | 14-year study; **40 percent** reduction in Evanston | TOP p249 |
| **Canadian** | Hutton 1951; Brown and Poplove 1965 | Brantford fluoridated, Sarnia control (*extra: role not printed*); **Stratford** (natural 1.3 ppm) auxiliary control. **50 percent** less in Brantford after 17 years | TOP p249; TPD4 p359 |
| **Dutch: Tiel-Culemborg** | Backer Dirks et al. 1961 | Tiel 1.1 ppm, Culemborg 0.10 ppm; 13 years: **88 percent** less smooth surface and **43 percent** less pit and fissure caries | TOP p249; TPD4 p359 |
| **New Zealand: Hastings** | Ludwig 1965 (1954-1964) | DMF **5.48 to 2.46**; approximal **69 percent**, occlusal **49 percent** less | TOP p249 |

### How Grand Rapids began *(TPD4 p357)*
In December **1942** the US Public Health Service began the study in Grand Rapids and Muskegon, holding 1 ppm to be best for caries control and well within safety. On **25 January 1945** NaF was added: the first time a permissible quantity of a beneficial dietary nutrient was added to communal drinking water.

**Print differences kept:** the study starts in 1942 *(TPD4 p357)*, 1944 *(TOP p249)*; water was first fluoridated in 1945."""
            },
            {
                "title": "6. History of Topical Fluorides",
                "content": """*(TPD4 Reference, p361)*
* Dean: people who moved away from a fluoride area after tooth calcification had **more** caries than those who stayed, so there is a benefit after eruption.
* Early 1940s: extracted teeth dipped in dilute fluoride for a few seconds bound fluoride, and their enamel became less soluble.

| Year | Agent |
| :--- | :--- |
| **1941** | **NaF**, 0.1 percent, Bibby: first clinical study |
| **1947** | SnF2 |
| **1963** | APF |
| **1963** | Sodium monofluorophosphate (printed "Na MPP") |
| **1965** | Amine fluoride |
| **1968** | Varnish containing fluoride (developed by Schmidt in 1964, *p363*) |"""
            },
            {
                "title": "7. High-Yield Viva Pearls & Rapid Review",
                "content": """* **McKay** found, **Churchill** measured, **Dean** correlated *(TPD4 p354-355; TOP p249)*.
* **1197, 632, 97** *(TPD4 p355)*.
* **Catch question:** which surfaces gain most from water fluoride? Smooth surfaces: 88 against 43 percent *(TOP p249)*.
* **Catch question:** which Canadian city had natural fluoride? Stratford, 1.3 ppm *(TOP p249)*.
* **Catch question:** did WHO endorse it in 1964 or 1969? Endorsed with the Pan American Health Organization in 1964 *(TPD4 p355)*; recommended 1 ppm in 1969 *(TOP p249)*."""
            },
            {
                "title": "8. Must-Draw Diagram: Fluoride Timeline and Caries Studies",
                "content": """Draw a **timeline** 1901, 1916, 1931, 1934, 1939, 1945, 1969 with one name on each point, and below it bars of percentage reduction in the milestone studies. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Fluoridated City and Its Control",
                "headers": ["Study", "Fluoridated", "Control"],
                "rows": [
                    ["Michigan, USA", "Grand Rapids", "Muskegon"],
                    ["New York, USA (state is extra)", "Newburgh", "Kingston"],
                    ["Illinois, USA (state is extra)", "Evanston", "Oak Park"],
                    ["Canada", "Brantford", "Sarnia; Stratford as auxiliary (1.3 ppm natural)"],
                    ["Netherlands", "Tiel, 1.1 ppm", "Culemborg, 0.10 ppm"]
                ]
            }
        ],
        "must_draw": "Timeline of fluoride discovery with a bar chart of caries reduction in the milestone studies.",
        "viva_questions": [
            "Who first noticed Colorado stains, and when? (Answer: McKay, 1901 [TPD4 p354].)",
            "What are denti di chiaie? (Answer: Brown stained teeth of people from Naples, described by Eager in 1902 [TOP p248].)",
            "First hint of a link between fluoride and caries? (Answer: Crichton-Browne, 1892 [TOP p247].)",
            "Who found 13.7 ppm in Bauxite? (Answer: HV Churchill, 1931 [TPD4 p355].)",
            "Who did the Shoe Leather Survey? (Answer: H Trendley Dean [TPD4 p355].)",
            "Questionnaires sent and answered? (Answer: 1197 and 632 [TPD4 p355].)",
            "Finding at 4 ppm or more? (Answer: Discrete pitting [TPD4 p355].)",
            "Name the four Illinois cities. (Answer: Galesburg, Monmouth, MaComb, Quincy [TPD4 p355].)",
            "Date of the first community water fluoridation? (Answer: 25 January 1945, Grand Rapids [TPD4 p357].)",
            "Control city for Grand Rapids? (Answer: Muskegon [TOP p249].)",
            "Fall in DMF at Grand Rapids? (Answer: 12.48 to 6.22 [TOP p249].)",
            "Result of the Tiel-Culemborg study? (Answer: 88 percent less smooth surface and 43 percent less pit and fissure caries [TOP p249].)",
            "Who began the era of topical fluoride? (Answer: Bibby, 1941, 0.1 percent NaF [TPD4 p361].)"
        ]
    },
    # ------------------------------------------------------------------
    # TOPIC 3: MECHANISM OF ACTION
    # ------------------------------------------------------------------
    {
        "id": "prev_ch29_mechanism_of_action",
        "title": "Mechanism of Action of Fluoride",
        "badge": "Long Essay Model",
        "category": "Preventive Dentistry",
        "reading_time": "14 min read",
        "key_points": [
            "Nine mechanisms: crystallinity, void theory, acid solubility, enzyme inhibition, suppressing flora, antibacterial action, surface energy, desorption, tooth morphology (TPD4 Reference p355-356).",
            "Hydroxyapatite Ca10(PO4)6(OH)2: a and b axes 9.42 angstrom, c axis 6.88 angstrom, angles 60 and 120 degrees (TPD4 p357).",
            "Void theory: fluoride fills missing hydroxyl sites in the center of the calcium triangle (TPD4 p356).",
            "Enolase needs a divalent cation; fluoride binds it (TPD4 p356).",
            "HF crosses the bacterial wall; the ion cannot. Inside it splits and blocks enolase (TOP Reference p251-252).",
            "Helping remineralization now matters more than inhibiting demineralization (TOP p251).",
            "The topical effect is greater than incorporation into developing teeth (AAPD Guideline, Fluoride Therapy p1)."
        ],
        "clinical_pearl": "A little fluoride, all the time, at the enamel-saliva interface does more than a rare large dose. This is the reason for twice daily fluoride toothpaste (TOP p252; AAPD Guideline, Fluoride Therapy p3-4).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Explain the mechanism of action of fluoride (*TPD4 questionnaire, p374*).
* **Short Notes (5 Marks each):** (a) Void theory; (b) Structure of hydroxyapatite; (c) How does fluoride bring about remineralization of incipient caries? (*TOP self-assessment, p272*); (d) Role of low fluoride.
* **Brief Answers (2 Marks each):** (1) Antienzymatic action of topical fluoride (*TOP p272*); (2) Unit cell; (3) White spot; (4) Why HF enters bacteria; (5) Fluorapatite versus hydroxyapatite."""
            },
            {
                "title": "2. Structure of Hydroxyapatite",
                "content": """*(TPD4 Reference, p357)*
* Primary chemical constituents of enamel: **calcium, phosphate, hydroxyl and carbonate**, arranged as microcrystals of **hydroxyapatite, Ca10(PO4)6(OH)2**. Trace elements: **F, Mg, Mo, Sr, Cl, Na**; fluoride is the most significant.
* **Unit cell:** the smallest space unit, of 10 calcium, 6 phosphate and hydroxyl. An isolated unit cell cannot exist: the formula is the **minimum number of atoms** needed to form one, not its molecular formula.
* **Shape:** a **rhomboid**. The a and b axes lie in one plane, each side **9.42 angstrom**, angles **60 and 120 degrees**. The **c axis**, at right angles and parallel to the long axis of the crystal, is **6.88 angstrom**.
* **Hydroxyl** ions stand in columns parallel to the c axis, at **one-fourth and three-fourths** of its height.
* **Calcium** forms an equilateral **triangle** around the column; successive triangles are rotated **180 degrees**, a **screw axis symmetry**; stacked, they are out of phase by **60 degrees**. Other calcium ions stand in vertical columns, near the halfway point and near the a-b plane.
* **Phosphate** fills most of the space: a **tetrahedron**, phosphorus at the center, oxygen at each apex.

### Enamel in TOP Reference *(p247, p250)*
Crystals are arranged in rods with **structural imperfections** and inclusions of **carbonate and magnesium** that increase acid solubility. Carbonate is about **5 percent**, hence **carbonate apatite**. Enamel is **85 percent mineral by volume**; the other 15 percent, water, protein and lipid, forms **diffusion channels** for fluoride, minerals and acids."""
            },
            {
                "title": "3. The Nine Mechanisms (Table 29.1)",
                "content": """*(TPD4 Reference, p356)*

| Mechanism | How it works |
| :--- | :--- |
| **1. Improved crystallinity** | Increases crystal size with less strain in the lattice, by converting **amorphous calcium phosphate into crystalline hydroxyphosphate** |
| **2. Void theory** | Fluoride fills missing hydroxyl sites (see section 4) |
| **3. Acid solubility** | Fluorapatite (solubility constant printed **10.60**) is less soluble than hydroxyapatite (**10.55**), so more stable |
| **4. Enzyme inhibition** | Inhibits **enolase**, a metalloenzyme, by complexing its divalent cation; inhibits glucose transport; also nonmetalloenzymes such as **phosphatases**: less acid |
| **5. Suppressing the flora** | **Stannous fluoride** oxidizes the **thiol** group in bacteria and inhibits metabolism |
| **6. Antibacterial action** | Above **2 ppm** in solution it progressively reduces **glucose uptake** by oral streptococci and reduces **ATP synthesis** |
| **7. Lowering free surface energy** | Substitution for hydroxyl reduces surface energy, so less **pellicle and plaque** |
| **8. Desorption of protein and bacteria** | Hydroxyapatite is **amphoteric**: acidic protein binds calcium, basic binds phosphate. Fluoride blocks the binding of **acidic protein** |
| **9. Alteration in tooth morphology** | **Rounded cusps and shallow fissures** in fluoridated communities, from selective inhibition of ameloblasts |"""
            },
            {
                "title": "4. Void Theory",
                "content": """*(TPD4 Reference, p356)*
1. Hydroxyl lies slightly above or below the plane of the calcium triangle; for symmetry equal numbers must lie on both sides.
2. Where hydrogens of adjacent hydroxyls **point towards each other**, steric interference eliminates one hydroxyl: a **void**.
3. Voids lower stability and raise reactivity.
4. **Fluoride fills the void**, sits at the **center** of the calcium triangle and forms strong **coulomb** forces with calcium, shortening the axis. It also forms **hydrogen bonds** with neighboring hydroxyls.
5. **Result:** larger, more stable crystals; lower solubility; greater resistance to acid. A small amount improves the crystal considerably."""
            },
            {
                "title": "5. Fluoride Incorporation into Enamel",
                "content": """*(TOP Reference, p247, p250)*
* Now accepted: fluoride **in and on the enamel surface** is the key to its effect. Incorporation during development is **not the principal** cariostatic mechanism.
* **Pre-eruptive:** enters the fluid-filled sac around the developing tooth, then the enamel; highest at or near the surface. Pits and fissures may become **shallower**.
* **Post-eruptive:** crystals change from carbonated apatite and hydroxyapatite to **fluorapatite (FAP) and fluorhydroxyapatite (FHAP)**, less acid soluble.
* **AAPD Guideline** *(Fluoride Therapy, p1):* topical and remineralization effects have a greater impact than incorporation into developing teeth. High levels from gels and varnish leave a temporary **calcium fluoride-like layer** that releases fluoride when pH drops.
* **Three ways, AAPD** *(Policy, p1):* strengthens enamel as fluorapatite, remineralizes enamel, and reduces acid production by cariogenic bacteria."""
            },
            {
                "title": "6. Demineralization, Remineralization and the White Spot",
                "content": """*(TOP Reference, p250-251)*
* **Demineralization:** acid from fermentable carbohydrate drops the pH; calcium and phosphate leave the enamel in ionic form and enter plaque fluid. **Remineralization** is the reverse, helped by fluoride.
* New crystals are **larger, more acid resistant and richer in fluoride**. So an arrested white spot is **less reactive to acid than the unaffected enamel beside it**.
* **White spot:** mineral-rich surface over a mineral-poor layer **diffracts light**. First clinical evidence, though caries begins much earlier. **With fluoride: smooth and shiny. Without: rough and chalky.**
* **Do not probe hard:** weak layers may break and cavitate. Treat with topical fluoride.

### Inhibiting demineralization
* Fluoride is highest in first-formed enamel near the **incisal edge** and falls steeply towards the **cervical** region, so in young children enamel around the **neck** of the tooth is most susceptible. In older children the pattern is inverted.
* **Two premises for semiannual application:** (1) raise enamel fluoride as high as possible in a short time; (2) prevent formation of calcium fluoride and other precipitates more soluble than fluoridated hydroxyapatite.
* **pH cycling:** oral fluid holds from undetectable to **20 ppm**, depending on recent exposure. Fluoride-containing crystals under the pellicle better resist mineral loss."""
            },
            {
                "title": "7. Action on Plaque Bacteria: the HF Trap",
                "content": """*(TOP Reference, p251-252)*
1. Plaque is a **reservoir**; about **2 percent** of its fluoride is free ion.
2. Ionized fluoride **cannot cross** the cell wall and membrane.
3. Bacteria make acid; at low pH hydrogen and fluoride join as **HF** (TOP prints "hydroxyfluoride"; hydrogen fluoride is meant, *extra*), which diffuses in rapidly.
4. Inside, at pH 7, HF **dissociates**: the cell is **acidified** and fluoride **inhibits enolase**.
5. This draws in more HF. Metabolism and plaque formation are inhibited."""
            },
            {
                "title": "8. Role of Low Fluoride in the Oral Environment",
                "content": """**Brown and coworkers (1996):** low concentrations enhance remineralization; a continuous supply at the enamel-saliva interface keeps caries inactive *(TOP p252)*. Studies from Manipal:

| Workers | Low fluoride | Finding |
| :--- | :--- | :--- |
| Tandon and Tissy 1988 | **0.4 percent APF** | As protective as 1.23 percent APF in vitro |
| Shyama and Tandon 1991 | **0.4 mg NaF** sustained release tablet | No difference from 200 mg NaF |
| Tandon et al. 1992 | **175 ppm** NaF dentifrice | Raises enamel microhardness slowly and steadily, compared with 300, 700 and 1000 ppm |
| Sandra and Tandon 1994 | **289 ppm** paste | Continuous uptake; significant difference at 12 weeks against 900 ppm |
| Tandon and Paul 1996 | **289 ppm** paste, 6-11 years | Similar to 900 ppm in both dentitions |
| Altaf and Tandon 1996 (name unclear in print) | Q-switched **Nd-YAG laser 50 mJ**, then fluoride | Maximum resistance to artificial caries |"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* Axes **9.42, 9.42, 6.88 angstrom** *(TPD4 p357)*.
* **Catch question:** which fluoride compound attacks the thiol group? Stannous fluoride *(TPD4 p356)*.
* **Catch question:** can fluoride ion enter a bacterium? No, only as HF *(TOP p251)*.
* **Catch question:** which matters more, systemic or topical? Topical *(AAPD, Fluoride Therapy p1; TOP p250)*.
* **Catch question:** should a white spot be probed? Not hard: it may cavitate *(TOP p251)*."""
            },
            {
                "title": "10. Must-Draw Diagram: Void Theory and the HF Trap",
                "content": """Draw the **calcium triangle column** with hydroxyl off the plane and a void, beside one with **fluoride in the plane**; then a **bacterial cell** at plaque pH 4 with HF entering, splitting at pH 7 and blocking enolase. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Hydroxyapatite versus Fluorapatite",
                "headers": ["Feature", "Hydroxyapatite", "Fluorapatite"],
                "rows": [
                    ["Ion in the column (TPD4 p356)", "Hydroxyl, slightly off the calcium plane", "Fluoride, at the center of the triangle"],
                    ["Voids (TPD4 p356)", "Inherent voids", "Voids filled"],
                    ["Solubility constant as printed (TPD4 p356)", "10.55", "10.60"],
                    ["Acid solubility", "Higher", "Lower"]
                ]
            },
            {
                "title": "White Spot With and Without Fluoride (TOP p251)",
                "headers": ["Feature", "Fluoride present", "Fluoride absent"],
                "rows": [
                    ["Surface", "Smooth and shiny", "Rough and chalky"],
                    ["Reaction to further acid", "Less than adjacent enamel", "Progresses"]
                ]
            }
        ],
        "must_draw": "Void theory (calcium triangle with hydroxyl, void and fluoride) and the entry of HF into a plaque bacterium.",
        "viva_questions": [
            "Formula of hydroxyapatite? (Answer: Ca10(PO4)6(OH)2 [TPD4 p357].)",
            "Dimensions of the unit cell? (Answer: a and b 9.42 angstrom, c 6.88 angstrom [TPD4 p357].)",
            "Shape of the unit cell? (Answer: Rhomboid, angles 60 and 120 degrees [TPD4 p357].)",
            "What is the void theory? (Answer: Fluoride fills voids left by missing hydroxyl groups and stabilizes the crystal [TPD4 p356].)",
            "Why does a void form? (Answer: Hydrogens of adjacent hydroxyls point at each other and one hydroxyl is eliminated [TPD4 p356].)",
            "Which enzyme does fluoride inhibit? (Answer: Enolase [TPD4 p356].)",
            "How does SnF2 suppress bacteria? (Answer: It oxidizes the thiol group [TPD4 p356].)",
            "Fluoride level that affects streptococcal glucose uptake? (Answer: Above 2 ppm [TPD4 p356].)",
            "Form in which fluoride enters bacteria? (Answer: HF [TOP p251].)",
            "Free ionic fluoride in plaque? (Answer: About 2 percent [TOP p251].)",
            "Mineral content of enamel by volume? (Answer: 85 percent [TOP p250].)",
            "Why does a white spot look white? (Answer: Mineral loss below a mineral-rich surface diffracts light [TOP p251].)",
            "Effect of fluoride on crown shape? (Answer: Rounded cusps and shallow fissures [TPD4 p356].)"
        ]
    },
    # ------------------------------------------------------------------
    # TOPIC 4: WATER AND SCHOOL FLUORIDATION
    # ------------------------------------------------------------------
    {
        "id": "prev_ch29_water_school_fluoridation",
        "title": "Community Water Fluoridation and School Water Fluoridation",
        "badge": "Long Essay Model",
        "category": "Preventive Dentistry",
        "reading_time": "13 min read",
        "key_points": [
            "Water fluoridation: upward adjustment of fluoride ion in public water to one part per million by weight (TPD4 Reference p357).",
            "Optimum: 0.7-1.2 ppm (USPH 1986, TPD4 p357); 0.5-1.0 ppm (WHO 1994, TOP Reference p258); 0.7 ppm (AAPD Guideline, 2015 US level).",
            "Galagan and Vermillion 1957: ppm F = 0.34/E, E = -0.038 + 0.0062 x t (TPD4 p358).",
            "Three systems: saturator, dry feeder, solution feeder (TPD4 p358-359).",
            "Average caries reduction 50-60 percent (TOP p258); 35 percent primary and 26 percent permanent in recent reviews (AAPD Guideline).",
            "Halo or diffusion effect: benefit passed on by beverages bottled in fluoridated areas (TOP p258).",
            "School water: 4.5 times the normal level (TPD4 p359); started 1954, St Thomas."
        ],
        "clinical_pearl": "Hot climate, more water drunk, less fluoride needed. The optimum falls from 1.1-1.3 ppm in the cold to 0.5-0.7 ppm above 26.7 C (Richards 1967, TPD4 p358).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Write a note on water fluoridation (*TPD4 questionnaire, p374*). Add its history, compounds, equipment, optimum level, advantages and disadvantages.
* **Short Notes (5 Marks each):** (a) Discuss school water fluoridation (*TPD4 p374*); (b) What is the Galagan and Vermillion formula? (*TPD4 p374*); (c) Why is water fluoridation not effective in India? (*TOP self-assessment, p273*).
* **Brief Answers (2 Marks each):** (1) Define fluoridation and defluoridation (*TOP p273*); (2) Optimum level of fluoride (*TOP p273*); (3) Halo effect; (4) Venturi system; (5) Saturator system."""
            },
            {
                "title": "2. Definitions",
                "content": """| Term | Definition (verbatim) | Source |
| :--- | :--- | :--- |
| **Water fluoridation** | "It is defined as the upward adjustment of the concentration of fluoride ion in public water supply in such way that the concentration of fluoride ion in the water may be consistently maintained at one part per million (ppm) by weight." | TPD4 p357 |
| **Community water fluoridation** | "Community water fluoridation in the process of adjusting the amount of fluoride in a community water supply to an optimum level for the prevention of dental caries." ("in" is printed for "is") | TOP p257 |
| **Community water fluoridation** | "the process of adjusting the fluoride in community water supplies to optimal concentration for preventing caries" | AAPD Guideline, Policy p1 |
| **School water fluoridation** | "School water fluoridation is the adjustment of the fluoride concentration of a school's water supply for caries prevention." | TOP p258 |"""
            },
            {
                "title": "3. Compounds and Equipment",
                "content": """**Compounds** *(TPD4 p357):* fluorspar, sodium fluoride, silicofluorides, sodium silicofluoride, hydrofluosilicic acid, ammonium silicofluoride. NaF was the **first** used; the cheaper **sodium silicofluoride** replaced it; use of **hydrofluosilicic acid** is increasing *(TOP p258)*.

### Three systems *(TPD4 p359)*
| System | Procedure | Limiting factor | Recommended for |
| :--- | :--- | :--- | :--- |
| **Saturator** | **4 percent saturated NaF** solution is made and injected with a pump | Gravel bed used for filtration must be cleaned | Medium towns needing **less than 3.8 million L/day** |
| **Dry feeder** | NaF or silicofluoride **powder** goes into a dissolving basin | Care in handling; pipes block; powder compacts in storage | Medium towns, **3.8 to 19 million L/day** |
| **Solution feeder** | **Volumetric pump** adds hydrofluosilicic acid in proportion to the water treated | Equipment must resist the acid: **polyvinyl chloride** or other plastic | Medium and large towns, **more than 7.6 million L/day** |"""
            },
            {
                "title": "4. Optimum Level and the Formula",
                "content": """| Authority | Level | Source |
| :--- | :--- | :--- |
| **WHO 1971** | 0.7 to 1.2 ppm: cold climate **1.2**, summer or temperate **0.7** | TOP p258 |
| **USPH 1986** | **0.7 to 1.2 ppm** | TPD4 p357 |
| **WHO 1994** | **0.5 to 1.0 ppm**, because of concern over opacities | TOP p258 |
| **US HHS 2015** | **0.7 ppm** for all, to balance caries benefit and fluorosis | AAPD Guideline, Fluoride Therapy p2 |

**Galagan and Vermillion (1957)** *(TPD4 p358):*
**ppm F = 0.34 / E**, where **E = -0.038 + 0.0062 x t**
* **E:** estimated daily water intake of children in **oz per lb** body weight. **t:** mean maximum daily air temperature in **degrees Fahrenheit**.
* **Print conflict:** TOP *(p258)* prints E = **0.38** + 0.0062 x temperature. *Extra (worked check):* at 80 F the TPD4 form gives E 0.458 and **0.74 ppm**, inside the accepted range; the TOP form gives 0.39 ppm. Quote the TPD4 form.

**Richards et al. (1967)** *(TPD4 p358):*

| Temperature (C) | Recommended ppm |
| :--- | :--- |
| Below 18.3 | 1.1-1.3 |
| 18.9-26.6 | 0.8-1.0 |
| Above 26.7 | 0.5-0.7 |

**Daily dose:** children in a 1 ppm area are assumed to take **1 mg** a day from water and food *(TPD4 p357)*. For children above 3 years the recommended dose is 1 mg, or **one liter at 1 ppm** *(TOP p257)*."""
            },
            {
                "title": "5. Benefits and Percentage Reduction",
                "content": """* Large numbers benefit; consumption is regular *(TPD4 p358)*. **Least expensive and most effective** way for a large group *(TPD4 p358; TOP p258)*.
* Acts **systemically** during tooth formation and **topically** through saliva; salivary fluoride stays raised *(TPD4 p358; TOP p258)*.
* Helps **primary and permanent** teeth, pre- and post-eruptively. **Smooth, especially proximal, surfaces** gain most; pits and fissures become shallower and self-cleansing *(TOP p258)*.
* Local health authorities can test the natural fluoride level *(TOP p258)*.
* **Diffusion or Halo effect:** beverages bottled in fluoridated areas carry the benefit to deprived populations *(TOP p258)*.
* **Cornerstone** of national caries prevention policy: WHO resolutions of **1969 and 1975** *(TOP p257)*. One of the **10 greatest public health achievements** of the 20th century *(AAPD Guideline, Policy p1)*.

### Average reduction by method (Table 6.15) *(TOP p258)*
| Method | Reduction |
| :--- | :--- |
| Community water fluoridation | **50-60 percent** |
| Salt fluoridation (printed "salt water") | 40 percent |
| Dietary supplements | 50-85 percent |
| Fluoride dentifrices | 20-30 percent |
| Professional topical | 30-40 percent |
| Self-applied topical | 20-50 percent |

### AAPD Guideline figures *(Fluoride Therapy p1-2; Policy p1)*
* **73 percent** of the US population on community water had fluoridated water in 2018.
* Reduction **35 percent** in primary and **26 percent** in permanent teeth; **15 and 14 percent** more caries-free children.
* Caries in at least one permanent tooth, 12-17 years: **90 percent** in the 1960s, **60 percent** in 1999-2004.
* Fluorosis of esthetic concern: **12 percent** at 0.7 ppm."""
            },
            {
                "title": "6. Disadvantages, Safety and Use by Country",
                "content": """**Disadvantages** *(TPD4 p358):* interferes with **human rights**; other modes are not considered; a **common water supply** may not exist.

**Safety** *(AAPD Guideline, Fluoride Therapy p2):* evidence does not support a link of the recommended level with cognitive loss, endocrine disruption or cancer.
* Canadian cohort (births 2008-2012; 41 percent in fluoridated communities): each extra **1 mg** a day in pregnancy went with an FSIQ **4.49 points lower in boys**, not girls; confounders were not adjusted and the full population showed no difference.
* New Zealand and Swedish studies found no relation.

**AAPD policy** *(Policy p2):* fluoridated water plus fluoride paste twice daily are the most effective methods in children; adjust public water to 0.7 ppm where feasible; print fluoride content on food, beverage and infant formula labels; tell medical colleagues of the fluorosis risk before enamel matures. **Refusal** of topical fluoride mirrors vaccination refusal: address it by chairside education.

**Using it** *(TPD4 p357):* Argentina, Australia, Brazil, Brunei, Canada, Chile, Fiji, Guatemala, Guyana, Hong Kong, Irish Republic, Israel, Libya, Malaysia, New Zealand, Panama, Papua New Guinea, Peru, Serbia, Singapore, South Korea, Spain, United Kingdom, United States, Vietnam.

**Refused it** *(TPD4 p357):* Portugal, Romania, Denmark, Austria, China, The Netherlands, Belgium, Hungary, Switzerland, Luxembourg, Sweden, Norway, Finland, Japan, France, Czech Republic, **India**, Germany."""
            },
            {
                "title": "7. School Water Fluoridation",
                "content": """An alternative where community fluoridation is not feasible *(TPD4 p359)*.
* **Why more fluoride:** children are at school for only part of the day (**6 to 8 hours**, *TOP p259*) and there are holidays.
* **Started 1954**, St Thomas, US Virgin Islands, by the US Public Health Service *(TPD4 p359)*.
* **Level:** **4.5 times** the normal *(TPD4 p359)*; **4 to 6 times** *(TOP p259)*.
* **Result:** **25 to 40 percent** less caries *(TPD4 p359)*. **Elk Lake, Pennsylvania, 5 ppm:** **28.6 percent** less in 5 years, **39 percent** less DMF in 10 years *(TOP p259)*.
* **Venturi system** fluoridators suit small and medium schools: almost no maintenance *(TPD4 p359)*.
* Used in several hundred rural US schools and a few in Brazil and Thailand *(TOP p259)*.

| Advantages | Disadvantages |
| :--- | :--- |
| Good caries reduction; minimal equipment; not expensive *(TPD4 p359)* | No benefit until school begins; not all children go to school in poor countries like India; amount drunk cannot be regulated *(TPD4 p359)* |
| Effective public health measure where community fluoridation is not possible *(TOP p259)* | Children are 5 to 6 on starting: no pre-eruptive contact for primary teeth and only limited pre-eruptive benefit; intermittent exposure, **5-6 hours, less than 180 days** a year *(TOP p259)* |"""
            },
            {
                "title": "8. High-Yield Viva Pearls & Rapid Review",
                "content": """* **1 ppm = 1 mg in 1 liter** *(TOP p257)*.
* **Catch question:** which unit is t in, and E? Fahrenheit; oz per lb *(TPD4 p358)*.
* **Catch question:** which system needs a plastic plant? Solution feeder *(TPD4 p359)*.
* **Catch question:** first compound used, commonest later? NaF; sodium silicofluoride *(TOP p258)*.
* **Catch question:** has India accepted water fluoridation? No, it is on the refused list *(TPD4 p357)*."""
            },
            {
                "title": "9. Must-Draw Diagram: Optimum Fluoride and Equipment",
                "content": """Draw a **thermometer scale** with the three Richards bands, the **formula box**, and three boxes for **saturator, dry feeder and solution feeder** with capacities. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Community versus School Water Fluoridation",
                "headers": ["Feature", "Community", "School"],
                "rows": [
                    ["Level", "0.7-1.2 ppm (TPD4 p357)", "4.5 times more (TPD4 p359)"],
                    ["First", "Grand Rapids, 1945 (TPD4 p355)", "St Thomas, 1954 (TPD4 p359)"],
                    ["Caries reduction", "50-60 percent (TOP p258)", "25-40 percent (TPD4 p359)"],
                    ["Pre-eruptive benefit", "Full, from birth", "Limited (TOP p259)"],
                    ["Exposure", "Whole year", "Less than 180 days a year (TOP p259)"]
                ]
            }
        ],
        "must_draw": "Temperature scale with recommended ppm, the Galagan and Vermillion formula and the three fluoridation systems.",
        "viva_questions": [
            "Define water fluoridation. (Answer: Upward adjustment of fluoride ion in public water supply, maintained at one part per million by weight [TPD4 p357].)",
            "Optimum level by USPH? (Answer: 0.7 to 1.2 ppm [TPD4 p357].)",
            "WHO 1994 level? (Answer: 0.5 to 1.0 ppm [TOP p258].)",
            "Current US level? (Answer: 0.7 ppm [AAPD Guideline, Fluoride Therapy p2].)",
            "State the Galagan and Vermillion formula. (Answer: ppm F = 0.34/E; E = -0.038 + 0.0062 x t [TPD4 p358].)",
            "Recommended ppm above 26.7 C? (Answer: 0.5 to 0.7 [TPD4 p358].)",
            "Three systems of fluoridation? (Answer: Saturator, dry feeder, solution feeder [TPD4 p357].)",
            "Which suits more than 7.6 million L/day? (Answer: Solution feeder [TPD4 p359].)",
            "What is the halo effect? (Answer: Benefit spread by beverages bottled in fluoridated areas [TOP p258].)",
            "Average caries reduction with water fluoridation? (Answer: 50 to 60 percent [TOP p258].)",
            "Fluoride level in school water? (Answer: 4.5 times normal [TPD4 p359]; 4 to 6 times [TOP p259].)",
            "Where was school fluoridation first done? (Answer: St Thomas, Virgin Islands, 1954 [TPD4 p359].)",
            "Three disadvantages of water fluoridation? (Answer: Human rights, other modes ignored, no common supply [TPD4 p358].)"
        ]
    },
    # ------------------------------------------------------------------
    # TOPIC 5: SALT, MILK, SUGAR, SUPPLEMENTS
    # ------------------------------------------------------------------
    {
        "id": "prev_ch29_salt_milk_supplements",
        "title": "Salt, Milk and Sugar Fluoridation, Dietary Supplements and Prenatal Fluoride",
        "badge": "Long Essay Model",
        "category": "Preventive Dentistry",
        "reading_time": "12 min read",
        "key_points": [
            "Salt: Wespi, Switzerland, 1955; 90 mgF/kg at first, now 200-350 (TPD4 Reference p359) or 200-250 (TOP Reference p260).",
            "Milk: Ziegler 1956; 0.625 mg in 250 mL (TPD4 p360).",
            "Toth, Hungary: 39 percent less deft at 6 years after 8 years of fluoridated salt (TPD4 p359).",
            "Sugar: 42 percent caries reduction in a 3-year trial, Luoma 1979 (TOP p260).",
            "Supplements, below 0.3 ppm: 0.25 mg, 0.50 mg, 1.00 mg at 6 months-3 years, 3-6 and 6-16 years (TPD4 p360).",
            "No supplement before 6 months or where water has more than 0.6 ppm (TPD4 p360; AAPD Guideline).",
            "Prenatal fluoride: claims banned by the FDA in 1966 for lack of evidence (TPD4 p360)."
        ],
        "clinical_pearl": "Before writing a supplement, ask two questions: how old is the child, and how much fluoride is in the water the child mainly drinks? (TOP p260-261).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Name the modes of administration of fluorides (*TOP self-assessment, p272*). Discuss systemic fluorides other than water fluoridation.
* **Short Notes (5 Marks each):** (a) Why is salt fluoridation a viable method? (*TOP p273*); (b) Milk fluoridation and its feasibility in India; (c) Dietary fluoride supplement schedule; (d) Prenatal fluoride.
* **Brief Answers (2 Marks each):** (1) Who introduced milk and salt fluoridation? (*TOP p273*); (2) Fluoride drops (*TOP p273*); (3) Fluoride tablets (*TOP p273*); (4) Daily dose of fluoride tablets (*TOP p273*)."""
            },
            {
                "title": "2. Modes of Fluoride Administration (Fig. 6.9)",
                "content": """*(TOP Reference, p257)*

| Systemic | Topical |
| :--- | :--- |
| Water fluoridation | **Professional:** solution, varnish, foam, gels |
| School water fluoridation | **Self:** solution, rinse, fluoride devices, sustained release |
| Milk, salt and sugar fluoridation | (dentifrice and floss are covered in the text, p266-267) |
| Dietary supplements: drops, drops with vitamins, tablets or lozenges, tablets with vitamins | - |

**Systemic fluoride** benefits teeth **before eruption**, by incorporation into developing enamel, and **after**, by returning in saliva and gingival exudate.

**Forms of dietary fluoride** *(TOP p259):* milk, salt, sugar, citrus beverages, drops, drops with vitamins, tablets or lozenges, tablets with vitamins, oral rinse supplements. Supplementation can begin at birth and run all year, unlike a school programme."""
            },
            {
                "title": "3. Salt Fluoridation",
                "content": """Domestic salt is **second only to drinking water** as a vehicle *(TPD4 p359)*.

| Point | TPD4 Reference *(p359)* | TOP Reference *(p259-260)* |
| :--- | :--- | :--- |
| **Introduced** | **Wespi, Switzerland, 1955** | Wespi, "1961", promoted from the mid 1940s |
| **Level** | 90 mgF/kg, now **200 to 350** | 90 mgF/kg, now **200 to 250** |
| **Compounds** | NaF or KF | KF (250 mg/kg), NaF (225 mg/kg) |
| **Where** | Colombia, Hungary, Mexico, Switzerland (oldest) | Policies in Belgium, France, Germany, Spain, Switzerland; Hungary considering (Banting 1999) |

* **Antioquia, Colombia, 1967:** first in the Americas. **WHO and FDI, 1982:** start as soon as possible in all countries *(TPD4 p359)*.
* **Making it:** spray concentrated NaF or KF on salt on a **conveyor belt**, or mix with a **phosphate carrier salt** and add to the bulk *(TPD4 p359)*.
* **Toth, Hungary:** **39 percent** less deft in 6-year-olds after 8 years *(TPD4 p359)*.

**Advantages:** safe; systemic and topical action; no supervised distribution system; low cost; leaves the individual free to accept or reject *(TPD4 p359)*. Suits India, where a central water supply is limited; cheap and used in almost all houses *(TOP p260)*.

**Disadvantages:** intake varies, so no precise control; conflicts with efforts to **reduce sodium**; consumption is **lowest in early life**, when the need is greatest *(TPD4 p360)*. Taken with meals, so absorption is slow *(TOP p260)*."""
            },
            {
                "title": "4. Milk Fluoridation",
                "content": """* **Ziegler, 1956** first mentioned it. **0.625 mg in 250 mL** *(TPD4 p360)*.
* Goes straight to children; may cost less than water fluoridation; systemic and topical *(TPD4 p360)*.
* Amount depends on **age** and **water fluoride**, complicated by varying milk intake *(TPD4 p360)*.
* **Compounds:** calcium fluoride, sodium fluoride, disodium monofluorophosphate, disodium silicofluoride *(TPD4 p360)*.
* **Ericsson (1985)**, radioactive isotope: availability from milk equals water **4 hours** after intake, despite binding with calcium and protein *(TPD4 p360)*.
* **Banoczy et al. (1984):** 3 to 9 years, 200 ml milk daily, **300 days** a year, with **0.4 mg** F (3-5 years) or **0.75 mg** (6-9 years): caries increment lower in years 2 and 3 *(TOP p259)*.

**Disadvantages:** many children do not drink milk *(TPD4 p360)*; intake falls with age; slower absorption than water *(TOP p259)*.

**Not feasible in India** *(TPD4 p360):* (1) most children cannot afford milk daily and there is **no central milk supply**; (2) intake varies with **socioeconomic, religious and ethnic** factors."""
            },
            {
                "title": "5. Sugar and Citrus Beverages",
                "content": """*(TOP Reference, p260)*
* **Sugar:** may reduce the cariogenic effect of sugar where other vehicles are impractical. **42 percent** reduction in 3 years (Luoma et al. 1979). Manipal: a fluoridated sugar rinse controlled salivary pH and *S. mutans* counts (Tandon 1994, unpublished).
* **Objections:** marketing a "harmless" sugar may raise sucrose consumption and cause **nutritional imbalance**; one product may not reach all who need it.
* **Citrus beverages:** a potential vehicle (Galon et al. 1983)."""
            },
            {
                "title": "6. Dietary Fluoride Supplements",
                "content": """**Examples:** fluoride drops, Fluoritab liquid, Vi-Daylin/F ADC drops, Pediaflor drops. They need much co-operation, so direct them to the **needy** *(TPD4 p360)*.

### Schedule: daily dose by water fluoride
| Age | Below 0.3 ppm | 0.3-0.6 ppm | Above 0.6 ppm |
| :--- | :--- | :--- | :--- |
| **Birth-6 months** | 0 | 0 | 0 |
| **6 months-3 years** | **0.25 mg** | 0 | 0 |
| **3-6 years** | **0.50 mg** | **0.25 mg** | 0 |
| **6 to at least 16 years** | **1.00 mg** | **0.50 mg** | 0 |

*Source: TPD4 p360; the same table is in the AAPD Guideline (Fluoride Therapy p2).*

**Answer: 0.25 mg at 3-6 years and 0.50 mg at 6-16 years** in this column, as in TPD4. TOP Table 6.16 (revised 1999, *p260*) prints **None** in the 0.3-0.6 ppm column at **every** age.
**Answer: start at 6 months.** TPD4 text says the American Academy of Pediatrics allows supplements from **2 weeks after birth** to 16 years *(p360)*; the schedule beside it gives none before 6 months.

### Rules
* No more than **1 mg** a day from supplements and water together *(TPD4 p360)*. **Ripa:** full or half strength by age and water fluoride *(TPD4 p360)*.
* Acts topically before swallowing and systemically through saliva *(TPD4 p360)*.
* Know the child's **age** and the fluoride of the **primary source** of drinking water *(TOP p260-261)*.
* **Drops** for infants, with or without vitamins; **tablets** once all primary teeth are present. Vitamins do not change the effect but improve **compliance** *(TOP p261)*.
* **Oral rinse supplements:** swish (topical), then swallow (systemic) *(TOP p261)*.

### AAPD Guideline *(Fluoride Therapy p2-4; Policy p1)*
* Consider only for children at **high caries risk** drinking fluoride-deficient water (less than **0.6 ppm**), after counting **all sources**: home, day care and school water, soda, juice, infant formula, prepared food, toothpaste. Caution **under 6 years**.
* The schedule dates from the early 1990s and has not been revised since 0.7 ppm became standard.
* **Infant formula:** ready-to-feed 0.15 ppm (milk) and 0.21 ppm (soy); reconstituted with 1 ppm water, **0.64 to 1.07 ppm**. Slightly higher risk of mild fluorosis; continued use of fluoridated water is still advised."""
            },
            {
                "title": "7. Prenatal Fluoride Supplements",
                "content": """* Once prescribed on the belief that fluoride crosses the placenta and protects teeth that begin forming before birth. Before **1969** in TPD4 *(p360)*; before **1966** in TOP *(p261)*.
* **US FDA, 1966:** evidence insufficient; banned **advertising** of a dental benefit but **not sale by prescription** *(TPD4 p360)*.
* **Legros et al. (1983)** *(TOP p261):* smooth teeth with shallow grooves; less depth of etching; more densely placed rods with more mineralized crystals of better crystallinity.
* **Current view:** not recommended; no conclusive evidence of less caries in the offspring *(TOP p261)*."""
            },
            {
                "title": "8. High-Yield Viva Pearls & Rapid Review",
                "content": """* **S**alt, **S**witzerland; **Z**iegler for milk *(TPD4 p359-360)*.
* Doses double: **0.25, 0.50, 1.00 mg** *(TPD4 p360)*.
* **Catch question:** supplement for a 4-month-old in a fluoride-free area? None *(TPD4 p360)*.
* **Catch question:** did the FDA ban prenatal fluoride? Only the advertising claims *(TPD4 p360)*.
* **Catch question:** does milk calcium stop fluoride absorption? Availability equals water at 4 hours *(Ericsson, TPD4 p360)*."""
            },
            {
                "title": "9. Must-Draw Diagram: Modes of Administration and Supplement Schedule",
                "content": """Draw a **tree** of systemic and topical modes and beside it a **step chart** of supplement doses by age. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Water, Salt and Milk as Vehicles",
                "headers": ["Feature", "Water", "Salt", "Milk"],
                "rows": [
                    ["Pioneer", "Grand Rapids 1945 (TPD4 p355)", "Wespi 1955 (TPD4 p359)", "Ziegler 1956 (TPD4 p360)"],
                    ["Level", "1 ppm", "200-350 mgF/kg", "0.625 mg in 250 mL"],
                    ["Main limit", "Needs a central supply", "Low intake in early life; sodium", "Not all children drink milk"],
                    ["In India", "Refused (TPD4 p357)", "Viable (TOP p260)", "Not feasible (TPD4 p360)"]
                ]
            }
        ],
        "must_draw": "Tree of modes of fluoride administration with a step chart of the supplement schedule.",
        "viva_questions": [
            "Who introduced salt fluoridation? (Answer: Wespi, Switzerland, 1955 [TPD4 p359].)",
            "Fluoride level in salt? (Answer: 200 to 350 mgF/kg [TPD4 p359]; 200 to 250 [TOP p260].)",
            "First American country with fluoridated salt? (Answer: Colombia, Antioquia, 1967 [TPD4 p359].)",
            "Who introduced milk fluoridation? (Answer: Ziegler, 1956 [TPD4 p360].)",
            "Fluoride in a 250 mL milk bottle? (Answer: 0.625 mg [TPD4 p360].)",
            "Why is milk fluoridation not feasible in India? (Answer: Cost, no central supply, variable intake [TPD4 p360].)",
            "Caries reduction with fluoridated sugar? (Answer: 42 percent in 3 years [TOP p260].)",
            "Supplement for a 4-year-old with water below 0.3 ppm? (Answer: 0.50 mg a day [TPD4 p360].)",
            "Supplement for an 8-year-old with water of 0.5 ppm? (Answer: 0.50 mg [TPD4 p360]; none in the TOP table [TOP p260].)",
            "Above what level is no supplement given? (Answer: 0.6 ppm [TPD4 p360].)",
            "Maximum daily fluoride from supplements and water? (Answer: 1 mg [TPD4 p360].)",
            "When did the FDA act on prenatal fluoride? (Answer: 1966, advertising claims banned [TPD4 p360].)",
            "Who should receive supplements today? (Answer: High-caries-risk children drinking fluoride-deficient water [AAPD Guideline, Fluoride Therapy p2].)"
        ]
    },
    # ------------------------------------------------------------------
    # TOPIC 6: PROFESSIONAL TOPICAL FLUORIDES
    # ------------------------------------------------------------------
    {
        "id": "prev_ch29_topical_naf_snf2_apf",
        "title": "Professionally Applied Topical Fluorides: Sodium, Stannous and Acidulated Phosphate Fluoride",
        "badge": "Long Essay Model",
        "category": "Preventive Dentistry",
        "reading_time": "15 min read",
        "key_points": [
            "NaF 2 percent, neutral pH, 9200 ppm (TPD4 Reference p361) or 9,040 ppm (TOP Reference p262); four weekly applications at 3, 7, 11 and 13 years (Knutson).",
            "SnF2 8 percent, 19,360 ppm, pH 2.1-2.3; once a year; Dudding and Muhler 1957, 32 percent reduction (TPD4 p362; TOP p262-263).",
            "APF 1.23 percent F, 12,300 ppm, pH 3.0; twice a year; Brudevold, 28 percent reduction (TPD4 p362-363; TOP p263).",
            "All three are kept on the teeth for 4 minutes, with no eating, drinking or rinsing for 30 minutes.",
            "Choking off: the first CaF2 layer blocks further diffusion of fluoride, so NaF is applied once and left to dry (TPD4 p361; TOP p262).",
            "APF forms DCPD, which converts to fluorapatite; reapply every 30 seconds (TPD4 p363).",
            "Tray gel: no more than 2.5 mL (half a teaspoon) per tray, with suction, upright patient (TOP p261)."
        ],
        "clinical_pearl": "Store fluoride solutions in plastic: in glass the fluoride reacts with silica. Mix stannous fluoride fresh each time, because stannous tin oxidizes to inactive stannic tin (TPD4 p361-362).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** What are topical fluorides? Write a note on Knutson's technique (*TPD4 questionnaire, p374*). Compare NaF, SnF2 and APF.
* **Short Notes (5 Marks each):** (a) APF (*TPD4 p374*); (b) Choking off mechanism (*TPD4 p374; TOP self-assessment, p272*); (c) Technique of stannous fluoride application (*TOP p272*); (d) APF gel versus solution (*TOP p272*).
* **Brief Answers (2 Marks each):** (1) Preparation of 2 percent NaF (*TOP p272*); (2) DCPD (*TOP p272*); (3) Thixotropic property (*TOP p272*); (4) Products of SnF2 application (*TOP p272*); (5) Frequency of 8 percent SnF2 (*TOP p272*)."""
            },
            {
                "title": "2. Topical Fluorides: Overview",
                "content": """**Topical fluorides** are applied directly to erupted teeth; they do not penetrate deeply and give **local** protection *(TOP p261)*. Uptake is inward through the less dense **interprismatic spaces**; depth depends on **concentration, time, pH and type of agent** *(TOP p261)*.

| Professionally applied | Self applied |
| :--- | :--- |
| Neutral NaF; stannous fluoride; APF; amine fluoride; fluoride varnishes; fluoride gels | Tooth brushing dentifrices; tooth brushing solutions; tooth brushing prophylaxis pastes; mouth rinses |

*(TPD4 p361)*

### To limit ingestion *(TOP p261)*
1. Seat the patient **upright**.
2. Use trays with **absorptive liners**.
3. No more than **2.5 mL** (half a teaspoon) of gel per tray (the decimal point is faint in print; half a teaspoon confirms it).
4. **Suction** during and after treatment.
5. Patient **expectorates thoroughly** after the trays are removed."""
            },
            {
                "title": "3. Sodium Fluoride, 2 Percent",
                "content": """**Milestones:** Bibby 1941; Knutson 1942; **Knutson and Feldman 1948**: 4 applications of 2 percent NaF at **weekly** intervals in a year at **3, 7, 11 and 13 years** *(TPD4 p361)*. Reduction **45 percent** in year 1, **36 percent** in year 2 *(TPD4 p361)*.

**Strength:** neutral pH; **9200 ppm** *(TPD4 p361)*, **9,040 ppm, pH 7** *(TOP p262)*.

**Preparation:** **20 g NaF in 1 liter** distilled water in a **plastic bottle**. In glass, fluoride reacts with silica to form SiF2 (as printed), reducing free active fluoride *(TPD4 p361; TOP p262)*. The 4th edition prints "About 20% NaF solution"; 20 g in 1 liter is **2 percent**, as its Knutson dose confirms *(extra: worked check)*.

### Knutson's technique *(TPD4 p361, flowchart; TOP p262)*
1. **Clean and polish** the teeth, at the **first of the four** visits only.
2. **Isolate** quadrants with cotton rolls (TOP: upper and opposing lower quadrant); **dry** thoroughly.
3. Apply NaF with **cotton applicators**; let it **dry for about 4 minutes**.
4. **Repeat** for the remaining quadrants.
5. No eating, drinking or rinsing for **30 minutes**.
6. **Second, third and fourth** applications at weekly intervals.

### Mechanism *(TPD4 p361; TOP p263)*
* NaF reacts with hydroxyapatite to form **CaF2**, the dominant product. A thick layer stops more fluoride from reaching the crystal: the **choking off effect**. So NaF is applied once and left to dry for 4 minutes.
* CaF2 then reacts with hydroxyapatite to form fluoridated hydroxyapatite: more **stable**, **less acid soluble**, **antienzymatic** in plaque, helps **remineralize** decalcified areas.

* Ca10(PO4)6(OH)2 + 20 F → 10 CaF2 + 6 PO4 + 2 OH
* CaF2 + 2 Ca5(PO4)3OH → 2 Ca5(PO4)3F + Ca(OH)2

| Advantages | Disadvantages |
| :--- | :--- |
| Chemically stable; acceptable taste; does not irritate gingiva; does not discolor teeth; cheap | 4 minutes of continuous application; four visits in a short time; follow-up is difficult |"""
            },
            {
                "title": "4. Stannous Fluoride, 8 Percent",
                "content": """**History:** potassium, lead, silicon, tin and zirconium fluorides were tried; SnF2 was found **three times** more effective than NaF. **Dudding and Muhler 1957:** single annual 8 percent application, **32 percent** reduction *(TPD4 p362)*.

**Strength:** 19,360 ppm; natural pH **2.1 to 2.3** *(TOP p262-263)*.

**Preparation:** **No. 0 gelatin capsule** filled with **0.8 g** SnF2, stored airtight in plastic. Dissolve one capsule in **10 mL** distilled water in a plastic container, shake briefly, use **immediately**. No shelf life: stannous tin oxidizes to stannic *(TPD4 p362)*.

### Technique (Muhler 1957) *(TPD4 p362; TOP p262)*
1. Thorough prophylaxis.
2. Isolate a quadrant or half the mouth with cotton rolls; dry, preferably with compressed air.
3. Apply continuously with a cotton applicator; **reapply every 15 to 30 seconds** to keep teeth wet for **4 minutes**.
4. No eating, drinking or rinsing for **30 minutes** *(TOP)*.
5. **Once a year.**

### Mechanism *(TPD4 p362, flowchart)*
* New crystalline product: **stannous trifluorophosphate**. Tin and fluoride penetrate rapidly, in 30 seconds, hence the continuous reapplication.
* Three more products: **stannous hydroxyphosphate, calcium fluoride, calcium trifluorostannate**.

* **Low concentration:** Ca5(PO4)3OH + 2 SnF2 → 2 CaF2 + Sn2(OH)PO4 + Ca3(PO4)2
* **High concentration:** Ca5(PO4)3OH + 16 SnF2 → CaF2 + 2 Sn3F3PO4 + Sn2(OH)PO4 + 4 CaF2(SnF3)2 *(TOP p263; TPD4 p362 prints 2 CaF2 and 2 SnF3PO4)*
* **Then:** 2 Ca5(PO4)3OH + CaF2 → 2 Ca5(PO4)3F + Ca(OH)2

| Advantages *(TOP p262)* | Disadvantages *(TPD4 p362; TOP p263)* |
| :--- | :--- |
| Tin and fluoride penetrate within 30 seconds; highly insoluble **tin-fluorophosphate** complex, more resistant to decay than enamel | Unstable, prepare fresh; low pH, astringent; metallic taste; gingival irritation, more so if dehydrated or diseased; discolors teeth, more so if hypocalcified; stains restoration margins |"""
            },
            {
                "title": "5. Acidulated Phosphate Fluoride, 1.23 Percent",
                "content": """**History:** **Bibby 1947**: enamel took up more fluoride as the pH of NaF fell. **Brudevold** and co-workers sought maximum fluoride deposition with minimum demineralization: semiannual **1.23 percent** APF for **4 minutes** reduces caries by **28 percent** *(TPD4 p362)*. Brudevold technique 1963 *(TOP p264)*.

**Preparation** *(TPD4 p362-363; TOP p263):* **20 g NaF in 1 liter of 0.1 M phosphoric acid**; add **50 percent hydrofluoric acid** to give **pH 3.0** and **1.23 percent** fluoride (12,300 ppm). **Gel:** add **methylcellulose or hydroxyethyl cellulose**; pH **4 to 5**. (TOP prints "23% F" for the gel; 12,300 ppm beside it shows 1.23 is meant.)

### Solution (Brudevold 1963) *(TOP p264)*
1. Prophylaxis; isolate a quadrant.
2. Apply repeatedly with cotton applicators; keep moist for **4 minutes**.
3. Pass **floss** through each embrasure to wet proximal surfaces.
4. Repeat for the other quadrants; nothing by mouth for 30 minutes.

### Gel in trays *(TPD4 p363, flowchart)*
1. Prophylaxis; isolate with cotton rolls on lingual and buccal sides.
2. Patient **upright**, with a **saliva ejector**.
3. Fill **one-third of the trough** of the tray.
4. Seat it; **squeeze** the buccal and lingual sides to force gel between the teeth; **4 minutes**.
5. **Expectorate** at once; no eating or drinking for **30 minutes**.
6. **Semiannual.**
TOP seats upper and lower trays **together** and has the patient bite down tightly for 4 minutes *(p264)*.

### Mechanism *(TPD4 p363; TOP p264)*
1. Acid causes **dehydration and shrinkage** of hydroxyapatite crystals.
2. Hydrolysis forms **dicalcium phosphate dihydrate (DCPD)**.
3. DCPD is highly reactive with fluoride and forms **fluorapatite**; amount and depth depend on the DCPD.
4. Full conversion needs a continuous supply: apply **every 30 seconds**, wet for 4 minutes.

* Ca5(PO4)3OH + 4 H → 5 Ca + 3 HPO4 + H2O
* Ca + HPO4 → CaHPO4.2H2O (DCPD)
* 5 CaHPO4.2H2O + F → Ca5(PO4)3F + 2 HPO4 + 3 H + 2 H2O

**Thixotropic gel** *(TOP p264):* high viscosity at low shear, very low at high shear. It **thins under biting force** and flows between teeth, but stays in the tray at rest and does not run down the throat.

| | Advantages | Disadvantages |
| :--- | :--- | :--- |
| **APF** *(TPD4 p363)* | Acceptable taste; no staining; no gingival irritation; stable, long shelf life; cheap | Keep wet 4 minutes; acidic |
| **Solution** *(TOP p264)* | Uptake much faster than NaF, **50 percent more effective**; cheap; stable in an **opaque plastic** bottle | Wet for 4 minutes; acidic, sour and bitter, needs suction |
| **Gel** *(TOP p264)* | Flavored; constant contact, no reapplication; can be self-applied; thixotropic; more caries reduction than solution | Irritates inflamed gingiva and open lesions: **restore carious teeth first** |

**Answer:** the plain solution is acidic and sour; flavored gels taste acceptable. The books: taste is acceptable *(TPD4 p363)* yet sour and bitter *(TPD4 p362; TOP p264)*."""
            },
            {
                "title": "6. AAPD Guideline on Professional Topical Fluoride",
                "content": """*(Fluoride Therapy p3-4; Policy p1-2)*
* Agents in common use: **5 percent NaF varnish** (2.26 percent F, 22,600 ppm) and **APF** (1.23 percent F, 12,300 ppm).
* **Under 6 years:** unit-dose **5 percent NaF varnish is the only** professional agent recommended.
* Gels at **3-month to 1-year** intervals reduce caries in permanent teeth. **No trial supports less than 4 minutes.** Evidence for foam in children is limited.
* At risk: at least **every 6 months**; recommendation: at least twice a year.
* Application may be delegated to trained personnel on a dentist's or physician's order after caries risk assessment. The US Preventive Services Task Force (2014) advised varnish by non-dental staff in medical settings."""
            },
            {
                "title": "7. Newer Agents",
                "content": """*(TPD4 Reference, p363)*
* **Amine fluoride:** Muhlemann, Zurich, **1945**. Superior to inorganic fluorides in reducing enamel solubility: **chemical** protection by fluoride plus **physicochemical** protection by the organic part. **Surface active:** holds fluoride on enamel longer.
* **Stannous hexafluorozirconate, SnZrF6:** Indiana University; reduces enamel solubility and prevents caries."""
            },
            {
                "title": "8. High-Yield Viva Pearls & Rapid Review",
                "content": """* Visits: NaF **4 weekly**, SnF2 **1 a year**, APF **2 a year** *(TPD4 p361-363)*.
* Reduction: **45/36, 32, 28 percent** *(TPD4 p361-363)*.
* **Catch question:** which agent must not be reapplied, and why? NaF: choking off *(TPD4 p361)*.
* **Catch question:** which stains teeth? SnF2 *(TPD4 p362)*.
* **Catch question:** which must be mixed fresh? SnF2 *(TPD4 p362)*.
* **Catch question:** which is safe under 6 years? Only 5 percent NaF varnish *(AAPD, Fluoride Therapy p3)*."""
            },
            {
                "title": "9. Must-Draw Diagram: Three Topical Agents Compared",
                "content": """Draw three columns for **NaF, SnF2 and APF** with strength, pH, visits, reaction product and caries reduction, and the **choking off** layer of CaF2 on enamel. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "NaF versus SnF2 versus APF",
                "headers": ["Feature", "NaF", "SnF2", "APF"],
                "rows": [
                    ["Strength", "2 percent", "8 percent", "1.23 percent F"],
                    ["Fluoride (ppm)", "9200 (TPD4); 9,040 (TOP)", "19,360 (TOP p262)", "12,300 (TOP p263)"],
                    ["pH", "7", "2.1-2.3", "3.0 solution, 4-5 gel"],
                    ["Preparation", "20 g in 1 L water", "0.8 g in 10 mL, fresh", "20 g NaF in 1 L 0.1 M phosphoric acid with HF"],
                    ["Frequency", "4 weekly at 3, 7, 11, 13 years", "Once a year", "Twice a year"],
                    ["During 4 minutes", "Applied once, left to dry", "Reapplied every 15-30 s", "Reapplied every 30 s; gel stays in tray"],
                    ["Main product", "CaF2", "Stannous trifluorophosphate", "DCPD, then fluorapatite"],
                    ["Caries reduction (TPD4)", "45, then 36 percent", "32 percent", "28 percent"],
                    ["Technique named after", "Knutson", "Muhler", "Brudevold"],
                    ["Staining", "No", "Yes", "No"]
                ]
            }
        ],
        "must_draw": "Three-column chart of NaF, SnF2 and APF with the choking off effect.",
        "viva_questions": [
            "Define choking off effect. (Answer: The first CaF2 layer stops further diffusion of fluoride to hydroxyapatite [TPD4 p361].)",
            "Strength of NaF in Knutson's technique? (Answer: 2 percent [TPD4 p361].)",
            "Ages for Knutson's technique? (Answer: 3, 7, 11 and 13 years [TPD4 p361].)",
            "How is 2 percent NaF made? (Answer: 20 g in 1 liter of distilled water, in plastic [TPD4 p361].)",
            "Why not glass? (Answer: Fluoride reacts with silica [TPD4 p361].)",
            "How is 8 percent SnF2 made? (Answer: 0.8 g capsule in 10 mL distilled water [TPD4 p362].)",
            "Why is SnF2 made fresh? (Answer: Stannous tin oxidizes to stannic and becomes inactive [TPD4 p362].)",
            "Main product of SnF2 with enamel? (Answer: Stannous trifluorophosphate [TPD4 p362].)",
            "pH of APF solution and gel? (Answer: 3.0, and 4 to 5 [TPD4 p363].)",
            "What is DCPD? (Answer: Dicalcium phosphate dihydrate, the intermediate product of APF [TPD4 p363].)",
            "What is thixotropic gel? (Answer: Thins under biting force, thick at rest [TOP p264].)",
            "Gel per tray? (Answer: Not more than 2.5 mL [TOP p261]; one-third of the trough [TPD4 p363].)",
            "Who studied amine fluoride first? (Answer: Muhlemann, Zurich, 1945 [TPD4 p363].)",
            "Caries reduction with APF? (Answer: 28 percent [TPD4 p362].)"
        ]
    },
    # ------------------------------------------------------------------
    # TOPIC 7: VARNISH, FOAM, SDF, OTHERS
    # ------------------------------------------------------------------
    {
        "id": "prev_ch29_varnish_foam_sdf",
        "title": "Fluoride Varnish, Foam, Silver Diamine Fluoride and Other Professional Methods",
        "badge": "Long Essay Model",
        "category": "Preventive Dentistry",
        "reading_time": "14 min read",
        "key_points": [
            "Varnish: Schmidt, 1964, F-lacquer (TPD4 Reference p363-364).",
            "Duraphat: NaF, 2.26 percent F, 22,600 ppm; Fluor Protector: difluorosilane, 0.7 percent F, 7000 ppm (TPD4 p364).",
            "Dose 0.3-0.5 mL for the full dentition; lower arch first; no cotton rolls (TPD4 p364).",
            "0.5 mL holds 11.3 mg F (Duraphat) or 3.1 mg F (Fluor Protector) (TPD4 p365).",
            "Fluor Protector deposits twice the fluoride but Duraphat prevents more caries (TPD4 p364).",
            "Foam: 0.92 percent F, 9200 ppm, pH 4.5 (TOP Reference p265).",
            "SDF 38 percent arrests cavitated lesions in primary teeth; conditional recommendation, low-quality evidence; stains lesions black (AAPD Guideline, SDF p3, p5)."
        ],
        "clinical_pearl": "Tell the parent before SDF: the decay will turn black for good, and that is the sign that it has worked (AAPD Guideline, SDF p5, p8).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** What are fluoride varnishes? (*TPD4 questionnaire, p374*) Describe their composition, technique, mechanism and safety.
* **Short Notes (5 Marks each):** (a) Technique of application of Duraphat, Fluor Protector and Bifluoride 12 (*TOP self-assessment, p272*); (b) Advantages of varnish (*TOP p272*); (c) Silver diamine fluoride; (d) Iontophoresis.
* **Brief Answers (2 Marks each):** (1) Commonly used varnishes (*TOP p272*); (2) Composition of varnishes (*TOP p272*); (3) Fluoride foam; (4) Fluoride in amalgam; (5) Epoxylite 9070."""
            },
            {
                "title": "2. Why Varnish Was Developed",
                "content": """*(TPD4 Reference, p363-364)*
* **Drawback 1:** solutions touch the teeth for only **5 to 10 minutes** before saliva dilutes them: superficial effect.
* **Drawback 2:** much of the acquired fluoride (unreacted F and CaF2) **leaches away** soon after.
* **Answer:** prolong contact for deeper penetration and more permanently bound fluoride. **Schmidt, 1964:** a lacquer, **F-lacquer**, releasing fluoride for several hours in the moist mouth."""
            },
            {
                "title": "3. Composition",
                "content": """| Feature | Duraphat | Fluor Protector |
| :--- | :--- | :--- |
| **Compound** | **Sodium fluoride**, neutral pH | **Difluorosilane** |
| **Vehicle** | Alcoholic solution of natural organic varnishes | Colorless **polyurethane** lacquer in **chloroform** |
| **Fluoride** | **2.26 percent, 22.6 mg F/mL, 22,600 ppm** | **0.7 percent by weight, 7000 ppm** |
| **Supply** | 30 mL bottle, "50 mg NaF/mg" as printed (per mL is expected, *extra*) | 1 mL ampules |
| **Fluoride in 0.5 mL** | **11.3 mg** | **3.1 mg** |
| **Country** *(TOP p265)* | Germany | Liechtenstein |

*(TPD4 p364-365)*

* **Bifluoride 12:** 2.71 percent NaF, 2.92 percent CaF2 *(TOP p265)*. **Fluoritop:** India *(TOP p265)*.
* **AAPD Guideline** *(Policy p1)* lists difluorosilane varnish as **0.9 percent difluorosilane, 0.1 percent fluoride**: differs from the 0.7 percent of TPD4."""
            },
            {
                "title": "4. Technique",
                "content": """*(TPD4 p364, flowchart; TOP p265)*
1. **Prophylaxis**, then dry the teeth.
2. **No cotton rolls:** varnish is sticky and clings to cotton.
3. **0.3 to 0.5 mL** covers the full dentition (printed "6.9-1.5 mg F"; from 22.6 mg/mL, 0.3-0.5 mL is 6.8-11.3 mg, *extra*).
4. **Lower arch first**, as saliva collects there faster, then upper; single-tufted small brush (TOP: brush or foam pellet); start with **proximal** surfaces. Paint **thinly**: thick layers separate.
5. Mouth **open for 4 minutes** before spitting.
6. Instructions; aim for about **18 hours** of contact.

| Instruction | TPD4 *(p364)* | TOP *(p265)* |
| :--- | :--- | :--- |
| **Rinse or drink** | Not for **1 hour** | Not at all **that day** (yet liquids are allowed in the next line) |
| **Solids** | Not till next morning | Not that day |
| **Allowed** | Liquids and semisolids till next morning | Same |
| **Brushing** | Not stated | Not that day |

**Frequency:** semiannual *(TOP p265)*; at least every 6 months for children at risk *(AAPD, Fluoride Therapy p3)*."""
            },
            {
                "title": "5. Mechanism, Effect and Safety",
                "content": """### Mechanism *(TPD4 p364-365; TOP p265)*
* A **reservoir** of fluoride builds up around enamel and slowly releases: deeper penetration and more **fluorapatite**.
* 10 Ca5(PO4)3OH + 10 F → 6 Ca5(PO4)3F + 2 CaF2 + 6 Ca3(PO4)2 + 10 OH
* CaF2 then reacts: 2 Ca5(PO4)3OH + CaF2 → 2 Ca5(PO4)3F + Ca(OH)2
* **Fluor Protector:** silane fluoride with water yields **hydrofluoric acid**, which enters enamel more readily; fluorosilanes use the enamel network as a conduit. R-SiF2OH + H2O → R-Si(OH)3 + 2 HF (as printed).
* So Fluor Protector deposits **twice as much** fluoride from a lower content, yet inhibits caries **far less** than Duraphat. **Duraphat is the most effective varnish** *(TPD4 p373)*.

### Advantages *(TOP p265)*
Watertight film against thermal and chemical influences; stays for several days. **Disadvantage:** needs patient compliance.

### Safety *(TPD4 p365)*
Peak plasma fluoride **60 to 120**, within **2 hours** (unit printed mg/mL; ng/mL is likely, *extra*): far below toxic doses.

### Evidence *(AAPD, Fluoride Therapy p3)*
23 trials favor varnish in primary and permanent teeth; effective in higher-risk children **under 5**; semiannual 5 percent NaF varnish can arrest **ICDAS 2** lesions. No valid conclusion on reversing white spots."""
            },
            {
                "title": "6. Fluoride Foam",
                "content": """*(TOP Reference, p265)*
* **0.92 percent F, 9200 ppm, pH 4.5**; commercial; semiannual.
* **Advantages:** less dense than gel, flows better over surfaces and interproximally; less weight, so less risk of ingestion and toxicity.
* **Disadvantage:** poor retention, as no polymers are added.
* AAPD: evidence in children is **limited** *(Fluoride Therapy p3)*."""
            },
            {
                "title": "7. Silver Diamine Fluoride (SDF)",
                "content": """*(AAPD Guideline: SDF 2017, and Fluoride Therapy 2023 where stated. Newer documents spell it "diammine".)*

**Composition:** 38 percent SDF: about **24-28 percent silver** and **5-6 percent fluoride** (w/v) *(SDF p5)*; **44,800 ppm F** *(Fluoride Therapy p3)*. FDA cleared as a dentin **desensitizer** in adults.

**Recommendation** *(SDF p3):* 38 percent SDF for the **arrest of cavitated caries lesions in primary teeth** as part of a comprehensive caries management program. **Conditional, low-quality evidence.** The 2023 document extends use to permanent teeth *(Fluoride Therapy p4)*.

**Action** *(Fluoride Therapy p3):* silver is **antibacterial**; fluoride **remineralizes**; together in alkaline solution they hinder **collagenase** activation, so dentin breaks down less.

### Efficacy *(SDF p3-4)*
| Follow-up | SDF arrested | Control arrested | Relative risk |
| :--- | :--- | :--- | :--- |
| 24 months | **68.0 percent** | 47.9 | 1.45 (0.79-2.66) |
| 24 months or more | 72.4 | 49.6 | 1.42 (1.17-1.72) |
| 30 months or more | 76.4 | 50.8 | **1.48** (1.32-1.66) |
| Semiannual, 24 months or more | **87.7** | 72.4 | 1.25 (0.99-1.58) |

248 more lesions arrested per 1000 surfaces at 30 months. Other trials report arrest of **35 to 80 percent**; twice a year beats varnish for dentin lesions; less than one drop treats several lesions, so it is cost-effective *(Fluoride Therapy p3)*.

### Indications *(SDF p8)*
* High caries risk with active cavitated anterior or posterior lesions.
* Behavioral or medical management problems.
* Many lesions that cannot all be treated in one visit; lesions difficult to treat.
* Poor access to dental care.
* Active cavitated lesions with **no clinical signs of pulp involvement**.

**Contraindication:** allergy to **silver** compounds *(SDF p5)*. Cytotoxic if placed directly on pulp *(Fluoride Therapy p3)*.

### Technique *(SDF p8)*
1. **Consent**: staining of lesions, possible staining of skin and clothes, need to reapply.
2. Universal precautions; plastic-lined bib and glasses; **plastic dappen dish** (SDF corrodes glass and metal).
3. Remove gross debris. **No excavation needed**; it may reduce blackening, for esthetics.
4. Protect gingiva: cocoa butter or cotton rolls, keeping it off the lesion. Isolate.
5. Dry with gentle air.
6. Bend a micro sponge brush, dip, dab off excess; apply to the **affected surface only**.
7. Dry with gentle air for at least **1 minute**.
8. Remove excess; keep isolated up to **3 minutes** when possible.
9. Dispose of gloves, rolls and brush in a plastic bag.

**After:** no limits set by the maker; may eat, drink and brush as usual. Several trials advised nothing for 30 minutes to 1 hour.

### Adverse effects *(SDF p5)*
* **Permanent black** staining of enamel and dentin lesions; temporary **henna-like** tattoo on skin, shed in **14 days**; stains counters and clothes.
* No deaths or systemic effects in over **4,000** children. EPA suggests silver in drinking water should not exceed 1.142 mg/L. One drop has less fluoride than 0.25 mL of varnish.
* Mild pulpal inflammation in deep lesions; as an indirect pulp agent, no benefit over controls but no harm *(Fluoride Therapy p3)*.

**Why recommend it** *(SDF p4-5):* untreated decay is common; avoids sedation and general anesthesia and their risks; low cost; arrest above 70 percent; staining is outweighed in most cases."""
            },
            {
                "title": "8. Reading the SDF Evidence: GRADE",
                "content": """*(AAPD Guideline, SDF p2-3)*

| Quality of evidence | Meaning |
| :--- | :--- |
| **High** | True effect lies close to the estimate |
| **Moderate** | Likely close, possibly substantially different |
| **Low** | May be substantially different |
| **Very low** | Likely to be substantially different |

* **Strong recommendation:** desirable effects clearly outweigh undesirable ones; most patients would want it; can become policy.
* **Conditional:** they **probably** outweigh; appreciable uncertainty; many patients may decline, so allow more time for explanation.
* **Weak points of the evidence:** few trials, high heterogeneity, unclear randomization, no blinding (staining gives it away), poor criteria for lesion activity; background fluoride may raise arrest in controls."""
            },
            {
                "title": "9. Other Professional Methods",
                "content": """*(TOP Reference, p266)*
* **Fluoride prophylaxis paste and cup:** friction heats enamel and **heat increases uptake** (Putt et al. 1978). Cups of thermoplastic resin with NaF and SnF2 raise enamel fluoride. With fluoride paste, effects are similar with plain or impregnated cups (Stookey and Statiman 1976).
* **Iontophoresis:** a small **electric current** drives fluoride deeper: less enamel solubility, more fluorapatite, less dentin sensitivity, even root canal sterilization.
* **Dental materials:** enamel in contact takes up fluoride.
  * **Carboxylate cement** for crowns and bands.
  * **Amalgam** with **1.5 percent SnF2** (Jerman 1970): lower enamel solubility.
  * **Epoxylite 9070** (TOP prints "Expoxylite"): polyurethane with **10 percent sodium monofluorophosphate**; **36.6 percent** less carious surface on first permanent molars.
  * **Glass ionomers:** dominate through fluoride leaching."""
            },
            {
                "title": "10. High-Yield Viva Pearls & Rapid Review",
                "content": """* **22,600** and **7000 ppm** *(TPD4 p364)*; SDF **44,800 ppm** *(AAPD, Fluoride Therapy p3)*.
* **Catch question:** which varnish deposits more fluoride, which prevents more caries? Fluor Protector; Duraphat *(TPD4 p364)*.
* **Catch question:** why the lower arch first? Saliva collects there sooner *(TPD4 p364)*.
* **Catch question:** must decay be removed before SDF? No *(AAPD, SDF p8)*.
* **Catch question:** why a plastic dish for SDF? It corrodes glass and metal *(AAPD, SDF p8)*."""
            },
            {
                "title": "11. Must-Draw Diagram: Varnish and SDF Steps",
                "content": """Draw a **fluoride ladder** in ppm (Fluor Protector 7000, NaF 9200, APF 12,300, SnF2 19,360, varnish 22,600, SDF 44,800) with the steps of varnish and SDF side by side. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Fluoride Varnish versus SDF",
                "headers": ["Feature", "5 percent NaF varnish", "38 percent SDF"],
                "rows": [
                    ["Fluoride", "22,600 ppm", "44,800 ppm"],
                    ["Main use", "Prevention; early enamel lesions", "Arrest of cavitated lesions"],
                    ["Staining", "None stated", "Permanent black lesion"],
                    ["Isolation", "No cotton rolls (TPD4 p364)", "Cotton rolls or cocoa butter (AAPD, SDF p8)"],
                    ["Frequency", "Semiannual", "Once or twice a year in the trials; twice is better"]
                ]
            }
        ],
        "must_draw": "Fluoride concentration ladder with side by side steps for varnish and SDF.",
        "viva_questions": [
            "Who developed fluoride varnish? (Answer: Schmidt, 1964 [TPD4 p363].)",
            "Fluoride in Duraphat? (Answer: 2.26 percent, 22,600 ppm [TPD4 p364].)",
            "Compound in Fluor Protector? (Answer: Difluorosilane, 0.7 percent F [TPD4 p364].)",
            "Volume of varnish for a full dentition? (Answer: 0.3 to 0.5 mL [TPD4 p364].)",
            "Why are cotton rolls avoided? (Answer: Varnish sticks to cotton [TPD4 p364].)",
            "Contact time aimed at after varnish? (Answer: About 18 hours [TPD4 p364].)",
            "Fluoride in 0.5 mL of Duraphat? (Answer: 11.3 mg [TPD4 p365].)",
            "Strength and pH of foam? (Answer: 0.92 percent F, pH 4.5 [TOP p265].)",
            "What is iontophoresis? (Answer: A small electric current drives fluoride deeper into enamel [TOP p266].)",
            "Strength of SDF? (Answer: 38 percent, about 44,800 ppm F [AAPD Guideline, Fluoride Therapy p3].)",
            "Grade of the SDF recommendation? (Answer: Conditional, low-quality evidence [AAPD Guideline, SDF p3].)",
            "Arrest rate two years after SDF? (Answer: About 68 percent [AAPD Guideline, SDF p3].)",
            "Contraindication to SDF? (Answer: Silver allergy [AAPD Guideline, SDF p5].)",
            "Professional agent of choice under 6 years? (Answer: 5 percent NaF varnish in unit doses [AAPD Guideline, Fluoride Therapy p3].)"
        ]
    },
    # ------------------------------------------------------------------
    # TOPIC 8: SELF-APPLIED AND SLOW RELEASE
    # ------------------------------------------------------------------
    {
        "id": "prev_ch29_self_applied_slow_release",
        "title": "Self-Applied Fluorides (Dentifrices, Rinses, Floss) and Slow-Release Fluoride Devices",
        "badge": "Long Essay Model",
        "category": "Preventive Dentistry",
        "reading_time": "13 min read",
        "key_points": [
            "Fluoride dentifrices proven since 1955; SnF2 0.4 percent in calcium pyrophosphate (TPD4 Reference p365).",
            "MFP 0.76 percent = 0.1 percent F; 17 percent reduction unsupervised, 34 percent supervised (TPD4 p366).",
            "Dentifrices hold 1,000 to 1,500 ppm F (TOP Reference p266; AAPD Guideline).",
            "Below 4 years: not recommended in TPD4 (p366) and TOP (p267). AAPD Guideline: smear of rice size under 3, pea size at 3 to 6.",
            "Rinses: 0.05 percent NaF daily (225 ppm), 0.2 percent weekly (900 ppm); 20 to 50 percent less caries (TOP p267).",
            "Slow release: copolymer (Cowsar 1976), glass (Leeds), hydroxyapatite-Eudragit RS100 (TPD4 p372-373).",
            "Glass device: 13.3-21.9 percent fluoride, release up to 2 years (TPD4 p373)."
        ],
        "clinical_pearl": "Spit, do not rinse. Brush last thing at night: saliva is low and the fluoride stays (TOP p267; AAPD Guideline, Fluoride Therapy p4).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Describe self-applied topical fluorides. What are the recent advancements in intraoral fluoride? (*TPD4 questionnaire, p374*)
* **Short Notes (5 Marks each):** (a) Mechanism of action of sodium monofluorophosphate (*TOP self-assessment, p272*); (b) Recommendations for fluoride tooth paste in children (*TOP p272*); (c) Slow-release fluoride devices; (d) Fluoride mouth rinses (*TOP p272*).
* **Brief Answers (2 Marks each):** (1) Copolymer membrane device; (2) Eudragit RS100; (3) Fluoride floss; (4) Pea-sized paste."""
            },
            {
                "title": "2. Fluoride Dentifrices",
                "content": """**Market:** about **95 percent** of pastes in Norway, Sweden, Denmark, UK, USA, Netherlands and Australia *(TPD4 p365)*; about **85 percent** of the world market *(TOP p266)*.

| Agent | Key points *(TPD4 p365-366)* |
| :--- | :--- |
| **NaF** | First to be added; efficacy very limited, as calcium abrasives reduce available fluoride |
| **SnF2** | **1955**, **0.4 percent** in **calcium pyrophosphate**. Failed: poor compatibility with abrasives, stained anterior composites, metallic astringent taste |
| **Amine fluoride** | First tested in **Zurich**; antibacterial and anticariogenic, superior to inorganic; marketed only in Europe |
| **Sodium monofluorophosphate (MFP)** | Overcame incompatibility with calcium abrasives; preferred worldwide since **1969**; **0.76 percent MFP, 0.1 percent F**, with **sodium metaphosphate** abrasive; reduction **17 percent** unsupervised, **34 percent** supervised |

ADA-accepted pastes: **1,000 to 1,500 ppm**, NaF or MFP, none with SnF2 *(TOP p266)*. AAPD: over the counter at least 1000 and below 1500 ppm; prescription up to **5000 ppm**, or 605 mg F per 100 mL *(Fluoride Therapy p4)*. A higher concentration, more frequent brushing and supervision each reduce caries further in children at high risk *(p3)*.

### How MFP works *(TPD4 p366)*
* **Ericsson (1963):** MFP is deposited in the lattice; fluoride is released within the crystal and **replaces hydroxyl** to form fluorapatite.
* **Ingram (1972):** the anticariogenic activity belongs to **MFP itself**. Its fluorine is **covalently bonded to phosphorus**. It is incorporated directly, or hydrolyzed to phosphate and fluoride, then forms fluorapatite.
* PO3F + H2O → H2PO4 + F; PO3F + OH → PO4 + F + H (as printed).
* **Advantages:** neutral pH; stable to oxidation and hydrolysis; long shelf life; more available fluoride; no staining.

**Why pastes work:** frequent low-dose fluoride, two or three times a day; for all ages, in fluoridated and non-fluoridated areas *(TOP p266)*."""
            },
            {
                "title": "3. How Much Paste, How Often",
                "content": """| TPD4 age *(p366)* | TOP age *(Table 6.20, p267)* | Fluoride paste | Without fluoride |
| :--- | :--- | :--- | :--- |
| Below 4 | Below 4 | **Not recommended** | - |
| 4 to 6 | 4 to 6 | **Once** daily | Twice |
| **6 to 10** | **6 to 12** | **Twice** daily | Once |
| **Above 10** | **Above 12** | **Three times** daily | - |

### AAPD Guideline *(Fluoride Therapy p3-4)*
| Age | Amount | Fluoride |
| :--- | :--- | :--- |
| Under 3 | **Smear or rice size** | 0.1 mg |
| 3 to 6 | **Pea size** | 0.25 mg |

Twice daily, **supervised**, starting with the **first tooth**; keep rinsing to a minimum.

**Answer: start at the first tooth with a smear**, then a pea size from 3 years. The textbooks withhold fluoride paste below 4 years; the newer AAPD Guideline starts it at the first tooth, in a tiny amount.

### Precautions
* Supervise preschool children; pea size up to **6 years** *(TOP p266)*.
* A ribbon along an adult brush is about **1 g**: do not swallow *(TOP p267)*.
* One brushing **just before bed**, before saliva falls *(TOP p267)*.
* Keep fluoride products out of reach; parents dispense paste under 3 *(AAPD, Fluoride Therapy p4)*."""
            },
            {
                "title": "4. Fluoride Mouth Rinses",
                "content": """*(TOP Reference, p267-268; Table 6.21 read from page image)*
* Simple and frequent exposure at school or home; NaF, APF and SnF2 rinses cut caries by **20 to 50 percent**.
* **Non-prescribed:** 0.05 percent NaF, about 225 ppm; swish vigorously **1 minute, once a day**, spit.
* **Prescribed:** 0.2 percent NaF, about 900 ppm; supervised, **once a week**, 1 minute.

| Program | Agent | Frequency | Fluoride | Volume | Fluoride dose |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Home | 0.05 percent NaF | Daily | 0.023 percent | 10 ml | **2.3 mg** |
| Home | 0.044 percent APF | Daily | 0.02 percent | 10 ml | **2.0 mg** |
| Home | 0.01 percent SnF2 (as printed; 0.1 fits the fluoride figure, *extra*) | Daily | 0.024 percent | 10 ml | **2.4 mg** |
| School | 0.2 percent NaF | Weekly | 0.09 percent | 10 ml | **9.0 mg** |

* **Not for children under 5** and some handicapped children, who may swallow it *(TOP p268)*. AAPD: **0.5 percent F** gels and pastes and **0.02-0.09 percent F** rinses for **high-risk patients over 6 years**, such as adolescents, special needs or fixed appliances *(Fluoride Therapy p4)*."""
            },
            {
                "title": "5. Fluoride-Impregnated Floss",
                "content": """*(TOP Reference, p267)*
* Adds fluoride to plaque control on **interproximal** enamel.
* **Gillings (1973)** patented flosses with NaF and SnF2. **No definitive conclusion**: unknown sample size and lack of clinical data."""
            },
            {
                "title": "6. Slow-Release Devices",
                "content": """**Aim:** a regular, slow intraoral release for a long period; constant low fluoride better remineralizes incipient lesions *(TOP p268)*.

| Feature | Copolymer membrane *(TPD4 p372)* | Fluoride glass *(TPD4 p372-373)* | HA-Eudragit RS100 *(TPD4 p373)* |
| :--- | :--- | :--- | :--- |
| **Origin** | **Cowsar, 1976, USA** | **Leeds, UK** | Newest |
| **Make-up** | Membrane-controlled reservoir: core of **HEMA/MMA 50:50** with NaF; membrane of **30:70 HEMA/MMA** controls release | Glass with **13.3 to 21.9 percent** fluoride; dissolves slowly in saliva | Hydroxyapatite, NaF, **Eudragit RS100**; **18 mg NaF** |
| **Size** | **8 x 3 x 2 mm** | Dome **4 mm** wide, 2 mm thick; then **kidney** 6 x 2.5 x 2.3 mm; then a **disk in a plastic bracket** | - |
| **Site** | Buccal of first permanent molar: retainer spot welded to a band, or bonded | Buccal of first permanent molar, bonded | Labial of upper incisors, buccal of molars, lingual of lower incisors |
| **Release** | **0.02 to 1.0 mg F/day, up to 180 days** | Continuous, **up to 2 years** | **0.15 mg F/day**; raises salivary and urinary F for at least **1 month** |

* **Copolymer:** once hydrated, NaF dissolves until the matrix is saturated; water uptake of core and membrane sets the rate.
* **Glass:** the dome was changed for poor **retention**; the disk eases handling and replacement.
* **Eudragit RS100:** copolymer of ethyl acrylate, methyl methacrylate and a low content of methacrylic acid ester with **quaternary ammonium** groups, which make it permeable.
* Fluoride is also released by cements, acrylics and resins *(TOP p268)*."""
            },
            {
                "title": "7. Reports on Slow Release",
                "content": """*(TOP Reference appendix 14b, 14c, p743-744; read from page images)*

| Study | Material | Effect |
| :--- | :--- | :--- |
| Fazzi et al. 1977 | Amalgam | Release falls with time |
| Henry and Friedman 1984 | Acrylic plates | Frequent application required |
| Cooley et al. 1988 | Composite resins | Variable, short term |
| Cooley et al. 1990 | Fissure sealants | 7 days |
| Habiovisc-Kofman and Koch 1991 | Glass ionomer sealants | Up to 1 year |

| Human study | System | Duration | Finding |
| :--- | :--- | :--- | :--- |
| Cowsar et al. 1976 (printed "Crowsar") | Copolymer | 30-180 days | Salivary F rises |
| Mirth 1980 | Tablets, capsules | 16 hours | Salivary F rises |
| Kuala et al. 1987 | Copolymer | 6 months | Salivary F rises |
| Shyama and Tandon 1991 | NaF tablet | 19 months | Rises even with low F |
| Toumba and Curzon 1992 | Glass ionomer | 6 months | Salivary F rises |
| Tandon and Paul 1993 | Dentifrice | 24 months | High and low F have equal cumulative effect |"""
            },
            {
                "title": "8. High-Yield Viva Pearls & Rapid Review",
                "content": """* **MFP** is the commonest active ingredient in toothpaste *(TPD4 p373)*.
* **Catch question:** which bond makes MFP different? Covalent fluorine-phosphorus *(TPD4 p366)*.
* **Catch question:** daily or weekly, 0.2 percent NaF? Weekly *(TOP p267)*.
* **Catch question:** which device lasts longest? Glass, 2 years *(TPD4 p373)*.
* **Catch question:** paste for a 2-year-old? Textbooks: none; AAPD: rice-sized smear."""
            },
            {
                "title": "9. Must-Draw Diagram: Paste Amounts and Slow-Release Devices",
                "content": """Draw a toothbrush with **smear** and **pea** amounts, then the three devices with dimensions, site and duration of release. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Daily versus Weekly Rinse (TOP p267)",
                "headers": ["Feature", "Home", "School"],
                "rows": [
                    ["Agent", "0.05 percent NaF", "0.2 percent NaF"],
                    ["Fluoride", "About 225 ppm", "About 900 ppm"],
                    ["Frequency", "Daily, 1 minute", "Weekly, 1 minute, supervised"],
                    ["Dose in 10 ml", "2.3 mg", "9.0 mg"]
                ]
            }
        ],
        "must_draw": "Smear and pea-sized paste, and three slow-release devices with size and duration.",
        "viva_questions": [
            "Strength of SnF2 in the 1955 dentifrice? (Answer: 0.4 percent [TPD4 p365].)",
            "Why did SnF2 pastes fail? (Answer: Incompatible abrasive, staining, metallic taste [TPD4 p365].)",
            "Concentration of MFP in paste? (Answer: 0.76 percent, giving 0.1 percent F [TPD4 p366].)",
            "Caries reduction with MFP? (Answer: 17 percent unsupervised, 34 percent supervised [TPD4 p366].)",
            "Two views on MFP action? (Answer: Ericsson 1963, fluoride effect; Ingram 1972, MFP itself [TPD4 p366].)",
            "Fluoride in accepted toothpastes? (Answer: 1,000 to 1,500 ppm [TOP p266].)",
            "Paste for a child under 3, by AAPD? (Answer: Smear or rice size, 0.1 mg F [AAPD Guideline, Fluoride Therapy p4].)",
            "Fluoride paste for a 5-year-old, by TPD4? (Answer: Once daily [TPD4 p366].)",
            "Fluoride in a 0.05 percent NaF rinse? (Answer: About 225 ppm [TOP p267].)",
            "Who should not use rinses? (Answer: Children under 5 and those who swallow [TOP p268].)",
            "Who developed the copolymer device? (Answer: Cowsar, 1976 [TPD4 p372].)",
            "Release life of the glass device? (Answer: Up to 2 years [TPD4 p373].)",
            "Fluoride load of the Eudragit device? (Answer: 18 mg NaF, 0.15 mg F a day [TPD4 p373].)"
        ]
    },
    # ------------------------------------------------------------------
    # TOPIC 9: TOXICITY AND FLUOROSIS
    # ------------------------------------------------------------------
    {
        "id": "prev_ch29_toxicity_fluorosis",
        "title": "Fluoride Toxicity, Dental Fluorosis, Fluorosis Indices and Skeletal Fluorosis",
        "badge": "Long Essay Model",
        "category": "Preventive Dentistry",
        "reading_time": "17 min read",
        "key_points": [
            "Safe 8-16, toxic 16-32, lethal 32-64 mg/kg body weight (TPD4 Reference p366); probably toxic dose 5 mg/kg (AAPD Guideline).",
            "Certainly lethal dose, 70 kg adult: 5-10 g NaF; safely tolerated dose is one-fourth of it (TOP Reference p270).",
            "First aid: vomiting and milk; above 5 mg/kg add 5 percent calcium gluconate and hospitalize (TPD4 p367).",
            "Above 15 mg/kg: hospital, cardiac monitoring, slow 10 percent calcium gluconate (TPD4 p367).",
            "Dean's index 1934: 0, 0.5, 1, 2, 3, 4 (TPD4 p369).",
            "Thylstrup and Fejerskov index: 0 to 9 (TPD4 p368).",
            "Skeletal fluorosis: mild above 4 ppm, severe above 8 ppm (TPD4 p369)."
        ],
        "clinical_pearl": "Color is not severity. Brown stain in fluorosis is picked up after eruption from the diet, so grade the enamel loss and not the brown (TPD4 p367).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** (a) Discuss acute toxicity with its clinical features and management (*TPD4 questionnaire, p374*); (b) Explain dental fluorosis (*TPD4 p374*).
* **Short Notes (5 Marks each):** (a) Fluorosis indices (*TPD4 p374*); (b) Emergency treatment of acute fluoride toxicity (*TOP self-assessment, p273*); (c) Skeletal fluorosis.
* **Brief Answers (2 Marks each):** (1) CLD and STD (*TOP p273*); (2) Probably toxic dose; (3) Two types of fluoride toxicity (*TOP p273*); (4) Snow cap phenomenon; (5) Echinocytes."""
            },
            {
                "title": "2. Definitions",
                "content": """| Term | Definition (verbatim) | Source |
| :--- | :--- | :--- |
| **Acute toxicity** | "Ingestion of large doses of fluoride at one time." | TPD4 p366 |
| **Probably toxic dose (PTD)** | "Defined as the threshold dose that could cause serious or life-threatening systemic signs and symptoms" | TPD4 p366 |
| **Chronic toxicity** | "It is defined as ingestion of variant doses of fluoride over a prolonged period of time." | TPD4 p367 |
| **Chronic toxicity** | "Chronic toxicity is due to a long term ingestion of a smaller amount of fluoride which usually effect the hard tissue and kidney." | TOP p268 |
| **Dental fluorosis** | "Dental fluorosis is a developmental disturbance of dental enamel, caused by successive exposures to high concentrations of fluoride during tooth development, leading to enamel with lower mineral content and increased porosity." | TPD4 p367 |"""
            },
            {
                "title": "3. Acute Toxicity: Doses",
                "content": """**Mass poisoning, Oregon State Hospital** (Lidbech et al. 1943): NaF, then a common pesticide, was mistaken for powdered milk; **17 pounds** went into 10 gallons of scrambled eggs. **263 cases, 47 deaths** *(TPD4 p366)*.

| Dose per kg body weight | TPD4 *(p366)* | Other sources |
| :--- | :--- | :--- |
| **Safely tolerated** | **8-16 mg** | TOP: 8-16 mg F/kg, or **1.25-2.5 g NaF** in a 70 kg adult *(p270)* |
| **Toxic** | **16-32 mg** | AAPD: **probably toxic dose 5 mg/kg** *(Fluoride Therapy p4)* |
| **Lethal** | **32-64 mg** | TOP: **certainly lethal dose** 32-64 mg F/kg, or **5-10 g NaF** *(p270)*; text gives 35-70 mg F/kg, 1.0-2.0 g NaF for a 15 kg child *(p268)*. AAPD: **15 mg/kg** likely fatal for a small child |

**Answer: act on 5 mg/kg**, the probably toxic dose. The TPD4 "safe" range is above the AAPD probably toxic dose. TPD4 itself starts hospital care at **5 mg/kg** *(p367)*.

### CLD and STD by age (Table 6.23b) *(TOP p270; read from page image)*
| Age (years) | Weight (lb) | CLD (mg) | STD (mg) |
| :--- | :--- | :--- | :--- |
| 2 | 22 | 320 | 80 |
| 4 | 29 | 422 | 106 |
| 6 | 37 | 538 | 135 |
| 8 | 45 | 655 | 164 |
| 10 | 53 | 771 | 193 |
| 12 | 64 | 931 | 233 |
| 14 | 83 | 1,206 | 301 |
| 16 | 92 | 1,338 | 334 |
| 18 | 95 | 1,382 | 346 |

Weights are the 3rd percentile for age. **STD = one-fourth of CLD.**

**Factors:** bioavailability, route, age, rate of absorption, acid-base status *(TPD4 p366)*.

US poison centers receive over **20,000** fluoride reports a year, over **80 percent** in children under 6 *(AAPD, Fluoride Therapy p4)*."""
            },
            {
                "title": "4. Acute Toxicity: Signs and Symptoms",
                "content": """* **Gut:** nausea, vomiting, abdominal pain, diarrhea, excess salivation and mucosal discharge *(TPD4 p366)*; thirst and muscle tremors *(TOP p268)*.
* **Muscle:** generalized weakness, **carpopedal spasm** *(TPD4 p366)*.
* **Circulation:** weak thready pulse, fall in blood pressure, **cardiac arrhythmia** *(TPD4 p366)*.
* **Respiratory center** depressed *(TPD4 p366)*.
* **Blood:** **calcium falls, potassium rises** *(TPD4 p366)*.
* **Coma and death** *(TPD4 p366)*.
* **Central nervous system** at higher doses: seizures, tetany *(AAPD, Fluoride Therapy p4)*.

| Low doses *(TOP p270; Stanley and Herschel 1984)* | High doses |
| :--- | :--- |
| Nausea, vomiting, hypersalivation, abdominal pain, diarrhea | Convulsions, cardiac arrhythmias, comatose |"""
            },
            {
                "title": "5. Acute Toxicity: Management",
                "content": """**Immediate aims:** reduce absorption, induce vomiting, replace fluid, monitor plasma **calcium and potassium** *(TPD4 p367)*.

| Fluoride ingested | Management *(TPD4 p367)* |
| :--- | :--- |
| **Less than 5 mg/kg** | Give milk; induce vomiting |
| **More than 5 mg/kg** | Give milk; induce vomiting; **5 percent calcium gluconate**; hospitalize |
| **More than 15 mg/kg** | Induce vomiting; hospitalize; **cardiac monitoring** (peaked T wave, prolonged Q-T); **slow 10 percent calcium gluconate**; maintain urine output; support for shock |

### TOP Reference *(p268)*
1. Vomiting with **syrup of ipecac** or by stimulating the tongue or throat.
2. Fluoride-binding liquids: warm water, calcium hydroxide, antacid with aluminum or magnesium hydroxide, or milk.
3. Hospitalize; wash the stomach thoroughly with **lime water**.
4. At the first **muscle tremor**, **intravenous calcium gluconate** with saline to prevent shock.

### Reducing non-dietary intake *(TPD4 p366-367)*
Parental supervision; a small amount of paste; low-fluoride products; teach children not to swallow; follow professional advice; no unsupervised use; keep out of reach."""
            },
            {
                "title": "6. Chronic Toxicity: Doses and Effects",
                "content": """**Types:** dental and skeletal fluorosis *(TPD4 p367)*.

### Table 6.22 *(TOP p268; read from page image)*
| Effect | Dosage | Duration |
| :--- | :--- | :--- |
| Dental fluorosis | 2 times optimal | Until 5 years (excluding third molars) |
| Skeletal fluorosis | 10-25 mg/day | 10-20 years |
| Kidney | 5-10 mg/day | 6-12 months |

* Recommended levels cause no harmful effects *(TOP p268)*.
* Dental fluorosis at **2.0 mg/L** or more, especially in the **first eight years** of life *(TOP p268)*.

### Systemic effects of chronic exposure *(TPD4 p369)*
| System | Effect |
| :--- | :--- |
| **Gut** | Non-ulcer dyspepsia, drying of goblet cells, gastric mucosal fissures, delayed emptying, nausea, bloating, loss of appetite |
| **Skeletal muscle** | Actin and myosin destroyed; weakness; cannot stand erect |
| **Red cells** | Membrane loses calcium and folds like an amoeba: **echinocytes** |
| **Reproductive** | Male infertility, abnormal sperm, low testosterone, testicular oxidative stress; repeated abortions and still births from calcified fetal vessels |
| **Nervous** | Nervousness, depression, tingling of fingers and toes, thirst, frequent urination; Li et al.: low IQ in children exposed to high fluoride |
| **Other** | Arthritis, cataract, thyroid problems, fractures, urinary and gallstones |

### Effect on enamel formation by plasma peak *(TOP appendix 14a, p743; read from page image)*
| Stage | Fluoride (micromol/L) | Effect |
| :--- | :--- | :--- |
| **Cell proliferation** | 1 and above; 3 and above | Cell inhibition, cell death; delayed differentiation, epithelial-mesenchymal interaction affected (row alignment is loose in print) |
| | 0.2 | Vacuolation and matrix accumulation; slight rise in polar amino acids; slightly less protein breakdown |
| | 26.5 | Slight elevation of existing mineral |
| | 53 | New matrix fails to mineralize |
| **Transition** | Up to 159 | Fluoride accumulates with dose; proline-rich matrix (amelogenin) persists |
| **Maturation** | 10.6 | Dramatic slowing of ameloblast modulation; more protein; incomplete maturation, crystal growth inhibited; more magnesium |"""
            },
            {
                "title": "7. Dental Fluorosis",
                "content": """*(TPD4 Reference, p367)*
* **Hypoplasia or hypomaturation** of enamel or dentin.
* **Both dentitions**, but **permanent teeth more**: much primary mineralization occurs before birth, and the placenta is a barrier.
* **Pathogenesis:** direct inhibition of ameloblast **enzymes**, defective matrix, then **hypomineralization**.
* **Causes:** excess fluoride in water; nonprescribed supplements; swallowed topical fluoride.

### Clinical stages, mild to severe
1. Thin **white striae** along the **perikymata**, best seen when dried. Cusp tips, incisal edges or marginal ridges opaque white: **snow cap** phenomenon.
2. Lines broader; some merge into **cloudy, paper-white** areas.
3. Whole surface with irregular opaque or cloudy areas; cervical enamel evenly opaque; mesioincisal part of upper incisors may be **brown** (posteruptive).
4. Whole surface **chalky white**; vigorous probing may **flake** enamel.
5. Focal loss of outer enamel: **pits**, which merge into **horizontal bands**.
6. Almost total loss of surface enamel; only a **cervical rim** of opaque enamel may remain; dark brown.

**Discoloration depends on diet after eruption and must not be used as a sign of severity.**

### AAPD Guideline *(Fluoride Therapy p2)*
* Permanent incisors are most at risk at **15-30 months** of age.
* Iowa study, mild fluorosis: **13 percent** at average intakes of 0.04 mg/kg; **23 percent** at 0.04-0.06; **38 percent** at 0.06 mg/kg or more.
* NHANES 1999-2004: 23 percent of ages 6-49 had very mild or mild fluorosis. At ages 16-17: 29.4 percent (2001-2002), over 60 percent (2011-2012).
* Very mild and mild grades go with **less caries** and are generally not an esthetic problem."""
            },
            {
                "title": "8. Fluorosis Indices",
                "content": """Named: Dean, Thylstrup and Fejerskov, Horowitz, Moller, FDI *(TPD4 p367)*.

### Dean's index
**1934**; all tooth surfaces, good natural light, child facing a window *(TPD4 p369)*. TOP gives the **1945** version *(p744; read from page image)*.

| Score | Grade | TPD4 criteria *(p369)* | TOP description *(p744)* |
| :--- | :--- | :--- | :--- |
| **0** | Normal | Usual translucency; smooth, shiny, pale creamy to grey white | None |
| **0.5** | Questionable | A few white flecks to occasional white spots | A few white flecks or white spots |
| **1** | Very mild | Small, opaque, paper white areas, **not more than 25 percent** | Not more than 25 percent |
| **2** | Mild | More extensive, **more than 25 but less than 50 percent** | Not more than 50 percent |
| **3** | Moderate | All surfaces affected, with **attrition** | Distinct **brown stains**, all surfaces affected |
| **4** | Severe | Marked hypoplasia changes the general form; discrete or confluent **pitting** with brown stains | Worn and hypoplastic, with brown staining |

### Thylstrup and Fejerskov index *(TPD4 p368)*
| Score | Criteria |
| :--- | :--- |
| **0** | Normal enamel |
| **1** | Narrow lines along the perikymata (printed "narrow wide lines") |
| **2** | More pronounced lines |
| **3** | Merging and irregular cloudy areas |
| **4** | Entire surface chalky white |
| **5** | Opacity with pits |
| **6** | Regularly arranged pits and horizontal bands |
| **7** | Loss of outer enamel, less than half the surface |
| **8** | Loss of enamel over more than half |
| **9** | Loss of structure changes the anatomy |

### FDI index (dental developmental index, modified 1989) *(TPD4 p368)*
| Score | Criteria |
| :--- | :--- |
| **1** | Normal |
| **2** | Demarcated opacities: white/cream; yellow/brown |
| **3** | Diffuse opacities: lines; patchy; confluent; confluent/patchy with staining and loss of enamel |
| **4** | Hypoplasia: pits; missing enamel |
| **5** | Any other defects |"""
            },
            {
                "title": "9. Skeletal Fluorosis (Osteofluorosis)",
                "content": """*(TPD4 Reference, p369)*
* **Etiology:** water over **4 ppm** mild; over **8 ppm** severe.
* **Bone:** density rises, contours change, irregular periosteal growth. Spine and pelvis: roughened, blurred trabeculae. **Marble white** shadows, **wooly** outline; cortex thick, medullary cavity small.
* **Joints:** ligaments and tendons calcify; vague pain, stiffness, limited movement, finally **crippling fluorosis**.

### Classification of Teotia et al.
| Grade | Clinical | Radiological |
| :--- | :--- | :--- |
| **Mild** | Generalized bone and joint pains | Osteosclerosis only |
| **Moderate** | Mild signs plus stiffness, rigidity, restricted spine and joints | Mild plus periosteal bone; calcified interosseous membrane, ligaments, attachments, capsules, tendons |
| **Severe** | Moderate plus flexion deformities of spine, hips, knees; genu valgum, genu varum; bowed, rotated legs; neurological complications; bedridden | Moderate plus metabolic bone disease (rickets, osteomalacia, osteoporosis), exostosis, osteophytosis |"""
            },
            {
                "title": "10. High-Yield Viva Pearls & Rapid Review",
                "content": """* **8-16-32-64**: each limit doubles *(TPD4 p366)*. Management limits: **5 and 15 mg/kg** *(TPD4 p367)*.
* **Catch question:** plasma calcium in acute poisoning? Falls; potassium rises *(TPD4 p366)*.
* **Catch question:** why does milk help? Calcium binds fluoride *(TOP p255, p268)*.
* **Catch question:** which Dean's score is not a whole number? 0.5, questionable *(TPD4 p369)*.
* **Catch question:** why are primary teeth less affected? Prenatal mineralization and the placental barrier *(TPD4 p367)*."""
            },
            {
                "title": "11. Must-Draw Diagram: Fluorosis Grades and Emergency Ladder",
                "content": """Draw **six incisors** graded by Dean's index from 0 to 4, and below them a **three-step ladder** of management at under 5, over 5 and over 15 mg/kg. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Acute versus Chronic Fluoride Toxicity",
                "headers": ["Feature", "Acute", "Chronic"],
                "rows": [
                    ["Intake", "Large dose at one time", "Variant doses over a long period"],
                    ["Result", "Nausea to coma and death", "Dental and skeletal fluorosis"],
                    ["Blood", "Calcium low, potassium high", "Not stated"],
                    ["Care", "Milk, vomiting, calcium gluconate", "Defluoridate the water (TPD4 p369)"]
                ]
            },
            {
                "title": "Dean's Index versus Thylstrup-Fejerskov Index",
                "headers": ["Feature", "Dean", "Thylstrup-Fejerskov"],
                "rows": [
                    ["Scores", "0, 0.5, 1, 2, 3, 4", "0 to 9"],
                    ["Basis", "Percentage of surface; pitting; stain", "Lines, clouds, pits, bands, loss of enamel"],
                    ["Severe end", "One grade", "Four grades of enamel loss (6 to 9)"]
                ]
            }
        ],
        "must_draw": "Six teeth graded by Dean's index and the three-step emergency ladder.",
        "viva_questions": [
            "Define probably toxic dose. (Answer: The threshold dose that could cause serious or life-threatening systemic signs and symptoms [TPD4 p366].)",
            "Lethal dose of fluoride? (Answer: 32 to 64 mg/kg [TPD4 p366].)",
            "What is STD? (Answer: Safely tolerated dose, one-fourth of the certainly lethal dose [TOP p270].)",
            "First aid under 5 mg/kg? (Answer: Milk and vomiting [TPD4 p367].)",
            "Drug above 15 mg/kg? (Answer: Slow 10 percent calcium gluconate with cardiac monitoring [TPD4 p367].)",
            "ECG signs? (Answer: Peaked T wave, prolonged Q-T interval [TPD4 p367].)",
            "Electrolyte change? (Answer: Calcium falls, potassium rises [TPD4 p366].)",
            "What is the snow cap phenomenon? (Answer: Opaque white cusp tips, incisal edges or marginal ridges in early fluorosis [TPD4 p367].)",
            "Dean's score for mild fluorosis? (Answer: 2, more than 25 but less than 50 percent [TPD4 p369].)",
            "Range of the TF index? (Answer: 0 to 9 [TPD4 p368].)",
            "Water fluoride causing severe skeletal fluorosis? (Answer: Above 8 ppm [TPD4 p369].)",
            "Who classified skeletal fluorosis clinically and radiologically? (Answer: Teotia et al. [TPD4 p369].)",
            "What are echinocytes? (Answer: Red cells folded by loss of membrane calcium [TPD4 p369].)",
            "Probably toxic dose by AAPD? (Answer: 5 mg/kg [AAPD Guideline, Fluoride Therapy p4].)"
        ]
    },
    # ------------------------------------------------------------------
    # TOPIC 10: DEFLUORIDATION
    # ------------------------------------------------------------------
    {
        "id": "prev_ch29_defluoridation_nalgonda",
        "title": "Defluoridation of Water and the Nalgonda Technique",
        "badge": "Long Essay Model",
        "category": "Preventive Dentistry",
        "reading_time": "13 min read",
        "key_points": [
            "Defluoridation: removing excess, naturally occurring fluorides from drinking water (TPD4 Reference p369).",
            "Indian work began at NEERI, Nagpur, in 1961 (TPD4 p369).",
            "Four groups: adsorption, ion exchange, precipitation, others (reverse osmosis, electrochemical) (TPD4 p369-370).",
            "Nalgonda: Nawalakhe 1974; lime or sodium aluminate, bleaching powder, alum, in that order (TPD4 p371).",
            "Domestic: 20-25 L container, stir 10 minutes, settle 1 hour (TPD4 p371).",
            "Defluoron-2, 1968: sulphonated coal on the aluminum cycle, life 2 to 4 years (TPD4 p370).",
            "Prashanthi (Prasanti) technique uses activated alumina; Satya Sai University (TPD4 p372; TOP Reference p271)."
        ],
        "clinical_pearl": "Order matters in the Nalgonda technique: lime and bleaching powder go in first and are mixed, and alum goes in last (TPD4 p371).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Discuss defluoridation with special reference to the Nalgonda technique (*TPD4 questionnaire, p374*).
* **Short Notes (5 Marks each):** (a) Nalgonda technique (*TOP self-assessment, p273*); (b) Anion and cation exchange resins (*TOP p273*); (c) Bone char; (d) Prasanti technology.
* **Brief Answers (2 Marks each):** (1) Define defluoridation (*TOP p273*); (2) Name the defluoridation methods (*TOP p273*); (3) Defluoron-2; (4) Role of bleaching powder; (5) Two bucket technique."""
            },
            {
                "title": "2. Definition and Background",
                "content": """| Definition (verbatim) | Source |
| :--- | :--- |
| "It is the process of removing excess, naturally occurring fluorides from drinking water in order to reduce the prevalence and severity of dental fluorosis." | TPD4 p369 |
| "Defluoridation is a scientific means to improve the quality of water with high fluoride concentration by adjusting the optimum level in drinking water." | TOP p270 |

* **WHO 1963** optimum: **0.7 to 1.2 ppm** *(TPD4 p369)*. Target: **less than 1 mg/L** *(TOP p270)*.
* **NEERI, Nagpur**, began in **1961** *(TPD4 p369)*.

| TPD4 classification *(p369-370)* | TOP classification *(p270)* |
| :--- | :--- |
| 1. Adsorption | 1. Adsorption and ion exchange |
| 2. Ion exchange | - |
| 3. Precipitation | 2. Precipitation |
| 4. Others: electrochemical, reverse osmosis | 3. Membrane separation |"""
            },
            {
                "title": "3. Adsorption",
                "content": """Fluoride is held on the surface of an active agent *(TPD4 p370)*.

| Agent | Points |
| :--- | :--- |
| **Activated alumina** | Domestic units launched by **UNICEF** in rural India. Community plant at **Bartlett, Texas, 1952** (described by Horowitz and Helfetz, 1972). **Limits:** works only in a specific pH range, so pH is adjusted before and after; frequent reactivation is costly |
| **Bone char** | Ion exchange and adsorption with the **carbonate** of its apatite (Fangsrekam). Depends on temperature, pH and contact time: **21.1, 22.4, 25.7 micromol/g** at 25, 35, 45 C; saturation in **9 hours**; optimum pH **7.00-7.50**. **Limits:** harbors bacteria; no sign when exhausted |
| **Brick pieces column** | Clay contains **aluminum oxide**, activated by the kiln; works like alumina |
| **Mud pot** | Heat treated like brick; cheap and accepted in villages |
| **Natural adsorbents** | Drumstick seeds, vetiver roots, tamarind seeds |

**TOP list** *(p270):* activated alumina, fluidized activated alumina, activated bauxite, zeolite, tricalcium phosphate, superphosphate, activated bone char, magnesite, activated carbon, palan carbon, charcoal, clay and soil, bricks. The process depends on pH, temperature, flow rate and grain size; surface **hydroxyl** is exchanged for fluoride."""
            },
            {
                "title": "4. Ion Exchange",
                "content": """*(TPD4 Reference, p370)*

| Resin | Points |
| :--- | :--- |
| **Anion:** polystyrene; basic quaternary ammonium type | Removes fluoride (Bhakuni), but capacity falls with use, costly, alters taste |
| **Defluoron-1** (cation) | Bhakuni: sulphonated **saw dust** with **2 percent alum**; poor hydraulic properties, heavy attritional loss |
| **Carbion** (cation) | Durable; sodium and hydrogen cycles |
| **Magnesia** | Thergaonkar 1971: works, but pH goes **beyond 10**; needs acidification or recarbonation |
| **Defluoron-2** | **1968**; sulphonated **coal** on the **aluminum cycle**; excellent results, life **2 to 4 years**, very cost effective; but regeneration needs skilled staff |"""
            },
            {
                "title": "5. Precipitation, Reverse Osmosis and Electrolysis",
                "content": """* **Precipitation:** coagulants precipitate a sparingly soluble salt, **insoluble fluorapatite**. Alum, lime, poly aluminum chloride, poly aluminum hydroxy sulphate, brushite *(TPD4 p370)*. TOP adds lime softening and calcium chloride; high pH; aluminum ions flocculate *(p270)*.
* **Reverse osmosis:** pressure forces water through a semipermeable membrane, leaving salts behind. Removal rises from **45 to 90 percent** as pH goes from **5.5 to 7** *(TPD4 p370-371)*. Called the best purification, but **30 percent of raw water is lost** and it is expensive *(TOP p270)*.
* **Electrolysis:** fluoride is adsorbed on fresh **aluminum hydroxide** from anodic dissolution of aluminum; current carries ions through membranes (Hall and Crow 1993). **Advantages:** no added chemicals, little sludge, any capacity, small floor space, operator friendly, less electricity *(TPD4 p371)*."""
            },
            {
                "title": "6. Nalgonda Technique",
                "content": """**Origin:** **WG Nawalakhe, 1974**, because Defluoron-2 needed skilled upkeep; even illiterate persons can use it *(TPD4 p371)*. TOP: developed in **1975**; first community plant at **Kathri, Nalgonda district, Andhra Pradesh**, hence the name *(p271)*.

### Principle *(TPD4 p371)*
Three chemicals in sequence: **sodium aluminate or lime, bleaching powder, filter alum**. Then **flocculation, sedimentation, filtration**.

| Chemical | Function |
| :--- | :--- |
| **Lime or sodium aluminate** | Hastens **settling** of the precipitate |
| **Bleaching powder** | **Disinfects** |
| **Alum** | Coagulant that removes fluoride |

### Domestic procedure *(TPD4 p371)*
1. Container of **20 to 25 L**; a tap **3 to 5 cm** above the bottom is useful, not essential.
2. Add **lime water and bleaching powder**; mix well.
3. Pour in **alum solution**; stir for **10 minutes**.
4. **Settle for 1 hour.**
5. Draw off clear water by the tap or decant slowly.

**TOP** *(p271):* lime depends on **alkalinity**; none if it is adequate. Stir **gently 10 minutes**; flocs form and settle in an hour. At home: mix in a closed vessel and **leave overnight**.

| Advantages | Disadvantages *(TPD4 p371)* |
| :--- | :--- |
| No regeneration of media; no caustic acids or alkalis; chemicals readily available; adaptable to homes; simple design, construction and upkeep; little water wasted; minimal equipment *(TPD4 p371)* | Desalination may be necessary; hardness of **200-600 mg/L** needs precipitation softening; more **sludge** than electrochemical method; large amount of alum |
| Domestic and community use; manual; same chemicals as urban supply; cost effective; flexible design; meets the **Bureau of Indian Standards**, below 1 mg/L *(TOP p271)* | - |

### Modifications *(TPD4 p371)*
* **Poly aluminum chloride (PAC):** better than alum at higher fluoride levels.
* **Poly aluminum hydroxy sulphate (PAHS):** less flocculation and settling time.
* **Two bucket technique, Tanzania:** buckets with taps, and a sieve with **cotton cloth**. Add alum and lime **together**; stir **fast counting to 60** (1 minute), **slowly counting to 300** (5 minutes); settle about **1 hour**; tap through the cloth into the treated water bucket."""
            },
            {
                "title": "7. Other Indian and Combined Methods",
                "content": """*(TOP Reference, p271-272)*
* **Nalgonda with calcined magnesite:** Tanzania pilot plant, 1985-1990. Water passes through calcined magnesite granules, but pH rises **over 10** and the granules need regeneration: impractical in villages.
* **Prasanti technology** (TPD4 "Prashanthi technique"): **activated alumina**, from research at the **Bio-science Department, Satya Sai University for Higher Learning, Prasanti Nilayam**, Anantapur district, Andhra Pradesh *(TPD4 p372; TOP p271)*. **25 community plants**, each for **200-400 people**, since 1998, and about **500 domestic filters**. Popular and cost effective.
* **Fish bone charcoal:** University of Roorkee; cheaper.
* **Drumstick (*Moringa oleifera*):** seeds coagulate and clarify; effect possibly from calcium and magnesium.
* **Askali:** mycelial biomass extract of *Aspergillus niger*, Osmania University; binds fluoride, mechanism unclear.
* **Clay minerals:** montmorillonite KSF, kaolin and a silty clay sediment series.
* **Tricalcium phosphate:** complex reaction that needs energy.

(Species and clay names are misspelt in print: "Cleifera", "riger", "montmoslloniteKSF".)"""
            },
            {
                "title": "8. High-Yield Viva Pearls & Rapid Review",
                "content": """* **1961** NEERI, **1968** Defluoron-2, **1974** Nalgonda *(TPD4 p369-371)*.
* **Catch question:** is Nalgonda a person or place? A district in Andhra Pradesh (as printed) *(TOP p271)*.
* **Catch question:** which chemical disinfects? Bleaching powder *(TPD4 p371)*.
* **Catch question:** which methods push pH over 10? Magnesia and calcined magnesite *(TPD4 p370; TOP p271)*.
* **Catch question:** Nalgonda belongs to which class? Precipitation (flocculation) *(extra: class inferred; alum and lime are listed there, TPD4 p370)*."""
            },
            {
                "title": "9. Must-Draw Diagram: Nalgonda Technique",
                "content": """Draw a **20-25 L bucket** with a tap 3-5 cm above the base, sediment below and clear water above, with arrows for the three chemicals in order, and times of **10 minutes** and **1 hour**. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Fluoridation versus Defluoridation",
                "headers": ["Feature", "Fluoridation", "Defluoridation"],
                "rows": [
                    ["Need", "Too little fluoride: caries", "Too much fluoride: fluorosis"],
                    ["Process", "Upward adjustment to 1 ppm (TPD4 p357)", "Removal of excess, below 1 mg/L (TOP p270)"],
                    ["Pioneer place", "Grand Rapids, 1945", "NEERI, Nagpur, 1961"],
                    ["In India", "Refused (TPD4 p357)", "Practised"]
                ]
            }
        ],
        "must_draw": "Domestic Nalgonda bucket with the three chemicals in sequence and the times.",
        "viva_questions": [
            "Define defluoridation. (Answer: Removing excess, naturally occurring fluorides from drinking water to reduce dental fluorosis [TPD4 p369].)",
            "Where and when did it start in India? (Answer: NEERI, Nagpur, 1961 [TPD4 p369].)",
            "Four classes of technique? (Answer: Adsorption, ion exchange, precipitation, others [TPD4 p369-370].)",
            "Who gave the Nalgonda technique? (Answer: WG Nawalakhe, 1974 [TPD4 p371].)",
            "Three chemicals in order? (Answer: Lime or sodium aluminate, bleaching powder, alum [TPD4 p371].)",
            "Function of lime? (Answer: Hastens settling of the precipitate [TPD4 p371].)",
            "Stirring and settling times? (Answer: 10 minutes and 1 hour [TPD4 p371].)",
            "What is Defluoron-2? (Answer: Sulphonated coal working on the aluminum cycle, 1968 [TPD4 p370].)",
            "What is Defluoron-1? (Answer: Sulphonated saw dust with 2 percent alum [TPD4 p370].)",
            "Optimum pH for bone char? (Answer: 7.00 to 7.50 [TPD4 p370].)",
            "Water lost in reverse osmosis? (Answer: 30 percent [TOP p270].)",
            "Material in Prasanti technology? (Answer: Activated alumina [TPD4 p372; TOP p271].)",
            "Stirring counts in the two bucket technique? (Answer: Fast to 60, slow to 300 [TPD4 p371].)"
        ]
    },
    # ------------------------------------------------------------------
    # TOPIC 11: METHODS ON THE HORIZON, VACCINE
    # ------------------------------------------------------------------
    {
        "id": "prev_ch29_methods_horizon_vaccine",
        "title": "Methods on the Horizon in Caries Prevention, with the Caries Vaccine (TOP 6.6)",
        "badge": "Short Note Model",
        "category": "Preventive Dentistry",
        "reading_time": "12 min read",
        "key_points": [
            "Three-pronged strategy: combat microorganisms, increase tooth resistance, modify diet (TOP Reference p274).",
            "Antiplaque: glucosyltransferase inhibitors; mango leaf, neem and tea extracts; controlled release devices (TOP p274).",
            "Lasers: CO2 laser makes enamel less prone to caries; depth control is a concern (TOP p274).",
            "Replacement therapy: use a thorn to draw a thorn (TOP p274).",
            "Vaccine: a suspension of attenuated or killed micro-organisms (Stedman's dictionary, 1990) (TOP p276).",
            "Five headings: oral, systemic, active gingivo-salivary, active immunization, passive immunization (TOP p276).",
            "Main antibody in saliva: secretory IgA; IgG reaches the mouth through crevicular fluid (TOP p276)."
        ],
        "clinical_pearl": "A sugar-free gum after meals counters the pH drop. In the Manipal trial, urea gum gave the highest plaque pH, followed by fluoride and then sugar (TOP p275).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Discuss newer methods of caries prevention.
* **Short Notes (5 Marks each):** (a) Caries vaccine: routes of administration; (b) Passive immunization; (c) Replacement therapy; (d) Chewing gums in caries prevention.
* **Brief Answers (2 Marks each):** (1) Define vaccine; (2) Self assembling polypeptides; (3) Microdentistry; (4) Teledentistry; (5) Transgenic plants.

*The molecular targets and trials of the caries vaccine are in the Chapter 38 topic; this topic covers TOP section 6.6.*"""
            },
            {
                "title": "2. Antiplaque Agents",
                "content": """*(TOP Reference, p274)*
* **Sucrose analogues** inhibit **glucosyltransferase (GTF)** and glucan synthesis.
* Plant and fungal products alter adhesion of cell surface glucans. **Rajesh et al. 1997:** mango leaf, neem leaf and tea extracts reduced plaque and *S. mutans* counts.
* Antibacterials are cleared quickly, so **controlled release devices (CRD)** or polymers raise **substantivity**."""
            },
            {
                "title": "3. Increasing Tooth Resistance",
                "content": """*(TOP Reference, p274)*
* **Surface active polymeric agents** (Bowen et al. 1995), two stages: a **monomer** that bonds chemically, then a **polymeric top coat** for durability and esthetics.
* **Two-step fluoride uptake:** acidified calcium phosphate solution, then a fluoride solution; professional, as a rinse, or as chewing gum with **amorphous calcium phosphate (ACP)** plus fluoride paste.
* **CO2 lasers** alter enamel so it is less prone to caries; targets are pits, fissures and roots. Concerns: depth control and irradiation conditions."""
            },
            {
                "title": "4. Replacement Therapy and Genetic Engineering",
                "content": """*(TOP Reference, p274-275)*
* **"Use a thorn to draw a thorn":** replace cariogenic bacteria by benign ones.
* The gene for **lactic acid** in *S. mutans* can be mutated.
* Genes for **mutanase**, which degrades sticky extracellular polymers, are moved into bacteria such as ***Streptococcus gordonii***.
* The **arginine deiminase** gene of *S. sanguis*, which makes base, has been transferred to *S. mutans* to counter acid."""
            },
            {
                "title": "5. Other New Approaches",
                "content": """*(TOP Reference, p275)*

| Method | Points |
| :--- | :--- |
| **Self assembling polypeptides (SAP)** | Strafford et al. 1999; large crystals form within SAP in mineralizing solution, by nucleation; used in pacifiers against baby bottle caries, rinses and dentifrices |
| **Chewing gums** | After meals, to counter the pH drop; xylitol, lactitol, urea. **Gopinath and Tandon 1996:** highest pH with **urea**, then fluoride, then sugar; advised in high-risk children |
| **Tooth friendly sweets** | **Lactitol** biscuits (Tandon et al. 1997): less plaque and carbohydrate; more calcium, phosphate and protein |
| **Microdentistry** | Treatment before the condition arises; a microscope shows the invisible; also motivates the patient |
| **Teledentistry** | Dental care where patient and provider are **not in the same location**; preventive home care advice |
| **Indigenous products** | Mango leaf, neem, tea: antiplaque and anticariogenic |"""
            },
            {
                "title": "6. Caries Vaccine: Definition and Basis",
                "content": """**Definition** *(TOP p276; read from page image):* "a suspension of attenuated or killed micro-organisms administered for the prevention, amelioration or treatment of infectious diseases" (Stedman's dictionary, 1990).

* **Concept:** mutans streptococci are the key organisms, so prevent their **colonization**.
* **How it works:** first exposure makes **B and T memory cells**; a later attack meets a faster, stronger **secondary immune response**.
* **Antibodies:** secretory **IgA** is the main one in saliva; **IgG** is very low. High antibody in gingival fluid goes with **low caries**. T lymphocytes of caries-free subjects respond more to *S. mutans*.
* **Two schools:** IgG and systemic vaccination with a cell wall constituent; IgA and oral vaccination."""
            },
            {
                "title": "7. Caries Vaccine: Routes",
                "content": """*(TOP Reference, p276-277)*

| Route | Points |
| :--- | :--- |
| **Oral** | Stimulates **secretory IgA** through the common mucosal system (**MALT, GALT**); GTF much studied. Protein breaks down quickly; **safer** than systemic, given concern over cross reactivity |
| **Systemic** | Subcutaneous *S. mutans* in **monkeys**: mainly IgG, IgM and IgA, reaching the mouth through **crevicular fluid** |
| **Active gingivo-salivary** | Localizes the response and limits side effects; IgG, with raised IgA. Tried: **lysozyme** injected into rabbit gingiva (local response); live *S. mutans* brushed on rhesus gingiva (**failed**); **smaller molecular weight** antigen (better) |

### Active immunization: new approaches *(p277)*
* **Synthetic peptides**, from GTF: avoid hypersensitivity; IgG and T-cell response in humans; antibodies in crevicular fluid **and saliva**.
* **Cholera toxin subunit:** the nontoxic unit binds lymphoid cells: an excellent **adjuvant** (intraoral, Katz 1993).
* **Fusion with avirulent *Salmonella*:** a vaccine vector, by recombinant technique.
* **Liposomes:** closed vesicles with a bilayered phospholipid membrane; efficacy **doubled** in rats; more IgA in humans."""
            },
            {
                "title": "8. Passive Immunization",
                "content": """Antibodies are supplied from outside. **Drawback:** immunity is temporary, so applications are repeated *(TOP p277-278)*.

| Approach | Points |
| :--- | :--- |
| **Monoclonal antibodies** | Against *S. mutans* cell surface **antigen I/II**; topical use markedly reduced implanted *S. mutans*; fewer side effects, as it bypasses the system |
| **Bovine milk and whey** | Cows immunized with whole mutans streptococci give IgG; less caries in rats; a whey rinse lowered plaque *S. mutans* (Filler et al. 1991) |
| **Egg-yolk antibodies** | **Hamada 1990:** hen antibody to cell-associated GTF; formalin-killed whole cells or cell-associated GTF; less caries with both |
| **Transgenic plants** | Latest: genetic material easily exchanged; constant region adapted to humans, avoiding cross reactivity; cheap, large scale |

**"An apple a day":** at Guy's Hospital, London, a gene and peptide that stop *S. mutans* adhering were isolated; delivery through **apples or strawberries** is being studied (James 2000) *(p278)*."""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** main salivary antibody? Secretory IgA, not IgG *(TOP p276)*.
* **Catch question:** which route is safer, oral or systemic? Oral *(TOP p276)*.
* **Catch question:** passive immunity lasts? Temporary *(TOP p277)*.
* **Catch question:** role of the cholera toxin subunit? Adjuvant *(TOP p277)*."""
            },
            {
                "title": "10. Must-Draw Diagram: Three Strategies and Immunization",
                "content": """Draw **three columns** (microorganism, tooth, diet) with the methods under each, and below them an **active versus passive** immunization chart. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Active versus Passive Immunization against Caries",
                "headers": ["Feature", "Active", "Passive"],
                "rows": [
                    ["Antibody made by", "The patient", "Outside source: cow, hen, plant, monoclonal"],
                    ["Duration", "Memory cells form (TOP p276)", "Temporary, repeat applications (TOP p277)"],
                    ["Examples", "Synthetic peptide, cholera toxin subunit, Salmonella, liposome", "Monoclonal antibody, whey, egg yolk, transgenic plant"],
                    ["Main concern", "Cross reactivity, hypersensitivity", "Repeated application"]
                ]
            }
        ],
        "must_draw": "Three-strategy chart with an active versus passive immunization table.",
        "viva_questions": [
            "Three strategies against caries? (Answer: Combat microorganisms, increase tooth resistance, modify diet [TOP p274].)",
            "Enzyme blocked by sucrose analogues? (Answer: Glucosyltransferase [TOP p274].)",
            "Three plant extracts tested against plaque? (Answer: Mango leaf, neem leaf, tea [TOP p274].)",
            "Laser used to alter enamel? (Answer: CO2 laser [TOP p274].)",
            "Philosophy of replacement therapy? (Answer: Use a thorn to draw a thorn [TOP p274].)",
            "What does mutanase do? (Answer: Degrades extracellular sticky polymers [TOP p275].)",
            "Which gum gave the highest plaque pH? (Answer: Urea [TOP p275].)",
            "Define teledentistry. (Answer: Provision of dental care where patient and provider are not physically in the same location [TOP p275].)",
            "Define vaccine. (Answer: A suspension of attenuated or killed micro-organisms administered for the prevention, amelioration or treatment of infectious diseases [TOP p276].)",
            "Main immunoglobulin in saliva? (Answer: Secretory IgA [TOP p276].)",
            "How do systemic antibodies reach the mouth? (Answer: Through gingival crevicular fluid [TOP p276].)",
            "Antigen used for monoclonal antibodies? (Answer: Cell surface antigen I/II [TOP p277].)",
            "Who introduced egg-yolk antibodies? (Answer: Hamada, 1990 [TOP p277].)"
        ]
    }
]
