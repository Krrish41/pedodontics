# -*- coding: utf-8 -*-
"""
Pedodontics Pro - Section 12: Oral Surgical Procedures in Children
Chapter 64: Pediatric Minor Oral Surgery
Sources: TPD4 Reference (4th edition) Ch 64 (PDF p836-843), merged with TOP Reference 10.3
(PDF p483-496). The 3rd edition (TPD Reference, PDF p770-779) has the same clinical content.
Flowcharts (TPD4 p838-840, p842), TOP Table 10.3 (p484) and TOP p488, p490, p496 were read
from page images.

Essay topics:

1. Principles: Surgical Considerations, Flaps, Drainage, Biopsy and Sutures
2. Lesions of the Newborn, Eruption Cyst, Mucocele and Ranula
3. Maxillary Frenectomy and Ankyloglossia
4. Cysts, Supernumerary Teeth and Odontoma
5. Osteomyelitis of the Jaws in Infants and Children
6. Apicoectomy
"""

CHAPTERS = [
    # ------------------------------------------------------------------
    # TOPIC 1
    # ------------------------------------------------------------------
    {
        "id": "surg_ch64_principles_flaps_sutures",
        "title": "Minor Oral Surgery in Children: Considerations, Flaps, Drainage, Biopsy and Sutures",
        "badge": "15-Mark Essay Model",
        "category": "Oral Surgery and Trauma",
        "reading_time": "11 min read",
        "key_points": [
            "Surgery in children is complicated by developing tooth follicles, growth and unvoiced fears (TPD4 Reference, p836).",
            "Condylar injury can restrict growth and cause ankylosis (TPD4 Reference, p836).",
            "Envelope flap: crevicular incision, broad base, releasing incisions at about 100 degrees, whole papilla included, incision lines on sound bone (TOP Reference, p483).",
            "Incise an abscess when the swelling points, that is, becomes a soft fluctuant mass (TOP Reference, p483).",
            "Excisional biopsy: ellipse with its long axis parallel to the muscle pull; specimen in 10 percent formal saline, not water (TOP Reference, p484).",
            "Polyglycolic acid is absorbed in 90 days; surgical gut within 70 days; nylon is non-resorbable (TOP Reference, p484)."
        ],
        "clinical_pearl": "Two follicles and one growth centre are always in the field: plan every incision and bur hole from a radiograph that shows where the unerupted teeth lie.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Principles of minor oral surgery in children, with flap design and suture materials.
* **Short Notes (5 Marks each):** (a) What are the common suture materials used in children? (self-assessment item 1, *TOP Reference, p496*); (b) What are the requirements of flap design? (item 2); (c) What are the indications for incisional biopsy? (item 6); (d) Incision and drainage.
* **Brief Answers (2 Marks each):** (1) Envelope flap; (2) Fixative for a biopsy; (3) When does a swelling "point"? (4) Suture for skin closure; (5) Why sound bone under a suture line?"""
            },
            {
                "title": "2. Special Considerations in Children",
                "content": """*(TPD4 Reference, p836)*

| Consideration | What it is | Why it matters |
| :--- | :--- | :--- |
| **Preoperative evaluation** | Clinical and radiographic; intraoral films, and extraoral if the area extends beyond the dentoalveolar complex | Shows the full field |
| **Behavior** | Social, emotional and psychological status; answer questions in the presence of the parent | Children have many **unvoiced fears** |
| **Growth** | Injury or surgery can disturb growth, development and function | **Condylar injury:** restricted growth, and ankylosis limits function |
| **Developing dentition** | Tooth follicles in both jaws | Standard treatment may need alteration to avoid injuring them |
| **Imaging** | Radiographs, tomography, cone beam computed tomography, 3-D imaging | Presence, absence, location and quality of crown and root development |"""
            },
            {
                "title": "3. Incision and Flap",
                "content": """*(TOP Reference, p483)*
On the buccal side flaps are most commonly of the **envelope** type, and generally **mucoperiosteal**.

### Requirements of Flap Design
| Requirement | How | Why it matters |
| :--- | :--- | :--- |
| Crevicular incision | Around the necks, incising the interdental papillae; along the **ridge** if edentulous | Clean reflection |
| **Broad base** | Two incisions, one at either end, at an obtuse angle of **about 100 degrees** | Good **blood supply** |
| **Complete papilla** in the flap | Position of the releasing incisions | Proper interdental suturing |
| Backed by **bone** | All incision lines at the end of the procedure | Support for healing |
| Palate | Generally **no releasing incisions** | Palatal vessels (reason added) |"""
            },
            {
                "title": "4. Incision and Drainage",
                "content": """*(TOP Reference, p483)*
### Stages of Pain
* Pus confined to hard tissue: dull, boring, **excruciating pressure pain**.
* Pus through the cortical plate: swelling appears and **pain diminishes**.

### Step-by-Step
1. Wait until the swelling **points**: a soft, fluctuant, palpable, localized mass.
2. If hard or indurated: bathe with **saline rinses for 5 minutes every hour** until fluctuant.
3. Anesthetize with a conduction block, or infiltration **around, not in**, the swollen tissue.
4. Spray topical anesthetic such as **ethyl chloride** just before the incision.
5. Quick sharp thrust of the scalpel through the **center** of the mass, down to the solid cortical plate.

Swelling and pain fall dramatically."""
            },
            {
                "title": "5. Biopsy",
                "content": """*(TOP Reference, p483-484)*

| | Incisional | Excisional |
| :--- | :--- | :--- |
| What | Part of the lesion | Whole small lesion in an **ellipse** of tissue |
| Purpose | Confirms a diagnosis | Diagnosis and removal |
| Who | Preferably the surgeon who will treat the lesion; **refer** | Dentist, non-attached mucosa |

### Rules for Excision
1. Long axis of the ellipse **parallel to the muscle pull**.
2. Hold the specimen with a **suture**: crushing makes it useless for histology.
3. Send **all** tissue removed: the lesion is sometimes not what was suspected.
4. Transport in **10 percent formal saline**, not in water.
5. Obviously benign lesions that do not disturb function or cause distress can be left in a young child and removed later."""
            },
            {
                "title": "6. Suture Materials Used in Children (Table 10.3)",
                "content": """*(TOP Reference, p484)*

| Suture | Indications | Size | Needle | Absorption and remarks |
| :--- | :--- | :--- | :--- | :--- |
| **Surgical silk** | General closure of most oral soft tissues; where strength is required | 3/0, 4/0 | Cutting | Degraded by **two years**; braided, not as clean as new material |
| **Surgical gut** | Extraction suture | 3/0 | Cutting | Absorbed within **70 days**; effective strength 2 to 3 days in the mouth |
| **Chromic catgut** | General closure | 4/0 | Taper | "Completely absorbed in two days" (as printed); excellent strength up to **5 days** |
| **Monofilament nylon** | Large flaps 3/0; extra strength as in palate closure 4/0; **skin 6/0** | 3/0, 4/0, 6/0 | Cutting | **Non-resorbable**, 15 to 20 percent degradation; excellent compatibility; very clean |
| **Polyglycolic acid** | Alveolar mucosa; attached gingiva | 4/0; 3/0, 4/0 | Taper; cutting | Absorbed in **90 days**; excellent strength for two weeks; braided, so collects plaque |

[NOTE] **Chromic catgut, print point:** a suture absorbed in two days cannot keep strength for five. The figure is clear on the page and probably a misprint; quote it only "as printed in TOP"."""
            },
            {
                "title": "7. High-Yield Viva Pearls & Rapid Review",
                "content": """* **100 degrees** at the releasing incision *(TOP p483)*.
* **10 percent formal saline**, never water *(TOP p484)*.
* **6/0 nylon** for skin *(TOP p484)*.
* **Catch question:** abscess pain suddenly falls and the face swells. Better or worse? The pus has only perforated the cortical plate *(TOP p483)*.
* **Catch question:** inject into the swelling? No, around it *(TOP p483)*."""
            },
            {
                "title": "8. Must-Draw Diagram: Flap Design",
                "content": """Draw the **envelope flap with two releasing incisions** (broad base, about 100 degrees, whole papilla), beside a **bar chart of suture absorption**. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Resorbable versus Non-resorbable Sutures (TOP p484)",
                "headers": ["Feature", "Resorbable (gut, polyglycolic acid)", "Nylon"],
                "rows": [
                    ["Removal", "Not needed", "Needed"],
                    ["Use", "Mucosa, extraction site", "Large flaps, palate, skin"],
                    ["Cleanliness", "Braided polyglycolic acid collects plaque", "Very clean"]
                ]
            }
        ],
        "must_draw": "Envelope flap with two releasing incisions (broad base, about 100 degrees, whole papilla, on sound bone) beside a bar chart of suture absorption times.",
        "viva_questions": [
            "Why is surgery in a child's jaws complicated? (Answer: Developing tooth follicles and growth can be affected [TPD4 p836].)",
            "What can condylar injury cause? (Answer: Restricted growth and ankylosis [TPD4 p836].)",
            "Which flap is most common buccally? (Answer: Envelope [TOP p483].)",
            "Why should the base be broad? (Answer: To maintain blood supply [TOP p483].)",
            "At what angle are releasing incisions placed? (Answer: About 100 degrees, obtuse [TOP p483].)",
            "Why include the whole papilla? (Answer: Proper interdental suturing [TOP p483].)",
            "Are releasing incisions placed in the palate? (Answer: Generally not [TOP p483].)",
            "When do you incise an abscess? (Answer: When it points: soft, fluctuant, localized [TOP p483].)",
            "What if it is indurated? (Answer: Saline rinses for 5 minutes every hour until fluctuant [TOP p483].)",
            "Which spray is used before incision? (Answer: Ethyl chloride [TOP p483].)",
            "How is the biopsy ellipse oriented? (Answer: Long axis parallel to the muscle pull [TOP p484].)",
            "Why hold the specimen with a suture? (Answer: To avoid crushing it [TOP p484].)",
            "What fluid carries the specimen? (Answer: 10 percent formal saline [TOP p484].)",
            "Which suture is used for skin? (Answer: 6/0 monofilament nylon [TOP p484].)",
            "When is polyglycolic acid absorbed? (Answer: In 90 days [TOP p484].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 2
    # ------------------------------------------------------------------
    {
        "id": "surg_ch64_mucocele_ranula",
        "title": "Lesions of the Newborn, Eruption Cyst, Mucocele and Ranula",
        "badge": "15-Mark Essay Model",
        "category": "Oral Surgery and Trauma",
        "reading_time": "13 min read",
        "key_points": [
            "Epstein's pearls: median palatal raphe, 75 to 80 percent of newborns; dental lamina cysts: crest of the ridge; Bohn's nodules: buccal and lingual ridge (TPD4 Reference, p836-837).",
            "These newborn cysts need no treatment and go within the first 3 months (TPD4 Reference, p837).",
            "Mucocele: the most common benign salivary gland problem in childhood, usually on the lower lip lateral to the midline (TPD4 Reference, p837).",
            "Remove the mucocele with the adjacent minor salivary glands; puncture alone recurs (TPD4 Reference, p837; TOP Reference, p485).",
            "Ranula: a mucocele in the floor of the mouth, between the mylohyoid muscle and the lingual mucosa (TPD4 Reference, p837).",
            "Plunging ranula passes through the mylohyoid and often needs excision of the sublingual gland (TPD4 Reference, p838).",
            "Marsupialization is the best procedure for ranula (TOP Reference, p485); gauze stays 7 to 10 days (TPD4 Reference, p838)."
        ],
        "clinical_pearl": "A mucocele that bursts looks cured and comes back, because the injured gland is still leaking. Whatever the technique, the gland that feeds the cyst has to come out or be sealed off.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Discuss the clinical features and technique of removal of ranula (questionnaire item 2, *TPD4 Reference, p843*). Add mucocele.
* **Short Notes (5 Marks each):** (a) Write a short note on mucocele (item 1, *TPD4 p843*); (b) What is the treatment of ranula? (item 4, *TOP p496*); (c) Why is enucleation contraindicated in ranula? (item 5, *TOP p496*); (d) Lesions of the newborn; (e) Eruption cyst.
* **Brief Answers (2 Marks each):** (1) Epstein's pearls; (2) Bohn's nodules; (3) Plunging ranula; (4) Origin of the word ranula; (5) Ducts of Rivini.

### Formal Verbatim Definitions
> **Mucocele (TPD4):** "An oral mucocele is a cavity of mucus that develops in association with the salivary glands." *(TPD4 Reference, p837)*

> **Ranula (TPD4):** "Ranula is a mucocele in the floor of the mouth." *(TPD4 Reference, p837)*

> **Ranulas (TOP):** "Ranulas are cavities of cyst like nature located in the floor of the mouth." *(TOP Reference, p485)*

> **Eruption cyst (TPD4):** "The eruption cyst is a soft tissue cyst that results from a separation of the dental follicle from the crown of an erupting tooth." *(TPD4 Reference, p837)*

> **Natal and neonatal teeth (TPD4):** "Natal teeth have been defined as those teeth present at birth, and neonatal teeth are those that erupt during the first 30 days of life." *(TPD4 Reference, p837)*"""
            },
            {
                "title": "2. Lesions of the Newborn",
                "content": """*(TPD4 Reference, p836-837)*

| Lesion | Site | Origin |
| :--- | :--- | :--- |
| **Epstein's pearls** | Median palatal raphe; **75 to 80 percent** of newborns | Epithelial remnants trapped along the fusion of the palatal halves |
| **Dental lamina cysts** | **Crests** of the ridges, often bilateral in the first primary molar region | Remnants of the dental lamina |
| **Bohn's nodules** | **Buccal and lingual** aspects of the ridge, away from the midline | Remnants of salivary gland epithelium |
| **Congenital epulis** | Listed by TPD4 without details | |

**Treatment:** none; the cysts usually disappear during the **first 3 months**."""
            },
            {
                "title": "3. Lesions of the Erupting Dentition",
                "content": """* Eruption cyst, eruption hematoma, natal and neonatal teeth; occur throughout childhood with deciduous and permanent teeth *(TPD4 Reference, p837)*.
* Small intraoral **hemangiomas** of the buccal mucosa and alveolar ridge should be considered: usually absent at birth, appearing within the first few months *(TPD4 p837)*.

### Eruption Cyst in TOP *(TOP Reference, p485)*
* **Looks like:** clear or blood tinged, fluid filled mass on the crest of the ridge.
* **Seen with:** natal teeth in the newborn, and erupting deciduous and permanent teeth.
* **Symptoms:** interferes with feeding or bleeds when traumatized; otherwise symptomless.
* **Course:** usually disappears when the tooth erupts.
* **Treatment:** **unroof and drain** if painful, infected or bleeding.
* **Natal and neonatal teeth** are mostly normal primary central incisors: observe; extract only if **extremely mobile**."""
            },
            {
                "title": "4. Mucocele",
                "content": """### Etiology *(TPD4 Reference, p837; TOP Reference, p485)*
| Type | Mechanism | Lining |
| :--- | :--- | :--- |
| **Extravasation** | Trauma ruptures a minor salivary gland duct; mucin leaks into connective tissue, later walled by a fibrous capsule | **Pseudocyst**, no epithelium |
| **Retention** | Duct partly or totally obstructed; saliva collects behind | **True cyst**, duct epithelium |

### Clinical Features *(TPD4 p837)*
* Well circumscribed, **bluish translucent**, fluctuant swelling (TPD4 adds "firm to palpation"); normal to whitish keratinized surface.
* **Lower lip**, usually lateral to the midline; also buccal mucosa, ventral tongue, retromolar region, floor of the mouth.
* Superficial lesions burst, leave shallow ulcers and heal in a few days.

### Technique of Removal
1. Consider the **size**: **unroofing** for larger lesions, **dissection** for moderate ones *(TPD4 p837)*.
2. **Approach A:** elliptical incision around the lesion, then excision *(TOP p485; TPD4 p837)*.
3. **Approach B:** superficial incision over the lesion, tissue separated on either side, lesion excised *(TOP p485)*.
4. Continue in the plane next to the capsule **down to the muscular layer** *(TPD4 p837)*.
5. Remove all marginal and associated **minor salivary glands** *(both books)*.
6. Primary closure; if deep, suture **in layers** to eliminate dead space *(TOP p485)*.

**Sequence in Figs 64.1A to J (p838):** hold the lower lip, place the incision, excise the tissue with a scalpel, inspect the site after excision, place the sutures, examine the excised tissue, review postoperatively. TOP adds that all removed tissue is sent for histology *(TOP p484)*.

### Complications *(TPD4 p837)*
* **Recurrence** is common; plain puncturing recurs *(TOP p485)*.
* Lower lip excision may harm the **labial branches of the mental nerve**."""
            },
            {
                "title": "5. Ranula",
                "content": """### Name and Origin *(TPD4 Reference, p837)*
* From the Latin for **frog**: the raised tongue recalls the look of a frog's tongue.
* Mostly pseudocysts from the deeper part of the **sublingual gland**; may be retention cysts of the **ducts of Rivini** (superficial part) or, less often, of **Wharton's duct**.

### Clinical Features
| Point | Finding | Source |
| :--- | :--- | :--- |
| Presentation | Big swelling in the floor of the mouth, usually with **obstructive symptoms** | TPD4 p843 |
| Infants and toddlers | **Congenital**: dilated ducts | Both |
| Older children | Usually **traumatic** | Both |
| Site | Sublingual space, between the **mylohyoid** and the lingual mucosa | Both |
| Growth | Starts on one side; slow, expansile; overlying tissue paper thin; turns **blue** | TOP p485 |
| **Plunging ranula** | Perforates the mylohyoid into the submental or submandibular space | Both |

**Extent:** hard to judge. Inject a **contrast medium**; take true lateral and postero-anterior views of the mandible for depth and width *(TOP p485)*.

### Treatment
| Lesion | Treatment | Source |
| :--- | :--- | :--- |
| Small | Excision | TPD4 p838 |
| Large | Observe several months until the lining is **mature**, then marsupialize | TPD4 p838 |
| Plunging | Often excision of the **sublingual gland** | TPD4 p838 |
| Any, best procedure | **Marsupialization** | TOP p485 |

**Not advised** *(TOP p485)*: simple incision and drainage **always recurs**; enucleation without rupture is practically impossible because the wall is thin, and once ruptured the lining cannot be followed.

### Marsupialization Step-by-Step (Flowchart) *(TPD4 Reference, p838)*
1. Wait until a distinct fibrous lining develops.
2. Excise the **roof** of the pseudocyst.
3. Drain; identify the mature lining and **suture it to the raw edge of the mucosa**.
4. Explore the floor to its depth for the source of extravasation; **pack with gauze**.
5. Leave the gauze **7 to 10 days**.
6. **Aim:** a foreign body response forms fibrous tissue that seals the leak, and the acini become atrophic.
7. **Identify and cannulate the submandibular duct** during the procedure.
8. This gives free drainage and avoids damage to ducts, sublingual glands, vessels and nerves."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Midline palate** Epstein; **crest** dental lamina; **sides of the ridge** Bohn *(TPD4 p836-837)*.
* **7 to 10 days** of gauze *(TPD4 p838)*.
* **Catch question:** is a mucocele a cyst? The extravasation type is a pseudocyst; the retention type is a true cyst *(TPD4 p837)*.
* **Catch question:** why not enucleate a ranula? The thin wall ruptures and the lining is lost *(TOP p485)*.
* **Catch question:** which duct must be protected? The submandibular (Wharton's) duct *(TPD4 p838)*."""
            },
            {
                "title": "7. Must-Draw Diagram: Mucocele and Ranula",
                "content": """Draw the **elliptical excision of a lower lip mucocele** with its glands, and a **section of the floor of the mouth** with a ranula above the mylohyoid and a plunging extension below it. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Mucocele versus Ranula",
                "headers": ["Feature", "Mucocele", "Ranula"],
                "rows": [
                    ["Site", "Lower lip, lateral to the midline (TPD4 p837)", "Floor of the mouth (TPD4 p837)"],
                    ["Gland", "Minor salivary glands", "Sublingual, less often submandibular"],
                    ["Cause", "Trauma", "Congenital in infants, traumatic later"],
                    ["Treatment", "Excision with adjacent glands", "Marsupialization"],
                    ["Nerve or duct at risk", "Labial branches of the mental nerve", "Submandibular duct"]
                ]
            },
            {
                "title": "Ranula Treatment: TPD4 Reference versus TOP Reference",
                "headers": ["Point", "TPD4 Reference (p837-838)", "TOP Reference (p485)"],
                "rows": [
                    ["Small", "Can be excised", "Enucleation practically impossible"],
                    ["Large", "Observe for months, then marsupialize and pack", "Marsupialize"],
                    ["Plunging", "Excise the sublingual gland", "Described; no separate treatment"]
                ]
            }
        ],
        "must_draw": "Elliptical excision of a lower lip mucocele with its minor glands, beside a section of the floor of the mouth showing a ranula above the mylohyoid and a plunging extension below it.",
        "viva_questions": [
            "Where are Epstein's pearls found? (Answer: Median palatal raphe [TPD4 p836].)",
            "How common are they? (Answer: 75 to 80 percent of newborns [TPD4 p836].)",
            "What do Bohn's nodules arise from? (Answer: Remnants of salivary gland epithelium [TPD4 p837].)",
            "How are newborn cysts treated? (Answer: No treatment; they disappear in the first 3 months [TPD4 p837].)",
            "Define eruption cyst. (Answer: Soft tissue cyst from separation of the dental follicle from the crown of an erupting tooth [TPD4 p837].)",
            "When is an eruption cyst unroofed? (Answer: If painful, infected or bleeding [TOP p485].)",
            "What is the commonest site of a mucocele? (Answer: Lower lip, lateral to the midline [TPD4 p837].)",
            "Which mucocele has an epithelial lining? (Answer: The retention type [TPD4 p837].)",
            "Why does a mucocele recur after puncture? (Answer: The damaged minor gland remains [TOP p485].)",
            "Which nerve is at risk in lower lip excision? (Answer: Labial branches of the mental nerve [TPD4 p837].)",
            "What does ranula mean? (Answer: Frog [TPD4 p837].)",
            "What is a plunging ranula? (Answer: One that perforates the mylohyoid into the submental or submandibular space [TPD4 p838].)",
            "What is the best procedure for ranula? (Answer: Marsupialization [TOP p485].)",
            "How long is the gauze left? (Answer: 7 to 10 days [TPD4 p838].)",
            "How is the extent of a ranula estimated? (Answer: Contrast medium with lateral and postero-anterior views [TOP p485].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 3
    # ------------------------------------------------------------------
    {
        "id": "surg_ch64_frenectomy_ankyloglossia",
        "title": "Maxillary Frenectomy and Ankyloglossia (Tongue-Tie)",
        "badge": "15-Mark Essay Model",
        "category": "Oral Surgery and Trauma",
        "reading_time": "12 min read",
        "key_points": [
            "Frenectomy is complete excision; frenotomy is partial removal or relocation (TPD4 Reference, p839).",
            "The superior labial frenum is a remnant of the tectolabial bands (TPD4 Reference, p838).",
            "Blanching of the interdental or palatal tissue on lip stretching shows an abnormal frenum (TPD4 Reference, p839).",
            "Maxillary frenectomy is usually done after eruption of the permanent canines and lateral incisors (TPD4 Reference, p839).",
            "Excision leaves a bell shaped defect; simple incision alone recurs (TPD4 Reference, p839; TOP Reference, p490).",
            "Ankyloglossia: prevalence 0.1 to 10.7 percent; heart-shaped tongue on protrusion (TPD4 Reference, p840).",
            "Lingual frenectomy: V-shaped defect closed as a Y with 5.0 chromic catgut (TPD4 Reference, p840)."
        ],
        "clinical_pearl": "Close the diastema first when you can. Surgery done after orthodontic closure lets the contracting scar hold the space shut; surgery done too early leaves a scar that can hold it open (second half added).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Explain maxillary frenectomy (questionnaire item 3, *TPD4 Reference, p843*). Describe the clinical implications and management of ankyloglossia (item 4).
* **Short Notes (5 Marks each):** (a) What is a tongue-tie? (item 3, *TOP p496*); (b) Diagnosis of an abnormal frenum; (c) Z-plasty; (d) Timing of frenectomy in midline diastema.
* **Brief Answers (2 Marks each):** (1) Frenectomy versus frenotomy; (2) Blanching test; (3) Tectolabial bands; (4) Heart-shaped tongue; (5) Bell shaped defect.

### Formal Verbatim Definitions
> **Superior labial frenum (TPD4):** "The superior labial frenum is a triangular fold of tissue that originates in the lip and inserts into the attached gingiva at the maxillary midline." *(TPD4 Reference, p838)*

> **Frenectomy and frenotomy (TPD4):** "Frenectomy is the complete excision of the frenum and the term frenotomy indicates a partial removal (relocation)." *(TPD4 Reference, p839)*

> **Ankyloglossia (TPD4):** "Ankyloglossia is a developmental anomaly of the tongue characterized by a prominent lingual frenum attached high on the lingual alveolar ridge, the thick lingual frenum resulting in limitation of tongue movement (partial ankyloglossia) or by the tongue appearing to be fused to the floor of the mouth (total ankyloglossia)." *(TPD4 Reference, p840)*

TOP describes the maxillary labial frenum as a band of **fibroelastic tissue** in the midline whose high attachment may cause the diastema to persist *(TOP Reference, p490)*."""
            },
            {
                "title": "2. Maxillary Frenum: Etiology, Features and Diagnosis",
                "content": """### Etiology *(TPD4 Reference, p839)*
The attachment normally moves **apically** as the alveolar process grows. If this migration fails, an abnormal attachment remains between the central incisors.

### Clinical Features *(TPD4 p839)*
* Prominent frenum: a common finding, a concern mainly with a **diastema**.
* Interference with oral hygiene, esthetics and psychological reasons add to the need for treatment.

### Diagnosis *(TPD4 p839)*
| Sign | What it means |
| :--- | :--- |
| Excessively wide, or attached close to the gingival margin | Abnormal frenum |
| No apparent zone of attached gingiva in the midline | Same |
| **Stretch the lip: movement and ischemia or blanching** of interdental or palatal tissue | Positive test |
| Alveolar process between the incisors **W-shaped or irregular ovoid**, not V-shaped | Hypertrophic frenum with **incomplete fusion of the intermaxillary suture** |"""
            },
            {
                "title": "3. Indications and Timing",
                "content": """### Indications
| TPD4 Reference (p839) | TOP Reference (p490) |
| :--- | :--- |
| Restricts lip movement | Gingival recession |
| Prevents closure of a midline diastema | Diastema formation |
| Prevents mechanical tooth cleansing | Accumulation of debris by reflection and opening of the sulcus |

### Timing with a Midline Diastema *(TPD4 p839)*
1. **Close the space first** orthodontically, then remove the frenum and retain: wound contraction helps retention.
2. **Remove before the end** of active treatment, when the frenum may inhibit closure.

In both, usually **after eruption of the permanent canines and lateral incisors**."""
            },
            {
                "title": "4. Maxillary Frenectomy: Technique",
                "content": """### Simple Frenectomy (Flowchart) *(TPD4 Reference, p839)*
1. Incise across the **base** of the frenum at its attachment to the **incisive papilla**.
2. Dissect down to the **periosteum**.
3. Extend on both sides of the frenum to its attachment on the labial mucosa.
4. Excise the frenum: a **bell shaped defect** results.
5. **Undermine** the wound edges.
6. Close the labial flaps with **5.0 chromic catgut**.
7. The **diamond shaped defect** in the attached gingiva heals by **secondary intention**.

### Z-Plasty *(TPD4 p839)*
Excise the frenum, make **two oblique incisions** down to periosteum, raise the triangular flaps and suture them in a **reverse position** with interrupted sutures.

### TOP Technique *(TOP Reference, p490)*
* **Simple incision** has a high recurrence and is avoided; complete excision is ideal.
* Incision **perpendicular to the frenum in the mucobuccal fold**, extended around it in both directions: bell shaped defect, carried **to the bone**.
* Excise the tissue; deepen the vestibule if it is shallow.
* Suture; a **periodontal pack** may cover the raw surface and is removed after **2 weeks**.

[NOTE] **Depth differs:** TPD4 dissects to periosteum, TOP carries the incision to bone."""
            },
            {
                "title": "5. Ankyloglossia: Features and Surgery",
                "content": """### Diagnosis *(TPD4 Reference, p840)*
Observation and history are sufficient. Short, thick frenum with decreased mobility; **heart-shaped tongue** on protrusion. Prevalence **0.1 to 10.7 percent**.

### Clinical Implications *(TPD4 p840)*
| Area | Effect |
| :--- | :--- |
| Feeding | More **nipple pain** in mothers |
| Speech | Rolling an "r", certain consonants and sounds |
| Function | Discomfort; difficulty licking the lips and cleaning the teeth |
| Periodontium | **Gingival recession** from intense pulling |
| Jaws | Hypothesis: low tongue, maxillary hypodevelopment, mandibular prognathism, **class III** |
| Prosthesis | Dislodges a denture |

### Frenotomy (Flowchart) *(TPD4 p840)*
1. Not much discomfort; "may be performed with anesthesia in children below 1 year of age" (as printed).
2. Stabilize the tongue with **gauze**.
3. Cut with **straight scissors**, one or several cuts.
4. Cut in the **uppermost free part** of the frenum and extend posteriorly **close to the tongue** until mobility is sufficient.
5. Hemostats can be used for hemostasis.

### Frenectomy (Flowchart) *(TPD4 p840)*
1. Cut the frenum from its **alveolar ridge** attachment.
2. Make parallel incisions along the frenum; remove the band.
3. Relieving incisions at the junction of the floor of the mouth and the tongue surface.
4. The defect forms a **"V"**, apex towards the tip of the tongue.
5. Undermine the edges and close as a **"Y"** with **5.0 chromic catgut**.

**Z-plasty** is also shown for the tongue *(Figs 64.4A and B, p840)*. The case in Figs 64.5A to H *(p841)* shows a heart-shaped tongue, high frenal attachment and restricted elevation, then an **elliptical incision** and relief of the attachment, with better elevation and protrusion afterwards.

[NOTE] **Figure references, as printed:** the frenectomy flowchart points to the Z-plasty drawings (Fig. 64.4) and the frenotomy flowchart points to the elliptical incision case (Fig. 64.5). Learn the steps from the flowcharts."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Bell** after maxillary excision, **diamond** in the attached gingiva, **V to Y** under the tongue *(TPD4 p839-840)*.
* **Catch question:** why operate after orthodontic closure? Wound contraction helps retention *(TPD4 p839)*.
* **Catch question:** which teeth should have erupted first? Permanent canines and lateral incisors *(TPD4 p839)*.
* **Catch question:** a W-shaped alveolar process means what? Incomplete fusion of the intermaxillary suture *(TPD4 p839)*.
* **Unsure:** "with anesthesia ... below 1 year" may be a misprint for "without"; the page is clear, so it is quoted as printed *(TPD4 p840)*."""
            },
            {
                "title": "7. Must-Draw Diagram: Two Frenectomies",
                "content": """Draw the **maxillary midline** with the frenum outlined and the bell and diamond shaped defects, beside the **ventral tongue** with a V defect closed as a Y. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Frenotomy versus Frenectomy (TPD4 p839-840)",
                "headers": ["Feature", "Frenotomy", "Frenectomy"],
                "rows": [
                    ["What", "Partial removal, relocation", "Complete excision"],
                    ["Instrument", "Straight scissors", "Scalpel incisions around the frenum"],
                    ["Closure", "Usually none described", "5.0 chromic catgut"],
                    ["Example", "Tongue-tie in an infant", "Diastema frenum; older child with tongue-tie"]
                ]
            }
        ],
        "must_draw": "Maxillary midline with the frenum outlined and the bell and diamond shaped defects, beside the ventral tongue with a V defect closed as a Y.",
        "viva_questions": [
            "Define frenectomy. (Answer: Complete excision of the frenum [TPD4 p839].)",
            "What is frenotomy? (Answer: Partial removal, a relocation [TPD4 p839].)",
            "What is the embryonal origin of the labial frenum? (Answer: Tectolabial bands [TPD4 p838].)",
            "How is an abnormal frenum tested? (Answer: Stretch the lip and look for movement and blanching [TPD4 p839].)",
            "What does a W-shaped alveolar process suggest? (Answer: Incomplete fusion of the intermaxillary suture [TPD4 p839].)",
            "When is maxillary frenectomy done? (Answer: Usually after eruption of permanent canines and lateral incisors [TPD4 p839].)",
            "What advantage comes from operating after space closure? (Answer: Wound contraction helps retention [TPD4 p839].)",
            "What defect results from excision? (Answer: Bell shaped [TPD4 p839; TOP p490].)",
            "How does the attached gingival defect heal? (Answer: Secondary intention [TPD4 p839].)",
            "Why is simple incision avoided? (Answer: High recurrence [TOP p490].)",
            "What is Z-plasty? (Answer: Excision with two oblique incisions and triangular flaps sutured in reverse position [TPD4 p839].)",
            "Define ankyloglossia. (Answer: Developmental anomaly with a prominent lingual frenum attached high on the lingual ridge, limiting tongue movement [TPD4 p840].)",
            "What is its prevalence? (Answer: 0.1 to 10.7 percent [TPD4 p840].)",
            "What shape is the protruded tongue? (Answer: Heart [TPD4 p840].)",
            "How is the lingual frenectomy wound closed? (Answer: V defect closed as a Y with 5.0 chromic catgut [TPD4 p840].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 4
    # ------------------------------------------------------------------
    {
        "id": "surg_ch64_cysts_supernumerary",
        "title": "Jaw Cysts, Supernumerary Teeth and Odontoma in Children",
        "badge": "15-Mark Essay Model",
        "category": "Oral Surgery and Trauma",
        "reading_time": "11 min read",
        "key_points": [
            "Odontogenic cysts in children are mostly dentigerous cysts; canines are involved more often than third molars (TOP Reference, p485-488).",
            "They are usually found when a permanent tooth has not erupted on time (TOP Reference, p488).",
            "Marsupialization opens and drains; enucleation removes the whole lining with primary closure (TOP Reference, p488).",
            "Marsupialize a cyst that is very large, risks fracture or devitalization, or holds a useful tooth (TOP Reference, p488).",
            "Traumatic bone cyst: the most common non-odontogenic cyst in childhood; no epithelial lining (TOP Reference, p488).",
            "A supernumerary tooth is one of the most common reasons for failure of eruption of maxillary incisors (TOP Reference, p490).",
            "SLOB: same direction as the cone is lingual, opposite is buccal (TOP Reference, p490)."
        ],
        "clinical_pearl": "Count the teeth against the calendar. One late incisor beside an erupted twin deserves an occlusal film: a supernumerary, an odontoma or a cyst is the usual reason, and early removal may let the incisor erupt by itself.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Management of odontogenic cysts in children.
* **Short Notes (5 Marks each):** (a) What is marsupialization? (self-assessment item 7, *TOP Reference, p496*); (b) Traumatic bone cyst; (c) Removal of an impacted supernumerary tooth; (d) Odontoma; (e) SLOB rule.
* **Brief Answers (2 Marks each):** (1) Marsupialization versus enucleation; (2) Best radiograph for a deeply impacted tooth with a cyst; (3) Types of odontoma; (4) Lining of a traumatic bone cyst.

### Formal Verbatim Lines
> **Marsupialization (TOP):** "The procedure basically involves removal of a part of the lining, to establish drainage, then the lesion re-epitheliazes after formation of the granulation tissue and shrinks in size. The cyst is then enucleated." *(TOP Reference, p488)*

> **Cyst enucleation (TOP):** "The lesion is removed completely along with all its lining." *(TOP Reference, p488)*"""
            },
            {
                "title": "2. Odontogenic Cysts",
                "content": """### Which Tooth? *(TOP Reference, p485-488)*
| Age | Dentigerous cyst with |
| :--- | :--- |
| Children | **Canines** more often than third molars |
| Late mixed and early permanent dentition | Impacted **premolars** and **12-year molars** |
| Teenagers | Impacted **wisdom teeth** |

Lateral periodontal and residual cysts are rare in childhood.

### Discovery and Radiograph *(TOP p488)*
* Usually found when a permanent tooth has not erupted on time.
* **Radiolucent area with a thin radio-opaque line.**
* A **panoramic** film avoids missing a cyst with a deeply impacted tooth."""
            },
            {
                "title": "3. Marsupialization and Enucleation",
                "content": """*(TOP Reference, p488)*
### Marsupialization
* **Indications:** very large cyst; removal may cause **pathologic fracture**, devitalize adjacent teeth or displace developing teeth; crowns that can serve a useful purpose.
* **Steps:** remove part of the lining; suture the exposed lining to the edge of the mucosa; place **ribbon gauze**; the cavity granulates, re-epithelializes and shrinks; enucleate later.
* **Patient:** must keep the cavity clean and prevent infection.
* A useful tooth is then moved into the arch **orthodontically**.

### Enucleation Step-by-Step
1. Raise a wider **envelope flap** until **sound bone** is reached all around the proposed opening.
2. Expect perforated or thin bone over the cyst; remove excess bone if required.
3. Separate the lining with **bi-angled spoon excavators**.
4. Remove the cyst **in toto**.
5. Check adherence to a **neurovascular bundle** (separates easily) or adjacent teeth.
6. Check **vitality** of adjacent teeth; evaluate the need for apicoectomy and root canal treatment.
7. **Primary closure.**

### Which One?
| Cyst | Treatment |
| :--- | :--- |
| Dentigerous, removable without morbidity | Enucleate and remove the impacted tooth |
| Large dentigerous | Marsupialize: enucleation could destroy nerve and blood supply of adjacent teeth |
| Dentigerous with a useful crown | Marsupialize, then orthodontic eruption |
| **Keratocyst** | Extra care: lining thin and friable, removal may be incomplete. TOP prints a high rate of "occurrence" (read recurrence) |"""
            },
            {
                "title": "4. Traumatic Bone Cyst",
                "content": """*(TOP Reference, p488-490)*

* **Other names:** extravasation bone cyst; progressive hemorrhage bone cavity.
* **Status:** most common **non-odontogenic** cyst in childhood.
* **Etiology:** trauma.
* **Lining:** connective tissue; **no epithelium**.
* **Mechanism:** intraosseous hemorrhage into cancellous tissue, osteoclastic activity and liquefaction of trabeculae; expansion by progressive infiltrating **edema** of the marrow and further resorption.
* **Treatment:** surgical exploration and **curettage to establish fresh bleeding**; pack **gelfoam or bone graft**; primary closure."""
            },
            {
                "title": "5. Supernumerary Tooth",
                "content": """*(TOP Reference, p490)*

* One of the most common reasons for lack of eruption of **maxillary incisors**. The maxillary anterior region is the most common site.
* **Early** removal, before the incisor's root is complete: it may erupt on its own. **Late:** eruption potential is lost and orthodontic traction may be needed.

### Localize First: Parallax or SLOB Rule
Take an IOPA with the cone shifted slightly **distally**:

* object moves the **same** way as the cone: **lingual**;
* object moves the **opposite** way (mesially): **buccal**.

In the maxilla an **occlusal** film is also essential.

### Removal Step-by-Step
1. **Crevicular incision**, buccal or palatal; extend a palatal incision on both sides for access.
2. Palatal flap: the **nasopalatine nerves or vessels** may have to be divided, depending on access.
3. Soft tissue cover only: raising the flap frees the tooth. Bone cover: remove bone, expose, remove.
4. After palatal removal give a **removable appliance** made on a cast, to prevent **hematoma**.

TOP also illustrates an **impacted primary central incisor** exposed after bone removal *(TOP p491)*."""
            },
            {
                "title": "6. Odontoma",
                "content": """*(TOP Reference, p490-493)*

* Most common of the odontogenic tumors; called **composite** because it contains a variety of tissues.
* **Types:** compound and complex.
* **Found:** on a routine radiograph; may obstruct eruption (a maxillary right central incisor in Fig. 10.13, p492).
* **Behavior:** no destruction of adjacent areas; separated from adjacent teeth by a **septum**; well **encapsulated**; sometimes diverges adjacent roots.
* **Treatment:** **enucleation**, with no harm to adjacent teeth.

**Traumatic fibroma:** TOP shows its surgical removal and suturing on the lower left gum, without further text *(TOP p489)*."""
            },
            {
                "title": "7. High-Yield Viva Pearls & Rapid Review",
                "content": """* **SLOB:** Same Lingual, Opposite Buccal *(TOP p490)*.
* **Catch question:** cyst without epithelium? Traumatic bone cyst *(TOP p488)*.
* **Catch question:** key difference in closure? Enucleation is closed primarily; marsupialization stays open *(TOP p488)*.
* **Catch question:** why a plate after palatal surgery? To prevent hematoma *(TOP p490)*."""
            },
            {
                "title": "8. Must-Draw Diagram: Two Operations and SLOB",
                "content": """Draw **marsupialization beside enucleation** of a dentigerous cyst, and the **SLOB rule** with two cone positions. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Marsupialization versus Enucleation (TOP p488)",
                "headers": ["Feature", "Marsupialization", "Enucleation"],
                "rows": [
                    ["Lining", "Part removed, rest sutured to mucosa", "All removed"],
                    ["Closure", "Open, ribbon gauze", "Primary"],
                    ["Best for", "Very large cyst; useful tooth inside", "Cyst removable without morbidity"],
                    ["Patient care", "Must keep the cavity clean", "Little"],
                    ["Stages", "Usually second stage enucleation", "One"]
                ]
            }
        ],
        "must_draw": "Marsupialization beside enucleation of a dentigerous cyst, and the SLOB rule with two cone positions.",
        "viva_questions": [
            "Which tooth is most often involved in a child's dentigerous cyst? (Answer: Canine, more often than the third molar [TOP p485-488].)",
            "How is a dentigerous cyst usually discovered? (Answer: A permanent tooth fails to erupt on time [TOP p488].)",
            "What does it look like on a radiograph? (Answer: Radiolucent area with a thin radio-opaque line [TOP p488].)",
            "What is marsupialization? (Answer: Removal of part of the lining to establish drainage so that the cyst shrinks [TOP p488].)",
            "Give two indications. (Answer: Very large cyst with fracture risk; danger to adjacent or developing teeth [TOP p488].)",
            "How does enucleation differ? (Answer: The whole lining is removed and closed primarily [TOP p488].)",
            "Which instrument separates the lining? (Answer: Bi-angled spoon excavator [TOP p488].)",
            "Why is a keratocyst treated with care? (Answer: Thin, friable lining may be left behind [TOP p488].)",
            "Name the most common non-odontogenic cyst in childhood. (Answer: Traumatic bone cyst [TOP p488].)",
            "What is its lining? (Answer: Connective tissue, no epithelium [TOP p488].)",
            "How is it treated? (Answer: Exploration, curettage to fresh bleeding, gelfoam or bone graft, closure [TOP p490].)",
            "Where are impacted supernumerary teeth most common? (Answer: Maxillary anterior region [TOP p490].)",
            "State the SLOB rule. (Answer: Same direction lingual, opposite buccal [TOP p490].)",
            "What are the two types of odontoma? (Answer: Compound and complex [TOP p490].)",
            "Why does an odontoma enucleate easily? (Answer: It is encapsulated and separated by a septum [TOP p493].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 5
    # ------------------------------------------------------------------
    {
        "id": "surg_ch64_osteomyelitis",
        "title": "Osteomyelitis of the Jaws in Infants and Children",
        "badge": "10-Mark Essay Model",
        "category": "Oral Surgery and Trauma",
        "reading_time": "9 min read",
        "key_points": [
            "Inflammation of the marrow spaces of the spongiosa and the haversian system of the cortex (TOP Reference, p493).",
            "Infants: maxilla more often; adults: mandible (TOP Reference, p493).",
            "Infantile form starts about two weeks after birth; Staphylococcus aureus (TOP Reference, p493).",
            "Infantile signs: edema of the palate and eyelids, proptosis, abscess in the canine fossa (TOP Reference, p493).",
            "In children it may follow measles, diphtheria, chickenpox, typhoid or pertussis (TOP Reference, p494).",
            "Radiographs may be normal for the first ten days (TOP Reference, p494).",
            "Chronic form: sequestrectomy and saucerization (TOP Reference, p494)."
        ],
        "clinical_pearl": "A sick baby with a swollen eye is easily sent to the eye clinic. Look in the mouth: swelling of the palate and the canine fossa points to osteomyelitis of the maxilla.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (10 Marks):** Osteomyelitis of the jaws in children: etiology, features, radiology and treatment.
* **Short Notes (5 Marks each):** (a) Acute osteomyelitis in infants; (b) Chronic osteomyelitis; (c) Radiological picture.
* **Brief Answers (2 Marks each):** (1) Organism; (2) Sequestrum; (3) Saucerization; (4) Exanthemata that precede it.

### Formal Verbatim Definition
> **Osteomyelitis (TOP):** "Osteomyelitis is the inflammation of the soft tissue of the bone marrow spaces of the spongiosa and the haversian system of the cortex." *(TOP Reference, p493)*

* **Site:** maxilla more than mandible in **infants**; mandible more in **adults** *(TOP p493)*.
* TPD4 Ch 64 does not cover osteomyelitis; this topic is from TOP only."""
            },
            {
                "title": "2. Acute Osteomyelitis in Infants",
                "content": """*(TOP Reference, p493)*
Rare; usually starts **two weeks after birth**.

### Etiology
1. **Birth trauma.**
2. Contaminated feeding bottle or unclean nipples of the mother.
3. Hematogenous spread from boils or the umbilicus.

**Organism:** *Staphylococcus aureus*.

### Clinical Features
1. **Sudden onset**: edema of the palate and eyelids with **proptosis**.
2. Induration and swelling of the cheeks; abscess on the alveolar mucosa.
3. Abscess in the **canine fossa**.
4. Multiple fistulas.
5. Sequestra from the **orbital margin** and outer surface of the maxilla; may affect jaw and tooth development.

### Treatment
1. **Intraoral** incision and drainage, to lessen toxemia.
2. Broad spectrum antibiotics.
3. Remove any sequestrum.
4. Nutritious diet and fluid replacement."""
            },
            {
                "title": "3. Acute Osteomyelitis in Children and Adults",
                "content": """*(TOP Reference, p493-494)*
Localized or widespread; necrosis with sequestration or pathological fracture.

### Etiology
| Group | Causes |
| :--- | :--- |
| Dental | Acute dentoalveolar abscess; deep periodontal pockets; **dry socket**; infective cysts and tumors |
| Spread | Acute facial infection and cellulitis; maxillary sinusitis |
| Other | Trauma; mercurial or bismuth stomatitis |
| **In children** | After exanthemata: measles, diphtheria, chickenpox, typhoid or pertussis (as listed) |

### Clinical Features
1. Fever up to **105 F**.
2. Severe neuralgic pain.
3. Offensive halitosis; tooth may be elevated.
4. Mandibular growth affected, with a **midline shift**.
5. Swelling, **unilateral numbness of the lip**, cellulitis; **trismus** if muscles of mastication are involved.
6. Multiple sinuses.
7. Regional nodes enlarged and tender.
8. Pathological fracture in weakened bone.
9. Extensive maxillary disease: proptosis, epiphora, impaired eye movement, even **blindness**.

### Radiological Picture
1. No findings for the **first ten days**.
2. Then multiple small radiolucent patches: broken trabecular pattern.
3. Sequestrum: **radiolucent margin** around the necrosed bone.

### Treatment
1. Incision and drainage.
2. Extract the offending tooth. **Curettage is contraindicated** at this stage.
3. Remove a formed sequestrum.
4. Culture and sensitivity, antibiotics, high protein and multivitamin diet, bed rest."""
            },
            {
                "title": "4. Chronic Osteomyelitis",
                "content": """*(TOP Reference, p494)*

* Usually **secondary** to acute osteomyelitis; **primary** when host resistance is good and virulence is low.
* Less severe: dull boring pain; history of chronic discharge in the mouth or on the face.
* **Sequestration** is common: necrotic bone separates from living bone.
* Localized **sclerosing osteomyelitis** near a tooth apex is common in the younger age group.
* **Treatment:** **sequestrectomy** (removal of the sequestrum) and **saucerization** (removal of the bony cavity).

TOP illustrates osteomyelitis of the mandible treated by curettage *(Fig. 10.14, p493)*; the curettage ban applies to the **acute** stage."""
            },
            {
                "title": "5. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Ten days** of normal radiographs *(TOP p494)*.
* **Two weeks** after birth *(TOP p493)*.
* **Catch question:** curette the socket in acute osteomyelitis? No *(TOP p494)*.
* **Catch question:** numb lip without an injection? Think of osteomyelitis of the mandible *(TOP p494)*."""
            },
            {
                "title": "6. Must-Draw Diagram: Stages and Two Faces",
                "content": """Draw a **time line** from acute infection to sequestrum with the ten day radiographic silence, and a table of **infant versus older child**. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Osteomyelitis: Infant versus Older Child (TOP p493-494)",
                "headers": ["Feature", "Infant", "Older child and adult"],
                "rows": [
                    ["Onset", "About two weeks after birth, sudden", "After infection, trauma or exanthemata"],
                    ["Jaw", "Maxilla", "Mandible in adults"],
                    ["Source", "Birth trauma, feeding, boils, umbilicus", "Abscess, dry socket, sinusitis"],
                    ["Key sign", "Palate and eyelid edema, proptosis", "Numb lip, trismus, sinuses"],
                    ["First treatment", "Intraoral drainage, antibiotics", "Drainage, extraction, no curettage"]
                ]
            }
        ],
        "must_draw": "Time line from acute infection to sequestrum with ten days of normal radiographs, above a comparison of infant (maxilla, eye signs) and older child (mandible, numb lip).",
        "viva_questions": [
            "Define osteomyelitis. (Answer: Inflammation of the soft tissue of the marrow spaces of the spongiosa and the haversian system of the cortex [TOP p493].)",
            "Which jaw is affected in infants? (Answer: Maxilla more often [TOP p493].)",
            "When does the infantile form start? (Answer: About two weeks after birth [TOP p493].)",
            "Which organism is common? (Answer: Staphylococcus aureus [TOP p493].)",
            "Name three infantile causes. (Answer: Birth trauma, contaminated bottle or nipple, spread from boils or umbilicus [TOP p493].)",
            "Which eye sign is seen? (Answer: Proptosis with eyelid edema [TOP p493].)",
            "Where does the infantile abscess collect? (Answer: Canine fossa [TOP p493].)",
            "Which childhood diseases may precede it? (Answer: Measles, diphtheria, chickenpox, typhoid, pertussis [TOP p494].)",
            "How high can the fever go? (Answer: 105 F [TOP p494].)",
            "When do radiographic changes appear? (Answer: Not before about ten days [TOP p494].)",
            "How does a sequestrum look? (Answer: Necrosed bone with a radiolucent margin [TOP p494].)",
            "What is contraindicated in the acute stage? (Answer: Curettage [TOP p494].)",
            "What is saucerization? (Answer: Removal of the bony cavity [TOP p494].)",
            "When is chronic osteomyelitis primary? (Answer: Good host resistance and low virulence [TOP p494].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 6
    # ------------------------------------------------------------------
    {
        "id": "surg_ch64_apicoectomy",
        "title": "Apicoectomy",
        "badge": "10-Mark Essay Model",
        "category": "Oral Surgery and Trauma",
        "reading_time": "9 min read",
        "key_points": [
            "Removal of the apical portion of the root with curettage of the periapical lesion (TPD4 Reference, p841).",
            "Considered when a lesion or discomfort persists after conventional root canal treatment (TOP Reference, p494).",
            "Contraindicated with systemic disease, deep pockets, grade three mobility and uncorrected traumatic occlusion (TPD4 Reference, p842).",
            "Flap extends at least one tooth on either side (TPD4 Reference, p842).",
            "Section less than one-third of the root length (TPD4 Reference, p842).",
            "Seal: hot burnisher (TPD4 Reference, p842) or zinc free amalgam retrofilling (TOP Reference, p496).",
            "Press firmly for 10 minutes after closure (TOP Reference, p496)."
        ],
        "clinical_pearl": "Apicoectomy removes the tip; the seal cures the lesion. A root cut without a sound filling or retrofilling simply gives the bacteria a wider door.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (10 Marks):** Define apicoectomy. Give indications, contraindications and technique.
* **Short Notes (5 Marks each):** (a) Indications and contraindications; (b) Flap design in apicoectomy; (c) Retrofilling materials.
* **Brief Answers (2 Marks each):** (1) Purpose of the bevel; (2) How much root is removed? (3) Ochsenbein-Luebke flap.

### Formal Verbatim Definitions
> **Apicoectomy (TPD4):** "Apicoectomy is the term used for surgery involving the root apex to treat the apical infection. It is the removal of the apical portion of the root and curettage of periapical necrotic, granulomatous, inflammatory or cystic lesions." *(TPD4 Reference, p841)*

> **Apicoectomy (TOP):** "Apicoectomy is the root resection or root amputation." *(TOP Reference, p494)*"""
            },
            {
                "title": "2. Indications and Contraindications",
                "content": """### Indications *(TPD4 Reference, p841-842)*
1. Apical anomalies: intracanal calcifications, dilacerations, open apex.
2. Broken instruments or overfillings.
3. Fracture of the **apical third**.
4. Periapical granuloma or cyst.
5. Draining sinus tract, or a tooth nonresponsive to root canal treatment.
6. Sealer or filling extended beyond the apex.

[NOTE] **Print point:** TPD4 runs items 3 and 4 together ("Fracture of apical-third of the root formation of periapical granuloma or cyst", p841). They are two separate indications, as the 3rd edition lists them *(TPD Reference, p777)*.

### TOP: Two Clinical Situations *(TOP Reference, p494)*
1. **Mechanical problem** during conventional treatment, such as apical discharge or perforation: the untreated apical portion is removed.
2. Unsuccessfully treated **apical accessory canal**: apicoectomy removes it; failure is rare.

### Contraindications *(TPD4 p842)*
1. Systemic diseases.
2. Deep periodontal pockets and **grade three mobility**.
3. Traumatic occlusion that cannot be corrected.
4. Acute infection nonresponsive to treatment."""
            },
            {
                "title": "3. Technique Step-by-Step",
                "content": """### TPD4 Flowchart *(TPD4 Reference, p842)*
1. Asepsis and isolation.
2. Local anesthesia by infiltration.
3. Incision design.
4. Mucoperiosteal flap: **semilunar**, **submarginal (Ochsenbein-Luebke)**, envelope, trapezoidal or triangular; at least **one tooth on either side**.
5. Raise the mucoperiosteum with a periosteal elevator.
6. Retract with a **Langenbeck** or other suitable retractor.
7. Bony window over the apex: mark with **round bur** holes, join with a **straight fissure bur**; protect adjacent roots.
8. Section the tip **horizontally, less than one-third** of the root length.
9. Remove granulation tissue with angulated curettes.
10. Seal the root tip with a **hot burnisher**.
11. Close the flap and suture.

**Case in Figs 64.6A to G (p842):** chronic periapical abscess and subluxation after trauma to 21; access cavity; serosanguineous discharge from the canal; working length, master cone and obturation; apicoectomy with periapical curettage; review at **two weeks**.

### TOP Technique *(TOP Reference, p496)*
1. Complete the root canal filling; decide the level that removes **any unfilled canal** and gives access to the cyst or granuloma.
2. Flap rules: (a) incision sharp and **perpendicular to bone**, for blood supply and tissue mass; (b) **large enough** for access; (c) **beyond the defect**, so the soft tissue rests on healthy bone.
3. Open the defect with a bur or chisel; amputate with a fissured cylindrical bur; enucleate the lesion in total with small curettes.
4. Hemorrhage: pressure, pledgets in **epinephrine**, or crushing bleeding points in bone.
5. Suture with silk or catgut.
6. Firm pressure for **10 minutes**, to avoid hematoma.
7. Postoperative radiograph for future comparison."""
            },
            {
                "title": "4. Bevel and Retrofilling",
                "content": """*(TOP Reference, p496)*

| Point | What it is | Why it matters |
| :--- | :--- | :--- |
| **Bevel** | Cut with a fissure bur such as **#701**: flat, smooth, easily seen surface | Gives access to the apex for **retrograde filling** |
| **Inclination** | Depends mainly on anatomic location and possible extra canals | Visibility is directly proportionate to the inclination |
| **Retrofilling** | **Zinc free amalgam** most commonly used; gutta percha also used with success | Seals the canal |

[NOTE] **Extra, not in either book:** mineral trioxide aggregate (MTA) is widely used today as a retrofilling material. If asked for current practice, say so after quoting the textbook."""
            },
            {
                "title": "5. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Less than one-third** of the root *(TPD4 p842)*.
* **10 minutes** of pressure *(TOP p496)*.
* **Catch question:** purpose of the operation when there is no cyst or perforation? To make a bevel for retrograde filling *(TOP p496)*.
* **Catch question:** when is the root canal filled? Before the resection in both books *(TPD4 p842, Fig. 64.6G; TOP p496)*."""
            },
            {
                "title": "6. Must-Draw Diagram: Apicoectomy in Four Steps",
                "content": """Draw four incisors in sequence: **lesion and filled canal**, **flap and bony window**, **resection and curettage**, **sealed apex and suture**. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Apicoectomy: TPD4 Reference versus TOP Reference",
                "headers": ["Point", "TPD4 Reference (p842)", "TOP Reference (p494-496)"],
                "rows": [
                    ["Level of cut", "Less than one-third of the root", "Enough to remove the unfilled canal"],
                    ["Shape of cut", "Horizontal", "Bevel, inclination varies"],
                    ["Seal", "Hot burnisher", "Zinc free amalgam or gutta percha"],
                    ["Window", "Round bur holes joined by a fissure bur", "Surgical bur or chisel"],
                    ["After closure", "Suture", "Firm pressure 10 minutes, radiograph"]
                ]
            }
        ],
        "must_draw": "Four incisors in sequence: lesion with filled canal, flap with bony window, resection with curettage, sealed apex with sutured flap.",
        "viva_questions": [
            "Define apicoectomy. (Answer: Removal of the apical portion of the root and curettage of the periapical lesion [TPD4 p841].)",
            "Name four indications. (Answer: Broken instrument, apical third fracture, granuloma or cyst, draining sinus or no response to root canal treatment [TPD4 p841].)",
            "Name four contraindications. (Answer: Systemic disease, deep pockets with grade three mobility, uncorrected traumatic occlusion, nonresponsive acute infection [TPD4 p842].)",
            "Which root anomalies are indications? (Answer: Calcified canals, dilaceration, open apex [TPD4 p841].)",
            "What are TOP's two clinical situations? (Answer: A mechanical problem in treatment and an untreated apical accessory canal [TOP p494].)",
            "Name the submarginal flap. (Answer: Ochsenbein-Luebke [TPD4 p842].)",
            "How far does the flap extend? (Answer: At least one tooth on either side [TPD4 p842].)",
            "How is the bony window made? (Answer: Round bur holes joined with a straight fissure bur [TPD4 p842].)",
            "How much root is removed? (Answer: Less than one-third [TPD4 p842].)",
            "How does TPD4 seal the tip? (Answer: Hot burnisher [TPD4 p842].)",
            "Which retrofilling material does TOP name first? (Answer: Zinc free amalgam [TOP p496].)",
            "Why bevel the root? (Answer: Access and visibility for retrograde filling [TOP p496].)",
            "How is bleeding in the bone controlled? (Answer: Pressure, epinephrine pledgets, crushing the bleeding points [TOP p496].)",
            "Why press for 10 minutes after closure? (Answer: To avoid a hematoma [TOP p496].)"
        ]
    }
]
