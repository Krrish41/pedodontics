# -*- coding: utf-8 -*-
"""
Pedodontics Pro - Section 6: Preventive Pedodontics
Chapter 27: Plaque Control in Children
Source: TPD4 Reference Ch 27 (PDF p326-344); checked against the 3rd edition,
TPD Reference Ch 27 (PDF p296-316). TOP Reference has no matching
chapter; its infant and age-wise hygiene advice (6.1, 6.2) is in the module
prev_infant_oral_health_parent_counseling and is cross-referenced here.

Essay topics:
1. Dental Plaque, Methods of Plaque Control and Disclosing Agents
2. Dentifrices
3. Toothbrush: Evolution, Design and Powered Brushes
4. Toothbrushing Techniques, Jenkins Concept and Tongue Cleansing
5. Interdental Cleaning Aids and Oral Irrigation
6. Chemotherapeutic Plaque Control
7. Home Oral Hygiene from Infancy to Adolescence
"""

CHAPTERS = [
    # ------------------------------------------------------------------
    # TOPIC 1: PLAQUE AND DISCLOSING AGENTS
    # ------------------------------------------------------------------
    {
        "id": "prev_ch27_plaque_disclosing_agents",
        "title": "Dental Plaque, Methods of Plaque Control and Disclosing Agents",
        "badge": "Long Essay Model",
        "category": "Preventive Dentistry",
        "reading_time": "7 min read",
        "key_points": [
            "WHO 1978: plaque is a specific but highly variable structural entity from colonization and growth of microorganisms (TPD4 Reference, p326).",
            "Marginal plaque: gingivitis; supragingival and tooth associated subgingival: calculus (TPD4 p326).",
            "Plaque control: removal of plaque and prevention of its accumulation (TPD4 p326).",
            "Mechanical: dentifrice, brush, floss, irrigation, interdental aids; chemical: chlorhexidine, other compounds (TPD4 p326).",
            "Two-tone solution, Block 1975: old plaque blue, new plaque red (TPD4 p327).",
            "Easlick's solution is Bismark brown; Skinner's is diluted tincture of iodine (TPD4 p327)."
        ],
        "clinical_pearl": "Two-tone solution shows habit, not just today's brushing: blue patches are the places the child always misses (TPD4 p327).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Define dental plaque and enumerate the methods of plaque control (*TPD4 questionnaire, p344*).
* **Short Notes (5 Marks each):** (a) Disclosing solutions (*TPD4 questionnaire, p344*); (b) Types of plaque and their disease association; (c) Two-tone disclosing solution.
* **Brief Answers (2 Marks each):** (1) WHO definition of plaque; (2) Plaque control; (3) Skinner's solution; (4) Uses of disclosing agents; (5) Plak light system."""
            },
            {
                "title": "2. Definitions",
                "content": """| Term | Definition (verbatim) | Source |
| :--- | :--- | :--- |
| **Bacterial dental plaque** (WHO 1978) | "a specific but highly variable structural entity resulting from colonization and growth of microorganism consisting of various species and strains embedded on an extracellular matrix." | TPD4 p326 |
| **Dental plaque** | "the nonmineralized microbial accumulation that adheres tenaciously to tooth surfaces, restorations, and prosthetic appliances; shows structural organization with predominance of filamentous forms; and is composed of an organic matrix derived from salivary glycoproteins and extracellular microbial products and cannot be removed by rinsing or water spray." | TPD4 p326 |
| **Plaque control** | "Plaque control is the removal of plaque and the prevention of its accumulation on the teeth and adjacent gingival surfaces." | TPD4 p326 |
| **Disclosing solution** | "It is a preparation in liquid, tablet, or lozenges that contains a dye or other coloring agent used to identify bacterial plaque deposits for instruction, evaluation, and research." | TPD4 p327 |"""
            },
            {
                "title": "3. Types of Plaque and Why They Matter",
                "content": """*(TPD4 Reference, p326)*

Plaque is **supragingival** or **subgingival** by its position on the tooth.

| Region | Associated process |
| :--- | :--- |
| **Marginal plaque** | Prime importance in **gingivitis** |
| **Supragingival** and **tooth associated subgingival** | Critical in **calculus** formation |
| **"Fissure associated" subgingival** | **Soft tissue destruction** |

**Print note:** "fissure associated" is probably meant to be **tissue** associated *(extra: not in the source)*.

* Caries and periodontal disease often begin in **childhood** and have long sequelae, so primary prevention must begin early in life.
* Plaque control is the **key to prevention and successful treatment of periodontal disease**. Removing plaque resolves early gingival inflammation; stopping plaque control brings it back."""
            },
            {
                "title": "4. Methods of Plaque Control",
                "content": """Done by **professional removal**, by **patient-performed hygiene**, or both *(TPD4 p326-327)*.

| Mechanical | Chemical |
| :--- | :--- |
| Dentifrice | Mouthwash |
| Toothbrush | Chlorhexidine |
| Dental floss | Other compounds |
| Oral irrigation | - |
| Interdental cleaning aids | - |"""
            },
            {
                "title": "5. Disclosing Agents",
                "content": """**Indications** *(TPD4 p327)*: patient education; instruction about plaque control; self-assessment by the patient; evaluation of plaque control measures; assessment of the clinician; preparation of plaque indices.

### Formulations *(TPD4 p327; read from page image)*
| Name | Preparation |
| :--- | :--- |
| **Skinner solution** | Diluted tincture of iodine; water 15.0 mL |
| **Iodine preparation** | Iodine crystals 3.3 g; tincture of iodine 21.0 mL; potassium iodide 1.0 g; zinc iodide 1.0 g; distilled water 16.0 mL; glycerin 16.0 mL |
| **Mercurochrome preparation** | Mercurochrome 1.5 g; water 30 mL; oil of peppermint 3 drops; artificial noncalorigenic sweetener |
| **Bismark brown (Easlick's solution)** | Bismark brown 3.0 g; ethyl alcohol 10 mL; glycerin 120 mL; flavoring agent 1 drop |
| **Erythrosine, topical** | Erythrosine 0.8 g; water 100 mL; alcohol (95 percent) 10.0 mL; oil of peppermint 2 drops |
| **Erythrosine, tablet** | FD and C red no. 3, 15.0 mg; sodium chloride 0.747, sodium sucaryl 0.747, calcium stearate 0.975, soluble saccharin 0.186, white oil 0.124 and flavoring 2.239 (all percent) |
| **Two-tone solution** (Block and co-workers, 1975) | FD and C **green no. 3** and **red no. 3**. **Thicker (older) plaque stains blue, thinner (newer) stains red** |
| **Plak light system** (Squillaro and co-workers) | Sodium fluorescein; glycerin 75 percent; FD and C yellow no. 8 |"""
            },
            {
                "title": "6. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** can plaque be rinsed off? No, not by rinsing or water spray *(TPD4 p326)*.
* **Catch question:** two dyes, green and red, but old plaque looks blue *(TPD4 p327)*.
* **Names:** Block two-tone; Easlick Bismark brown; Squillaro Plak light; Skinner iodine *(TPD4 p327)*."""
            },
            {
                "title": "7. Must-Draw Diagram: Plaque Map and Methods",
                "content": """Draw a **tooth in section** with marginal, supragingival and subgingival plaque labelled with the disease each causes, and a **tree** of mechanical and chemical methods. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Mechanical versus Chemical Plaque Control",
                "headers": ["Feature", "Mechanical", "Chemical"],
                "rows": [
                    ["Means (TPD4 p326)", "Brush, floss, irrigation, interdental aids", "Mouthwash, chlorhexidine"],
                    ["Limits", "Needs dexterity (TPD4 p332, p337)", "Staining and taste change (TPD4 p341)"]
                ]
            },
            {
                "title": "Erythrosine versus Two-Tone Solution (TPD4 p327)",
                "headers": ["Feature", "Erythrosine", "Two-tone"],
                "rows": [
                    ["Dye", "FD and C red no. 3", "FD and C green no. 3 and red no. 3"],
                    ["Shows", "Plaque", "Plaque and its age"],
                    ["Color", "Red (extra: dye color)", "Old blue, new red"]
                ]
            }
        ],
        "must_draw": "Tooth in section with marginal, supragingival and subgingival plaque and their disease links, and a tree of mechanical and chemical plaque control.",
        "viva_questions": [
            "Give the WHO definition of plaque. (Answer: A specific but highly variable structural entity resulting from colonization and growth of microorganisms of various species and strains embedded on an extracellular matrix [TPD4 p326].)",
            "What is plaque control? (Answer: Removal of plaque and prevention of its accumulation on teeth and adjacent gingival surfaces [TPD4 p326].)",
            "Can plaque be removed by water spray? (Answer: No [TPD4 p326].)",
            "Which plaque causes gingivitis? (Answer: Marginal plaque [TPD4 p326].)",
            "Which plaque leads to calculus? (Answer: Supragingival and tooth associated subgingival plaque [TPD4 p326].)",
            "List mechanical methods. (Answer: Dentifrice, toothbrush, floss, oral irrigation, interdental cleaning aids [TPD4 p326].)",
            "What is a disclosing solution? (Answer: A liquid, tablet or lozenge with a dye that identifies plaque deposits [TPD4 p326].)",
            "Who introduced the two-tone solution? (Answer: Block and co-workers, 1975 [TPD4 p327].)",
            "Color of old plaque in two-tone solution? (Answer: Blue [TPD4 p327].)",
            "Dyes in two-tone solution? (Answer: FD and C green no. 3 and red no. 3 [TPD4 p327].)",
            "What is Easlick's disclosing solution? (Answer: Bismark brown [TPD4 p327].)",
            "Dye in the Plak light system? (Answer: Sodium fluorescein [TPD4 p327].)",
            "Give uses of disclosing agents. (Answer: Patient education, instruction, self-assessment, evaluation, clinician assessment and plaque indices [TPD4 p327].)"
        ]
    },
    # ------------------------------------------------------------------
    # TOPIC 2: DENTIFRICES
    # ------------------------------------------------------------------
    {
        "id": "prev_ch27_dentifrices",
        "title": "Dentifrices: Composition, Functions and Therapeutic Types",
        "badge": "Short Notes Model",
        "category": "Preventive Dentistry",
        "reading_time": "6 min read",
        "key_points": [
            "Dentifrice: a substance used with a toothbrush to remove bacterial plaque, material alba and debris (TPD4 Reference, p328).",
            "Ebers Papyrus, about 1500 BC; Hippocrates first recommended dentifrices (TPD4 p328).",
            "Three largest parts, 20 to 40 percent each: abrasives, humectants, water (TPD4 p328).",
            "Detergent: sodium lauryl sulphate, 1.2 percent (TPD4 p328).",
            "NaF 0.24 percent = 1100 ppm; MFP 0.76 percent = 1000 ppm (TPD4 p328).",
            "No toothpaste for infants; a small pea-sized portion until the child can expectorate (TPD4 p343)."
        ],
        "clinical_pearl": "The parent should put the paste on the brush. A preschool child usually swallows whatever is placed there (TPD4 p343).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Discuss dentifrices with their composition, functions and use in children.
* **Short Notes (5 Marks each):** (a) What is the composition of a dentifrice? (*TPD4 questionnaire, p344*); (b) Therapeutic dentifrices; (c) Toothpaste for the preschool child.
* **Brief Answers (2 Marks each):** (1) Define dentifrice; (2) Humectants; (3) Detergent in toothpaste; (4) Abrasive versus polishing agent; (5) Binders."""
            },
            {
                "title": "2. Definition and History",
                "content": """> "A dentifrice is a substance used with a toothbrush to remove bacterial plaque, material alba, and debris from the gingiva and teeth for cosmetic and sanitary prevention and therapeutic purposes." *(TPD4 Reference, p328)*

* **Ebers Papyrus**, Egyptian medical manual of about **1500 BC**, mentions dentifrice.
* **Hippocrates** was the first to recommend dentifrices *(TPD4 p328)*."""
            },
            {
                "title": "3. Composition",
                "content": """*(TPD4 Reference, p328; table read from page image)*

| Component | Percent | Use | Example |
| :--- | :--- | :--- | :--- |
| **Detergent** | 1.2 | Lowers surface tension; penetrates and loosens deposits and stains; emulsifies debris; foaming | **Sodium lauryl sulphate** |
| **Cleaning and polishing** | 20-40 | Abrasive cleans; polishing agent gives a smooth, shining surface that resists discoloration and bacterial retention | Calcium carbonate, calcium pyrophosphate, bicalcium phosphate |
| **Binders** | 1-2 | Prevent separation of solid and liquid in storage; stability and consistency | Organic hydrophilic colloids, alginates, magnesium aluminum silicate, colloidal silica |
| **Humectants** | 20-40 | Retain moisture; prevent hardening in air; stabilize | **Glycerin, sorbitol** |
| **Preservatives** | Not given | Prevent bacterial growth; prolong shelf life | Alcohols, formaldehyde, dichlorinated phenols |
| **Sweetener** | 2-3 | Pleasant flavor | Sorbitol, glycerin |
| **Flavoring agent** | 1-15 | Makes it desirable; masks other ingredients | Peppermint, cinnamon, menthol |
| **Therapeutic agent** | 1-2 | Medicinal value | **Fluoride** |
| **Coloring agent** | 2-3 | Attractiveness | Not given |
| **Water** | 20-40 | Main transport medium | - |"""
            },
            {
                "title": "4. Therapeutic Dentifrices",
                "content": """*(TPD4 Reference, p328)*

* Toothpaste is an excellent **delivery system** for therapeutic agents.
* **Caries prevention:** stannous fluoride; **sodium fluoride 0.24 percent (1100 ppm)**; **sodium monofluorophosphate 0.76 percent (1000 ppm)**.
* **Reduction** of tooth sensitivity, calculus, plaque and gingivitis (the box prints "calculus promotion").
* Tooth whitening, for cosmetic effect.

**Print note:** the formula of monofluorophosphate is printed Na2PO4F2; the usual formula is Na2PO3F *(extra: not in the source)*."""
            },
            {
                "title": "5. Use in Children",
                "content": """| Child | Advice | Source |
| :--- | :--- | :--- |
| **Infant** | Toothpaste not necessary: hides the view, and the infant cannot expectorate | TPD4 p343 |
| **Toddler and preschool** | Usually swallows it; repeated large amounts raise systemic fluoride. The **parent** dispenses a **small pea-sized portion** | TPD4 p343 |
| **Early school age** | Can expectorate: **fluoridated dentifrice at each brushing** | TPD4 p343 |
| **Severely disabled** | Foam hides the view and stimulates gagging; may be left out | TPD4 p348 |

For current guideline amounts (smear to 3 years, pea size later) see the Fluorides topics of Chapter 29 *(AAPD Guideline)*."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** which part stops the paste drying? Humectant *(TPD4 p328)*. Which stops it separating? Binder.
* **Catch question:** abrasive or polishing agent? The abrasive cleans; the polishing agent leaves a smooth surface *(TPD4 p328)*.
* **Catch question:** which component carries the others? Water, the main transport medium *(TPD4 p328)*."""
            },
            {
                "title": "7. Must-Draw Diagram: Inside the Tube",
                "content": """Draw a **toothpaste tube cut into bands** in proportion to the components with one example each, and a **three-step strip** of paste use by age. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Binder versus Humectant (TPD4 p328)",
                "headers": ["Feature", "Binder", "Humectant"],
                "rows": [
                    ["Percent", "1-2", "20-40"],
                    ["Job", "Stops solid and liquid separating", "Retains moisture, stops hardening"],
                    ["Example", "Alginate, colloidal silica", "Glycerin, sorbitol"]
                ]
            },
            {
                "title": "Sodium Fluoride versus Monofluorophosphate Paste (TPD4 p328)",
                "headers": ["Feature", "Sodium fluoride", "Monofluorophosphate"],
                "rows": [
                    ["Compound", "0.24 percent", "0.76 percent"],
                    ["Fluoride", "1100 ppm", "1000 ppm"]
                ]
            }
        ],
        "must_draw": "Toothpaste tube in proportional bands with the use and example of each component, and a strip showing paste use in infant, preschool and school child.",
        "viva_questions": [
            "Define a dentifrice. (Answer: A substance used with a toothbrush to remove bacterial plaque, material alba and debris from the gingiva and teeth for cosmetic, sanitary, preventive and therapeutic purposes [TPD4 p328].)",
            "Oldest record of a dentifrice? (Answer: Ebers Papyrus, about 1500 BC [TPD4 p328].)",
            "Who first recommended dentifrices? (Answer: Hippocrates [TPD4 p328].)",
            "Detergent used and its percentage? (Answer: Sodium lauryl sulphate, 1.2 percent [TPD4 p328].)",
            "Percentage of abrasive? (Answer: 20 to 40 [TPD4 p328].)",
            "Name three abrasives. (Answer: Calcium carbonate, calcium pyrophosphate, bicalcium phosphate [TPD4 p328].)",
            "Function of a humectant? (Answer: Retains moisture and prevents hardening on exposure to air [TPD4 p328].)",
            "Function of a binder? (Answer: Prevents separation of solid and liquid ingredients [TPD4 p328].)",
            "Name two preservatives. (Answer: Alcohols and formaldehyde [TPD4 p328].)",
            "Fluoride in 0.24 percent NaF paste? (Answer: 1100 ppm [TPD4 p328].)",
            "Fluoride in 0.76 percent MFP paste? (Answer: 1000 ppm [TPD4 p328].)",
            "Why no toothpaste for an infant? (Answer: It obscures vision and the infant cannot expectorate [TPD4 p343].)",
            "How much paste for a preschool child? (Answer: A small pea-sized portion, dispensed by the parent [TPD4 p343].)"
        ]
    },
    # ------------------------------------------------------------------
    # TOPIC 3: TOOTHBRUSH
    # ------------------------------------------------------------------
    {
        "id": "prev_ch27_toothbrush_powered",
        "title": "Toothbrush: Evolution, Design, ADA Specifications and Powered Brushes",
        "badge": "Long Essay Model",
        "category": "Preventive Dentistry",
        "reading_time": "11 min read",
        "key_points": [
            "Addis 1780 first mass-produced brush; Wadsworth 1857 first patent; DuPont nylon, 24 February 1938 (TPD4 Reference, p329-330).",
            "Woog 1954, Switzerland: first electric toothbrush; Interplak 1987: first rotary action for home use (TPD4 p330).",
            "ADA: length 1-1.25 inch, width 5/16-3/8 inch, 2-4 rows, 5-12 tufts a row, 80-85 bristles a tuft (TPD4 p330).",
            "Head size by age: 15, 19, 22 and 25 mm for 0-2, 2-6, 6-12 and above 12 years (TPD4 p331).",
            "Soft, multitufted, end-rounded nylon is best (TPD4 p330-331).",
            "Powered brush: poor motor skill, handicapped, orthodontic appliances, or anyone who wants it (TPD4 p333).",
            "Ultrasonic: at least 20,000 Hz or 2,400,000 movements a minute; below that, sonic (TPD4 p334)."
        ],
        "clinical_pearl": "For small children choose an oscillating round head that plays music each minute: it is gentle and it times the brushing (TPD4 p333).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Explain the evolution of the toothbrush (*TPD4 questionnaire, p344*) and describe its design.
* **Short Notes (5 Marks each):** (a) Powered toothbrush (*TPD4 questionnaire, p344*); (b) What are the newer modifications of toothbrush? (*TPD4 questionnaire, p344*); (c) ADA specifications of a toothbrush.
* **Brief Answers (2 Marks each):** (1) Parts of a toothbrush; (2) Superbrush; (3) Pulsar; (4) Brush head size by age; (5) Sonic versus ultrasonic."""
            },
            {
                "title": "2. Evolution of the Toothbrush",
                "content": """*(TPD4 Reference, p329-330, p332-333)*

| Date | Event |
| :--- | :--- |
| **3000 BC** | Egyptians use small branches; oral hygiene practiced 5000 years ago; Romans used toothpicks of bone and metal |
| **Tang dynasty, China** | First bristle toothbrush found |
| **1223** | Japanese Zen master Dogen Kigen records monks in China using horse-tail hair on an ox-bone handle |
| **17th century; 1690** | Adopted in Europe; the word "toothbrush" in Anthony Wood's autobiography |
| **1780** | **William Addis**, England, a rag picker jailed in 1770: first mass-produced brush, conceived in prison from a bone and bristles in place of a rag with soot and salt (Wisdom Toothbrushes) |
| **1857** | First patent, **HN Wadsworth**, US 18,653; US mass production only in 1885; bone handle, Siberian boar hair |
| **1900s** | Celluloid replaces bone handles |
| **24 February 1938** | First **nylon** bristle brush, **DuPont** |
| **1954** | First **electric** brush, **Dr Philippe-Guy Woog**, Switzerland (Broxo SA); ran on AC line voltage; for limited motor skill and orthodontic patients |
| **1959 / 1960** | Broxodent in the USA by Squibb (p332 gives 1959, p330 gives 1960) |
| **1961** | General Electric rechargeable cordless brush with a charging stand; bulky; sealed NiCad batteries, so the whole unit was discarded when they failed |
| **1980** | **Reach**, Johnson and Johnson: first specialized design, modified angulation |
| **1987** | **Interplak**, first rotary action electric brush for home use |
| **2000** | Low-price power brushes become popular |
| **January 2003** | Toothbrush voted number one invention, Lemelson-MIT survey |

**Print note:** the timeline credits the bristle brush to China in **1223**, while the text places it in the earlier **Tang dynasty** and uses 1223 for Kigen's record. Page 330 prints natural bristles as coming from "logs"; **hogs** is probably meant *(extra: not in the source)*."""
            },
            {
                "title": "3. Parts and ADA Specifications",
                "content": """| Part *(TPD4 p330)* | What it is |
| :--- | :--- |
| **Handle** | Grasped in the hand |
| **Head** | Working part; tufts of bristles or filaments |
| **Shank** | Connects head and handle |

| ADA specification *(TPD4 p330; read from page image)* | Value |
| :--- | :--- |
| **Length** | 1 to 1.25 inches |
| **Width** | 5/16 to 3/8 inch |
| **Surface area** | 2.54 to 3.2 cm (as printed; square cm is meant) |
| **Rows** | 2 to 4 |
| **Tufts** | 5 to 12 per row |
| **Bristles** | 80 to 85 per tuft |
| **Bristle diameter** | Soft 0.007 inch; medium "0.12" inch; hard 0.014 inch |

**Print note:** medium is probably **0.012 inch**, since it must lie between 0.007 and 0.014.

### Head Size by Age *(TPD4 p331)*
| Age | 0-2 years | 2-6 years | 6-12 years | Above 12 years |
| :--- | :--- | :--- | :--- | :--- |
| **Diameter** | 15 mm | 19 mm | 22 mm | 25 mm |"""
            },
            {
                "title": "4. Bristles and Handles",
                "content": """### Bristle Material *(TPD4 p330-331)*
* **Natural** (hog) or **artificial**, mainly **nylon**. Both remove plaque. Nylon is superior in homogeneity, uniform size, elasticity, resistance to fracture, and repulsion of water and debris.
* **Soft, multitufted nylon** removes more plaque than hard bristles even with more pressure. **End-rounded** filaments abrade gingiva less than those cut across.
* **Rippled** pattern may clean proximal areas better.

| Bristle pattern | Claim |
| :--- | :--- |
| **Block** | Same length, neat block |
| **Wavy or V-shape** | Better contact around adjacent tooth surfaces |
| **Multilevel trim** | Reaches difficult areas |
| **Criss-cross** | Lifts plaque |
| **Cross-action with gum stimulator** | Removes plaque and stimulates gingiva |

| Handle *(TPD4 p331)* | Purpose |
| :--- | :--- |
| **Straight** | Conventional; easier to control |
| **Contra-angle** | Like a dental instrument; reaches difficult areas |
| **Flexible** | Reduces gum injury from excessive force |
| **Grip** | Prevents slipping |"""
            },
            {
                "title": "5. Powered Toothbrush",
                "content": """* Hygiene depends on **technique, motivation, dexterity and perseverance**. Behavior is hard to change, so brush design has the greatest potential for improvement *(TPD4 p332)*.
* **Three motions:** back and forth, circular, elliptical *(TPD4 p333)*.
* **Indications** *(TPD4 p333)*: lack of motor skill; handicapped patients; orthodontic appliances; whosoever wants to use one.
* **Braun Oral-B kids D10:** oscillating round head, no soft tissue damage, plays music at one-minute intervals; most effective in children *(TPD4 p333)*.

| Feature *(TPD4 p333)* | Manual | Powered |
| :--- | :--- | :--- |
| **Brushing duration** | 20-40 sec | 1-3 min |
| **Teeth at a time** | Multiple | One or multiple |
| **Head motion** | Cross and multiple | Minimal |
| **Head speed** | Zero | 1000s/min |
| **Head strokes** | 40-100/min | 10-40/min |
| **Head load** | 150-1000 g | 50-250 g |"""
            },
            {
                "title": "6. Newer Modifications",
                "content": """| Brush | Feature | Source |
| :--- | :--- | :--- |
| **Superbrush** | Three heads clean outer, inner and chewing surfaces together; shortens time; mainly for **disabled children** | TPD4 p333 |
| **Pulsar** (Oral-B) | **Manual** brush with a pulsating chip at the base of the bristles; soft vibration loosens plaque between teeth | TPD4 p333 |
| **Ultrasonic** | At least **20,000 Hz** or 2,400,000 movements a minute; FDA approved ones usually 1.6 MHz (192,000,000 a minute) | TPD4 p334 |
| **Sonic** | Less than that; falls in human hearing, about 20 to 20,000 Hz | TPD4 p334 |
| **Emmident** | Ultrasonic microchip in the head, up to 96 million impulses a minute, with Nano Bubble paste | TPD4 p334 |
| **Chewable** | Miniature molded plastic, used without water, mint or bubblegum; must not be swallowed; disposable | TPD4 p334 |
| **Disposable with paste ball** | Breakable plastic ball of paste on the bristles; no water; for travellers | TPD4 p334 |"""
            },
            {
                "title": "7. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Four names:** Addis brush, Wadsworth patent, DuPont nylon, Woog electric *(TPD4 p329-330)*.
* **Head size:** 15, 19, 22, 25 mm *(TPD4 p331)*.
* **Catch question:** is Pulsar a powered brush? It is described as a manual brush with a pulsating chip *(TPD4 p333)*.
* **Catch question:** which loads the tooth more, manual or powered? Manual, up to 1000 g *(TPD4 p333)*."""
            },
            {
                "title": "8. Must-Draw Diagram: Parts and Head Sizes",
                "content": """Draw a **manual brush** labelled head, shank and handle with the ADA numbers, **four circles** for head size by age, and a short **timeline**. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Manual versus Powered Toothbrush (TPD4 p333)",
                "headers": ["Feature", "Manual", "Powered"],
                "rows": [
                    ["Duration", "20-40 seconds", "1-3 minutes"],
                    ["Load", "150-1000 g", "50-250 g"],
                    ["Strokes", "40-100/min", "10-40/min"],
                    ["Best for", "Children with dexterity", "Poor motor skill, handicapped, orthodontic patients"]
                ]
            },
            {
                "title": "Sonic versus Ultrasonic Brush (TPD4 p334)",
                "headers": ["Feature", "Sonic", "Ultrasonic"],
                "rows": [
                    ["Frequency", "Below 20,000 Hz", "20,000 Hz or more"],
                    ["Movements a minute", "Below 2,400,000", "2,400,000 or more; typically 192,000,000"],
                    ["Hearing", "Within human range", "Above it"]
                ]
            },
            {
                "title": "Natural versus Nylon Bristles (TPD4 p330-331)",
                "headers": ["Feature", "Natural", "Nylon"],
                "rows": [
                    ["Source", "Hog", "Synthetic filament"],
                    ["Plaque removal", "Yes", "Yes"],
                    ["Uniformity, elasticity, water repulsion", "Inferior", "Clearly superior"]
                ]
            }
        ],
        "must_draw": "Manual toothbrush labelled head, shank and handle with ADA values, four circles showing head size by age, and a timeline from Addis to Interplak.",
        "viva_questions": [
            "Who made the first mass-produced toothbrush? (Answer: William Addis, England, 1780 [TPD4 p329].)",
            "Who held the first toothbrush patent? (Answer: HN Wadsworth, 1857 [TPD4 p329].)",
            "When was the first nylon brush sold? (Answer: 24 February 1938, by DuPont [TPD4 p330].)",
            "Who invented the electric toothbrush? (Answer: Dr Philippe-Guy Woog, Switzerland, 1954 [TPD4 p330].)",
            "First rotary action brush for home use? (Answer: Interplak, 1987 [TPD4 p330].)",
            "Parts of a toothbrush? (Answer: Head, shank and handle [TPD4 p330].)",
            "ADA length and width? (Answer: 1 to 1.25 inches and 5/16 to 3/8 inch [TPD4 p330].)",
            "Tufts and bristles by ADA? (Answer: 5 to 12 tufts per row and 80 to 85 bristles per tuft [TPD4 p330].)",
            "Diameter of a soft bristle? (Answer: 0.007 inch [TPD4 p330].)",
            "Head size for a 2 to 6 year old? (Answer: About 19 mm [TPD4 p331].)",
            "Why is nylon preferred? (Answer: Uniform, elastic, resists fracture and repels water and debris [TPD4 p330].)",
            "Indications for a powered brush? (Answer: Poor motor skill, handicap, orthodontic appliances, or choice [TPD4 p333].)",
            "What is a Superbrush? (Answer: Three brush heads that clean outer, inner and chewing surfaces together [TPD4 p333].)",
            "What makes a brush ultrasonic? (Answer: At least 20,000 Hz or 2,400,000 movements a minute [TPD4 p334].)",
            "Three motions of powered brushes? (Answer: Back and forth, circular and elliptical [TPD4 p333].)"
        ]
    },
    # ------------------------------------------------------------------
    # TOPIC 4: BRUSHING TECHNIQUES
    # ------------------------------------------------------------------
    {
        "id": "prev_ch27_brushing_techniques",
        "title": "Toothbrushing Techniques, Jenkins Concept and Tongue Cleansing",
        "badge": "Long Essay Model",
        "category": "Preventive Dentistry",
        "reading_time": "7 min read",
        "key_points": [
            "Six major techniques: Scrub, Bass, Charters, Fones, Roll and Stillman's (TPD4 Reference, p334).",
            "Small children: scrub. Older, with full dexterity: Bass (TPD4 p334, p344).",
            "Bass: bristles apically into the sulcus at 45 degrees, short vibratory strokes (TPD4 p335).",
            "Charters: bristles coronally at 45 degrees; clears interproximal areas; hard to learn (TPD4 p335).",
            "Fones: rotary motion with teeth in occlusion; interproximal areas not cleaned (TPD4 p335).",
            "Jenkins: brush before meals so that saliva can remineralize afterwards (TPD4 p332).",
            "Tongue: sweep forward from the middle, 6 to 8 times (TPD4 p334, p336)."
        ],
        "clinical_pearl": "Teach by hand skill, not by age alone. Scrub is easy and suits the small child; move to Bass only when dexterity is full (TPD4 p334).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Explain various techniques of toothbrushing with special reference to the technique used in children (*TPD4 questionnaire, p344*).
* **Short Notes (5 Marks each):** (a) What is Jenkins concept? (*TPD4 questionnaire, p344*); (b) Bass technique; (c) Tongue cleansing.
* **Brief Answers (2 Marks each):** (1) Best technique for small children; (2) Fones method; (3) Charters method; (4) Difference between Stillman's and modified Stillman's; (5) Why the tongue holds bacteria."""
            },
            {
                "title": "2. The Techniques",
                "content": """*(TPD4 Reference, p335; table read from page image)*

| Method | Bristle placement | Motion | Advantages and disadvantages |
| :--- | :--- | :--- | :--- |
| **Scrub** | Horizontal, on gingival margin | Anterior-posterior scrub, brush horizontal | Easy to learn; **best suited for children** |
| **Bass** | Apical, towards gingiva **into the sulcus at 45 degrees** to the tooth | Short back and forth **vibration**, bristles stay in the sulcus | Cleans cervical area and sulcus; easily learned; good gingival stimulation |
| **Charters** | **Coronally, 45 degrees**; sides of bristles half on teeth, half on gingiva | Small circles with apical movement towards the gingival margin | Hard to learn and position; **clears interproximal**; gingival stimulation |
| **Fones** | Perpendicular to the tooth | Teeth in occlusion, **rotary** motion over both arches and gingival margin | Easy to learn; interproximal areas not cleaned; may cause trauma |
| **Roll** | Apically, parallel to tooth, then over the tooth | Inward pressure, then **roll** the head to sweep bristles over gingiva and tooth | Does not clean sulcus; easy to learn; good gingival stimulation |
| **Stillman's** | Apically at an **oblique angle**; ends rest on gingiva and cervical part | Slight rotary motion, **bristle ends stationary** | Excellent gingival stimulation; moderate dexterity; moderate interproximal cleaning |
| **Modified Stillman's** | Apically at **45 degrees** | Pressure as in Stillman's, but **vibrate and move occlusally** | Good gingival stimulation; cleans interproximal area; easy to master |

### Technique in Children *(TPD4 p334, p344)*
* **Small children: Scrub.** Then **Bass** as they grow and achieve full manual dexterity."""
            },
            {
                "title": "3. When to Brush: Jenkins Concept",
                "content": """*(TPD4 Reference, p332, p344; graph read from page image)*

* Jenkins suggested that brushing **before a meal is optimal**.
* **Reason:** saliva is a good **remineralizing agent**; it neutralizes and buffers the low pH caused by acidic foods and fermentable carbohydrates. Brushing **after** meals may remove saliva and reduce remineralization.
* **Graph 1, brushing before sugar:** plaque pH dips only slightly and stays in the range where **enamel is insoluble**.
* **Graph 2, brushing after sugar:** pH falls to about 4.9, below the line where enamel dissolves, by about 5 minutes. It recovers above the line by about 15 minutes and is back to its starting level by about 30 minutes *(values read from the curve)*."""
            },
            {
                "title": "4. Tongue Cleansing",
                "content": """*(TPD4 Reference, p334, p336)*

* The tongue retains plaque: **fungiform papillae** create elevations and depressions that house debris and microorganisms.
* Brushing it reduces debris, plaque and the number of organisms.

**Method:**

1. Place the head of the tongue brush near the **middle** of the tongue, bristles towards the throat.
2. Extrude the tongue and sweep the brush **forward**.
3. Repeat **6 to 8 times**.
4. Use firm, overlapping scrub strokes from the back of the tongue towards the tip."""
            },
            {
                "title": "5. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Angle and direction:** Bass 45 degrees **apical**; Charters 45 degrees **coronal** *(TPD4 p335)*.
* **Catch question:** which method cleans the sulcus? Bass. Which does not? Roll *(TPD4 p335)*.
* **Catch question:** which is done with teeth closed? Fones *(TPD4 p335)*.
* **Catch question:** six or seven techniques? Six major, plus modified Stillman's in the table *(TPD4 p334-335)*.
* **Linked advice:** TOP names **bedtime** as the ideal time for the parent to brush, because salivary flow slows in sleep *(TOP p228)*."""
            },
            {
                "title": "6. Must-Draw Diagram: Bristle Angles",
                "content": """Draw **tooth and gingiva in section** six times with the brush head and an arrow for each method, and the **two Jenkins pH curves**. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Bass versus Charters (TPD4 p335)",
                "headers": ["Feature", "Bass", "Charters"],
                "rows": [
                    ["Bristles point", "Apically, into the sulcus", "Coronally"],
                    ["Motion", "Short vibration", "Small circles"],
                    ["Cleans best", "Cervical area and sulcus", "Interproximal area"],
                    ["Learning", "Easy", "Hard"]
                ]
            },
            {
                "title": "Scrub versus Fones (TPD4 p335)",
                "headers": ["Feature", "Scrub", "Fones"],
                "rows": [
                    ["Bristles", "Horizontal, on gingival margin", "Perpendicular to the tooth"],
                    ["Motion", "Anterior-posterior", "Rotary, teeth in occlusion"],
                    ["Remark", "Best suited for children", "May cause trauma"]
                ]
            },
            {
                "title": "Stillman's versus Modified Stillman's (TPD4 p335)",
                "headers": ["Feature", "Stillman's", "Modified Stillman's"],
                "rows": [
                    ["Motion", "Slight rotary, bristle ends stationary", "Vibration and occlusal movement"],
                    ["Interproximal cleaning", "Moderate", "Yes"],
                    ["Skill", "Moderate dexterity", "Easy to master"]
                ]
            }
        ],
        "must_draw": "Tooth and gingiva in section showing bristle angle and motion for scrub, Bass, Charters, Fones, roll and Stillman's, with the two Jenkins pH curves.",
        "viva_questions": [
            "Name the six major brushing techniques. (Answer: Scrub, Bass, Charters, Fones, Roll and Stillman's [TPD4 p334].)",
            "Best technique for small children? (Answer: Scrub [TPD4 p334].)",
            "Best technique for older children? (Answer: Bass [TPD4 p344].)",
            "Bristle position in Bass? (Answer: Apically into the sulcus at 45 degrees to the tooth surface [TPD4 p335].)",
            "Bristle direction in Charters? (Answer: Coronally at 45 degrees [TPD4 p335].)",
            "Which method is hard to learn? (Answer: Charters [TPD4 p335].)",
            "Disadvantage of Fones? (Answer: Interproximal areas not cleaned; may cause trauma [TPD4 p335].)",
            "Which method does not clean the sulcus? (Answer: Roll [TPD4 p335].)",
            "Which gives excellent gingival stimulation? (Answer: Stillman's [TPD4 p335].)",
            "How is Stillman's modified? (Answer: Vibration and occlusal movement are added [TPD4 p335].)",
            "State Jenkins concept. (Answer: Brush before meals, so that saliva can buffer and remineralize afterwards [TPD4 p332].)",
            "Why does the tongue harbor bacteria? (Answer: Fungiform papillae create elevations and depressions [TPD4 p334].)",
            "How many strokes for the tongue? (Answer: 6 to 8 [TPD4 p336].)"
        ]
    },
    # ------------------------------------------------------------------
    # TOPIC 5: INTERDENTAL AIDS
    # ------------------------------------------------------------------
    {
        "id": "prev_ch27_interdental_irrigation",
        "title": "Interdental Cleaning Aids and Oral Irrigation",
        "badge": "Long Essay Model",
        "category": "Preventive Dentistry",
        "reading_time": "9 min read",
        "key_points": [
            "Selection depends on the anatomy of the interdental area (TPD4 Reference, p336).",
            "Parmly 1819 inventor of floss; Codman and Shurtleff 1882 commercial silk; Bass 1948 nylon (TPD4 p336).",
            "ADA floss: Type I unbonded, Type II bonded, Type III with a drug (TPD4 p336).",
            "String method 18 inches; circle method 10 to 12 inches (TPD4 p336-338).",
            "Floss goes 2 to 3 mm below the tip of the papilla; never snap it (TPD4 p337).",
            "Interdental brush slightly larger than the embrasure; ISO 16409:2006, sizes 1 to 7 by passage hole diameter (TPD4 p337, p339).",
            "Irrigation is contraindicated in advanced periodontitis, leukemia, AIDS, diabetes and bleeding disorders (TPD4 p339)."
        ],
        "clinical_pearl": "Take extra care with floss around erupting teeth: the col is not keratinized and the epithelium is less firmly attached, so pressure can destroy the attachment (TPD4 p337).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** What are interdental cleaning aids? (*TPD4 questionnaire, p344*) Describe the technique of flossing.
* **Short Notes (5 Marks each):** (a) Dental floss; (b) Interproximal brushes; (c) Oral irrigation.
* **Brief Answers (2 Marks each):** (1) ADA types of floss; (2) Precautions in flossing; (3) Stim-U-Dent; (4) End-tufted brush; (5) Contraindications of irrigation."""
            },
            {
                "title": "2. Dental Floss",
                "content": """The usual interdental aids are **dental floss, interproximal brush, wooden tips, oral irrigation devices, dental tapes and end-tufted brushes** *(TPD4 p336)*.

### History *(TPD4 p336)*
* **1819, Parmly:** first paper; credited as inventor.
* **1882, Codman and "Shurtuff"** (as printed): first commercial floss, silk.
* **1898, Johnson and Johnson:** first patent.
* **1948, Dr Charles C Bass:** nylon superior to silk.

**Size:** 300 to 1500 denier; filaments 2 to 3 denier thick.

### Types *(TPD4 p336)*
* Twisted and nontwisted; bonded and nonbonded (printed "banded"); thin and thick; microfilament and multifilament.

| ADA type | Description |
| :--- | :--- |
| **Type I** | **Unbonded** yarn, no additives |
| **Type II** | **Bonded** yarn, no additives other than a binding or cosmetic agent |
| **Type III** | Bonded or unbonded, with a **drug** for therapeutic use |"""
            },
            {
                "title": "3. Technique of Flossing",
                "content": """### General Application *(TPD4 p337; flowchart read from page image)*
1. In healthy, properly contoured tissue the floss can go **2 to 3 mm below the tip of the papilla** without damage.
2. Hold it firmly in a **diagonal or oblique** position.
3. Guide it past the contact with a **gentle motion**.
4. Control it so that it does not **snap** onto the gingiva.
5. **Maxillary teeth:** over two thumbs, or a thumb and an index finger; rest a finger on the opposite side of the arch as fulcrum. **Mandibular teeth:** two index fingers, one lingual and one facial, with a rest on the opposite side.
6. Pass below the gingival margin, **curve around the tooth**, press, and slide up and down. Loop over the distal of the last tooth and teeth next to edentulous areas.

### String Method *(TPD4 p336-338)*
1. Take **18 inches**; wrap **2 to 3 inches** around the middle finger of each hand. Leave **1 to 2 inches** between thumbs and index fingers. Thumbs direct floss for upper teeth.
2. Index fingers guide it for lower teeth.
3. Use a gentle **zig-zag** motion. Do not snap. Contour around the side of the tooth.
4. Slide up and down and under the gumline; a clean section for each tooth.

### Circle Method *(TPD4 p337, p338; steps read from page image)*
1. Take about **10 to 12 inches**; make a circle, about the size of an **orange**, that fits the fingers without the thumbs.
2. **Double knot** it so that it does not slip; keep the knot to the left of the working area.
3. Place the middle, ring and little fingers of both hands inside and keep it taut.
4. Upper left: left thumb and right index. Upper right: right thumb and left index.
5. Not more than **1 inch** between thumb and index (index fingers only for lower teeth).
6. **C-wrap** each tooth; move up and down **3 to 6 times** until "squeaky" clean, going just below the gum.
7. Move around the circle (counter-clockwise) to a clean area for each tooth.
8. Lower teeth with both index fingers. Do not be quick or vigorous.
9. **Once a day**, before or after brushing, is enough.

**Suggestions:** use a new portion for each surface; floss may be doubled for a wide rubbing surface; **floss holders** make it easier."""
            },
            {
                "title": "4. Precautions and Flossing in Children",
                "content": """*(TPD4 Reference, p337)*

* The **col is not keratinized** and is open to bacterial invasion. Too much pressure, especially with **fine floss**, which tears more easily, can destroy the attachment. This matters most in **children with erupting teeth**, whose epithelium is less firmly attached.
* Do not hold a **long piece** between the fingers for insertion.
* Do not **snap** through the contact.
* **Not all children can floss.** Ability depends on age, manual dexterity and hand-eye coordination."""
            },
            {
                "title": "5. Interproximal, End-Tufted and Wooden Aids",
                "content": """### Interproximal Brushes *(TPD4 p337, p339)*
* Cone shaped brushes on a handle, single-tufted brushes or small conical brushes.
* For **large, irregular or concave** surfaces next to **wide** interdental spaces.
* Insert interproximally; short back and forth strokes.
* Diameter **slightly larger than the embrasure**, so bristles press on the tooth.
* Single-tufted brushes help on the lingual of mandibular molars and premolars, where the tongue impedes a regular brush. The source prints "slightly effective"; **highly** effective is probably meant *(extra: not in the source)*.
* **Shape:** tapered (Christmas tree) or nontapered (bottle neck).
* **ISO 16409:2006**, sizes 1 to 7 by **passage hole diameter (PHD)**.

| Color | Size | Wire | PHD |
| :--- | :--- | :--- | :--- |
| **Pink** | 0 | 0.4 mm | - |
| **Orange** | 1 | 0.45 mm | 0.8 mm or less |
| **Red** | 2 | 0.5 mm | 0.9-1.0 mm |
| **Blue** | 3 | 0.6 mm | 1.1-1.2 mm |
| **Yellow** | 4 | 0.7 mm | 1.3-1.5 mm |
| **Green** | 5 | 0.8 mm | 1.6-1.8 mm |
| **Purple** | 6 | 1.1 mm | More than 1.9 mm |
| **Gray** | 7 | 1.3 mm | - |
| **Black** | 7 | 1.5 mm | - |

### End-Tufted Brush *(TPD4 p339)*
* Cleans along the **gumline**; bristles in a pointed arrow pattern. For crowns, bridgework, crowded teeth and fixed orthodontic appliances.

### Wooden Tips *(TPD4 p339)*
* Soft **triangular** tips such as **Stim-U-Dent**, of bass wood or balsa wood. Moved in and out of the embrasure: remove soft deposit and stimulate gingiva. Limited to **facial** surfaces."""
            },
            {
                "title": "6. Oral Irrigation",
                "content": """*(TPD4 Reference, p339-340)*

* **Definition:** "Irrigation is the targeted application of a pulsated or steady stream of water or other irrigant for a cleansing and therapeutic purpose which can be done by the patient or the clinician."
* Cleans adherent bacteria and debris more effectively than brush and rinse; useful around **orthodontic appliances and fixed prostheses**.
* As an adjunct to brushing it slows plaque and calculus and reduces gingival inflammation.
* **Target:** loosely attached **subgingival** plaque.
* **Contraindications:** advanced periodontitis; leukemia, AIDS, diabetes, bleeding disorders.
* **Tips:** metal or rubber; straight or angulated; standard or specialized.

| Device | Power driven | Nonpower driven |
| :--- | :--- | :--- |
| **Jet** | Intermittent or pulsating | Nonpulsatile, from the household supply |
| **Pressure** | Adjustable dial | Uncontrolled |
| **Tip** | Hand-held, rotates 360 degrees | Hand-held, interchangeable |
| **Subgingival effect** | Good for gingival margin use | Limited |"""
            },
            {
                "title": "7. High-Yield Viva Pearls & Rapid Review",
                "content": """* **18 and 10 to 12 inches:** string and circle methods *(TPD4 p336-338)*.
* **Catch question:** Bass gave a brushing technique and what else? Nylon floss, 1948 *(TPD4 p336)*.
* **Catch question:** small or large interdental brush? Slightly larger than the embrasure *(TPD4 p337)*.
* **Catch question:** can wooden tips be used lingually? No, facial surfaces only *(TPD4 p339)*."""
            },
            {
                "title": "8. Must-Draw Diagram: C-Wrap and Embrasure",
                "content": """Draw **two teeth with floss in a C-shape** below the papilla tip, beside an **aid selection chart** by size of the interdental space, and the **ISO color row**. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "String versus Circle Method of Flossing (TPD4 p336-338)",
                "headers": ["Feature", "String", "Circle"],
                "rows": [
                    ["Length", "18 inches", "10 to 12 inches"],
                    ["Hold", "Wound on middle fingers", "Double-knotted ring, fingers inside"],
                    ["Fresh floss", "Unwind to a clean section", "Rotate the circle counter-clockwise"],
                    ["Free length", "1 to 2 inches", "Not more than 1 inch"]
                ]
            },
            {
                "title": "Interdental Aids by Site",
                "headers": ["Feature", "Floss", "Interproximal brush", "Wooden tip"],
                "rows": [
                    ["Best site", "Proximal contact, normal papilla (TPD4 p337)", "Wide spaces, concave roots (TPD4 p337)", "Embrasure, facial side (TPD4 p339)"],
                    ["Skill", "High; age and dexterity", "Short back and forth strokes", "In and out movement"],
                    ["Caution", "Snapping, thin floss", "Choose slightly larger size", "Facial surfaces only"]
                ]
            }
        ],
        "must_draw": "Two teeth with floss wrapped in a C below the papilla tip, an aid selection chart by interdental space, and the ISO color row of interproximal brushes.",
        "viva_questions": [
            "Who invented dental floss? (Answer: Parmly, 1819 [TPD4 p336].)",
            "Who recommended nylon floss? (Answer: Dr Charles C Bass, 1948 [TPD4 p336].)",
            "Describe ADA Type III floss. (Answer: Bonded or unbonded floss with a drug for therapeutic use [TPD4 p336].)",
            "How much floss for the string method? (Answer: 18 inches [TPD4 p336].)",
            "How far below the papilla tip can floss go? (Answer: 2 to 3 mm in healthy tissue [TPD4 p337].)",
            "Why is the col vulnerable? (Answer: It is not keratinized [TPD4 p337].)",
            "Why is floss risky around erupting teeth? (Answer: The epithelium is less firmly attached [TPD4 p337].)",
            "What decides a child's ability to floss? (Answer: Age, manual dexterity and hand-eye coordination [TPD4 p337].)",
            "Size of interdental brush to choose? (Answer: Slightly larger than the gingival embrasure [TPD4 p337].)",
            "ISO standard for interdental brushes? (Answer: 16409:2006, by passage hole diameter [TPD4 p339].)",
            "Two shapes of interproximal brush? (Answer: Tapered, Christmas tree; nontapered, bottle neck [TPD4 p339].)",
            "Material of wooden tips? (Answer: Bass wood or balsa wood [TPD4 p339].)",
            "Target of oral irrigation? (Answer: Loosely attached subgingival plaque [TPD4 p340].)",
            "Contraindications of irrigation? (Answer: Advanced periodontitis, leukemia, AIDS, diabetes and bleeding disorders [TPD4 p339].)",
            "Disadvantage of nonpower irrigators? (Answer: Uncontrolled pressure and a nonpulsatile jet [TPD4 p340].)"
        ]
    },
    # ------------------------------------------------------------------
    # TOPIC 6: CHEMICAL PLAQUE CONTROL
    # ------------------------------------------------------------------
    {
        "id": "prev_ch27_chemical_plaque_control",
        "title": "Chemotherapeutic Plaque Control: Chlorhexidine and Other Agents",
        "badge": "Long Essay Model",
        "category": "Preventive Dentistry",
        "reading_time": "9 min read",
        "key_points": [
            "Six groups: bisguanides, quaternary ammonium, enzymes, fluoride and inorganic ions, antibiotics, organic compounds (TPD4 Reference, p340).",
            "Chlorhexidine 0.12 to 0.2 percent: cationic bisbiguanide, the positive control for other agents (TPD4 p340-341).",
            "Substantivity: saliva antibacterial up to 5 hours, oral surfaces over 12 hours (TPD4 p341).",
            "Side effects: yellowish stain and altered taste (TPD4 p341).",
            "Listerine: plaque down 20-34 percent, gingivitis 28-34 percent (TPD4 p341).",
            "Cetylpyridinium 0.05 percent leaves its binding sites faster than chlorhexidine (TPD4 p341-342).",
            "Triclosan is nonionic: no stain; added zinc citrate, copolymer or pyrophosphate (TPD4 p342)."
        ],
        "clinical_pearl": "Substantivity, not strength, makes chlorhexidine the standard: cetylpyridinium also binds plaque strongly but lets go sooner, so it works less well (TPD4 p341).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Classify chemotherapeutic plaque control agents and describe chlorhexidine.
* **Short Notes (5 Marks each):** (a) Write a note on chlorhexidine (*TPD4 questionnaire, p344*); (b) Essential oils; (c) Triclosan.
* **Brief Answers (2 Marks each):** (1) Substantivity; (2) Side effects of chlorhexidine; (3) Sanguinarine; (4) Prebrushing rinse; (5) Why cetylpyridinium is weaker than chlorhexidine."""
            },
            {
                "title": "2. Classification",
                "content": """*(TPD4 Reference, p340)*

| Group | Agents |
| :--- | :--- |
| **Bisguanides and related compounds** | Chlorhexidine, alexidine (printed "Alhexidine") |
| **Quaternary ammonium compounds** | Cetylpyridinium |
| **Enzymes** | Dextranase, glucose-amyloglucosidase |
| **Fluoride and inorganic ions** | Stannous fluoride, hydrogen peroxide |
| **Antibiotics** | Penicillin, metronidazole |
| **Organic compounds** | Sanguinarine, menthol/thymol |"""
            },
            {
                "title": "3. Chlorhexidine",
                "content": """*(TPD4 Reference, p340-341)*

* Primary agent for chemical plaque control, used for over two decades; the **positive control** against which others are measured.
* **Nature:** cationic bisbiguanide; broad spectrum; low mammalian toxicity; strong affinity for skin and mucous membrane.
* **Spectrum:** gram-positive and gram-negative bacteria, yeasts, dermatophytes, some lipophilic viruses.
* **Dose effect:** low concentration **bacteriostatic**, high concentration **bactericidal**.

### Antibacterial Action *(flowchart read from page image)*
1. The bacterial cell is **negatively** charged.
2. Cationic chlorhexidine is rapidly attracted and adsorbs to phosphate-containing compounds.
3. The integrity of the cell membrane is altered.
4. It moves to the inner membrane and binds **phospholipids**.
5. The inner membrane becomes more permeable.
6. Low molecular weight components such as **potassium ions** leak out.
7. Antimicrobial action results.

### Anti-Plaque Action (0.12 to 0.2 percent)
Binds to teeth, mucosa, pellicle and saliva. After one rinse **saliva is antibacterial for up to 5 hours**, and it persists on oral surfaces for **over 12 hours**.

1. **Pellicle:** blocks acidic groups on salivary glycoprotein; less protein adsorbs to the tooth.
2. **Adsorption of plaque:** binds the bacterial surface in sublethal amounts.
3. **Formation of plaque:** precipitates agglutination factors in saliva and displaces calcium from the matrix.

> "Substantivity is the ability of an agent to be retained in the oral cavity and slowly released in its active form over an extended period of time." *(TPD4 p341)*

**Disadvantages:** yellowish staining of teeth; alteration in taste."""
            },
            {
                "title": "4. Other Agents",
                "content": """*(TPD4 Reference, p341-342)*

| Agent | Nature and dose | Mechanism | Effect | Adverse effects |
| :--- | :--- | :--- | :--- | :--- |
| **Essential oils (Listerine)** | Oldest mouthwash; thymol, eucalyptol, menthol, methyl salicylate | Cell wall disruption; inhibits bacterial enzymes. Anti-inflammatory, prostaglandin synthetase inhibitor (**Goodson 1985**); free radical scavenger (**Kuehl 1977**), so it should affect leukocyte activity | Plaque 20-34, gingivitis 28-34 percent less | Initial burning, bitter taste |
| **Quaternary ammonium: cetylpyridinium chloride** | Cationic, 0.05 percent; Cepacol 0.05, Scope 0.45 percent (as printed) | Ruptures cell wall, alters cytoplasm. Binds oral tissues less strongly than bisbiguanides; binds plaque and teeth strongly but is **released rapidly** | Less effective than chlorhexidine | Yellow-brown tongue and gingival margin stain, burning, occasional desquamation |
| **Triclosan** | Trichloro-2-hydroxydiphenyl ether (TPD p313: "2-hydroxyl diphenyl ether"); bisphenol; **nonionic** germicide of low toxicity | In dentifrices and rinses. Broad spectrum; inhibits cyclo-oxygenase and lipoxygenase, so less prostaglandin and leukotriene | Anti-inflammatory; binds poorly, so it is combined | **No stain** |
| **Sanguinarine** | Alkaloid of bloodroot, *Sanguinaria canadensis*; extract 0.03 percent (0.01 percent sanguinarine, 0.2 percent zinc chloride) | Not given | Plaque 17-42, gingivitis 18-57 percent less | Initial burning |
| **Propolis** (printed "Propoile") | Bee product: wax, plant extracts; flavones, flavanones, flavonols | Not given | Very low clinical effectiveness but significant plaque inhibition | Not given |
| **Stannous fluoride** | Aqueous gel; **0.04 percent** most effective (as printed); once or twice daily | Interferes with bacterial synthesis, metabolism and aggregation | Also lowers enamel solubility, aids mineralization | Not given in this chapter |
| **Prebrushing rinse (PLAX)** | Sodium benzoate with a soapy agent | Surfactant action on plaque | **Not approved by the ADA** | Not given |

### Triclosan Combinations *(TPD4 p342)*
* **Zinc citrate:** more anti-plaque action.
* **Copolymer of methoxyethylene and maleic acid:** longer retention.
* **Pyrophosphates:** less calculus.

**Print note:** Scope is printed as 0.45 percent, nine times Cepacol; 0.045 percent may be meant *(extra: not in the source)*."""
            },
            {
                "title": "5. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Cation meets anion:** positive chlorhexidine, negative bacterial wall *(TPD4 p341)*.
* **5 and 12 hours:** saliva and surfaces *(TPD4 p341)*.
* **Catch question:** which agent does not stain, and why? Triclosan; it is nonionic *(TPD4 p342)*.
* **Catch question:** oldest mouthwash? Essential oils, Listerine *(TPD4 p341)*.
* **Disabled child:** apply chlorhexidine by **spray or swab** when rinsing is not possible *(TPD4 p349)*."""
            },
            {
                "title": "6. Must-Draw Diagram: Chlorhexidine on the Cell",
                "content": """Draw a **bacterial cell** with a negative wall, positive chlorhexidine molecules, damaged membrane and escaping potassium ions, and a **bar** of 5 and 12 hour persistence. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Chlorhexidine versus Cetylpyridinium versus Triclosan (TPD4 p341-342)",
                "headers": ["Feature", "Chlorhexidine", "Cetylpyridinium", "Triclosan"],
                "rows": [
                    ["Charge", "Cationic", "Cationic", "Nonionic"],
                    ["Strength", "0.12-0.2 percent", "0.05 percent", "Not given"],
                    ["Substantivity", "High, over 12 hours", "Released rapidly", "Poor alone; copolymer helps"],
                    ["Stain", "Yellowish teeth", "Yellow-brown tongue and margins", "None"]
                ]
            },
            {
                "title": "Essential Oils versus Sanguinarine (TPD4 p341-342)",
                "headers": ["Feature", "Essential oils", "Sanguinarine"],
                "rows": [
                    ["Source", "Thymol, eucalyptol, menthol, methyl salicylate", "Bloodroot plant alkaloid"],
                    ["Plaque reduction", "20-34 percent", "17-42 percent"],
                    ["Gingivitis reduction", "28-34 percent", "18-57 percent"],
                    ["Side effect", "Burning, bitter taste", "Burning at first use"]
                ]
            }
        ],
        "must_draw": "Bacterial cell showing attraction of cationic chlorhexidine, membrane damage and potassium leakage, with a bar for 5-hour salivary and 12-hour surface persistence.",
        "viva_questions": [
            "Classify chemical plaque control agents. (Answer: Bisguanides, quaternary ammonium compounds, enzymes, fluoride and inorganic ions, antibiotics and organic compounds [TPD4 p340].)",
            "What is chlorhexidine chemically? (Answer: A cationic bisbiguanide [TPD4 p340].)",
            "Concentration in mouth rinse? (Answer: 0.12 to 0.2 percent [TPD4 p341].)",
            "Define substantivity. (Answer: Ability to be retained in the oral cavity and slowly released in active form over an extended period [TPD4 p341].)",
            "How long is saliva antibacterial after one rinse? (Answer: Up to 5 hours [TPD4 p341].)",
            "Persistence on oral surfaces? (Answer: Over 12 hours [TPD4 p341].)",
            "What leaks from the bacterial cell? (Answer: Low molecular weight components such as potassium ions [TPD4 p341].)",
            "Is chlorhexidine bacteriostatic or bactericidal? (Answer: Static at low and cidal at high concentration [TPD4 p341].)",
            "Side effects of chlorhexidine? (Answer: Yellowish staining and altered taste [TPD4 p341].)",
            "Constituents of Listerine? (Answer: Thymol, eucalyptol, menthol and methyl salicylate [TPD4 p341].)",
            "Why is cetylpyridinium less effective? (Answer: It is released from its binding sites more rapidly [TPD4 p341].)",
            "Why does triclosan not stain? (Answer: It is nonionic, unlike cationic agents [TPD4 p342].)",
            "Source of sanguinarine? (Answer: Bloodroot, Sanguinaria canadensis [TPD4 p342].)",
            "Most effective stannous fluoride strength for plaque? (Answer: 0.04 percent [TPD4 p342].)",
            "Name a prebrushing rinse. (Answer: PLAX, sodium benzoate; not ADA approved [TPD4 p342].)"
        ]
    },
    # ------------------------------------------------------------------
    # TOPIC 7: HOME ORAL HYGIENE
    # ------------------------------------------------------------------
    {
        "id": "prev_ch27_home_hygiene_by_age",
        "title": "Guidelines for Home Oral Hygiene from Infancy to Adolescence",
        "badge": "Long Essay Model",
        "category": "Preventive Dentistry",
        "reading_time": "7 min read",
        "key_points": [
            "Prenatal counseling: parents are more open to advice than at any other time (TPD4 Reference, p342).",
            "Infant: clean from the eruption of the first tooth, damp cloth or gauze, once a day, no paste (TPD4 p342-343). TOP: from the first week (TOP Reference, p222).",
            "Toddler: parent totally responsible; thorough plaque removal at least once a day; floss contacts (TPD4 p343).",
            "Early school age: child tries, parent completes each evening; fluoride paste (TPD4 p343).",
            "Preadolescent: coordination by 10 or 11 years (TPD4 p343).",
            "Adolescent: skill present, motivation may be lacking (TPD4 p343)."
        ],
        "clinical_pearl": "For a toddler use the knee-to-knee position: parents face each other with the child supine on their knees; one brushes and the other stabilizes (TPD4 p343).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** What are the guidelines of home oral hygiene for children from infancy to adolescence? (*TPD4 questionnaire, p344*)
* **Short Notes (5 Marks each):** (a) Oral hygiene of the infant; (b) Role of the parent in a toddler's plaque control; (c) Prenatal counseling.
* **Brief Answers (2 Marks each):** (1) When to start cleaning; (2) Knee-to-knee position; (3) Amount of paste for a preschool child; (4) Disclosing agents at school age; (5) Problem in adolescents."""
            },
            {
                "title": "2. Prenatal Counseling and Infant",
                "content": """### Prenatal Counseling *(TPD4 p342)*
* Goal: **education**. Teach parents, before birth, to provide an environment for lifelong oral health habits.
* Effective because parents are **more open to health information** now than at any other time.

### The Infant *(TPD4 p342-343)*
1. Begin **by the time the first tooth erupts**.
2. Wrap a **damp washcloth or gauze** around the index finger; clean teeth and gum pads **once a day**.
3. As more teeth erupt, use a **small soft toothbrush**.
4. **No toothpaste:** it hides the view and the infant cannot expectorate.
5. Give secure physical support with slow, careful movements.
6. **Position:** cuddle the infant in one arm, with one of the child's arms slipped around the parent's back; stabilize with one hand and work with the other.

**Answer:** wipe the gum pads **daily from birth**. TOP starts gum pad cleaning **within the first week of birth, twice a day** *(TOP p222)*."""
            },
            {
                "title": "3. The Toddler and Preschool Child",
                "content": """*(TPD4 Reference, p343)*

* The parent is **totally responsible**, as for the infant. A specific **routine** is convenient and builds habits.
* Brush **systematically**: begin in one area and progress in order, with a dampened, soft bristled brush. **Floss** where adjacent teeth are in contact.
* Let the child **attempt** brushing, but the effort will be inadequate: the parent does a thorough removal **at least once a day**.
* **Position:** parents face each other with the child **supine on their knees**; one brushes, the other stabilizes.
* **Paste:** the preschool child usually swallows it. Repeated large amounts raise systemic fluoride, so the **parent dispenses a small pea-sized portion** until the child can expectorate."""
            },
            {
                "title": "4. School Age to Adolescence",
                "content": """*(TPD4 Reference, p343)*

| Stage | Child | Parent and dentist |
| :--- | :--- | :--- |
| **Early school age** | Developing skill; attempts brushing and flossing; can expectorate, so fluoridated paste at each brushing | Major responsibility: thorough plaque removal **each evening before bed**. **Disclosing agents** show where to improve; praise success; reinforce office instructions |
| **Preadolescent** | Takes more responsibility; by **10 or 11 years** often coordinated enough for effective brushing and flossing | Instruction in proper technique; adult supervision *(p343)* |
| **Adolescent** | Has the dexterity to brush and floss without direct help | May **lack motivation** for a routine |"""
            },
            {
                "title": "5. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Who holds the brush?** Parent, parent, parent with child, child with supervision, child alone *(TPD4 p342-343)*.
* **Catch question:** what fails in adolescence, skill or will? Will *(TPD4 p343)*.
* **Catch question:** should a toddler be stopped from brushing? No; encourage it, then finish the job *(TPD4 p343)*.
* **Summary line of the chapter:** clean with **warm gauze** as soon as teeth erupt, later shift to a **finger brush** *(TPD4 p344)*.
* **Later stages in detail,** with diet, fluoride and injuries, are in the parent counseling topics *(TOP p226-230)*."""
            },
            {
                "title": "6. Must-Draw Diagram: Handing Over the Brush",
                "content": """Draw a **crossing chart** of parent's share falling and child's share rising from birth to adolescence, with the cleaning tool for each age, and a **knee-to-knee sketch**. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Start of Mouth Cleaning: TPD4 versus TOP",
                "headers": ["Feature", "TPD4 p342-343", "TOP p222"],
                "rows": [
                    ["Start", "By eruption of the first tooth", "Within the first week of birth"],
                    ["Tool", "Damp cloth or gauze on the index finger", "Gauze 2 x 2 inch, finger cot, infant brush, wipes"],
                    ["Frequency", "Once a day", "Twice a day, 2 to 3 minutes"]
                ]
            },
            {
                "title": "Toddler versus Early School Age Child (TPD4 p343)",
                "headers": ["Feature", "Toddler", "Early school age"],
                "rows": [
                    ["Responsibility", "Parent totally", "Parent mainly, child attempts"],
                    ["Paste", "Pea-sized, dispensed by parent", "Fluoride paste at each brushing"],
                    ["Aid", "Knee-to-knee position", "Disclosing agent"]
                ]
            }
        ],
        "must_draw": "Chart of parent's and child's share of plaque removal crossing between infancy and adolescence, with the tool for each age, and the knee-to-knee position.",
        "viva_questions": [
            "Goal of prenatal dental counseling? (Answer: Education [TPD4 p342].)",
            "Why is it effective? (Answer: Parents are more open to health information then than at any other time [TPD4 p342].)",
            "When should cleaning begin? (Answer: By eruption of the first tooth [TPD4 p342]; within the first week of birth in TOP [TOP p222].)",
            "What is used for an infant? (Answer: A damp washcloth or gauze around the index finger, once a day [TPD4 p343].)",
            "Is paste used for infants? (Answer: No [TPD4 p343].)",
            "Who is responsible for a toddler's hygiene? (Answer: The parent, totally [TPD4 p343].)",
            "Describe the knee-to-knee position. (Answer: Parents face each other with the child supine on their knees; one brushes, one stabilizes [TPD4 p343].)",
            "When does flossing begin? (Answer: When adjacent teeth are in contact, done by the parent [TPD4 p343].)",
            "How often must the parent clean a toddler's teeth? (Answer: Thoroughly at least once a day [TPD4 p343].)",
            "When does the parent brush for an early school age child? (Answer: Each evening before bed [TPD4 p343].)",
            "Age of coordination for brushing and flossing? (Answer: 10 or 11 years [TPD4 p343].)",
            "Main problem in adolescents? (Answer: Lack of motivation [TPD4 p343].)",
            "Use of disclosing agents at school age? (Answer: Parents stain the teeth after brushing and show where to improve [TPD4 p343].)"
        ]
    },
]
