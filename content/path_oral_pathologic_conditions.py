# -*- coding: utf-8 -*-
"""
Pedodontics Pro - Section 15: Pediatric Oral Pathology
Chapter 75: Common Oral Pathologic Conditions Associated with Pediatric Dentistry
Sources: TPD4 Reference Ch 75 (PDF p970-982) and TOP Reference 13.2 (PDF p686-697).
The 3rd edition (TPD Reference p910-922) was compared: same text, nothing extra.
Surgical treatment of cysts is in surg_minor_oral_surgery.py.

Essay topics:
1. Cysts of the Jaws
2. Odontoma, Ameloblastoma and Cherubism
3. Salivary Gland Conditions
4. Oral Mucosal Lesions: Decision Tree, Lip, Tongue and Cheek
5. Viral, Fungal and Bacterial Lesions and Swellings
"""

CHAPTERS = [
    {
        "id": "path_ch75_cysts",
        "title": "Cysts of the Jaws: Dentigerous, Keratocyst and Radicular",
        "badge": "Long Essay Model",
        "category": "Oral Pathology and Forensics",
        "reading_time": "12 min read",
        "key_points": [
            "Cyst: a pathological cavity containing fluid, semifluid or gas, usually lined by epithelium and not formed by pus (TPD4 Reference, p970).",
            "True cyst has an epithelial lining; pseudocyst has none (TPD4 p970).",
            "Dentigerous cyst: encloses the crown of an unerupted tooth, attached to the neck; from reduced enamel epithelium (TPD4 p970).",
            "Dentigerous: mandibular third molar and maxillary canine; men 1.8:1 (TPD4 p971).",
            "Keratocyst: dental lamina; mandible 75%, angle; lining 5-8 cells, corrugated, palisaded basal layer (TPD4 p973).",
            "Keratocyst recurs: weak epithelial attachment and daughter cysts (TPD4 p974).",
            "Radicular cyst: apex of a nonvital tooth; 50% or more of jaw cysts; maxilla 60% (TPD4 p974).",
            "Radicular lining 6-20 cells thick with arcading pattern (TPD4 p974-975)."
        ],
        "clinical_pearl": "Relate the radiolucency to the tooth. Around the crown: dentigerous. At the apex of a dead tooth: radicular. No clear link, soap-bubble, angle of the mandible: think of keratocyst (TPD4 p970-974).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe the etiopathogenesis, clinical features, radiographic and histologic picture of dentigerous cyst *(TPD4 questionnaire, p982)*.
* **Short Notes (5 Marks each):** (a) Radiographic and histological features of odontogenic keratocyst *(TPD4 p982)*; (b) What is radicular cyst? *(TPD4 p982)*; (c) Radiological types of keratocyst.
* **Brief Answers (2 Marks each):** (1) Define cyst *(TPD4 p982)*; (2) Pseudocyst; (3) Residual cyst; (4) Daughter cysts; (5) Arcading pattern; (6) Syndromes with multiple keratocysts."""
            },
            {
                "title": "2. Definitions",
                "content": """> **Cyst:** "Cyst is a pathological cavity containing fluid, semifluid, or gas, which is usually lined by epithelium and is not formed by the accumulation of pus." *(TPD4 p970)*

> **Dentigerous cyst:** "It is the most common type of odontogenic cyst which encloses the crown of an unerupted tooth by expansion of its follicle and is attached to the neck." *(TPD4 p970)*

> **Odontogenic keratocyst (OKC):** "Odontogenic keratocyst (OKC) is a developmental odontogenic cyst of epithelial origin." *(TPD4 p972)*

> **Radicular cyst:** "Radicular or periapical cyst is the most common odontogenic cystic lesion of inflammatory origin, which occurs in relation to the apex of a nonvital tooth." *(TPD4 p974)*

**True cyst:** lining present. **Pseudocyst:** lining absent. Contents: fluid, keratin, blood or gas *(TPD4 p970)*."""
            },
            {
                "title": "3. Dentigerous Cyst: Origin and Pathogenesis",
                "content": """*(TPD4 p970)* Old names: follicular or pericoronal cyst; renamed by **Browne and Smith**.

1. Lining from **reduced enamel epithelium**.
2. **Mechanical:** a blocked eruption lets fluid collect within the reduced enamel epithelium, or between it and enamel.
3. The impacted tooth compresses thin-walled **venous channels**: transudation raises follicular pressure.
4. **Cellular:** many **mast cells and IgE** cells round the crown; IgE releases **histamine**: vasodilation and exudation.

**Misprint:** "crown of an erupted tooth, lying impacted" and "interrupted tooth" *(p970)*; unerupted is meant, as in the definition."""
            },
            {
                "title": "4. Dentigerous Cyst: Features",
                "content": """**Clinical** *(TPD4 p970-971)*

* May be large before diagnosis; mostly found on a radiograph taken for an **unerupted or missing tooth**.
* Slowly enlarging swelling, common in **edentulous** patients with retained teeth; pain if infected.
* More in whites; "found mostly in 1st decade"; **men 1.8:1**.
* **Mandibular third molar** and **maxillary permanent canine** regions.

**Radiographic** *(TPD4 p972)*

* **Unilocular** radiolucency at the crown of an unerupted tooth; **well-defined sclerotic margin** unless infected.
* Trabeculations may falsely suggest a multilocular lesion.

**Histology** *(TPD4 p972)*

* Thin wall; **nonkeratinized stratified squamous** lining, **2-4 cells** thick; cuboidal or low columnar cells; **no rete pegs**.
* Rarely keratin from metaplasia, mistaken for keratocyst.

**Check:** first decade sits oddly beside the third molar as the commonest site *(comment is extra)*."""
            },
            {
                "title": "5. Odontogenic Keratocyst: Origin and Features",
                "content": """*(TPD4 p972-973)* **Primordial cyst** (Robinson, 1945). Pindborg and Hansen used keratocyst for any jaw cyst with a keratinized lining. WHO name: **keratocystic odontogenic tumor**.

**Origin:** dental lamina or remnants; primordium of tooth germ or enamel organ; sometimes basal layer of oral epithelium. Mostly believed to follow cystic degeneration of the **stellate reticulum** before calcification. **Daughter cysts** are common.

**Prevalence:** **1%** of jaw cysts; 2nd and 3rd decades; males; **mandible 75%**, **angle**. In the maxilla, anterior; may relate to the sinus. Rarely gingiva.

**Clinical**

* Silent early; larger lesions: pain, swelling, tooth mobility and displacement, buccal expansion.
* Sometimes lip and tooth **paresthesia**, pathological fracture, pus if infected.
* **Multiple:** nevoid basal cell carcinoma (**Gorlin-Goltz**), **Marfan, Ehlers-Danlos, Noonan** syndromes."""
            },
            {
                "title": "6. Odontogenic Keratocyst: Radiograph and Histology",
                "content": """**Radiograph** *(TPD4 p973)*

* Majority **unilocular** and smooth; some large with irregular borders. Often **multilocular "soap-bubble"**. TPD4 prints both.
* **Hazy** from keratin; thin sclerotic rim. Grows **anteroposteriorly**; may perforate the cortex.

| Type *(TPD4 p973)* | Relation to teeth |
| :--- | :--- |
| **Replacement** | In place of a normal tooth, which is absent |
| **Envelopmental** | Encloses an impacted tooth |
| **Extraneous** | Away from tooth-bearing areas |
| **Collateral** | Between the roots |

**Histology** *(TPD4 p973-974)*

* **Parakeratinized 80-90%**; orthokeratinized less common.
* **Corrugated** surface; regular **5-8 cell layers**; **no rete ridges**.
* **Columnar palisaded basal layer**, dark nuclei placed away from the basement membrane; basal hyperplasia.
* Epithelial islands form **daughter (satellite) cysts**, more in syndrome patients.
* **Weak epithelium-connective tissue attachment:** the lining tears at removal and the cyst **recurs**."""
            },
            {
                "title": "7. Radicular Cyst",
                "content": """*(TPD4 p974-975)* Also **periapical** cyst. Left in bone after the tooth is lost: **residual cyst**.

* **50% or more** of jaw cysts; 3rd to 5th decades; males; **maxilla 60%**, mandible 40%.
* Tooth is **always nonvital** (fractured or discolored). Rare on a primary tooth.
* Small: symptom-free (misprinted "as symptomatic"). Large: slow, **bony hard** swelling, cortical distortion, occlusal disturbance; thin cortex gives **springiness**.
* **Radiograph:** well-defined, round, **unilocular**, millimeters to centimeters, at the root apex, **corticated**; hazy if infected.
* **Histology:** nonkeratinized stratified squamous lining, **6-20 cells**; local proliferation and edema; epithelium encircling connective tissue: **arcading pattern**; inflammation; vascular capsule with chronic inflammatory cells.

**Two "most common" cysts:** TPD4 calls the dentigerous cyst "the most common type of odontogenic cyst" *(p970)* but gives the radicular cyst 50% or more of all *(p974)*. Safe answer: radicular overall and of inflammatory origin; dentigerous among **developmental** cysts *(reading is extra)*.

Marsupialization and enucleation: see Minor Oral Surgery."""
            },
            {
                "title": "8. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** cells in the three linings? 2-4, 5-8, 6-20 *(TPD4 p972-974)*.
* **Catch question:** why does the keratocyst recur? Weak attachment and satellite cysts *(TPD4 p974)*.
* **Catch question:** which cyst needs a vitality test? Radicular: the tooth is nonvital *(TPD4 p974)*."""
            },
            {
                "title": "9. Must-Draw Diagram: Three Cysts",
                "content": """Draw a mandible with a **dentigerous cyst at the crown, keratocyst at the angle, radicular cyst at an apex**, and the three linings below. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Dentigerous versus Keratocyst versus Radicular (TPD4 p970-975)",
                "headers": ["Feature", "Dentigerous", "Keratocyst", "Radicular"],
                "rows": [
                    ["Nature", "Developmental", "Developmental", "Inflammatory"],
                    ["Origin", "Reduced enamel epithelium", "Dental lamina", "Not stated; cell rests of Malassez (extra)"],
                    ["Tooth", "Crown of unerupted tooth", "Four types", "Apex of nonvital tooth"],
                    ["Site", "Lower third molar, upper canine", "Mandible 75%, angle", "Maxilla 60%"],
                    ["Decade", "1st", "2nd, 3rd", "3rd to 5th"],
                    ["Radiograph", "Unilocular, sclerotic margin", "Unilocular or soap bubble, hazy", "Unilocular, corticated"],
                    ["Lining", "2-4 cells", "5-8 cells, corrugated", "6-20 cells, arcading"]
                ]
            }
        ],
        "must_draw": "Mandible with dentigerous cyst, keratocyst and radicular cyst, and their three epithelial linings.",
        "viva_questions": [
            "Define cyst. (Answer: A pathological cavity containing fluid, semifluid or gas, usually lined by epithelium and not formed by accumulation of pus [TPD4 p970].)",
            "True cyst versus pseudocyst? (Answer: Epithelial lining present in a true cyst, absent in a pseudocyst [TPD4 p970].)",
            "Lining of the dentigerous cyst comes from? (Answer: Reduced enamel epithelium [TPD4 p970].)",
            "Who renamed the follicular cyst? (Answer: Browne and Smith [TPD4 p970].)",
            "Where is the dentigerous cyst attached? (Answer: To the neck of the unerupted tooth [TPD4 p970].)",
            "Commonest sites of dentigerous cyst? (Answer: Mandibular third molar and maxillary permanent canine [TPD4 p971].)",
            "Lining thickness of dentigerous cyst? (Answer: 2 to 4 cell layers, nonkeratinized [TPD4 p972].)",
            "Old name of keratocyst? (Answer: Primordial cyst [TPD4 p972].)",
            "WHO name of keratocyst given in the book? (Answer: Keratocystic odontogenic tumor [TPD4 p973].)",
            "Commonest site of keratocyst? (Answer: Angle of the mandible [TPD4 p973].)",
            "Four radiological types of keratocyst? (Answer: Replacement, envelopmental, extraneous, collateral [TPD4 p973].)",
            "Lining thickness of keratocyst? (Answer: 5 to 8 cell layers, corrugated, without rete ridges [TPD4 p973].)",
            "Syndromes with multiple keratocysts? (Answer: Gorlin-Goltz, Marfan, Ehlers-Danlos, Noonan [TPD4 p973].)",
            "Why does a keratocyst recur? (Answer: Weak epithelial attachment and satellite cysts [TPD4 p974].)",
            "What is a residual cyst? (Answer: A radicular cyst left in bone after the tooth is extracted or exfoliated [TPD4 p974].)",
            "Share of radicular cyst among jaw cysts? (Answer: About 50% or more [TPD4 p974].)",
            "What is the arcading pattern? (Answer: Proliferating epithelium encircling connective tissue of the capsule in a radicular cyst [TPD4 p975].)"
        ]
    },
    {
        "id": "path_ch75_tumors_cherubism",
        "title": "Odontoma, Ameloblastoma and Cherubism",
        "badge": "Long Essay Model",
        "category": "Oral Pathology and Forensics",
        "reading_time": "11 min read",
        "key_points": [
            "Odontoma: hamartoma of odontogenic origin with complete differentiation; enamel and dentin in abnormal position (TPD4 Reference, p978).",
            "Compound: many small teeth, anterior maxilla. Complex: irregular mass, mandibular molars (TPD4 p978).",
            "TPD4 swaps the two definitions in its Types list and summary (TPD4 p978, p982).",
            "Ameloblastoma: benign, locally invasive; mandible 80%, molar-ramus 70% (TPD4 p979).",
            "Eggshell crackling; honeycomb or soap-bubble radiograph (TPD4 p979).",
            "Variants: follicular 32%, plexiform 28%, acanthomatous 12%, desmoplastic (TPD4 p979-981).",
            "Cherubism: autosomal dominant, bilateral jaw swelling from 1-5 years; heavenward look (TPD4 p981).",
            "Cherubism: Ramon and Engelberg grades I to IV; eosinophilic perivascular cuffing (TPD4 p981)."
        ],
        "clinical_pearl": "Bilateral painless jaw swelling in a young child with a family history is cherubism. It may regress near puberty (TPD4 p981; TOP p696).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** What is ameloblastoma? Classify its histological variants *(TPD4 questionnaire, p982)*.
* **Short Notes (5 Marks each):** (a) Odontome *(TPD4 p982)*; (b) Cherubism *(TPD4 p982)*; (c) Compound and complex odontome.
* **Brief Answers (2 Marks each):** (1) Eggshell crackling; (2) Heavenward look; (3) Floating tooth syndrome; (4) Grades of cherubism; (5) Ghost cells in odontome."""
            },
            {
                "title": "2. Definitions",
                "content": """> **Odontoma:** "It is hamartoma of odontogenic origin in which both epithelial and mesenchymal cells exhibit complete differentiation with enamel and dentin laid down in abnormal position." *(TPD4 p978)*

> **Ameloblastoma (WHO):** "Solid multicystic ameloblastoma is polymorphic neoplasm consisting of proliferating odontogenic epithelium, which usually has a follicular or plexiform pattern, lying in a fibrous stroma." *(TPD4 p979)*

> **Cherubism:** "Cherubism is a rare benign hereditary condition/being inherited as an autosomal dominant which affects only the jawbones of children bilaterally and symmetrically, usually producing the so-called cherubic look." *(TPD4 p981)*"""
            },
            {
                "title": "3. Odontoma: Types and the Swapped Definitions",
                "content": """| Feature *(TPD4 p978)* | Compound odontome | Complex odontome |
| :--- | :--- | :--- |
| **Tissue** | Many small, discrete, **tooth-like** structures | Disorganized diffuse mass of enamel, dentin, cementum |
| **Site** | **Incisor-canine area of maxilla** | **Mandibular first and second molar** area |
| **Radiograph** | Miniature teeth beside roots or above an impacted crown | Round, oval or **sunburst** opaque mass, irregular, narrow radiolucent band |

**Misprint:** the Types list on p978 opens with "Compound odontome: ... a completely disorganized and diffuse mass" and puts the tooth-like description under "Complex odontome", though its own sentence there says "Compound odontome presents collections of numerous small, discrete, and tooth-like structures". The summary on p982 repeats the swap. The radiographs and histology on p978 agree with the table above. Write it as in the table."""
            },
            {
                "title": "4. Odontoma: Pathogenesis, Features and Histology",
                "content": """*(TPD4 p978-979)*

**Pathogenesis:** local **trauma, infection, genetic mutation** cause hamartomatous proliferation and altered ectomesenchymal interaction. Ameloblasts and odontoblasts function, but cells fail to reach the **morphodifferentiation** stage, so the pattern is abnormal.

**Clinical**

* 1st and 2nd decades; slightly more males.
* Slow, expanding, mostly painless; pain and inflammation in only **4%**.
* Some give large, bony hard swelling, cortical expansion, displaced teeth. May be multiple.

**Histology**

* Compound: encapsulated mass of separate **denticles** in fibrous stroma.
* Thin peripheral cementum; islands of epithelial **ghost cells**; enamel, dentin, cementum, pulp arranged as in a normal tooth."""
            },
            {
                "title": "5. Ameloblastoma: Origin and Features",
                "content": """*(TPD4 p979)* First reported by **Broca, 1868**. Benign, **locally invasive**. Second commonest odontogenic tumor after odontoma.

* **Origin:** cell rests of the enamel organ, remnants of dental lamina or of Hertwig's sheath (**rests of Malassez**).
* **Etiology listed:** trauma, infection, previous inflammation, extraction, dietary factors, viral infection.
* 2nd to 5th decades; more in blacks and males; **mandible 80%**, **molar-ramus 70%**.
* Slow, painless, ovoid or fusiform, **bony hard** swelling. Mucosa normal; teeth usually **vital**.
* Large: cortical thinning, fluctuation, **"eggshell crackling"** on pressure, pathological fracture; facial deformity, pressure in the eyeball, nasal obstruction.
* Pain, paresthesia, mobility in few.
* Typical history: an "abscess" or "cyst" **operated on several times that recurs**.

**Radiograph:** **multilocular** (honeycomb or soap bubble) or **unilocular**."""
            },
            {
                "title": "6. Ameloblastoma: Histological Variants",
                "content": """*(TPD4 p979-981)*

| Variant | Share | Picture |
| :--- | :--- | :--- |
| **Follicular** | **32%** | Islands with a center like **stellate reticulum** and peripheral cuboidal or columnar cells like inner enamel epithelium |
| **Plexiform** | **28%** | **Network** of epithelium bound by cuboidal to columnar cells; cysts form from **stromal** degeneration |
| **Acanthomatous** | **12%** | Usually follicular type with **squamous metaplasia**, sometimes keratin |
| **Desmoplastic** | Not given | Mostly in old age |"""
            },
            {
                "title": "7. Cherubism",
                "content": """*(TPD4 p981)* Nonneoplastic hereditary bone lesion; **autosomal dominant**. Only the jaws; does not cross a suture.

| Grade (Ramon and Engelberg) | Involvement |
| :--- | :--- |
| **I** | Both ascending rami |
| **II** | Rami and maxillary tuberosities, bilateral |
| **III** | Whole maxilla and mandible except the **condylar process** |
| **IV** | Grade III plus the **floor of the orbit** |

* **Normal at birth**; bilateral, painless, symmetric swelling between **1 and 5 years**. Males more. Familial.
* Pressure on the orbital floor turns the eyes up and shows white sclera below the iris: **"heavenward look"** (cherub = angel).
* Nasal obstruction, lymphadenopathy, dry mouth, drooling, missing teeth, diastemas, misplaced teeth.

**Radiograph:** bilateral cyst-like areas, starting at the **angle of the mandible** before clinical signs; later expansion, thin cortex, sometimes **ground glass**; **"floating tooth syndrome"**.

**Histology:** vascular fibrous stroma, extravasated red cells, **multinucleated giant cells**; more fibrous tissue as it regresses; **eosinophilic perivascular cuffing** of collagen. Resembles central giant cell tumor and hyperparathyroidism: correlate clinically.

**TOP p696:** starts at **3 or 4 years** (TPD4: 1-5); chubby face; premature shedding of primary teeth, missing or late permanent teeth; may **regress toward puberty**."""
            },
            {
                "title": "8. Tumors of the Jaws in Children",
                "content": """*(TOP p696)* Often **metastases** from elsewhere; may be primary. The **mandible** is affected more than the maxilla. For osteomyelitis and jaw cysts TOP refers to its Section 10."""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** compound or complex: which has little teeth? Compound *(TPD4 p978)*.
* **Catch question:** commonest odontogenic tumor? Odontoma; ameloblastoma is second *(TPD4 p979)*.
* **Catch question:** which part of the mandible escapes in grade III cherubism? Condylar process *(TPD4 p981)*."""
            },
            {
                "title": "10. Must-Draw Diagram: Two Odontomes and Cherub Face",
                "content": """Draw **compound and complex odontomes**, a **soap-bubble ameloblastoma** and the **heavenward look**. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Compound versus Complex Odontome (TPD4 p978)",
                "headers": ["Feature", "Compound", "Complex"],
                "rows": [
                    ["Look", "Many small teeth", "Irregular mass"],
                    ["Site", "Anterior maxilla", "Posterior mandible"],
                    ["Order of tissues", "As in a tooth", "Haphazard"]
                ]
            },
            {
                "title": "Ameloblastoma versus Cherubism (TPD4 p979-981)",
                "headers": ["Feature", "Ameloblastoma", "Cherubism"],
                "rows": [
                    ["Nature", "Neoplasm", "Hereditary, nonneoplastic"],
                    ["Age", "2nd to 5th decades", "1 to 5 years"],
                    ["Side", "Usually one (extra)", "Bilateral, symmetric"],
                    ["Course", "Locally invasive, recurs", "May regress at puberty (TOP p696)"],
                    ["Cells", "Odontogenic epithelium", "Giant cells in fibrous stroma"]
                ]
            }
        ],
        "must_draw": "Compound and complex odontomes, multilocular ameloblastoma, and the heavenward look of cherubism.",
        "viva_questions": [
            "Define odontoma. (Answer: Hamartoma of odontogenic origin in which epithelial and mesenchymal cells differentiate completely with enamel and dentin in abnormal position [TPD4 p978].)",
            "Site of compound odontome? (Answer: Incisor-canine area of the maxilla [TPD4 p978].)",
            "Site of complex odontome? (Answer: Mandibular first and second molar area [TPD4 p978].)",
            "Which stage do the cells of an odontome fail to reach? (Answer: Morphodifferentiation [TPD4 p978].)",
            "How often is an odontome painful? (Answer: 4% [TPD4 p978].)",
            "Who first reported ameloblastoma? (Answer: Broca, 1868 [TPD4 p979].)",
            "Site of ameloblastoma? (Answer: Mandible 80%, molar-ramus area 70% [TPD4 p979].)",
            "What is eggshell crackling? (Answer: Thin cortical bone cracking under digital pressure over an ameloblastoma [TPD4 p979].)",
            "Radiograph of ameloblastoma? (Answer: Honeycomb or soap-bubble multilocular, or unilocular radiolucency [TPD4 p979].)",
            "Commonest variant of ameloblastoma? (Answer: Follicular, 32% [TPD4 p979].)",
            "Share of plexiform ameloblastoma? (Answer: 28% [TPD4 p980].)",
            "What marks the acanthomatous type? (Answer: Squamous metaplasia in the tumor islands [TPD4 p980].)",
            "Inheritance of cherubism? (Answer: Autosomal dominant [TPD4 p981].)",
            "What is the heavenward look? (Answer: Upturned eyes with sclera showing below the iris from pressure on the orbital floor [TPD4 p981].)",
            "Grade IV cherubism? (Answer: Grade III plus the floor of the orbit [TPD4 p981].)",
            "Distinctive histology of cherubism? (Answer: Eosinophilic perivascular cuffing of collagen [TPD4 p981].)",
            "Floating tooth syndrome? (Answer: Unerupted displaced teeth in cyst-like spaces in cherubism [TPD4 p981].)"
        ]
    },
    {
        "id": "path_ch75_salivary",
        "title": "Salivary Gland Conditions: Pleomorphic Adenoma, Sjogren's Syndrome and Others",
        "badge": "Long Essay Model",
        "category": "Oral Pathology and Forensics",
        "reading_time": "12 min read",
        "key_points": [
            "Pleomorphic adenoma: benign; epithelial and mesenchymal differentiation; 10% occur in children (TPD4 Reference, p975).",
            "It makes 60-65% of parotid, 50% of submandibular, 25% of sublingual neoplasms (TPD4 p975).",
            "Presents as a painless firm mass in the superficial parotid lobe or posterior palate (TPD4 p976).",
            "Sjogren's syndrome, 1933: dry eyes, dry mouth, rheumatoid arthritis; women 10:1 (TPD4 p977).",
            "Schirmer test: under 5 mm in 5 minutes is positive (TPD4 p977).",
            "Stimulated flow below 0.5-1.0 mL/min; normal 1-1.5 (TPD4 p978).",
            "Mucocele: lower lip, trauma, lip biting; ranula: sublingual gland (TOP Reference, p686-687).",
            "Chronic sialadenitis is the commonest salivary inflammation in children (TOP p695)."
        ],
        "clinical_pearl": "A bluish, brilliantly transilluminant swelling in the floor of the mouth is a ranula. A sublingual dermoid looks similar but does not transilluminate (TOP p687).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe pleomorphic adenoma in detail *(TPD4 questionnaire, p982)*.
* **Short Notes (5 Marks each):** (a) Clinical features and diagnostic tests for Sjogren's syndrome *(TPD4 p982)*; (b) Etiology and site of ranula *(TOP self-assessment, p696)*; (c) Sialadenitis *(TOP p696)*; (d) Mucocele.
* **Brief Answers (2 Marks each):** (1) Schirmer test; (2) Rose Bengal test; (3) Plunging ranula; (4) Plasmacytoid cells; (5) Mumps."""
            },
            {
                "title": "2. Definitions",
                "content": """> **Pleomorphic adenoma:** "It is a benign neoplasm consisting of cells exhibiting the ability to differentiate to epithelial (ductal and nonductal) and mesenchymal (chondroid, myxoid, and osseous) cells." *(TPD4 p975)*

> **Sjogren's syndrome:** "It is a chronic inflammatory disease that predominately affects salivary, lacrimal, and other exocrine glands." *(TPD4 p977)*

> **Mucocele:** "Mucocele or mucous retention cyst is a lesion of traumatic origin." *(TOP p686)*

> **Ranula:** "Extravasation cysts of damaged sublingual gland." *(TOP p687)*

> **Mumps:** "Mumps is an acute contagious viral infection which is characterized by swelling of the parotid glands." *(TOP p695)*"""
            },
            {
                "title": "3. Pleomorphic Adenoma: Prevalence and Features",
                "content": """*(TPD4 p975-976)* Also mixed tumor, enclavoma, branchioma, endothelioma, enchondroma. **Origin (multicellular theory):** intercalated duct and **myoepithelial** cells.

* 5th and 6th decades; **10% in children**; female to male **60:40**.

| Gland | Pleomorphic adenomas among its neoplasms |
| :--- | :--- |
| Parotid | **60-65%** |
| Submandibular | **50%** |
| Sublingual | **25%** |
| Minor glands | About **45%** |

80% of parotid tumors are benign: 75% pleomorphic adenoma, 5% Warthin's tumor.

**Clinical**

* Two sites: **superficial lobe of the parotid** and **posterior palatal mucosa**; painless, firm.
* Slow, sometimes intermittent growth, noticed for months or years. Round when small, **lobulated** when larger; "not more than 1-2 cm".
* Minor gland lesions: smooth, dome-shaped. Palatal ones are firm, less movable, ulcerate only after trauma.
* Large ones disturb speech and chewing.
* **Malignant change** is uncommon; risk rises with duration and size. TOP: the commonest benign lip tumor, usually **upper lip**; excision biopsy *(p686)*."""
            },
            {
                "title": "4. Pleomorphic Adenoma: Histology",
                "content": """*(TPD4 p976-977)*

**Foote and Frazell (1954, printed "Frazewell"):** (1) principally myxoid; (2) myxoid and cellular equal; (3) predominantly cellular; (4) extremely cellular.

* **Epithelium:** ducts, polygonal, cuboidal, spindle cells in sheets, clumps, islands or strands; ducts hold eosinophilic coagulum or mucoid. Squamous cells with bridges, **keratin pearls**.
* **Myoepithelial cells:** stellate or spindle; **plasmacytoid** cells have eccentric nucleus and hyalinized cytoplasm. Hyaline cells.
* Uncommon cystic spaces; some **cribriform** areas like adenoid cystic carcinoma.
* **Signs of malignancy:** extensive hyalinization, atypia, necrosis, calcification, invasion."""
            },
            {
                "title": "5. Sjogren's Syndrome: Types and Features",
                "content": """*(TPD4 p977)* **Henrik Sjogren, 1933.** Triad: **keratoconjunctivitis sicca, xerostomia, rheumatoid arthritis**. Middle-aged and elderly women, **10:1**.

| Type | Parts |
| :--- | :--- |
| **Primary (sicca syndrome)** | Dry eyes + dry mouth |
| **Secondary** | Dry eyes + dry mouth + collagen disease (rheumatoid arthritis, lupus erythematosus) |

**Etiology:** genetic, hormonal, infectious, immunologic.

* **Mouth:** no saliva pool, frothy saliva; later glazed, dry, wrinkled mucosa; burning; difficulty with dry food and dentures; **caries** and tooth loss.
* **Tongue:** red, **lobulated**, depapillated; poor taste.
* **Infection:** candida, angular and denture stomatitis; pus from the duct.
* **Glands:** parotid enlarged in about **one-third**; also submandibular.
* **General:** dry nose, larynx, pharynx, bronchi; fatigue, mild arthralgia.
* Polyclonal B-cell overactivity may select one clone: **lymphoma**.

**Histology:** **lymphocytic infiltration** is the hallmark; acinar atrophy; **epimyoepithelial islands**."""
            },
            {
                "title": "6. Sjogren's Syndrome: Diagnostic Tests",
                "content": """*(TPD4 p977-978)*

| Test | Method | Positive |
| :--- | :--- | :--- |
| **Rose Bengal** | Dye on the cornea | Keratotic lesion stains **pink** |
| **Schirmer** | Filter paper between eye and lid | Under **5 mm in 5 min** |
| **Sialometry** | Stimulated flow, mainly parotid | Below **0.5-1.0 mL/min** (normal 1-1.5) |
| **Sialochemistry** | Parotid saliva | **Twice** the total lipid; raised phospholipids, glycolipids, sodium chloride |"""
            },
            {
                "title": "7. Mucocele, Submucous Cyst, Ranula and Sublingual Dermoid",
                "content": """| Lesion | Cause | Features | Treatment |
| :--- | :--- | :--- | :--- |
| **Mucocele** *(TOP p686)* | Trauma, **lip biting**; minor duct obstruction | **Lower lip**; superficial (bluish vesicle) or deep; thick mucin | Excision |
| **Submucous cyst** *(TOP p686)* | Blocked mucous gland duct | Painless, slow; lower lip; pink, bluish or gray | Complete excision (local anesthesia in older children, general in infants or large cysts); marsupialization |
| **Ranula** *(TOP p687)* | Damaged **sublingual** gland | Bluish, floor of mouth, **brilliantly transilluminant**; into the neck behind mylohyoid: **plunging ranula**; may burst or get infected | Complete excision; partial with marsupialization if very large |
| **Sublingual dermoid** *(TOP p687)* | Ectoderm trapped at midline fusion | Midline, rarely lateral; painless, firm or cystic; **not transilluminant** | Excision |

TPD4's decision tree calls the mucocele a **mucous extravasation phenomenon** *(p971)*; TOP calls it a retention cyst *(p686)*."""
            },
            {
                "title": "8. Parotid Lesions",
                "content": """*(TOP p695)*

* **Acute sialadenitis:** viral or bacterial; mainly parotid. Antipyretics, analgesics, antibiotics if bacterial. Resolves in **2-3 weeks**; a rare abscess needs drainage.
* **Chronic sialadenitis:** commonest salivary inflammation in children. Repeated infection destroys acini: **sialectasis**. Obstructive (stenosis, stricture, stones) or not. Heat, analgesics, antibiotics; marsupialize the duct if obstructed; excise the gland if refractory.
* **Parotid fistula:** from injury. **Gland** fistulas heal alone; **duct** fistulas need exploration. Preoperative **sialogram**; repair without tension, or cheek mucosal flap or vein graft.
* **Mumps:** firm parotid swelling, **pain on chewing**, fever, headache, earache; rarely the submandibular glands."""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** sicca syndrome or secondary? No arthritis in primary *(TPD4 p977)*.
* **Catch question:** mucocele in lower or upper lip? Lower. Pleomorphic adenoma: upper *(TOP p686)*.
* **Catch question:** why is a pleomorphic adenoma "mixed"? Epithelial and mesenchymal cells *(TPD4 p975)*."""
            },
            {
                "title": "10. Must-Draw Diagram: Salivary Swellings",
                "content": """Draw the **three major glands** with their tumor percentages, and the **mucocele and ranula** sites. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Mucocele versus Ranula versus Sublingual Dermoid (TOP p686-687)",
                "headers": ["Feature", "Mucocele", "Ranula", "Sublingual dermoid"],
                "rows": [
                    ["Site", "Lower lip", "Floor of mouth", "Floor of mouth, midline"],
                    ["Gland", "Minor", "Sublingual", "None; ectoderm"],
                    ["Light test", "Not stated", "Transilluminant", "Not transilluminant"],
                    ["Color", "Bluish", "Bluish", "Not stated"]
                ]
            },
            {
                "title": "Primary versus Secondary Sjogren's Syndrome (TPD4 p977)",
                "headers": ["Feature", "Primary", "Secondary"],
                "rows": [
                    ["Dry eyes and mouth", "Yes", "Yes"],
                    ["Collagen disease", "No", "Rheumatoid arthritis or lupus"],
                    ["Other name", "Sicca syndrome", "-"]
                ]
            }
        ],
        "must_draw": "Major salivary glands with pleomorphic adenoma percentages, and the sites of mucocele and ranula.",
        "viva_questions": [
            "Define pleomorphic adenoma. (Answer: Benign neoplasm of cells able to differentiate to epithelial and mesenchymal cells [TPD4 p975].)",
            "Other name of pleomorphic adenoma? (Answer: Mixed tumor [TPD4 p975].)",
            "Share of pleomorphic adenoma in the parotid? (Answer: 60-65% of its neoplasms [TPD4 p975].)",
            "How many pleomorphic adenomas occur in children? (Answer: 10% [TPD4 p975].)",
            "Two common presentations of pleomorphic adenoma? (Answer: Painless firm mass in the superficial parotid lobe or posterior palatal mucosa [TPD4 p976].)",
            "Who classified it histologically? (Answer: Foote and Frazell, 1954 [TPD4 p976].)",
            "Triad of Sjogren's syndrome? (Answer: Keratoconjunctivitis sicca, xerostomia, rheumatoid arthritis [TPD4 p977].)",
            "Primary Sjogren's syndrome is also called? (Answer: Sicca syndrome [TPD4 p977].)",
            "Positive Schirmer test? (Answer: Less than 5 mm in 5 minutes [TPD4 p977].)",
            "What does Rose Bengal show? (Answer: Corneal keratotic lesions stain pink [TPD4 p977].)",
            "Normal stimulated salivary flow? (Answer: 1 to 1.5 mL/min [TPD4 p978].)",
            "Malignancy in Sjogren's syndrome? (Answer: Lymphoma [TPD4 p977].)",
            "Cause of mucocele in children? (Answer: Trauma, usually lip biting [TOP p686].)",
            "What is a plunging ranula? (Answer: A ranula extending into the neck behind the posterior border of mylohyoid [TOP p687].)",
            "Ranula versus sublingual dermoid? (Answer: Ranula is transilluminant, dermoid is not [TOP p687].)",
            "Commonest salivary inflammation in children? (Answer: Chronic sialadenitis [TOP p695].)",
            "Which parotid fistula heals by itself? (Answer: One from the gland substance; duct fistulas need exploration [TOP p695].)"
        ]
    },
    {
        "id": "path_ch75_mucosal_lesions",
        "title": "Oral Mucosal Lesions: Decision Tree, Lip, Tongue and Cheek",
        "badge": "Long Essay Model",
        "category": "Oral Pathology and Forensics",
        "reading_time": "13 min read",
        "key_points": [
            "Decision tree: surface lesions (white, pigmented, vesicular-ulcerated-erythematous) or soft tissue enlargements (reactive, tumor) (TPD4 Reference, p971).",
            "Hemangioma is a hamartoma; most resolve with age; port-wine stain is permanent (TOP Reference, p686-687).",
            "Fissured tongue: Down's and Melkersson-Rosenthal syndromes (TOP p687).",
            "Macroglossia: cretinism, Down's syndrome, tongue tumors (TOP p687).",
            "Geographic tongue: benign migratory glossitis; loss of filiform papillae (TOP p689).",
            "Riga-Fede disease: ulcer under the tongue from natal or neonatal teeth (TOP p689).",
            "Aphthae: minor under 0.5 cm, heal in 10-14 days; herpetiform 1-2 mm, not viral (TOP p690).",
            "Fordyce granules: ectopic sebaceous glands, appear after 3 years (TOP p690)."
        ],
        "clinical_pearl": "In Riga-Fede disease treat the tooth, not the ulcer. Smooth or cover the edge of a firm tooth; extract one with little or no root, and check the need for vitamin K first (TOP p689-690).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Define cysts and classify the oral mucosal lesions *(TPD4 questionnaire, p982)*.
* **Short Notes (5 Marks each):** (a) Riga-Fede disease; (b) Aphthous ulcers; (c) Hemangioma; (d) Tongue tie; (e) Geographic tongue.
* **Brief Answers (2 Marks each):** (1) Fordyce granules; (2) Frictional keratosis; (3) Lingual thyroid; (4) Cystic hygroma; (5) TUGSE; (6) Types of nevi."""
            },
            {
                "title": "2. Decision Tree: Surface Lesions",
                "content": """*(TPD4 p971, revised 3/08; read from the page image)*

**White**

| Group | Lesions |
| :--- | :--- |
| **Epithelial thickening** | Geographic tongue (erythema migrans), hairy tongue, leukoedema, white sponge nevus, hairy leukoplakia, lichen planus, nicotine stomatitis, hyperkeratosis, epithelial dysplasia, carcinoma in situ, squamous cell carcinoma |
| **Surface debris** | Candidiasis, burn |
| **Subepithelial** | Congenital keratotic cysts, scar, Fordyce granules |

**Pigmented**

| Group | Lesions |
| :--- | :--- |
| **Localized: intravascular** | Hemangioma, varix, Kaposi's sarcoma |
| **Localized: extravasated blood** | Hematoma, ecchymosis, petechiae |
| **Localized: melanocytic** | Oral melanotic macule, nevus, melanoma, ephelis |
| **Localized: tattoo** | Tattoo |
| **Generalized** | Hereditary, Addison's disease, heavy metal ingestion, Peutz-Jeghers syndrome, neurofibromatosis, polyostotic fibrous dysplasia, pregnancy, medication, smoker's melanosis |

**Vesicular-ulcerated-erythematous**

| Group | Lesions |
| :--- | :--- |
| **Hereditary** | Epidermolysis bullosa |
| **Viral** | Herpes simplex (primary, recurrent), herpangina, hand, foot and mouth disease, herpes zoster, infectious mononucleosis, varicella |
| **Autoimmune** | Erosive lichen planus, mucous membrane pemphigoid, pemphigus vulgaris, bullous pemphigoid, lupus erythematosus |
| **Idiopathic** | Aphthous ulcers, erythema multiforme, erythroplasia (epithelial dysplasia, carcinoma in situ, squamous cell carcinoma), medication-induced mucositis, contact stomatitis |
| **Mycotic** | Candidosis |"""
            },
            {
                "title": "3. Decision Tree: Soft Tissue Enlargements",
                "content": """*(TPD4 p971)*

| Group | Lesions |
| :--- | :--- |
| **Reactive** | Parulis or sinus track, periodontal abscess, mucocele (mucous extravasation phenomenon), fibrous hyperplasia, inflammatory papillary hyperplasia, necrotizing sialometaplasia |
| **Benign: epithelial** | Papilloma, verruca vulgaris, condyloma acuminatum |
| **Benign: mesenchymal** | Fibroma (irritation fibroma, epulis fissuratum), peripheral ossifying fibroma, leiomyoma, rhabdomyoma, peripheral giant cell granuloma, hemangioma, lymphangioma, pyogenic granuloma, lipoma, neuroma, neurofibroma, schwannoma, granular cell tumor, congenital epulis |
| **Benign branch: salivary gland** | Pleomorphic adenoma, papillary cystadenoma lymphomatosum, adenoid cystic carcinoma, acinic cell adenocarcinoma, low-grade mucoepidermoid carcinoma, polymorphous low-grade adenocarcinoma, monomorphic adenoma |
| **Cysts** | Gingival cyst of adult, lymphoepithelial cyst, epidermoid or dermoid cyst, thyroglossal tract cyst |
| **Malignant** | Squamous cell carcinoma, verrucous carcinoma, lymphoma, metastatic carcinoma, melanoma, sarcoma, salivary gland adenocarcinoma (adenoid cystic, mucoepidermoid, polymorphous low-grade, acinic cell) |

**Check:** the figure places four salivary carcinomas under the benign branch as well as under malignant. They are malignant *(comment is extra)*."""
            },
            {
                "title": "4. Lip: Neoplasms and Vascular Lesions",
                "content": """*(TOP p686-687, p689)* Mucocele and submucous cyst are in the salivary topic.

* **Benign lip tumor:** usually pleomorphic adenoma, upper lip; also lipoma, papilloma, lymphangioma. Excision biopsy.
* **Malignant:** usually squamous cell carcinoma; very rare in children; outdoor workers; **lower lip 90%**. May arise from benign tumors. Excision + chemotherapy + radiotherapy.

**Hemangioma:** developmental malformation of blood vessels (hamartoma), not a true tumor. Lips, tongue, buccal mucosa, palate. Most **resolve with age**; treat only if they persist.

| Type | Features | Treatment |
| :--- | :--- | :--- |
| **Capillary** | Salmon patch and strawberry angioma disappear; **port-wine stain is permanent** | Wait |
| **Venous (cavernous)** | Many venous channels; may mix with other tissues | Sclerosing agent, laser, excision |
| **Arterial (plexiform)** | Congenital arteriovenous fistula; may **pulsate** (cirsoid aneurysm) | Ligate feeding vessels, with or without excision; embolization |

**Lymphangioma:** congenital anomaly of lymphatics. Capillary: small skin vesicles. Cavernous: lymphatic cysts; in neck or axilla called **cystic hygroma**. Causes **macrocheilia or macroglossia**. Excision, total or subtotal; malignancy extremely rare."""
            },
            {
                "title": "5. Tongue: Developmental Lesions",
                "content": """*(TOP p687, p689)*

| Lesion | Features | Treatment |
| :--- | :--- | :--- |
| **Lingual thyroid** | At the base; may be the **only thyroid tissue**; dysphagia, speech or breathing trouble, bleeding | Thyroxine, radio-iodine ablation, excision |
| **Fissured tongue** | More, deeper, wider fissures; Down's, **Melkersson-Rosenthal**; chronic trauma, vitamin deficiency | - |
| **Microglossia** | Rare; hypoglossia-hypodactylia syndrome | - |
| **Macroglossia** | Commoner; cretinism, Down's (relative), tongue tumors | - |
| **Geographic tongue** (benign migratory glossitis) | Unknown cause; patches without **filiform papillae** heal and appear elsewhere | - |
| **Tongue tie** | Short thick lingual frenum; tongue cannot protrude fully, edges evert, middle heaps up; may affect speech | Divide close to the tongue; close with fine catgut |"""
            },
            {
                "title": "6. Riga-Fede Disease",
                "content": """*(TOP p689-690)* Ulcer on the **ventral tongue** from the sharp edge of **natal or neonatal teeth**. May disturb feeding and nutrition.

**Names:** Cardarelli 1857 (first description); Riga 1881 and Fede 1890 (histology); sublingual growth in infants, sublingual ulcer, sublingual granuloma, reparative lesion. Elzay 1983 (printed "Elzaz"): **TUGSE, traumatic ulcerative granuloma with stromal eosinophilia**: microbes, toxins or foreign protein enter through the ulcer and set off a mast cell-eosinophil reaction.

**Treatment**

1. Remove the **cause**, not the lesion. Early treatment was excision.
2. **Mature tooth (enough root):** save it: smooth the incisal edge, place a rounded composite. Small lesions heal.
3. **Large lesion, or immature tooth** (little or no root, danger of **aspiration**): extract. Evaluate the need for **vitamin K**."""
            },
            {
                "title": "7. Cheek, Papilloma, Nevus and Rhabdomyosarcoma",
                "content": """*(TOP p690, p692)*

* **Fordyce granules:** not a disease; sebaceous gland inclusions, buccal mucosa opposite the first molar; not in infants, appear **after 3 years**, increase at puberty.
* **Frictional keratosis:** sharp tooth, appliance, cheek biting; pale and translucent, then dense, white, rough. Remove the irritant.
* **Papilloma:** floor of mouth, tongue, cheek; single or multiple; **cauliflower** surface; sessile or pedunculated; mostly benign. Excise.
* **Hamartoma of cheek:** "a developmental malformation consisting of a tumour like overgrowth in which tissues of a particular part are arranged haphazardly with an excess of one or more components"; means fault or misfire; may turn malignant with age. Excision, hard as the capsule is poor.
* **Nevus:** plaques or dome-shaped nodules from childhood; palate, facial mucosa, lips, tongue. **Junction, compound, intramucosal, blue, spindle cell.**
* **Rhabdomyosarcoma:** malignancy of embryonic mesenchyme forming skeletal muscle. Silent mass, or fever, anorexia, weight loss. CT, MRI, **open biopsy**. Embryonal, alveolar, pleomorphic, undifferentiated, undetermined. Wide excision, chemotherapy, radiotherapy if needed. **Orbital and superficial** head and neck tumors do better."""
            },
            {
                "title": "8. Aphthous Ulcers",
                "content": """*(TOP p690)*

| Type | Size | Healing |
| :--- | :--- | :--- |
| **Minor** | Under **0.5 cm**; yellow base, red margin; crops, painful | **10-14 days** |
| **Major** | Larger, deeper | Longer; sometimes **scars** |
| **Herpetiform** | **1-2 mm**, multiple | Not caused by herpes simplex virus |

**Treatment:** chlorhexidine mouthwash; local triamcinolone (printed "triaminolane")."""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** which hemangioma never fades? Port-wine stain *(TOP p687)*.
* **Catch question:** what must you check before removing a lingual thyroid? That it is not the only thyroid tissue *(TOP p687; the check is extra)*.
* **Catch question:** are herpetiform ulcers herpetic? No *(TOP p690)*."""
            },
            {
                "title": "10. Must-Draw Diagram: Decision Tree",
                "content": """Draw the **decision tree** from clinical impression to the main groups. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Minor, Major and Herpetiform Aphthae (TOP p690)",
                "headers": ["Feature", "Minor", "Major", "Herpetiform"],
                "rows": [
                    ["Size", "Under 0.5 cm", "Larger, deeper", "1-2 mm"],
                    ["Healing", "10-14 days", "Longer", "Not stated"],
                    ["Scar", "Not stated", "Sometimes", "Not stated"]
                ]
            },
            {
                "title": "Hemangioma versus Lymphangioma (TOP p687-689)",
                "headers": ["Feature", "Hemangioma", "Lymphangioma"],
                "rows": [
                    ["Vessels", "Blood", "Lymph"],
                    ["Types", "Capillary, venous, arterial", "Capillary, cavernous"],
                    ["Course", "Most resolve with age", "Excision"],
                    ["Special form", "Cirsoid aneurysm", "Cystic hygroma"]
                ]
            }
        ],
        "must_draw": "Decision tree for oral mucosal lesions from clinical impression to the main groups.",
        "viva_questions": [
            "Two main branches of the decision tree? (Answer: Surface lesions of oral mucosa and soft tissue enlargements [TPD4 p971].)",
            "Three groups of surface lesions? (Answer: White, pigmented, vesicular-ulcerated-erythematous [TPD4 p971].)",
            "White lesions from surface debris? (Answer: Candidiasis and burn [TPD4 p971].)",
            "Name the reactive enlargements. (Answer: Parulis, periodontal abscess, mucocele, fibrous hyperplasia, inflammatory papillary hyperplasia, necrotizing sialometaplasia [TPD4 p971].)",
            "Is a hemangioma a true tumor? (Answer: No, it is a hamartoma [TOP p686].)",
            "Which capillary hemangioma is permanent? (Answer: Port-wine stain [TOP p687].)",
            "What is a cystic hygroma? (Answer: A cavernous lymphangioma in the neck or axilla [TOP p689].)",
            "Syndromes with fissured tongue? (Answer: Down's and Melkersson-Rosenthal [TOP p687].)",
            "Causes of macroglossia? (Answer: Cretinism, Down's syndrome, tumor of the tongue [TOP p687].)",
            "Other name of geographic tongue? (Answer: Benign migratory glossitis [TOP p689].)",
            "What is Riga-Fede disease? (Answer: Ulceration of the ventral tongue by natal or neonatal teeth [TOP p689].)",
            "What does TUGSE mean? (Answer: Traumatic ulcerative granuloma with stromal eosinophilia [TOP p689].)",
            "Which natal tooth is extracted? (Answer: An immature one with little or no root, because it may be aspirated [TOP p690].)",
            "What are Fordyce granules? (Answer: Sebaceous gland inclusions, mostly in the buccal mucosa [TOP p690].)",
            "Size and healing of minor aphthae? (Answer: Under 0.5 cm, 10 to 14 days [TOP p690].)",
            "Basic types of nevi? (Answer: Junction, compound, intramucosal, blue, spindle cell [TOP p692].)",
            "Which rhabdomyosarcomas have a better prognosis? (Answer: Orbital and superficial head and neck tumors [TOP p690].)"
        ]
    },
    {
        "id": "path_ch75_infections",
        "title": "Viral, Fungal and Bacterial Lesions and Oral Swellings",
        "badge": "Long Essay Model",
        "category": "Oral Pathology and Forensics",
        "reading_time": "9 min read",
        "key_points": [
            "Herpetic stomatitis: HSV type 1; incubation 4-7 days; ulcers with diffuse gingivitis (TOP Reference, p692).",
            "Herpangina: coxsackie or ECHO virus; ulcers of the posterior mouth (TOP p692).",
            "Chickenpox ulcers look like herpes but without gingivitis (TOP p692).",
            "Zoster: varicella-zoster virus latent in the sensory ganglion; unilateral (TOP p692).",
            "Koplik's spots: buccal mucosa in measles; gone in 4-5 days (TOP p693).",
            "Thrush: white plaques wipe off to a red base; nystatin, miconazole (TOP p693).",
            "Hutchinson's triad: tooth hypoplasia, eighth nerve deafness, interstitial keratitis (TOP p694).",
            "Ludwig's angina: sublingual, submental, submandibular, both sides; glottic edema can kill (TOP p694-695)."
        ],
        "clinical_pearl": "In a child with ulcers look at the gingiva and at the back of the mouth. Red swollen gingiva: herpes. Normal gingiva with a rash: chickenpox. Ulcers at the back only: herpangina (TOP p692).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe the viral lesions of the oral cavity in children and their management.
* **Short Notes (5 Marks each):** (a) Thrush *(TOP self-assessment, p696)*; (b) Koplik's spots *(TOP p696)*; (c) Spaces involved in Ludwig's angina *(TOP p696)*; (d) Congenital syphilis; (e) Noma.
* **Brief Answers (2 Marks each):** (1) Which virus causes herpes zoster? *(TOP p696)*; (2) Strawberry tongue; (3) Hutchinson's triad; (4) Congenital epulis; (5) Cellulitis."""
            },
            {
                "title": "2. Viral Lesions",
                "content": """*(TOP p692-693)*

| Disease | Virus | Features | Management |
| :--- | :--- | :--- | :--- |
| **Herpetic stomatitis** | HSV, usually **type 1** | Incubation **4-7 days**; many ulcers, **diffuse gingivitis**, cervical lymphadenitis, fever, malaise, anorexia; poor areas and children | Clinical diagnosis; culture, immunodetection, electron microscopy at times; rising titer confirms. Soft diet, fluids, paracetamol elixir, chlorhexidine |
| **Herpangina** | **Coxsackie or ECHO** | Ulcers of the **posterior mouth**; fever, malaise, anorexia, vomiting; uncommon outbreaks in young children | Clinical; serology; symptomatic |
| **Chickenpox** | **Varicella-zoster** | Ulcers like HSV but **no gingivitis**; rash on face and trunk: papules, vesicles, pustules, scabs in crops; lymphadenitis, fever | Clinical; rising titer; symptomatic. Immunoglobulin or acyclovir if immunocompromised |
| **Herpes zoster (shingles)** | VZV latent in the **sensory ganglion** | **Unilateral** pain, rash, vesicles, then ulcers; elderly or immunocompromised | Clinical; analgesics, acyclovir |
| **Koplik's spots** | **Rubeola** (measles) | Bluish-white irregular lesion with a red margin, buccal mucosa; gone in **4-5 days**; malaise, fever, cough | - |

Primary herpes in full, with doses: see Gingivitis in Children (Chapter 58)."""
            },
            {
                "title": "3. Thrush (Acute Pseudomembranous Candidosis)",
                "content": """*(TOP p693)*

* **Who:** rare in healthy people; healthy **neonates**; antibiotics, corticosteroids (also **inhalers**), xerostomia; HIV, immunosuppression, leukemia, lymphoma, cancer, **diabetes**.
* **Features:** white or creamy plaques that **wipe off to a red base**; posterior upper buccal vestibule and soft palate.
* **Diagnosis:** clinical; **Gram smear for hyphae** or oral rinse. Separate from lichen planus, rarely Koplik's or Fordyce's spots. Find and treat the predisposing cause.
* **Treatment:** **nystatin** suspension or pastilles, amphotericin lozenges, miconazole gel or tablets, fluconazole tablets. Chlorhexidine has some action.

The diagnosis paragraph is printed under herpes zoster on p693, but it describes candidosis. No doses are given."""
            },
            {
                "title": "4. Bacterial Lesions",
                "content": """*(TOP p693-694)*

* **Scarlet fever:** group A beta-hemolytic streptococci. **Strawberry tongue:** white coat with red, swollen fungiform papillae. Fever, headache, tonsillitis, rash, congested palate.
* **Tuberculosis:** oral lesions uncommon: irregular, very painful ulcer of tongue, palate, lips. **Sinus** from cervical lymphadenitis or osteomyelitis: lymphadenitis, periadenitis, cold abscess, collar-stud abscess, sinus; **caseous** discharge. Excise sinus and nodes with full antitubercular therapy.
* **Congenital syphilis:** *Treponema pallidum* from the mother. Frontal bossing, short maxilla, saddle nose, **mulberry molars**, notched incisors. **Hutchinson's triad:** hypoplasia of incisors and molars, **eighth nerve deafness, interstitial keratitis**.
* **Noma:** rapidly spreading **gangrene** in undernourished children; begins as a gingival ulcer, spreads to jaws, lips, cheeks; tissue sloughs. Correct nutrition, antibiotics.
* **Pyogenic granuloma:** TOP refers to periodontal lesions."""
            },
            {
                "title": "5. Intraoral and Extraoral Swellings",
                "content": """*(TOP p694-695)*

* **Ludwig's angina:** **bilateral sublingual, submental and submandibular** involvement, usually **streptococcal**. Cellulitis goes below the deep cervical fascia; **glottic edema** can be fatal. High-dose antibiotics; if it persists, submandibular incision under local anesthesia, open the deep fascia, drain.
* **Epulis (of the newborn):** pink, pedunculated submucosal mass, usually **anterior maxillary ridge**; feeding difficulty, rarely breathing; **females**. Local excision. TPD4's tree lists it as congenital epulis *(p971)*.
* **Cellulitis:** diffuse soft tissue inflammation spreading along tissue spaces and fascial planes by breakdown of **hyaluronic acid** and fibrin; usually dental. Painful firm swelling, lymphadenitis. Antibiotics and removal of the cause."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** thrush or lichen planus? Thrush wipes off *(TOP p693)*.
* **Catch question:** one virus, two diseases? Varicella-zoster: chickenpox and shingles *(TOP p692)*.
* **Catch question:** what kills in Ludwig's angina? Glottic edema *(TOP p695)*."""
            },
            {
                "title": "7. Must-Draw Diagram: Where the Lesion Sits",
                "content": """Draw an **open mouth** and mark herpes (gingiva), herpangina (back), Koplik's spots (cheek), thrush (soft palate) and strawberry tongue. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Herpes, Herpangina and Chickenpox (TOP p692)",
                "headers": ["Feature", "Herpetic stomatitis", "Herpangina", "Chickenpox"],
                "rows": [
                    ["Virus", "HSV type 1", "Coxsackie, ECHO", "Varicella-zoster"],
                    ["Gingivitis", "Diffuse", "Not listed", "Absent"],
                    ["Site", "Whole mouth", "Posterior mouth", "Mouth, face, trunk"],
                    ["Rash", "Not listed", "Not listed", "In crops"]
                ]
            },
            {
                "title": "Ludwig's Angina versus Cellulitis (TOP p694-695)",
                "headers": ["Feature", "Ludwig's angina", "Cellulitis"],
                "rows": [
                    ["Spaces", "Three, both sides", "Any tissue space"],
                    ["Danger", "Glottic edema", "Spread"],
                    ["Treatment", "High-dose antibiotics, drainage", "Antibiotics, remove cause"]
                ]
            }
        ],
        "must_draw": "Open mouth with the sites of herpes, herpangina, Koplik's spots, thrush and strawberry tongue.",
        "viva_questions": [
            "Virus of herpetic stomatitis? (Answer: Herpes simplex, usually type 1 [TOP p692].)",
            "Incubation of herpetic stomatitis? (Answer: 4 to 7 days [TOP p692].)",
            "Viruses of herpangina? (Answer: Coxsackie or ECHO viruses [TOP p692].)",
            "Site of herpangina ulcers? (Answer: Posterior mouth [TOP p692].)",
            "How do chickenpox ulcers differ from herpes? (Answer: No associated gingivitis [TOP p692].)",
            "Which virus causes herpes zoster? (Answer: Varicella-zoster virus latent in the sensory ganglion [TOP p692].)",
            "In which disease are Koplik's spots found? (Answer: Measles (rubeola), on the buccal mucosa [TOP p693].)",
            "What is thrush? (Answer: Acute pseudomembranous candidosis, white plaques that wipe off leaving a red base [TOP p693].)",
            "Drugs for thrush? (Answer: Nystatin, amphotericin, miconazole, fluconazole [TOP p693].)",
            "What is strawberry tongue? (Answer: White coated tongue with red edematous fungiform papillae in scarlet fever [TOP p693].)",
            "Hutchinson's triad? (Answer: Hypoplasia of incisors and molars, eighth nerve deafness, interstitial keratitis [TOP p694].)",
            "Organism of syphilis? (Answer: Treponema pallidum [TOP p694].)",
            "What is noma? (Answer: Rapidly spreading gangrene of oral tissues in undernourished children [TOP p694].)",
            "Spaces in Ludwig's angina? (Answer: Sublingual, submental and submandibular on both sides [TOP p694].)",
            "Cause of death in Ludwig's angina? (Answer: Glottic edema [TOP p695].)",
            "Site of epulis in the newborn? (Answer: Anterior maxillary alveolar ridge [TOP p695].)"
        ]
    }
]
