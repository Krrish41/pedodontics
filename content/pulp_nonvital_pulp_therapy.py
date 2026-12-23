# -*- coding: utf-8 -*-
"""
Pedodontics Pro - Section 10: Pediatric Endodontics
Chapter 55: Pulp Therapy for Nonvital Teeth
Sources: TPD4 Reference Ch 55 (PDF p706-719), with TPD Reference (3rd edition, p657-667) values kept
where they differ, merged with TOP Reference 8.2
(PDF p354-369) and the AAPD Guideline on pulp therapy (pages 4-7, tagged as guideline).

Essay topics:
1. Pulpectomy in Primary Teeth: Definitions, Indications, Root Canal Anatomy and Procedure
2. Obturation of Primary Teeth: Ideal Requirements, Techniques and Materials
3. Lesion Sterilization and Tissue Repair, and Newer Obturating Pastes
4. Apexification of Nonvital Immature Permanent Teeth
"""

CHAPTERS = [
    # ------------------------------------------------------------------
    # TOPIC 1: PULPECTOMY
    # ------------------------------------------------------------------
    {
        "id": "pulp_ch55_pulpectomy_primary_teeth",
        "title": "Pulpectomy in Primary Teeth: Definitions, Indications, Root Canal Anatomy and Procedure",
        "badge": "15-Mark Essay Model",
        "category": "Pulp Therapy",
        "reading_time": "16 min read",
        "key_points": [
            "Mathewson (1995): complete removal of the necrotic pulp from the root canals of primary teeth and filling them with an inert resorbable material so as to maintain the tooth in the dental arch (TPD4 Reference, p706).",
            "Because canals are complex, accessory canals and resorption are ever present and the anatomical apex cannot be determined, the term pulp canal treatment is preferred to pulpectomy (TPD4 Reference, p706).",
            "Rabinowitch studied 1363 canals: 5.5 visits for non-periapically involved and 7.7 visits for periapically involved teeth (TPD4 Reference, p706).",
            "Single visit pulpectomy: on-the-spot extension of pulpotomy when stump bleeding is dark red, slowly oozing and uncontrollable but there are no periapical changes (TPD4 Reference, p707).",
            "Multiple visit pulpectomy (Paterson and Curzon 1992): infection, abscess or chronic sinus; nonvital teeth; necrosis with periapical involvement; appointments 5 to 7 days apart (TPD4 Reference, p709-710).",
            "Working length 2 or 3 mm short of the radiographic root length; canals enlarged to a minimum size 30 to 35; debridement is more chemical than mechanical (TOP Reference, p360).",
            "AAPD: irrigate with chlorhexidine or 1% to 5% NaOCl or sterile water/saline; NaOCl must not be extruded; LSTR is preferred when the tooth must last less than 12 months and shows root resorption (AAPD Guideline, p4-5)."
        ],
        "clinical_pearl": "A primary molar root canal is never fully cleaned, so the canal is disinfected chemically and filled with a paste that will resorb with the root: keep the working length short, file selectively, and never let the filling material outlive the root it sits in.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Define pulpectomy and give its indications and contraindications. Explain the procedure of pulpectomy in primary molars. (Textbook questionnaire items 1 and 2, *TPD4 Reference, p718*.)
* **Short Notes (5 Marks each):** (a) Root canal anatomy of primary molars; (b) Single visit versus multiple visit pulpectomy; (c) Access opening in primary teeth; (d) Lesion sterilization and tissue repair (guideline).
* **Brief Answers (2 Marks each):** (1) Why is "pulp canal treatment" preferred to pulpectomy in primary teeth? (2) Interval between pulpectomy appointments; (3) Working length in primary teeth; (4) Who gave indications for multiple visit pulpectomy? (5) Approach for access in maxillary primary incisors.

### Formal Verbatim Definitions
> **Pulpectomy (Mathewson 1995):** "the complete removal of the necrotic pulp from the root canals of primary teeth and filling them with an inert resorbable material so as to maintain the tooth in the dental arch." *(TPD4 Reference, p706)*

> **Pulpectomy (Finn):** "removal of all pulpal tissue from the coronal and radicular portions of the tooth." *(TPD4 Reference, p706)*

> **Pulpectomy (TOP):** "Pulpectomy involves removal of the roof and contents of the pulp chamber in order to gain access to the root canals which are debrided, enlarged and disinfected. The canals are filled with resorbable material." *(TOP Reference, p354)*

> **Pulp canal treatment (TPD4):** "Although, pulpectomy is the total removal of the pulp tissue from the root canals, this cannot be achieved in primary dentition, because of the complexity and irregularity of the canals, accessory canals, ever present resorption and inability to determine an anatomical apex, therefore the term pulpectomy should not be used, but rather the term pulp canal treatment should be used." *(TPD4 Reference, p706)*

> **Pulpectomy (AAPD Guideline):** "Pulpectomy is a root canal procedure for pulp tissue that is irreversibly inflamed or necrotic due to caries or trauma." *(AAPD Guideline, p4)*

> **Lesion sterilization/tissue repair (AAPD Guideline):** "Lesion sterilization/tissue repair (LSTR) is a procedure that usually has no instrumentation of the root canals but, instead, an antibiotic mixture is placed in the pulp chamber which is intended to disinfect the root canals." *(AAPD Guideline, p4)*

### Concept and History *(TPD4 Reference, p706)*
* Most pulp therapy guidelines (AAPD, UK) divide pediatric endodontics into vital and nonvital therapy: if infection has spread to the radicular pulp with irreversible pulpitis the tooth is termed nonvital; treatment is **pulpectomy for primary teeth, apexification for young permanent teeth and RCT for permanent teeth**.
* Historical view was against pulpectomy in primary teeth: **Cohen** - primary teeth not suitable for biomechanical endodontics; **Massler** - only the most dedicated pediatric dentists should attempt it; **Brauer** - impractical in children.
* **Rabinowitch** documented **1363 root canals** on nonvital primary molars: average **5.5 visits** for non-periapically involved and **7.7 visits** for periapically involved teeth."""
            },
            {
                "title": "2. Classification: Types of Pulpectomy and Biomechanical Concepts",
                "content": """| Type | Basis | Source |
| :--- | :--- | :--- |
| **Single visit pulpectomy** | Extension of pulpotomy; uncontrollable dark red radicular bleeding, no periapical changes | *TPD4 p707* |
| **Multiple visit pulpectomy** | Infection, abscess or chronic sinus; nonvital teeth; necrosis with periapical involvement | *TPD4 p709* |
| **Relative (partial) pulpectomy** | Tortuous canals and numerous accessory canals make complete removal difficult or impossible - all procedures are partial pulpectomy | *TOP p359* |
| **Selective filing** | Resorption may have started and slender roots with thin apical ends may fracture with excessive preparation | *TOP p360* |
| **Lesion sterilization/tissue repair (guideline)** | No instrumentation; triple antibiotic paste in the chamber | *AAPD p4* |

TOP: if inflammation is beyond the coronal pulp with only inter-radicular but no periapical radiolucency, a single visit pulpectomy is preferred; if the pulp is necrotic with periapical involvement, filling is delayed *(TOP Reference, p360)*."""
            },
            {
                "title": "3. Applied Anatomy: Primary Root Canal Anatomy and Access",
                "content": """### Primary Root Canal Anatomy *(TOP Reference, p357)*
| Tooth | Canals | Significance |
| :--- | :--- | :--- |
| **Primary anteriors (general)** | Canal form resembles the exterior of the tooth | Access shape follows crown form |
| **Maxillary incisors** | Almost round but somewhat compressed; normally one canal without bifurcation; apical ramifications, accessory and lateral canals rare but occur | Single canal - straightforward filling |
| **Mandibular incisors** | Flattened mesially and distally, sometimes grooved, pointing to division into two canals; two canals in **less than 10%** | Look for a second canal |
| **Maxillary and mandibular canines** | Rounded triangular canal, base toward facial; sometimes compressed mesiodistally; no bifurcation normally; lateral and accessory canals rare | Single canal |
| **Primary molars (general)** | Same number and position of roots as permanent molars; maxillary 3 roots (two facial, one palatal); mandibular 2 roots (mesial, distal); roots long and slender relative to crown and **diverge to allow permanent tooth bud formation** | Thin roots, risk of perforation and fracture |
| **Maxillary first primary molar** | 2 to 4 canals; palatal root often round and longer than the two facial roots; mesiofacial root bifurcates into two canals in about **75%** | Search for MB2 |
| **Maxillary second primary molar** | 2 to 5 canals; mesiofacial root bifurcates or has two canals in about **85% to 95%** | Search for second mesiofacial canal |
| **Mandibular first primary molar** | Usually 3 canals (2 to 4); about **75% of mesial roots** have two canals; only **25% of distal roots** have more than one | Two mesial canals usual |
| **Mandibular second primary molar** | 2 to 5 canals, usually 3; mesial root two canals about **85%**; distal root more than one canal only **25%** | Two mesial canals usual |

### Access Opening *(TOP Reference, p359)*
* **Primary anterior teeth:** traditionally lingual access, the surface of choice **except for maxillary primary incisors**, where a **facial approach followed by acid etch composite** is recommended because of discoloration of endodontically treated incisors; facial access needs more extension to the incisal edge for a straight approach.
* **Primary posterior teeth:** essentially the same as permanent teeth, but note: length and bulbous shape of the crowns; very thin dentinal wall at the pulpal floor and root; depth to penetrate into the chamber is much less; distance from occlusal surface to pulp floor is much less - **do not grind on the pulpal floor, perforation is likely**. Once the roof is perforated, remove the entire roof with a bur; because crowns are bulbous, less extension is needed to uncover canal orifices.

### Isolation (Fig. 8.7) *(TOP Reference, p359)*
Rubber dam, first introduced by **Barnum (1864)**, is essential; it provides a clean, dry and sterilizable field."""
            },
            {
                "title": "4. Objectives, Indications & Contraindications",
                "content": """### Objectives
| TPD4 Reference (p706) | TOP Reference (p354) | AAPD Guideline (p4) |
| :--- | :--- | :--- |
| Maintain the tooth free of infection | Infectious process should resolve | Radiographic infection resolves in 6 months by bone deposition; clinical signs resolve within a few weeks |
| Biomechanically cleanse and obturate the canals | Radiographic evidence of successful filling without gross over-extension or underfilling | Same |
| Promote physiologic root resorption | Permit resorption of primary roots and filling material at the appropriate time for normal eruption of the successor | Same |
| Hold space for the erupting permanent tooth | No further breakdown of supporting tissues; alleviate and prevent sensitivity, pain or swelling; no internal or external root resorption or other pathology | No pathologic root resorption or furcation/apical radiolucency |

### Indications *(TPD4 Reference, p707)*
* **General:** good general health with no serious disease; maximum cooperation of patient and parents.
* **Clinical:** tooth planned for pulpotomy that shows uncontrolled pulpal hemorrhage; any primary tooth in absence of its permanent successor; any deciduous tooth with severe pulpal necrosis with no radiographic contraindication; primary teeth with necrotic pulps and minimum root resorption; pulpless primary teeth with stomas; pulpless primary teeth in hemophiliacs; pulpless primary anteriors when speech and esthetics are a factor; pulpless primary molars holding an orthodontic appliance.
* **Radiographic:** adequate periodontal and bony support.

**TOP Table 8.10 (p355):** strategically important tooth (e.g. deciduous second molar where the permanent first molar has not erupted); irreversible pulpitis; minimal periapical changes with sufficient bone support; at least 2/3rd of root length available; internal resorption without any obvious perforation.

### Contraindications *(TPD4 Reference, p707)*
* **General:** young patient with systemic illness such as congenital ischemic heart disease, leukemia; children on long-term corticosteroid therapy.
* **Clinical:** excessive tooth mobility; communication between the roof of the pulp chamber and the furcation; insufficient tooth structure for rubber dam isolation and extracoronal restoration.
* **Radiographic:** external root resorption; internal root resorption in the apical 3rd; radicular cyst, dentigerous/follicular cyst with the primary tooth; inter-radicular radiolucency communicating with the gingival sulcus.

**TOP Table 8.10 (p355):** systemic conditions; lack of patient cooperation; excessive mobility; non-restorable tooth.

**Points to Remember (TPD4 p718):** single sitting pulpectomy is for a large carious exposure with frank involvement of the radicular pulp without periapical changes; multiple sitting pulpectomy is for primary teeth with pulpal necrosis or periapical changes.

**Difference kept:** TOP lists internal resorption without obvious perforation as an indication; TPD4 lists internal resorption in the apical third as a contraindication.

### Single Visit Pulpectomy - Indication *(TPD4 Reference, p707)*
* Large carious exposure with frank involvement of radicular pulp but without periapical changes.
* Primary teeth with inflammation beyond coronal pulp, shown by dark red, slowly oozing, uncontrollable hemorrhage from amputated radicular stumps.

### Multiple Visit Pulpectomy - Indications (Paterson and Curzon 1992) *(TPD4 Reference, p709)*
* Infection, an abscess or chronic sinus exists.
* Nonvital primary teeth.
* Teeth with necrotic pulp and periapical involvement.

### AAPD Guideline *(AAPD Guideline, p4-5)*
* **Pulpectomy:** primary tooth with irreversible pulpitis or necrosis, or a pulpotomy-planned tooth whose radicular pulp shows irreversible pulpitis or necrosis (suppuration, purulence); roots with minimal or no resorption.
* **LSTR indications:** same pulp diagnoses; root resorption and strategic position considered; **when the tooth is to be maintained for less than 12 months and shows root resorption, LSTR is preferred to pulpectomy**.
* **LSTR contraindications:** allergy to the agents; excessive internal or external resorption; tooth nearing exfoliation; perforated pulpal floor; patients at risk for infective endocarditis."""
            },
            {
                "title": "5. Armamentarium, Irrigants & Medicaments",
                "content": """| Item | Use | Source |
| :--- | :--- | :--- |
| Barbed broaches | Extirpate coronal and radicular pulp | *TPD4 p709* |
| Files (gently curved) | Biomechanical preparation; enlarge several sizes past the first snug file, **minimum size 30 to 35** | *TOP p360* |
| Sodium hypochlorite | Digests organic debris | *TOP p360* |
| RC-prep | Produces effervescence to lift tissue from inaccessible areas | *TOP p360* |
| Absorbent paper points | Dry the canals | *TPD4 p709; TOP p360* |
| Camphorated parachlorophenol (barely moist pellet) | Intracanal medicament sealed between visits in necrotic teeth | *TOP p360* |
| Formocresol cotton pellet | Placed in chamber at the first appointment of multiple visit pulpectomy | *TPD4 p709* |
| Temporary cement | Seal between appointments | *TPD4 p710* |
| Stainless steel crown | Final restoration | *TPD4 p709, p710* |

### Irrigation and LSTR Medicaments *(AAPD Guideline, p3-4)*
* No difference in success between **chlorhexidine, 1% to 5% sodium hypochlorite and sterile water/saline**; NaOCl is a potent tissue irritant and **must not be extruded beyond the apex**.
* Irrigants should be dispensed from a single-use disposable syringe, not dental unit water lines.
* **LSTR:** canal orifices enlarged with a round bur into medication receptacles; chamber walls cleaned with **37% phosphoric acid**, rinsed and dried; a pellet in **10% sodium hypochlorite** controls hemorrhage; **triple antibiotic mix of clindamycin, metronidazole and ciprofloxacin** in polyethylene glycol and macrogol placed over the floor; covered by light-cured glass-ionomer; restored preferably with a stainless steel crown. Minocycline was used in place of clindamycin but staining may occur; doxycycline has greater success than minocycline; AAPD conditionally recommends **antibiotic mixtures without tetracycline**."""
            },
            {
                "title": "6. Step-by-Step Procedures (Figs 55.2A to J)",
                "content": """### A. Single Visit Pulpectomy *(TPD4 Reference, p709)*
1. Tooth is anesthetized and isolated.
2. Access cavity is prepared.
3. Pulp chamber is deroofed.
4. All accessible coronal and radicular pulp tissue is removed with broaches.
5. Irrigate with saline.
6. A diagnostic file radiograph is taken.
7. The canals are filed with the aim of enlarging them to permit condensation of root canal filling material. (The 4th edition chart prints "filled" for filed, a misprint.)
8. Flush out all debris and dentin shavings with irrigating solutions.
9. Dry the canals with adsorbent paper points.
10. Obturate the tooth completely sealing the coronal and radicular pulp.
11. Place the final restoration and stainless steel crown.

Figs 55.2A to J: preoperative carious tooth and radiograph; access opening; extirpation with broach; working length radiograph; biomechanical preparation; clean and enlarged canals; drying with paper point; obturating; postoperative X-ray *(TPD4 Reference, p708-709)*.

### B. Multiple Visit Pulpectomy *(TPD4 Reference, p709-710)*
**First appointment (access opening):** tooth anesthetized and isolated; access cavity prepared; pulp chamber deroofed; all accessible coronal and radicular pulp removed with broaches; **formocresol cotton pellet** placed in the chamber and temporary restoration done.

**Second appointment (cleaning and shaping):** appointments **5 to 7 days apart**; remove the temporary restoration; file the canals, progressively increasing file diameter to complete the biomechanical preparation (BMP); determine the working length; irrigate; **complete BMP is indicated by smooth canals with the same shape as the external walls**; irrigate and debride; dry the canals and place temporary restoration over a sterile cotton pellet in the chamber.

**Third appointment (obturation):** 5 to 7 days apart; remove temporary; irrigate and dry; start obturating - **first coat the canal walls with a thin watery mix of cement using a reamer, then use a thick mix and fill using lentulospirals**; keep adding fresh mix until no more can be incorporated; seal the chamber with temporary restoration; **recall after 1 week** and if asymptomatic do the final restoration and stainless steel crown.

### C. TOP Reference Cleaning and Shaping *(TOP Reference, p359-360)*
1. Rubber dam isolation; access as described.
2. Debridement is the main objective; an apical taper is desirable but an exact shape is not necessary.
3. Establish working length **2 or 3 mm short of the radiographic root length**, especially when apical root resorption is present.
4. Gently curve instruments to negotiate canals, maintain shape and lessen perforation risk; shape as for gutta-percha; enlarge several sizes past the first snug file, minimum 30 to 35.
5. Copious irrigation; debridement more chemical than mechanical: sodium hypochlorite and RC-prep effervescence.
6. For necrotic teeth with periapical involvement: flush with NaOCl, dry with sterile paper points, seal a barely moistened pellet of **camphorated parachlorophenol** in the chamber with temporary cement; at the next visit, if free of signs and symptoms, irrigate again with NaOCl and dry for filling.

### D. LSTR (AAPD Guideline, p4)
Open the chamber; enlarge orifices into receptacles; clean walls with 37% phosphoric acid; control hemorrhage with 10% NaOCl pellet; place triple antibiotic paste (clindamycin, metronidazole, ciprofloxacin in polyethylene glycol and macrogol); cover with light-cured GIC; restore preferably with a stainless steel crown."""
            },
            {
                "title": "7. Follow-up, Failures & Complications",
                "content": """### Follow-up after Primary Pulpectomy *(TOP Reference, p363)*
* Success is high, but teeth should be checked periodically. While resorbing normally without interfering with eruption, the tooth should stay **asymptomatic, firm in the alveolus and free from pathosis**.
* If pathosis is detected, **extraction and conventional space maintenance** are recommended.
* **Over-retention:** after physiologic resorption reaches the chamber, a large amount of ZOE may impair resorption and prolong retention of the crown; treatment is simple removal of the crown to let the permanent tooth erupt.

### AAPD Follow-up *(AAPD Guideline, p2, p4)*
* Radiograph of a primary tooth pulpectomy **immediately after the procedure** documents fill quality and serves as baseline.
* Nonvital pulp treatments evaluated clinically and radiographically **at least every 12 months**.
* Extraction should be considered when infection cannot be arrested, bony support cannot be regained, inadequate tooth structure remains or excessive pathologic root resorption exists.

| Error | Consequence | Prevention | Source |
| :--- | :--- | :--- | :--- |
| Grinding on the pulpal floor | Furcal perforation | Shallow chamber; remove roof only | *TOP p359* |
| Working length to radiographic apex | Over-instrumentation through a resorbing apex | 2 to 3 mm short | *TOP p360* |
| Excessive filing of slender roots | Root fracture | Selective filing | *TOP p360* |
| NaOCl extruded | Tissue irritation | Never extrude beyond apex | *AAPD p4* |
| Large ZOE mass in chamber | Over-retention of crown | Remove crown when needed | *TOP p363* |
| Facial access not used in maxillary incisors | Discoloration of treated incisor | Facial access with acid etch composite | *TOP p359* |"""
            },
            {
                "title": "8. Comparison Tables",
                "content": """### Single Visit versus Multiple Visit Pulpectomy *(TPD4 Reference, p707-710; TOP Reference, p360)*
| Feature | Single visit | Multiple visit |
| :--- | :--- | :--- |
| Pulp status | Radicular pulpitis, dark red uncontrollable bleeding | Nonvital, necrotic |
| Periapical status | No periapical change (only inter-radicular radiolucency allowed in TOP) | Abscess, chronic sinus, periapical involvement |
| Given by | Extension of pulpotomy | Paterson and Curzon 1992 |
| Visits | One | Three: access, cleaning and shaping, obturation; 5 to 7 days apart |
| Inter-visit medicament | None | Formocresol pellet (TPD4) / camphorated parachlorophenol (TOP) |

### Pulpectomy versus LSTR (AAPD Guideline, p4-5)
| Feature | Pulpectomy | LSTR |
| :--- | :--- | :--- |
| Canal instrumentation | Hand or rotary files, irrigation | Usually none |
| Medicament | Resorbable filling (ZOE, iodoform, iodoform plus Ca(OH)2) | Triple antibiotic paste in chamber |
| Preferred when | Roots with minimal or no resorption | Tooth kept less than 12 months with root resorption |
| Contraindicated | - | Allergy, excessive resorption, near exfoliation, perforated floor, risk of infective endocarditis |"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Mathewson 1995** definition; **Finn** definition *(TPD4 p706)*.
* **Rabinowitch:** 1363 canals; 5.5 and 7.7 visits *(p706)*.
* **Paterson and Curzon 1992:** indications for multiple visit pulpectomy *(p709)*.
* **Appointments 5 to 7 days apart; recall after 1 week** *(TPD4 p710)*.
* **Working length 2 to 3 mm short; minimum file 30 to 35** *(TOP p360)*.
* **Barnum 1864:** rubber dam *(TOP p359)*.
* **Canal percentages:** maxillary first molar MB bifurcation 75%; maxillary second molar 85-95%; mandibular molars mesial two canals 75% (first) and 85% (second); distal more than one canal 25% *(TOP p357)*.
* **Catch question:** Which primary anterior gets facial access? Maxillary primary incisors, for esthetic composite restoration *(TOP p359)*."""
            },
            {
                "title": "10. Must-Draw Diagram: Pulpectomy Steps in a Primary Molar",
                "content": """Draw a **mandibular primary molar** in three panels: **(1) access and deroofing** with broach in a canal, **(2) biomechanical preparation with a file stopped 2 to 3 mm short of the radiographic apex**, **(3) canals obturated with resorbable paste, chamber sealed, stainless steel crown**, showing the **successor tooth bud** between the divergent roots. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Single Visit versus Multiple Visit Pulpectomy",
                "headers": ["Feature", "Single visit", "Multiple visit"],
                "rows": [
                    ["Indication", "Uncontrollable dark red radicular bleeding, no periapical change", "Abscess, sinus, necrosis with periapical involvement (Paterson and Curzon 1992)"],
                    ["Visits", "One", "Three, 5 to 7 days apart"],
                    ["Inter-visit dressing", "None", "Formocresol pellet / camphorated parachlorophenol"],
                    ["Final restoration", "Stainless steel crown", "Stainless steel crown after 1 week recall"]
                ]
            }
        ],
        "must_draw": "Mandibular primary molar in three panels: access with broach, file 2 to 3 mm short of the radiographic apex, and obturated canals with stainless steel crown, showing the successor bud between divergent roots.",
        "viva_questions": [
            "Define pulpectomy according to Mathewson. (Answer: Complete removal of the necrotic pulp from the root canals of primary teeth and filling them with an inert resorbable material to maintain the tooth in the arch [TPD4 p706].)",
            "Why should 'pulp canal treatment' be used instead of pulpectomy in primary teeth? (Answer: Complex irregular canals, accessory canals, ever present resorption and inability to determine an anatomical apex prevent total removal [TPD4 p706].)",
            "What did Rabinowitch report? (Answer: 1363 canals; 5.5 visits without and 7.7 visits with periapical involvement [TPD4 p706].)",
            "List the objectives of pulpectomy. (Answer: Keep the tooth free of infection, biomechanically cleanse and obturate the canals, promote physiologic root resorption, hold space for the successor [TPD4 p706].)",
            "Give three clinical indications of pulpectomy. (Answer: Pulpotomy tooth with uncontrolled hemorrhage, absent successor, necrotic pulp with minimal resorption, pulpless teeth with stomas or in hemophiliacs [TPD4 p707].)",
            "Give two radiographic contraindications. (Answer: External root resorption, internal resorption in apical third, cyst with the tooth, inter-radicular radiolucency communicating with the sulcus [TPD4 p707].)",
            "When is single visit pulpectomy done? (Answer: When amputated radicular stumps bleed dark red, slowly oozing and uncontrollably but there are no periapical changes [TPD4 p707].)",
            "Who gave indications for multiple visit pulpectomy? (Answer: Paterson and Curzon in 1992 [TPD4 p709].)",
            "How far apart are pulpectomy appointments? (Answer: 5 to 7 days [TPD4 p710].)",
            "What indicates complete biomechanical preparation? (Answer: Smooth canals with the same shape as the external walls [TPD4 p710].)",
            "What working length is used in primary teeth? (Answer: 2 or 3 mm short of the radiographic root length [TOP p360].)",
            "What minimum file size is reached? (Answer: 30 to 35 [TOP p360].)",
            "Why is debridement mainly chemical in primary teeth? (Answer: Many pulpal ramifications cannot be reached mechanically; NaOCl and RC-prep are used [TOP p360].)",
            "What percentage of mandibular primary incisors have two canals? (Answer: Less than 10% [TOP p357].)",
            "What is over-retention after pulpectomy and its treatment? (Answer: Excess ZOE in the chamber impairs resorption and prolongs crown retention; remove the crown [TOP p363].)",
            "Name the triple antibiotic mix used in LSTR. (Answer: Clindamycin, metronidazole and ciprofloxacin in polyethylene glycol and macrogol [AAPD p4].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 2: OBTURATION
    # ------------------------------------------------------------------
    {
        "id": "pulp_ch55_obturation_materials",
        "title": "Obturation of Primary Teeth: Ideal Requirements, Techniques and Materials",
        "badge": "15-Mark Essay Model",
        "category": "Pulp Therapy",
        "reading_time": "15 min read",
        "key_points": [
            "Castagnola's ideal requirements: resorbs with the root, non-irritant, stable disinfecting power, surplus resorbs, easy to insert and remove, insoluble in water, no discoloration, radiopaque, harmless to the tooth germ (TPD4 Reference, p711).",
            "Endodontic pressure syringe: developed by Greenberg, technique by Spedding and Krakow (1965); needle 1 mm short of apex, withdrawn 3 mm with each quarter turn (TPD4 Reference, p710); TOP credits Camp (1984) with introducing it (TOP Reference, p360).",
            "Lentulospiral technique advocated by Kopel (1970); mechanical syringe Greenberg (1971); jiffy tubes Riffcin (1980); tuberculin syringe Aylard and Johnson (1987); incremental filling Gould (1972) (TPD4 Reference, p710-711).",
            "ZOE: discovered by Bonastre (1837), used in dentistry by Chisholm (1876), first root canal filling for primary teeth described by Sweet (1930); slow resorption is its main drawback (TPD4 Reference, p712).",
            "Vitapex (calcium hydroxide + iodoform + oil) resorbs in 1 or 2 weeks if extruded; 96 to 100 percent success (TPD4 Reference, p714); TOP calls it nearly ideal (TOP Reference, p361).",
            "KRI paste success 84% versus ZOE 65% (Holan 1993; TOP Reference, p361); gutta percha is contraindicated in primary teeth (TOP Reference, p361).",
            "Newer delivery systems: insulin syringe (2 mm short of apex), NaviTip, bidirectional spiral (Musikant 1998) and Pastinject, which gave the most optimally filled canals in Grover et al. (TPD4 Reference, p711)."
        ],
        "clinical_pearl": "The obturating paste for a primary tooth must behave like the root it fills - resorbing at the same pace, harmless to the successor beneath, and forgiving if a little is pushed past the apex - which is why gutta percha, the permanent-tooth standard, is contraindicated.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Enumerate the materials used for obturation of primary teeth and explain their ideal properties. Describe the obturation techniques. (Textbook questionnaire items 3 and 4, *TPD4 Reference, p718*.)
* **Short Notes (5 Marks each):** (a) Zinc oxide eugenol as a root canal filling material for primary teeth; (b) Vitapex; (c) Iodoform pastes (KRI, Maisto).
* **Brief Answers (2 Marks each):** (1) Who gave the ideal requirements? (2) Who advocated the lentulospiral technique? (3) Composition of KRI paste; (4) Why is gutta percha contraindicated? (5) Gauge of mechanical syringe needle; (6) Bidirectional spiral; (7) NaviTip; (8) Hollow tube effect.

### Formal Verbatim Definition
> **Aim of obturation:** "The aim in obturating the root canal system is to prevent recontamination of the canal from either apical or coronal leakage and to isolate and neutralize any remaining pulpal tissue or bacteria." *(TPD4 Reference, p710)*

> **Ultimate goal of obturation:** "The ultimate goal of endodontic obturation is to create a fluid-tight seal along the length of the root canal system, from the coronal opening to the apical termination." *(TPD4 Reference, p710)*

An ideal technique offers **consistency**, is **easy to use** and can be **mastered by the user** *(TPD4 Reference, p710)*.

> **Basis of the criteria (TOP):** "Developmental, anatomic and physiologic differences between the primary and permanent teeth calls for differences in the criteria for root canal filling materials." *(TOP Reference, p360)*"""
            },
            {
                "title": "2. Classification of Obturating Materials and Techniques",
                "content": """### Materials Used for Obturation (Figs 55.3A to H) *(TPD4 Reference, p712-713, table read from page)*
| Material | Composition |
| :--- | :--- |
| Zinc oxide eugenol | Zinc oxide powder + eugenol oil |
| Calcium hydroxide | ____ *(blank in the source table)* |
| Iodoform | Derivative of iodine |
| Vitapex | Calcium hydroxide + iodoform + oil additives |
| Walkhoff paste | Parachlorophenol + camphor + menthol |
| KRI paste | Iodoform + camphor + parachlorophenol + menthol |
| Maisto paste | Zinc oxide + iodoform + thymol + chlorophenol camphor + lanolin |
| Mineral trioxide aggregate | Tricalcium aluminate + tricalcium silicate + silicate oxide + tricalcium oxide + bismuth oxide |
| Endoflas | Barium sulfate + calcium hydroxide + iodoform + zinc oxide eugenol |

### Composition with Quantities (Table 8.11) *(TOP Reference, p361, read from page image)*
| Walkhoff paste | KRI paste | Maisto paste | Vitapex (Fig. 8.8) |
| :--- | :--- | :--- | :--- |
| Parachlorophenol | Iodoform 80.8% | Zinc oxide 14 gms | Calcium hydroxide |
| Camphor | Camphor 4.86% | Iodoform 42 gm | Iodoform |
| Menthol | Parachlorophenol 2.025% | Thymol 2 gm | Oily additives |
| | Menthol 1.215% | Chlorophenol camphor 3 cc; lanolin 0.50 gms | |

### Obturation Techniques *(TPD4 Reference, p710-711)*
| Technique | Credited to | Year |
| :--- | :--- | :--- |
| Endodontic pressure syringe | Developed by Greenberg; technique described by Spedding and Krakow | 1965 |
| Mechanical syringe | Greenberg | 1971 |
| Jiffy tubes | Popularized by Riffcin | 1980 |
| Tuberculin syringe | Aylard and Johnson | 1987 |
| Incremental filling technique | Gould | 1972 |
| Lentulospiral technique | Kopel | 1970 |
| Amalgam plugger | Nosonwitz (1960) and King (1984) | |
| Paper points | Spedding | 1973 |
| Plugging with wet cotton pellet | Donnenberg | 1974 |
| Reamer technique / incremental filling with reamer | - | |
| Insulin syringe technique | Nagar et al. | 2011 (reference list) |
| NaviTip | Ultradent | "Recently" |
| Bidirectional spiral | Dr Barry Musikant | 1998 |
| Pastinject | Micromega | - |

**Edition difference:** the 3rd edition prints one heading, "Tuberculin syringe Jiffy tubes" *(TPD Reference, p661)*; the 4th describes them as two separate techniques *(TPD4 Reference, p710)*.

**Difference kept:** TOP states that **Camp in 1984 introduced the endodontic pressure syringe** to overcome underfilling with thick ZOE *(TOP p360)*, whereas TPD4 credits Greenberg with developing it and Spedding and Krakow (1965) with the technique."""
            },
            {
                "title": "3. Governing Principles: Behaviour of Each Material",
                "content": """### Zinc Oxide Eugenol *(TPD4 Reference, p712; TOP Reference, p360)*
* Most commonly used.
* **Bonastre (1837)** discovered ZOE; used in dentistry by **Chisholm (1876)**; the **first root canal filling material recommended for primary teeth, described by Sweet in 1930**.
* Said to have anti-inflammatory and analgesic properties.
* **Limitations:** slow resorption, irritation to periapical tissues, necrosis of bone and cementum, alters the path of erupting teeth *(TPD4)*; difference between its rate of resorption and that of the root *(TOP)*.
* Thin mix coats the canal walls, then a thick mix is manually condensed into the lumen.
* **Research on ZOE** *(TPD4 Reference, p712)*:
  * **Praveen et al.:** excess forced through the apex can remain in the apical tissue during physiologic root resorption and takes a few months or even years to resorb.
  * **Hashieh et al.:** eugenol released in the periapical zone is 10^-4 immediately after placement, falls to 10^-6 after 24 hours and reaches zero after 1 month; within these concentrations it is anti-inflammatory and analgesic. (Printed "10-4" and "10-6" without a unit; read here as powers of ten.)
  * **Al-Ostwani et al.:** zinc oxide + **propolis (ZOP)** gave acceptable clinical and radiographic success, with faster resorption in some cases.
  * **Chandra et al.:** zinc oxide + **ozonated oil** - bactericidal, debriding, stimulates angiogenesis, high oxidizing power; progressive periapical bone regeneration at 12 months.
  * **Chawla et al.:** ZOE + Ca(OH)2 + **sodium fluoride** - fluoride gave a resorption rate that matched that of primary teeth.
* Underfilling is frequently clinically acceptable; overfilling may cause a mild foreign body reaction *(TOP)*.

### Iodoform Paste *(TPD4 Reference, p714; TOP Reference, p361)*
* Iodoform added to obturating materials improves properties because these pastes are **bactericidal**; **Castagnola** showed they are bactericidal to microorganisms in the root canal *(TPD4)*.
* **Disadvantages:** yellowish discoloration of the tooth and irritation to periapical tissues. Commercially available as Walkhoff paste and Maisto paste *(TPD4)*.
* **KRI paste** resorbs rapidly, has no undesirable effects on successors in abscessed primary teeth; extruded KRI is rapidly replaced by normal tissue; long lasting bactericidal potential; does not set into a hard mass, so it can be removed for retreatment *(TOP)*.
* **Maisto paste** has the same composition as KRI with additions; good results over many years *(TOP)*.

### Calcium Hydroxide *(TPD4 Reference, p714; TOP Reference, p361)*
* Since its introduction by **Herman**, used in many forms; now a prime root filling material for primary teeth, available as **Vitapex** (Neo Dental, Tokyo, Japan) and **Metapex** (Meta Biomed) *(TPD4)*.
* **Antibacterial action:** liberation of **hydroxyl ions** and inactivation of enzymes in the bacterial cytoplasmic membrane *(TPD4)*.
* **Hyperemic pulp:** Ca(OH)2 touching vital pulp remnants can trigger the cascade of **inflammatory root resorption** *(TPD4)*. Walia et al. also concluded that the type of paste can be a factor in accelerated root resorption after pulpectomy *(TPD4 Reference, p718)*.
* Resorbs from within the canal **faster than physiologic root resorption**; success 80 to 90 percent *(TPD4)*.
* TOP: generally not used for primary teeth alone, but the **calcium hydroxide-iodoform mixture (Vitapex, Neo Dental, Tokyo)** studied by **Fuchino and Nishino (1980)** is easy to apply, resorbs slightly faster than the root, has no toxic effect on the successor and is radiopaque - **nearly ideal**; Endoflas has a similar composition.

### Vitapex and the Hollow Tube Effect *(TPD4 Reference, p714)*
* The book places this under the heading **"Hollow tube effect"**, without defining the term. When extruded into furcal or apical areas it diffuses away or is resorbed by macrophages in **1 or 2 weeks**, with no foreign body reaction.
* Nurko C et al. and Kawakami T et al.: success **96 to 100 percent**.
* Barcelos et al.: 89 percent clinical success, with evident resorption of overfilled material.

### Endoflas - Books Differ
* **TPD4 (p714):** Endoflas ("Endofloss" in the 3rd edition, TPD p664) is a resorbable paste produced in **South America**, similar to Vitapex, zinc oxide and eugenol; powder of tri-iodomethane and iodine dibutilorthocresol **40.6%**, zinc oxide **56.5%**, calcium hydroxide **1.07%**, barium sulfate **1.63%**, mixed with eugenol and paramonochlorophenol liquid; hydrophilic (usable in humid canals), good seal, disinfects dentinal tubules, broad antibacterial spectrum, biocompatible; Ramar K et al. (2010): 100 percent clinical, 81.1 percent radiographic success.
* **TOP (p361):** Endoflas (Sanlon Laboratories, Cali, Colombia) has a composition similar to Vitapex and is available in the United States.

### Which Paste Is Most Antimicrobial? *(TPD4 Reference, p718)*
**Navit et al. (2016):** Endoflas > ZOE > Ca(OH)2 + chlorhexidine > Ca(OH)2 + iodoform + distilled water, about equal to Metapex > saline.

Newer pastes (Endoflas-CF, Calen paste, Pulpotec, aloe vera, ozonated oil) are in the next topic.

### Gutta Percha *(TOP Reference, p361)*
Not a resorbable material, so its use is **contraindicated in primary teeth**."""
            },
            {
                "title": "4. Ideal Requirements of Root Canal Filling Material",
                "content": """### Given by Castagnola *(TPD4 Reference, p711)*
1. Should resorb as the primary tooth root resorbs.
2. Should neither irritate the periapical tissues nor coagulate organic remnants in the canal.
3. Should have a stable disinfecting power.
4. Any surplus passed beyond the apex should be resorbed easily.
5. Should be inserted easily into the canal and removed easily if necessary.
6. Should not be soluble in water.
7. Should not discolor the tooth.
8. Should be radiopaque.
9. Should be harmless to the adjacent tooth germ.

### TOP Reference Ideal Requirements *(TOP Reference, p360)*
* Resorb at a similar rate as the primary root.
* Harmless to the periapical tissues and the permanent tooth germ; resorb readily if pressed beyond the apex.
* Stable disinfecting power.
* Inserted easily and removed easily if necessary.
* **Adhere to the walls of the canal and not shrink.**
* Not soluble in water.
* Radiopaque and not discolour the tooth.

**No material currently available meets all these criteria.** The most commonly used are zinc oxide eugenol paste, iodoform paste and calcium hydroxide *(TOP p360)*.

### AAPD Guideline on Filling Materials *(AAPD Guideline, p4)*
After drying, a resorbable material such as **nonreinforced ZOE, iodoform-based paste, or iodoform plus calcium hydroxide** fills the canals; a recent systematic review reports **ZOE performed better long term than iodoform-based pastes** (guideline statement; differs from the textbook preference for Vitapex)."""
            },
            {
                "title": "5. Armamentarium & Materials: Success-Rate Data",
                "content": """### Table 55.1 - Success of Pulpectomy in Primary Molars by Filling Material *(TPD4 Reference, p712)*
| Investigator | Year | Follow-up (months) | Teeth | Material | Success |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Rabinowitch | 1953 | N/A | 1363 | Black ZOE | 99.5% (calculated) |
| Gould | 1972 | 7-26 | 29 | ZOE | 82.9% (calculated) |
| Fuchino T et al. | 1978 | 1-19 | 130 | Vitapex | 86.2-97.7% |
| Rifkin | 1980 | 12 | 26 | KRI | 89.0% |
| Hideki C et al. | 1981 | 24-54 | 183 | Vitapex | 93.5% |
| Coll et al. | 1985 | 6-36 | 33 | ZOE | 80.5% |
| Coll et al. | 1985 | 60-82 | 29 | ZOE | 86.1% |
| Garcia-Godoy | 1987 | 6-24 | 55 | KRI | 95.6% |
| Reyes | 1989 | 6-24 | 53 | KRI + FC + Ca(OH)2 | 100.0% |
| Barr et al. | 1991 | 12-74 | 62 | ZOE + FC | 82.3% |
| Holan et al. | 1993 | 6-48 | 34 | ZOE | 65% |
| Holan et al. | 1993 | 6-48 | 44 | KRI | 84% |
| Coll et al. | 1999 | 3-22 | 33 | Vitapex | 100% |
| Fuks et al. | 2002 | 6-52 | 55 | Endoflas | 70% |

### ZOE Success Quoted in the Text *(TPD4 Reference, p712)*
Barr et al. 82.3 percent; Gould 86.1 percent; Coll et al. 86.1 percent; Barcelos et al. 85 percent with overfilling evident even after the evaluation period. **Note:** the text gives Gould 86.1% whereas Table 55.1 gives Gould 82.9% - both printed values kept.

### Research on Obturation Techniques *(TPD4 Reference, p711, p718)*
| Study | Finding |
| :--- | :--- |
| **Aylard and Johnson; Dandashi et al.** | Lentulo spiral in a slow-speed handpiece was superior in straight and curved primary canals (in vitro) |
| **Torres et al.** | Ca(OH)2 radiodensity in a curved canal was significantly greater with the lentulo spiral-only technique |
| **Sigurdsson et al.** | Lentulo application was more homogeneous than injection of Ca(OH)2 paste |
| **Deonizio et al.** | **15,000 rpm** filled the **apical third** better; **5,000 rpm** the **cervical and middle thirds** |
| **Memarpour et al.** | Optimal filling more often with the Lentulo than with the packing technique |
| **Grover et al.** | **Pastinject** most effective among lentulo spiral, bidirectional spiral, Pastinject and pressure syringe |
| **Pandranki et al.** | With Endoflas, motor driven lentulo spiral and pluggers were almost equally efficient; both better than NaviTip |

**Conflict kept:** most studies favour the lentulo spiral, but Grover et al. ranked Pastinject first *(p711)*.

### Instruments *(TPD4 Reference, p710-711; TOP Reference, p361-363)*
Endodontic pressure syringe (syringe barrel, threaded plunger, wrench, threaded needle); mechanical syringe with **30 gauge** needle; tuberculin syringe with standard **26 gauge, 3/8th inch** needle; endodontic plugger with rubber stop; lentulospiral on micromotor handpiece (Fig. 8.9); endodontic instrument holder (Fig. 8.10); reamer; amalgam plugger; paper points; wet cotton pellet."""
            },
            {
                "title": "6. Step-by-Step Obturation Techniques",
                "content": """### TPD4 Reference Techniques *(TPD4 Reference, p710-711)*
1. **Endodontic pressure syringe** (syringe barrel, threaded plunger, wrench, threaded needle): needle placed **1 mm short of the apex**; with a slow withdrawing motion the needle is withdrawn **3 mm with each quarter turn** of the screw until the canal is visibly filled at the orifice. **Disadvantages:** overfill, more time, more voids.
2. **Mechanical syringe (Greenberg 1971):** cement loaded into a syringe with a **30 gauge** needle per manufacturer's recommendation and expressed into the canal with continuous pressure while withdrawing.
3. **Jiffy tubes (Riffcin 1980):** standardized ZOE mix loaded into the tube, placed at the canal orifice and expressed with a **downward squeezing motion** until the orifice appears visibly filled.
4. **Tuberculin syringe (Aylard and Johnson 1987):** standard **26 gauge, 3/8th inch** needle; material expressed by slow finger pressure until visibly filled at the orifice. **Disadvantage:** the tip is difficult to separate during injection, which may compromise filling and increase voids.
5. **Incremental filling (Gould 1972):** endodontic plugger matched to canal size with rubber stop places a thick mix shaped into a **flame** corresponding to the canal, tapped gently into the apical area. **Disadvantages:** poor consistency of material; voids from incomplete condensation.
6. **Reamer technique:** reamer coated with ZOE paste inserted with **clockwise** rotation and a **vibratory** motion so the material reaches the apex, then withdrawn while the clockwise rotation continues.
7. **Insulin syringe (Nagar et al.):** homogeneous ZOE mix loaded, stopper set to the working length, needle kept about **2 mm short of the apex**; material pressed in while the needle is retrieved outward.
8. **NaviTip (Ultradent):** thin, flexible metal tip in different lengths, with an adjustable rubber stop; it can express **Endoseal**, a syringe-delivered ZOE-based sealer.
9. **Bidirectional spiral (Musikant 1998):** coronal spirals spin the material down toward the apex and apical spirals spin it up toward the coronal end, so a **minimal amount passes the apex**.
10. **Pastinject (Micromega):** paste carrier with **flattened blades** that improve placement; fewest voids in Grover et al.
11. **Lentulospiral (Kopel 1970):** dipped into the mix, introduced to its predetermined length and rotated; paste added until the canal is filled.
    * Take a lentulo **one size smaller** than the last file (printed "last fill"). Coat the canals with a **very thin** mix, then insert the **thick** mix at **slow speed**.
    * **Two precautions:** always work short of the working length; start the motion only after entering the canal orifice.
    * One of the best methods for consistency, voids and filling. **Disadvantages:** overfill and instrument breakage.
12. **Others:** amalgam plugger (Nosonwitz 1960, King 1984); paper points (Spedding 1973); plugging with wet cotton pellet (Donnenberg 1974); incremental filling with reamer.

**Two books differ on the reamer:** TPD4 withdraws it with **clockwise** rotation continuing; TOP coats the walls with the reamer rotated **anticlockwise** while withdrawing.

### TOP Reference Techniques *(TOP Reference, p361-363)*
1. Larger canals: thin mix coats the walls with a **reamer rotated anticlockwise while withdrawing slowly**, followed by a thicker mix pushed manually.
2. **Lentulo spiral** on a micromotor handpiece; check the direction of rotation so the material flows into the canal (Figs 8.9, 8.10).
3. **Endodontic pressure syringe** for ZOE; the **Vitapex syringe is introduced up to 1/5 the distance from the apex** and the material injected slowly as it is withdrawn.
4. Whatever the method, prevent extrusion; check adequacy by radiograph; a small amount of ZOE forced through the foramen is left alone since it is resorbable (Fig. 8.11 - over obturation of distal root of mandibular second molar).
5. Place a fast-set temporary cement in the chamber over the canal filling; restore with a stainless steel crown.

### Final Steps (TPD4 third appointment, p710)
Coat walls with thin watery mix using a reamer, then thick mix with lentulospirals; add fresh mix until no more can be incorporated; seal chamber with temporary restoration; recall after 1 week; final restoration and stainless steel crown."""
            },
            {
                "title": "7. Errors, Failures & Complications",
                "content": """| Problem | Cause | Management / prevention | Source |
| :--- | :--- | :--- | :--- |
| Underfilling | Thick ZOE mixes | Pressure syringe; underfilling often clinically acceptable | *TOP p360* |
| Overfilling with ZOE | Material forced through foramen | Mild foreign body reaction; small excess left alone as it resorbs | *TOP p360, p363* |
| Slow resorption of ZOE | Material property | Prefer resorbable pastes; monitor for over-retention | *TPD4 p712; TOP p363* |
| Periapical irritation, bone and cementum necrosis, deflected successor | ZOE extrusion | Avoid extrusion | *TPD4 p712* |
| Overfilled Vitapex | Extrusion | Resorbs in 1 or 2 weeks, no foreign body reaction | *TPD4 p714* |
| Overfill and broken lentulo | Working to full length; starting outside the orifice | Work short of the working length; start only inside the orifice | *TPD4 p711* |
| Voids | Tuberculin tip separation; poor condensation; pressure syringe | Lentulo spiral or Pastinject | *TPD4 p710-711* |
| Yellowish tooth | Iodoform paste | Weigh in anterior teeth (extra) | *TPD4 p714* |
| Wrong lentulo rotation | Material pulled out of canal | Check rotation direction | *TOP p363* |
| Gutta percha in primary teeth | Non-resorbable | Contraindicated | *TOP p361* |"""
            },
            {
                "title": "8. Comparison Tables",
                "content": """### Comparison of Materials for Pulpectomy in Primary Teeth (Table 8.12) *(TOP Reference, p363, read from page image; Y = yes)*
| Property | ZOE | Ca(OH)2 with iodoform (Vitapex) | KRI paste |
| :--- | :--- | :--- | :--- |
| 1. Resorbs at the same rate as the tooth | - | - | - |
| 2. Harmless | Y | Y | Y |
| 3. Overfill resorbs | - | Y | Y |
| 4. Antiseptic | Y | Y | Y |
| 5. Easily applied | - | Y | - |
| 6. Adheres to the wall | Y | Y | Y |
| 7. Easily removed | - | Y | Y |
| 8. Radiopaque | Y | Y | Y |
| 9. No discolouration | Y | Y | Y |

Vitapex - Neo Dental Chemical Products Co. Ltd., Tokyo, Japan (2000).

### ZOE versus Vitapex versus KRI *(TPD4 Reference, p712-714; TOP Reference, p361)*
| Feature | ZOE | Vitapex | KRI paste |
| :--- | :--- | :--- | :--- |
| Resorption | Slower than root | Faster than root (TPD4) / slightly faster (TOP) | Rapid |
| Extruded material | Foreign body reaction, may deflect successor | Resorbed in 1 or 2 weeks | Rapidly replaced by normal tissue |
| Success | 65% (Holan 1993) to 86.1% | 96 to 100% | 84% (Holan 1993) to 95.6% |
| Sets hard | Yes | No | No - removable for retreatment |"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Castagnola** gave the ideal requirements *(TPD4 p711)*.
* **ZOE:** Bonastre 1837, Chisholm 1876, Sweet 1930 *(p712)*.
* **Kopel 1970** lentulospiral; **Gould 1972** incremental; **Greenberg 1971** mechanical syringe; **Spedding and Krakow 1965** pressure syringe *(p710-711)*.
* **Needle numbers:** pressure syringe 1 mm short, withdrawn 3 mm per quarter turn; mechanical syringe 30 gauge; tuberculin 26 gauge 3/8 inch *(p710)*.
* **Newer systems:** insulin syringe 2 mm short; bidirectional spiral, Musikant 1998; Pastinject has flattened blades *(TPD4 p711)*.
* **Lentulo speed:** 15,000 rpm for the apical third, 5,000 rpm for the cervical and middle thirds *(TPD4 p711)*.
* **KRI:** iodoform 80.8%, camphor 4.86%, parachlorophenol 2.025%, menthol 1.215% *(TOP p361)*.
* **Vitapex** syringe up to 1/5 the distance from the apex *(TOP p363)*.
* **Catch question:** Which property is met by none of ZOE, Vitapex and KRI in Table 8.12? Resorbs at the same rate as the tooth *(TOP p363)*."""
            },
            {
                "title": "10. Must-Draw Diagram: Obturation Techniques",
                "content": """Draw a **primary molar root** with four labelled inset methods: **pressure syringe needle 1 mm short withdrawn 3 mm per quarter turn**, **lentulospiral rotating paste in**, **plugger tapping a flame-shaped thick mix (Gould)**, and **tuberculin 26 gauge syringe**, with the **successor germ** below the apex. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Obturation Techniques for Primary Teeth (TPD4 Reference, p710-711)",
                "headers": ["Technique", "Credited to", "Key number"],
                "rows": [
                    ["Endodontic pressure syringe", "Greenberg; Spedding and Krakow 1965", "1 mm short; withdraw 3 mm per quarter turn"],
                    ["Mechanical syringe", "Greenberg 1971", "30 gauge needle"],
                    ["Jiffy tubes", "Riffcin 1980", "Downward squeezing motion"],
                    ["Tuberculin syringe", "Aylard and Johnson 1987", "26 gauge, 3/8 inch needle"],
                    ["Insulin syringe", "Nagar et al.", "Needle 2 mm short of the apex"],
                    ["Bidirectional spiral", "Musikant 1998", "Minimal material past the apex"],
                    ["Pastinject", "Micromega", "Flattened blades; best in Grover et al."],
                    ["Incremental filling", "Gould 1972", "Flame-shaped thick mix with plugger"],
                    ["Lentulospiral", "Kopel 1970", "Rotated to predetermined length"]
                ]
            }
        ],
        "must_draw": "Primary molar root with four inset obturation methods: pressure syringe (1 mm short, 3 mm per quarter turn), lentulospiral, plugger with flame-shaped thick mix, tuberculin 26 gauge syringe, with the successor germ below.",
        "viva_questions": [
            "What is the aim of obturation? (Answer: To prevent recontamination of the canal from apical or coronal leakage and to isolate and neutralize remaining pulpal tissue or bacteria [TPD4 p710].)",
            "Who gave the ideal requirements of a primary root canal filling material? (Answer: Castagnola [TPD4 p711].)",
            "List four ideal requirements. (Answer: Resorbs with the root, stable disinfecting power, surplus resorbs, radiopaque, harmless to tooth germ, no discoloration, insoluble in water [TPD4 p711].)",
            "Who described the endodontic pressure syringe technique? (Answer: Spedding and Krakow in 1965, syringe developed by Greenberg [TPD4 p710]; TOP credits Camp 1984 [TOP p360].)",
            "How is the pressure syringe needle used? (Answer: Placed 1 mm short of the apex and withdrawn 3 mm with each quarter turn of the screw [TPD4 p710].)",
            "Who advocated the lentulospiral technique? (Answer: Kopel in 1970 [TPD4 p711].)",
            "What gauge needle is used in the tuberculin syringe technique? (Answer: Standard 26 gauge, 3/8th inch (Aylard and Johnson 1987) [TPD4 p710].)",
            "Who discovered ZOE and who first recommended it for primary root canals? (Answer: Bonastre 1837 discovered it; Sweet 1930 described it for primary teeth [TPD4 p712].)",
            "Give the limitations of ZOE. (Answer: Slow resorption, periapical irritation, necrosis of bone and cementum, alters the path of erupting teeth [TPD4 p712].)",
            "What is the composition of Vitapex? (Answer: Calcium hydroxide, iodoform and oil additives [TPD4 p712; TOP p361].)",
            "How long does extruded Vitapex take to resorb? (Answer: 1 or 2 weeks, with no foreign body reaction [TPD4 p714].)",
            "Give the composition of KRI paste. (Answer: Iodoform 80.8%, camphor 4.86%, parachlorophenol 2.025%, menthol 1.215% [TOP p361].)",
            "What success did Holan et al. (1993) report for KRI versus ZOE? (Answer: 84% versus 65% [TPD4 p712; TOP p361].)",
            "Why is gutta percha contraindicated in primary teeth? (Answer: It is not resorbable [TOP p361].)",
            "What is the composition of Maisto paste? (Answer: Zinc oxide 14 g, iodoform 42 g, thymol 2 g, chlorophenol camphor 3 cc, lanolin 0.50 g [TOP p361].)",
            "What is the ultimate goal of obturation? (Answer: A fluid-tight seal along the length of the root canal system, from the coronal opening to the apical termination [TPD4 p710].)",
            "How does the bidirectional spiral avoid overfilling? (Answer: Coronal spirals drive paste apically and apical spirals drive it coronally, so minimal material passes the apex; Musikant 1998 [TPD4 p711].)",
            "Two precautions with a lentulo spiral? (Answer: Work short of the working length, and start rotation only after entering the canal orifice [TPD4 p711].)",
            "How does calcium hydroxide kill bacteria? (Answer: Hydroxyl ions are released and enzymes of the bacterial cytoplasmic membrane are inactivated [TPD4 p714].)",
            "Why avoid calcium hydroxide paste over a hyperemic pulp? (Answer: Contact with vital remnants can trigger inflammatory root resorption [TPD4 p714].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 3: LSTR AND NEWER PASTES (4th edition)
    # ------------------------------------------------------------------
    {
        "id": "pulp_ch55_lstr_newer_pastes",
        "title": "Lesion Sterilization and Tissue Repair, and Newer Obturating Pastes",
        "badge": "Short Note Model",
        "category": "Pulp Therapy",
        "reading_time": "9 min read",
        "key_points": [
            "LSTR was developed by the Niigata University School of Dentistry: damaged tissue may repair if lesions are disinfected (TPD4 Reference, p715).",
            "It is also called noninstrumentation endodontic treatment (NIET) and uses a triple antibiotic paste of metronidazole, ciprofloxacin and minocycline (TPD4 Reference, p715).",
            "Pinky et al.: ratio 1:3:3, one part ciprofloxacin to three parts each of metronidazole and minocycline; ornidazole can replace metronidazole (TPD4 Reference, p715).",
            "Trairatvorakul and Detsomboonrat: three mixture cannot replace conventional root canal treatment (TPD4 Reference, p715).",
            "AAPD uses clindamycin instead of minocycline and prefers LSTR when the tooth is needed for less than 12 months and shows root resorption (AAPD Guideline, p4-5).",
            "Endoflas-CF is free of chlorophenol, Calen paste is a radiopaque calcium hydroxide, and Pulpotec has iodoform as its main component (TPD4 Reference, p714).",
            "Rawi: induced periapical bleeding with MTA in nonvital deciduous molars, the clot acting as a scaffold (TPD4 Reference, p718)."
        ],
        "clinical_pearl": "LSTR treats the infection, not the canal: the paste sits on the pulpal floor and the canals are not filed, which suits a resorbing tooth needed only for a short time.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Short Notes (5 Marks each):** (a) Lesion sterilization and tissue repair; (b) Triple antibiotic paste; (c) Newer obturating materials for primary teeth.
* **Brief Answers (2 Marks each):** (1) NIET; (2) Ratio of the three mixture; (3) Endoflas-CF; (4) Calen paste; (5) Which drug of the mixture discolors teeth?

### Formal Verbatim Definitions
> **Theory of LSTR (TPD4):** "The theory behind lesion sterilization and tissue repair (LSTR) is that the repair of damaged tissue might occur if lesions are disinfected." *(TPD4 Reference, p715)*

> **LSTR (AAPD Guideline):** "Lesion sterilization/tissue repair (LSTR) is a procedure that usually has no instrumentation of the root canals but, instead, an antibiotic mixture is placed in the pulp chamber which is intended to disinfect the root canals." *(AAPD Guideline, p4)*

* **Origin:** Niigata University School of Dentistry.
* **Other name:** noninstrumentation endodontic treatment (**NIET**) *(TPD4 Reference, p715)*."""
            },
            {
                "title": "2. Classification: Antibiotic Mixtures and Newer Pastes",
                "content": """### Antibiotic Mixtures
| Mixture | Drugs | Source |
| :--- | :--- | :--- |
| **Three mixture** | Metronidazole + ciprofloxacin + minocycline | *TPD4 p715* |
| **Modified** | Ornidazole in place of metronidazole (Pinky et al.) | *TPD4 p715* |
| **Four mixture** | Contains rifampicin; its other drugs are not listed | *TPD4 p715* |
| **AAPD mixture** | Clindamycin + metronidazole + ciprofloxacin | *AAPD p4* |

### Newer Obturating Pastes *(TPD4 Reference, p714-715)*
| Paste | What it is |
| :--- | :--- |
| **Endoflas-CF** | Endoflas without chlorophenol |
| **Calen paste with zinc oxide** | Radiopaque Ca(OH)2 thickened with zinc oxide |
| **Pulpotec** | Iodoform is the main component |
| **Zinc oxide + aloe vera** | Herbal additive |
| **Zinc oxide + ozonated oil** | Ozone, an energized gaseous form of oxygen |
| **Zinc oxide + propolis (ZOP)** | Al-Ostwani et al. *(p712)* |"""
            },
            {
                "title": "3. Governing Principles: How They Work",
                "content": """### LSTR *(TPD4 Reference, p715)*
* The material can produce **vascular changes** in the pulp: inflammation and granulation tissue.
* Connective tissue and macrophages undergo **metaplasia** to form osteoclast-like multinucleated giant **odontoclasts**.
* The remaining vital pulp cells proliferate and form new pulp tissue into the coronal chamber, "so called **pulp revascularization**".

### Newer Pastes *(TPD4 Reference, p714-715)*
* **Endoflas-CF:** removing chlorophenol removes its **fixation effect**, which may affect osteoblast cells, and so avoids radiolucent lesions after treatment.
* **Calen paste + zinc oxide:** prevented pathologic root resorption and induced new bone formation; zinc oxide gives better consistency.
* **Pulpotec:** antiseptic, antibacterial and anti-inflammatory.
* **Aloe vera:** enhances wound healing - macrophage recruitment, collagen synthesis, wound contraction.
* **Ozonated oil:** strong oxidizing agent; bactericidal and fungicidal. Chandra et al. credited its success to the antibacterial and healing properties of **ozone peroxides**.

### Induced Bleeding (Regenerative Approach) *(TPD4 Reference, p718)*
**Rawi** applied a **blood clot technique** with **MTA** in nonvital deciduous molars. Inducing periapical bleeding was called a necessary step: the clot serves as a **matrix or scaffold** and brings mesenchymal stem cells from the periapical area."""
            },
            {
                "title": "4. Indications & Contraindications",
                "content": """### LSTR *(AAPD Guideline, p4-5; the textbook lists none)*
* **Indications:** primary tooth with irreversible pulpitis or necrosis; preferred to pulpectomy when it is to be kept for **less than 12 months** and shows **root resorption**.
* **Contraindications:** allergy to the agents; excessive internal or external resorption; tooth nearing exfoliation; perforated pulpal floor; risk of infective endocarditis.

### Pulpotec *(TPD4 Reference, p714)*
* Necrotic primary teeth, and teeth showing a bone lesion; it helps reduce the clinical signs of infection."""
            },
            {
                "title": "5. Armamentarium & Materials",
                "content": """| Item | Use | Source |
| :--- | :--- | :--- |
| **EDTA** (ethylenediaminetetraacetic acid) | Chemical cleaning of the access cavity walls | *TPD4 p715* |
| **37% phosphoric acid** | The same step in the guideline | *AAPD p4* |
| **Triple antibiotic paste** | Covers the pulpal floor | *TPD4 p715* |
| **Polyethylene glycol and macrogol** | Vehicle for the paste | *AAPD p4* |
| **10% sodium hypochlorite pellet** | Controls hemorrhage | *AAPD p4* |
| **Light-cured GIC; stainless steel crown** | Cover and final restoration | *AAPD p4* |"""
            },
            {
                "title": "6. Step-by-Step Procedure",
                "content": """### Textbook Sequence *(TPD4 Reference, p715)*
1. Prepare the access cavity.
2. Mechanical debridement.
3. Clean the walls chemically with **EDTA**.
4. Cover the **pulpal floor** with the three mixture antibiotic paste.

### Details Added by the AAPD Guideline *(p4)*
1. Enlarge the canal orifices with a round bur into medication receptacles.
2. Clean the walls with 37% phosphoric acid, rinse and dry.
3. Control bleeding with a pellet in 10% sodium hypochlorite.
4. Place the antibiotic mix over the floor.
5. Cover with light-cured glass ionomer; restore, preferably with a stainless steel crown."""
            },
            {
                "title": "7. Evidence, Limitations & Complications",
                "content": """| Study | Finding | Source |
| :--- | :--- | :--- |
| **Hoshino et al.** | Rifampicin, in the four mixture, discolors the tooth | *TPD4 p715* |
| **Pinky et al.** | Ratio 1:3:3; ornidazole has longer action, better efficacy and slower metabolism than metronidazole | *TPD4 p715* |
| **Trairatvorakul and Detsomboonrat** | Three mixture **cannot replace** conventional root canal treatment | *TPD4 p715* |
| **Khairwa et al.** | Zinc oxide + aloe vera: good success; an alternative to ZOE | *TPD4 p715* |
| **Chandra et al.** | Zinc oxide + ozonated oil: good clinical success at 12 months | *TPD4 p715* |

**Discoloration, sources differ:** the textbook blames **rifampicin** *(TPD4 p715)*; the guideline warns of staining with **minocycline** and recommends mixtures without tetracycline *(AAPD p4)*."""
            },
            {
                "title": "8. Comparison Tables",
                "content": """### LSTR in the Textbook and in the Guideline
| Point | TPD4 Reference (p715) | AAPD Guideline (p4) |
| :--- | :--- | :--- |
| Third drug | Minocycline | Clindamycin |
| Wall cleaning | EDTA | 37% phosphoric acid |
| Staining blamed on | Rifampicin | Minocycline |
| Place in treatment | Cannot replace root canal treatment | Preferred for short-term teeth with resorption |

### Endoflas versus Endoflas-CF *(TPD4 Reference, p714)*
| Feature | Endoflas | Endoflas-CF |
| :--- | :--- | :--- |
| Chlorophenol | Present in the liquid | Absent |
| Fixation effect | Possible effect on osteoblasts | Removed |"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **LSTR = Niigata; NIET** is the same treatment *(TPD4 p715)*.
* **1:3:3** = ciprofloxacin : metronidazole : minocycline *(TPD4 p715)*.
* **CF** = chlorophenol free *(TPD4 p714)*.
* **Catch question:** are the canals filed in LSTR? No, usually not *(TPD4 p715; AAPD p4)*.
* **Catch question:** which drug can replace metronidazole? Ornidazole *(TPD4 p715)*."""
            },
            {
                "title": "10. Must-Draw Diagram: LSTR in a Primary Molar",
                "content": """Draw a **primary molar** with **antibiotic paste on the pulpal floor**, glass ionomer above it, a stainless steel crown, and **unfiled canals**. Beside it write the **1:3:3** drug ratio. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "LSTR versus Pulpectomy (TPD4 p710, p715; AAPD p4-5)",
                "headers": ["Feature", "LSTR", "Pulpectomy"],
                "rows": [
                    ["Canals", "Usually not instrumented", "Filed, irrigated and dried"],
                    ["Material", "Triple antibiotic paste on the floor", "Resorbable paste in the canals"],
                    ["Best for", "Tooth needed under 12 months, with resorption", "Minimal or no root resorption"]
                ]
            }
        ],
        "must_draw": "Primary molar treated by LSTR: antibiotic paste on the pulpal floor, glass ionomer, stainless steel crown, unfiled canals, with the 1:3:3 ratio.",
        "viva_questions": [
            "Who developed LSTR? (Answer: Niigata University School of Dentistry [TPD4 p715].)",
            "What is the theory of LSTR? (Answer: Damaged tissue might repair if lesions are disinfected [TPD4 p715].)",
            "Expand NIET. (Answer: Noninstrumentation endodontic treatment [TPD4 p715].)",
            "Name the three drugs in the textbook mixture. (Answer: Metronidazole, ciprofloxacin and minocycline [TPD4 p715].)",
            "In what ratio are they mixed? (Answer: 1:3:3, ciprofloxacin, metronidazole, minocycline [TPD4 p715].)",
            "Which drug can replace metronidazole and why? (Answer: Ornidazole; longer action, better efficacy, slower metabolism [TPD4 p715].)",
            "What cleans the access cavity walls? (Answer: EDTA in the textbook [TPD4 p715]; 37% phosphoric acid in the guideline [AAPD p4].)",
            "Which drug of the four mixture discolors teeth? (Answer: Rifampicin [TPD4 p715].)",
            "Can three mixture replace root canal treatment? (Answer: No, according to Trairatvorakul and Detsomboonrat [TPD4 p715].)",
            "Why was Endoflas-CF developed? (Answer: To remove the fixation effect of chlorophenol on osteoblasts and avoid radiolucent lesions [TPD4 p714].)",
            "What is Calen paste? (Answer: A radiopaque calcium hydroxide paste; zinc oxide improves its consistency [TPD4 p714].)",
            "Main component of Pulpotec? (Answer: Iodoform [TPD4 p714].)",
            "How does aloe vera help healing? (Answer: Macrophage recruitment, collagen synthesis and wound contraction [TPD4 p715].)",
            "What does the blood clot do in Rawi's technique? (Answer: Acts as a scaffold and brings mesenchymal stem cells from the periapical area [TPD4 p718].)",
            "When does the AAPD prefer LSTR? (Answer: Tooth to be kept under 12 months and showing root resorption [AAPD p5].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 4: APEXIFICATION
    # ------------------------------------------------------------------
    {
        "id": "pulp_ch55_apexification",
        "title": "Apexification of Nonvital Immature Permanent Teeth",
        "badge": "15-Mark Essay Model",
        "category": "Pulp Therapy",
        "reading_time": "15 min read",
        "key_points": [
            "Apexification: a method of inducing apical closure by formation of mineralized tissue in the apical region of a nonvital permanent tooth with an incompletely formed root apex (TPD4 Reference, p715).",
            "Cohen: induce development of the root apex of an immature pulpless tooth by formation of osteocementum/bone like tissue; Morse et al. (1990) gave a similar definition (TPD4 Reference, p715).",
            "Indicated for nonvital permanent teeth with open apex (blunderbuss canals); objective is apical closure or an apical calcific barrier against which obturation can be done (TPD4 Reference, p715).",
            "Calcium hydroxide method: Ca(OH)2 filled 2 mm short of the radiographic apex, barium sulfate for radiopacity; re-entry after 6 to 24 months (TPD4 Reference, p716).",
            "Frank (1966) used calcium hydroxide with camphorated monochlorophenol (CMCP); Weine (1976) noted five possible outcomes at the 6 month recall (TOP Reference, p367).",
            "MTA apical plug: tapped in at the apical 3 to 4 mm, hardening checked after 2 days, recall at 3 to 6 months (TPD4 Reference, p717); AAPD reports MTA plug success greater than 94% (AAPD Guideline, p7).",
            "Evaluation every 3 months; quality of the barrier tested with a size 35 file; barrier may take 3 months to a year or more (TOP Reference, p367-368)."
        ],
        "clinical_pearl": "Apexification builds a wall at the end of a wide, thin-walled root so a filling can be packed against it - but the walls stay thin, so these teeth fracture more easily: the more developed the root when the pulp died, the better the prognosis.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Define apexification. Discuss its indications, materials and procedure, and differentiate it from apexogenesis. (Textbook questionnaire items 5 and 6, *TPD4 Reference, p718*.)
* **Short Notes (5 Marks each):** (a) Frank's criteria for apexification (questionnaire item 7); (b) MTA apical barrier versus calcium hydroxide apexification; (c) Problems in treating an immature incisor with a necrotic pulp.
* **Brief Answers (2 Marks each):** (1) Define apexification (Cohen); (2) What is a blunderbuss canal? (3) How short of the apex is Ca(OH)2 placed? (4) When is the tooth re-entered? (5) Which file size tests the apical barrier?

### Formal Verbatim Definitions
> **Apexification (TPD4):** "It is a method of inducing apical closure by formation of a mineralized tissue in the apical region of a nonvital permanent tooth with an incompletely formed root apex." *(TPD4 Reference, p715)*

> **Apexification (Cohen):** "It is defined as a method to induce development of the root apex of an immature pulpless tooth by formation of osteocementum/bone like tissue." *(TPD4 Reference, p715)*

> **Apexification (Morse et al. 1990):** "Apexification is a method of inducing apical closure through the formation of mineralized tissue in the apical pulp region of a nonvital tooth with an incompletely formed root and an open apex." *(TPD4 Reference, p715)*

> **Apexification (TOP, Table 8.13):** "It is the method of inducing the development of root apex in an immature pulpless tooth by formation of osteocementum or other bone like tissue." *(TOP Reference, p364)*

> **Apexification (AAPD Guideline):** "Apexification is a method of inducing root end closure of an incompletely formed nonvital permanent tooth by removing the coronal and nonvital radicular tissue just short of the root end." *(AAPD Guideline, p7)*

> **Immature permanent tooth (TOP):** "An immature permanent tooth is defined as one where the apex can be considered to be open." *(TOP Reference, p364)*

> **Regenerative endodontic treatment (AAPD Guideline):** "defined as biologically-based procedures designed to physiologically repair and regenerate damaged tooth structure, including dentin and root structures, as well as the pulp-dentin complex." *(AAPD Guideline, p7)*"""
            },
            {
                "title": "2. Classification: Materials and Methods of Root End Closure",
                "content": """### Materials Used *(TPD4 Reference, p715)*
* Zinc oxide eugenol.
* Metacresylacetate - camphorated parachlorophenol.
* Tricalcium phosphate + beta-tricalcium phosphate.
* Resorbable tricalcium phosphate.
* Collagen - calcium phosphate gel.
* Calcium hydroxide.
* Mineral trioxide aggregate.

### Materials Listed by TOP *(TOP Reference, p364, p367)*
Antiseptic and antibiotic paste (as reported by Frank), zinc oxide and metacresylacetate-camphorated parachlorophenol, tricalcium phosphate, collagen-calcium phosphate gel, resorbable tricalcium phosphate, ceramic, calcium hydroxide, empty canals and even no treatment at all.

### Forms of Calcium Hydroxide *(TOP Reference, p367)*
Most widely used and tested. Dry powder packed into the canal; powder with water; powder with intracanal medicaments or methyl cellulose; **calcium hydroxide points (58% calcium hydroxide, 42% gutta percha and colouring agent)**. There is little justification for mixing with an intracanal medicament: most are cytotoxic, and the antibacterial effect comes from Ca(OH)2.

### Nonvital Options for Immature Permanent Teeth *(AAPD Guideline, p7)*
1. **Apexification** with Ca(OH)2 (traditional) or an **apical barrier/plug of MTA or other calcium silicate**.
2. **Regenerative endodontic treatment** (regeneration, pulp revascularization, revitalization).
3. **Pulpectomy (conventional root canal treatment)** for apexified permanent teeth.

**Print note:** the 4th edition prints "I(superscript 2)-tricalcium phosphate" for the third material *(TPD4 p715)*; the 3rd edition's beta-tricalcium phosphate *(TPD p665)* is the correct reading."""
            },
            {
                "title": "3. Governing Principles: The Problem of the Open Apex",
                "content": """### Problems of Treating an Immature Incisor with a Necrotic Pulp *(TOP Reference, p364)*
1. There is an open apex, hence **no hard tissue stop** against which gutta percha can be packed.
2. The open apex tends to be shaped like a **blunderbuss**, making it difficult to obturate the apex with root filling material.
3. **Apicectomy is not advisable** because the walls of immature roots are likely to fracture when sealing the root apex.
Root canal treatment of these teeth requires a root end closure technique to form a complete calcific barrier at the apex, against which a GP root filling can be condensed without sealant or GP going into periapical tissues.

### Alternative to Conventional Apexification *(TOP Reference, p368-369)*
* A good apical stop confines the filling to the canal and allows adequate condensation; immature pulpless teeth have parallel or divergent walls in the apical third, making a normal apical stop impossible.
* **MTA** appears a significant improvement for procedures in bone: the **first restorative material that consistently allows overgrowth of cementum**, and it may facilitate regeneration of the PDL.

### Shape after Apexification *(TOP Reference, p368)*
The canal wall does not change during apexification; after the barrier forms the canal keeps a **reverse taper**, best suited to a **thermoplasticized** obturation technique (Fig. 8.14a, b, c).

### Philosophy of Pulp Therapy in Children *(TPD4 Reference, p716-717)*
Teeth inflamed by caries do not represent a normal physiological system, so pulp treatment of primary teeth keeps them functional for a limited time. Success depends on good case selection, the child's general condition, parents' motivation, the cariogenicity of the mouth and follow-up. **The tooth is the best space maintainer and the pulp is the ideal filling material.**"""
            },
            {
                "title": "4. Indications & Objectives",
                "content": """### Indication
* For **nonvital permanent teeth with open apex (blunderbuss canals)** *(TPD4 Reference, p715)*.
* Nonvital permanent teeth with incompletely formed roots *(TOP Reference, p364; AAPD Guideline, p7)*.
* TOP Table 8.13: cases where there is no normal pulp tissue, i.e. the pulp has undergone irreversible pulpal necrosis *(p364)*.

### Objectives
* **TPD4 (p715):** to induce either closure of the open apical third of the root canal or the formation of an apical calcific barrier against which obturation can be achieved.
* **TOP (p364):** induce root end closure at the apices of immature roots as shown by periodic radiographs; no prolonged sensitivity, pain or swelling; no abnormal canal calcification, internal or external resorption, lateral root pathosis or breakdown of periradicular supporting tissues.
* **AAPD (p7):** root end closure or an apical barrier confirmed clinically and radiographically; no external root resorption, lateral root pathosis, root fracture or periradicular breakdown; **the tooth should continue to erupt and the alveolus continue to grow with the adjacent teeth**.

### Regenerative Endodontics - Indication and Objectives *(AAPD Guideline, p7)*
Nonvital permanent teeth with incompletely formed roots; should give increased root wall width and may increase root length; goals are elimination of symptoms, resolution of apical periodontitis, thickening of canal walls and continued root maturation with apical closure, aiming to regain pulp vitality - for these reasons it **may be preferred over traditional apexification**."""
            },
            {
                "title": "5. Armamentarium & Materials",
                "content": """| Item | Use | Source |
| :--- | :--- | :--- |
| Rubber dam, local anesthetic | Isolation | *TPD4 p716; TOP p367* |
| Barbed broach | Remove debris and necrotic pulp | *TPD4 p716* |
| Large reamers and files | Remove debris from the coronal half and circumferential enlargement | *TPD4 p716; TOP p367* |
| Saline / sodium hypochlorite | Irrigation (repeated gentle NaOCl helps debris removal) | *TPD4 p716; TOP p367* |
| Paper points | Drying | *TPD4 p716* |
| Calcium hydroxide powder and saline | Fill the canal 2 mm short of the radiographic apex | *TPD4 p716* |
| Barium sulfate | Added for radiopacity | *TPD4 p716* |
| Camphorated monochlorophenol (CMCP) | Pellet in chamber; mixed with Ca(OH)2 (Frank) | *TOP p367* |
| Large plugger or cone-shaped instrument | Force paste to the apex | *TOP p367* |
| MTA with distilled water; amalgam carrier | Apical plug | *TPD4 p717* |
| Paper point or plugger | Tap MTA into the apical 3 to 4 mm | *TPD4 p717* |
| Reinforced ZOE | Seal access after MTA, over wet cotton | *TPD4 p717* |
| Gutta percha or bonded resin | Obturate the remaining canal | *TPD4 p717* |
| Size 35 file | Test the quality of the apical barrier | *TOP p367* |
| Absorbable collagen wound dressing | Placed at the root end when closure cannot be achieved by MTA, so MTA can be packed | *AAPD p7* |"""
            },
            {
                "title": "6. Step-by-Step Procedures (Figs 55.5A to D)",
                "content": """### A. Calcium Hydroxide Apexification - TPD4 *(TPD4 Reference, p716)*
**First visit:**
1. Preoperative assessment: clinical evaluation of colour, mobility, tenderness and swelling.
2. Periapical radiograph evaluated.
3. When acute signs and symptoms are absent, instrumentation is recommended.
4. Rubber dam after local anesthesia.
5. Access gained into the pulp chamber.
6. Barbed broach removes debris and necrotic pulp from the canal.
7. Irrigation with saline.
8. Working length determined.
9. Circumferential enlargement with the file and saline irrigation remove infected dentin from the canal walls.
10. Canal dried with paper points.
11. **Ca(OH)2 powder fills to 2 mm short of the radiographic apex.**
12. Remainder of the canal filled with Ca(OH)2 and saline.
13. **Barium sulfate** added for radiopacity.
14. A dry pledget of Ca(OH)2 is ejected into the chamber and forced against the paste ahead of it.
15. Place temporary restoration.

**Second visit:** after **6 to 24 months**; tooth re-entered and apexification verified; **if complete, RCT is done**.

### B. Frank's Method - TOP *(TOP Reference, p367)*
**Frank in 1966** was among the first to describe Ca(OH)2 paste with **camphorated monochlorophenol (CMCP)** to stimulate root closure (Fig. 8.13):
1. Isolate with rubber dam and gain access to the chamber.
2. With large reamers and files remove debris from the coronal half and establish file length radiographically.
3. Clean, irrigate and dry with a paper point; repeated gentle NaOCl assists debris removal.
4. Seal a pellet of CMCP in the chamber with a provisional restoration.
5. On recall in **1 to 3 weeks**, remove the restoration and clean the canal.
6. **Avoid instrumentation of the dentin walls near the apex.**
7. Mix Ca(OH)2 and CMCP paste on a glass slab; carry it to the canal and force it to the apex with a large plugger or cone-shaped instrument to fill the canal completely; check by radiograph.
8. At the **6 month recall**, look for radiographic evidence of apical closure (Weine 1976 - five alternatives, section 7).
9. When apical closure is accomplished, complete the root canal filling.
10. If not complete, repeat cleaning and insertion of the Ca(OH)2-CMCP paste.

### C. MTA Apical Barrier - TPD4 (comparative chart) *(TPD4 Reference, p717)*
1. Ca(OH)2 therapy done.
2. After **1 to 2 weeks** of Ca(OH)2 therapy,
3. MTA powder mixed with distilled water and carried into the canal with an **amalgam carrier**.
4. Tapped in place with a paper point or plugger at the **apical 3 to 4 mm**.
5. Apical barrier formation verified with radiographs.
6. Wet cotton placed over the chamber and access sealed with reinforced ZOE.
7. **After 2 days** hardening of MTA is checked.
8. Remaining canal obturated with gutta percha or bonded resin.
9. Recall after **3 to 6 months**.

### D. Schwartz et al. (1999) MTA Protocol *(TOP Reference, p369)*
1. First appointment: calcium hydroxide placed and tooth temporized.
2. Second appointment (3 weeks later): tooth still had a sinus tract.
3. Third appointment: sinus healed; a **thick mix of MTA and saline** introduced into the canal and left to set overnight; next day obturated with gutta percha. Asymptomatic with normal periapical structures at 9 and 20 month recall.

### E. AAPD Guideline *(AAPD Guideline, p7)*
Ca(OH)2 traditionally placed for **2 weeks to 1 month** to disinfect; apical plug of MTA or other calcium silicate; collagen dressing at the root end if closure cannot be achieved; gutta percha for the remaining canal, or MTA or composite resin when walls are thin, to strengthen against fracture."""
            },
            {
                "title": "7. Evaluation, Outcomes, Failures & Complications",
                "content": """### Frank's Criteria for Apexification *(TPD4 Reference, p717)*
1. Apex is closed, through minimum recession of the canal.
2. Apex is closed with no change in root space.
3. Radiographically apparent calcific bridge at the apex.
4. No radiographic evidence of apical closure, but on clinical instrumentation there is a definite stop at the apex, indicating calcific repair.

### Weine (1976) - Five Alternatives at 6 Month Recall *(TOP Reference, p367)*
1. No apparent apical closure, but a resistance point when a file is inserted.
2. Radiographic evidence of a calcified bridge at the apex.
3. Apical closure without canal space changes.
4. Normal continuance of apical closure.
5. Increased radiographic evidence of resolution of apical pathology.

### Follow-up *(TPD4 Reference, p716; TOP Reference, p367-368)*
* Apical development (Figs 55.6A to D) is monitored by comparing pre- and postoperative radiographs: formation of calcific bridge; continued apical development; absence of internal resorption or periapical radiolucency *(TPD4)*.
* **Fig. 55.6, four calcific responses after apexification** *(TPD4 Reference, p717)*: (A) calcification **at the apex**; (B) calcification **coronal to the apex**; (C) **root growth and apical calcification**; (D) **dystrophic calcification**.
* First evaluation after **3 months**; radiographic hard tissue is not reliable - test the barrier with a **size 35 file**; if the file penetrates easily, so will the obturating material, so reapply Ca(OH)2 *(TOP)*.
* Little change at 3 months - recall after another 3 months; Ca(OH)2 need not be changed if it fills the canal and the coronal seal is satisfactory; any doubt requires replacement of both *(TOP)*.
* **Shalini Gupta et al. (1999):** continued root formation in a carious non-vital immature mandibular second premolar after a **single visit** Ca(OH)2 apexification; barrier and a separate mesioapically growing root in 7 months; supports that frequent changing of Ca(OH)2 is not always required *(TOP p367-368)*.
* Evaluation repeated every 3 months until apical bridging; may take **as little as 3 months or as long as a year or more**, depending on apical destruction and repair ability *(TOP p368)*.
* Fig. 8.12c: apical constriction formed by **12-13 months** *(TOP p365)*.

### Complications
| Problem | Cause | Prevention | Source |
| :--- | :--- | :--- | :--- |
| Root fracture | Thin root canal walls | Prognosis better the more developed the root; fill thin canals with MTA or composite | *TOP p368; AAPD p7* |
| Barrier penetrated by file | Incomplete calcific barrier | Reapply Ca(OH)2; test with size 35 file | *TOP p367* |
| Damage to apical tissue | Instrumentation near the apex | Avoid instrumenting walls near apex | *TOP p367* |
| Cytotoxicity | Medicaments mixed with Ca(OH)2 | Little justification for mixing | *TOP p367* |
| Poorer prognosis in regenerative endodontics | Initial inflammatory root resorption | Case selection | *AAPD p7* |

### AAPD Outcome *(AAPD Guideline, p7)*
Root end closure with an **MTA or other calcium silicate apical plug** has shown success **greater than 94%**."""
            },
            {
                "title": "8. Comparison Tables",
                "content": """### MTA versus Calcium Hydroxide Apexification *(TPD4 Reference, p717)*
| Feature | MTA procedure | Calcium hydroxide procedure |
| :--- | :--- | :--- |
| Preliminary step | Ca(OH)2 therapy for 1 to 2 weeks | - |
| Material placement | MTA with distilled water via amalgam carrier, tapped at apical 3 to 4 mm | Ca(OH)2 powder 2 mm short of radiographic apex; rest with Ca(OH)2 and saline; BaSO4 for radiopacity |
| Check | Barrier verified radiographically; hardening checked after 2 days | Re-entry and verification after 6 to 24 months |
| Final filling | Gutta percha or bonded resin | RCT once complete |
| Recall | 3 to 6 months | Repeated until barrier forms |

### Apexification versus Regenerative Endodontics *(AAPD Guideline, p7)*
| Feature | Apexification | Regenerative endodontic treatment |
| :--- | :--- | :--- |
| Canal space filled with | Biocompatible foreign material | Host's own vital tissue |
| Root walls | Remain thin | Increased width, may increase length |
| Aim | Apical barrier for obturation | Resolution of apical periodontitis, root maturation, regain vitality |

### Apexogenesis versus Apexification
See Topic 5 of Chapter 54 (TOP Table 8.13): apexogenesis keeps a vital pulp and normal root end development; apexification acts on a pulpless tooth and usually yields a calcific barrier."""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Definitions:** TPD4, Cohen (osteocementum/bone like tissue), Morse et al. 1990 *(TPD4 p715)*.
* **Blunderbuss canal** = open apex of a nonvital immature tooth *(TPD4 p715; TOP p364)*.
* **Ca(OH)2 2 mm short**; BaSO4 for radiopacity; re-entry after **6 to 24 months** *(TPD4 p716)*.
* **Frank 1966:** Ca(OH)2 + CMCP; recall 1 to 3 weeks; 6 month recall *(TOP p367)*.
* **Weine 1976:** five alternatives *(TOP p367)*.
* **Size 35 file** tests the barrier; evaluate every 3 months *(TOP p367)*.
* **Ca(OH)2 points:** 58% Ca(OH)2, 42% gutta percha *(TOP p367)*.
* **MTA plug:** apical 3 to 4 mm; check after 2 days; recall 3 to 6 months *(TPD4 p717)*; success greater than 94% *(AAPD p7)*.
* **Catch question:** Why not apicectomy for an open apex? Thin immature walls fracture *(TOP p364)*."""
            },
            {
                "title": "10. Must-Draw Diagram: Apexification with Calcium Hydroxide and MTA Plug",
                "content": """Draw **two immature incisors with blunderbuss canals**: **(A) Ca(OH)2** filling the canal to **2 mm short of the radiographic apex** with a **calcific barrier** forming at the apex; **(B) MTA apical plug 3 to 4 mm** at the apex with **gutta percha** above it. Label the **thin divergent walls** and the time lines (6 to 24 months versus 2 days / 3 to 6 months). View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Calcium Hydroxide versus MTA Apexification (TPD4 Reference, p717)",
                "headers": ["Feature", "Calcium hydroxide", "MTA apical plug"],
                "rows": [
                    ["Placement", "2 mm short of radiographic apex", "Apical 3 to 4 mm, by amalgam carrier"],
                    ["Radiopacity", "Barium sulfate added", "Bismuth oxide in MTA"],
                    ["Time to obturation", "6 to 24 months", "After 2 days hardening check"],
                    ["Recall", "Until barrier forms", "3 to 6 months"]
                ]
            }
        ],
        "must_draw": "Two immature incisors with blunderbuss canals: (A) Ca(OH)2 filled 2 mm short of the apex with a calcific barrier forming; (B) MTA apical plug 3 to 4 mm with gutta percha above, labelling thin divergent walls and time lines.",
        "viva_questions": [
            "Define apexification. (Answer: A method of inducing apical closure by formation of a mineralized tissue in the apical region of a nonvital permanent tooth with an incompletely formed root apex [TPD4 p715].)",
            "Give Cohen's definition of apexification. (Answer: A method to induce development of the root apex of an immature pulpless tooth by formation of osteocementum/bone like tissue [TPD4 p715].)",
            "What is a blunderbuss canal? (Answer: The wide open apex of a nonvital immature permanent tooth; the indication for apexification [TPD4 p715; TOP p364].)",
            "Why is apicectomy not advisable in an immature tooth? (Answer: Thin walls of immature roots are likely to fracture when sealing the apex [TOP p364].)",
            "How short of the radiographic apex is calcium hydroxide placed? (Answer: 2 mm [TPD4 p716].)",
            "What is added to calcium hydroxide for radiopacity? (Answer: Barium sulfate [TPD4 p716].)",
            "When is the tooth re-entered after Ca(OH)2 apexification? (Answer: After 6 to 24 months [TPD4 p716].)",
            "List Frank's criteria for apexification. (Answer: Apex closed with minimum canal recession; apex closed with no change in root space; radiographic calcific bridge; no radiographic closure but a definite stop on instrumentation [TPD4 p717].)",
            "Which paste did Frank use in 1966? (Answer: Calcium hydroxide with camphorated monochlorophenol (CMCP) [TOP p367].)",
            "Who described five alternatives at the 6 month recall? (Answer: Weine in 1976 [TOP p367].)",
            "Which file tests the apical barrier? (Answer: Size 35 file [TOP p367].)",
            "What is the composition of calcium hydroxide points? (Answer: 58% calcium hydroxide, 42% gutta percha and colouring agent [TOP p367].)",
            "At what depth is MTA tapped for an apical plug? (Answer: Apical 3 to 4 mm [TPD4 p717].)",
            "When is MTA hardening checked? (Answer: After 2 days [TPD4 p717].)",
            "Which obturation technique suits the reverse taper canal after apexification? (Answer: Thermoplasticized technique [TOP p368].)",
            "Name the four calcific responses after apexification. (Answer: Calcification at the apex, calcification coronal to the apex, root growth with apical calcification, dystrophic calcification [TPD4 p717].)",
            "What success does the AAPD report for an MTA apical plug? (Answer: Greater than 94% [AAPD p7].)"
        ]
    }
]
