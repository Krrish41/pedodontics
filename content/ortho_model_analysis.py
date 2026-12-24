# -*- coding: utf-8 -*-
"""
Pedodontics Pro - Section 7: Pediatric Orthodontics
Chapter 34: Model Analysis
Sources: TPD4 Reference Ch 34 (PDF p436-445), read in full; the procedure flow charts and formulas were read from page images
and Table 34.1 was compared cell by cell. TPD Reference (3rd edition, PDF p408-417) is quoted only where it prints something different.
TOP Reference p395 (mixed dentition analyses) is cross-referenced; its full text is in Chapter 35.
Numbers in the worked examples are invented for practice and are labelled as extra.

Essay topics:
1. Model Analysis: Definition, Types and Arch Width Indices (Pont, Linder Harth, Korkhaus)
2. Arch Perimeter, Carey's and Ashley Howe's Analyses
3. Tooth Size Analyses: Bolton, Peck and Peck, Sanin-Savara
4. Mixed and Primary Dentition Analyses: Huckaba, Hixon and Oldfather, Nance Carey, Tanaka-Johnston, Boston University
5. Moyer's Mixed Dentition Analysis
6. Total Space Analysis (Merrifield)
"""

_M34_COLS = "| % | 19.5 | 20.0 | 20.5 | 21.0 | 21.5 | 22.0 | 22.5 | 23.0 | 23.5 | 24.0 | 24.5 | 25.0 | 25.5 |\n" + "| " + " | ".join([":---"] * 14) + " |\n"


def _m34(rows):
    levels = ["95", "85", "75", "65", "50", "35", "25", "15", "5"]
    return _M34_COLS + "\n".join("| **" + lv + "** | " + " | ".join(r.split()) + " |" for lv, r in zip(levels, rows))


# An asterisk marks a cell that is misprinted in Table 34.1 of both editions; the printed value is given in the note under the tables.
_M34_MAND_M = ["21.6 21.8 22.0 22.2 22.4 22.6 22.8 23.0 23.2 23.5 23.7 23.9 24.2",
               "20.8 21.0 21.2 21.4 21.6 21.9 22.1 22.3 22.5 22.7 23.0 23.2 23.4",
               "20.4 20.6 20.8 21.0 21.2 21.4 21.6 21.9 22.1 22.3 22.5 22.8 23.0",
               "20.0 20.2 20.4 20.6 20.9 21.1 21.3 21.5 21.8 22.0 22.2 22.4 22.7",
               "19.5 19.7 20.0 20.2 20.4 20.6 20.9 21.1 21.3 21.5 21.7 22.0 22.2",
               "19.0 19.3 19.5 19.7 20.0 20.2 20.4 20.7* 20.9 21.1 21.3 21.5 21.7",
               "18.7 18.9 19.1 19.4 19.6 19.8 20.1 20.3 20.5 20.7 21.0 21.2 21.4",
               "18.2 18.5 18.7 18.9 19.2 19.4 19.6 19.9 20.1 20.3 20.5 20.7 20.9",
               "17.5 17.7 18.0 18.2 18.5 18.7 18.9 19.2 19.4 19.6 19.8 20.0 20.2"]
_M34_MAND_F = ["20.8 21.0 21.2 21.5 21.7 22.0 22.2 22.5 22.7 23.0 23.3 23.6 23.9",
               "20.0 20.3 20.5 20.7 21.0 21.2 21.5 21.8 22.0 22.3 22.6 22.8 23.1",
               "19.6 19.8 20.1* 20.3 20.6 20.8 21.1 21.3 21.6 21.9* 22.1 22.4 22.7",
               "19.2 19.5 19.7 20.0 20.2 20.5 20.7 21.0 21.3 21.5 21.8 22.1 22.3",
               "18.7 19.0 19.2 19.5 19.8 20.0 20.3 20.5 20.8 21.1 21.3 21.6 21.8",
               "18.2 18.5 18.8 19.0 19.3 19.6 19.8 20.1 20.3 20.6 20.9 21.1 21.4",
               "17.9 18.1 18.4 18.7 19.0 19.2 19.5 19.7 20.0 20.3 20.5 20.8 21.0",
               "17.4 17.7 18.0 18.3 18.5 18.8 19.1 19.3 19.6 19.8 20.1 20.3 20.6",
               "16.7 17.0 17.2 17.5 17.8 18.1 18.3 18.6 18.9 19.1 19.3 19.6 19.8"]
_M34_MAX_M = ["21.2 21.4 21.6 21.9 22.1 22.3 22.6 22.8 23.1 23.4 23.6 23.9 24.1",
              "20.6 20.9 21.1 21.3 21.6 21.8 22.1 22.3 22.6 22.8 23.1 23.3 23.6",
              "20.3 20.5 20.8 21.0 21.3 21.5 21.8 22.0 22.3 22.5 22.8 23.0 23.3",
              "20.0 20.3 20.5 20.8 21.0 21.3 21.5 21.8 22.0 22.3 22.5 22.8 23.0",
              "19.7 19.9 20.2 20.4 20.7 20.9 21.2 21.5 21.7 22.0 22.2 22.5 22.7",
              "19.3 19.5 19.9 20.1 20.4 20.6 20.9 21.1 21.4 21.6 21.9 22.1 22.4",
              "19.1 19.3 19.6 19.9 20.1 20.4 20.6 20.9 21.1 21.4 21.6 21.9 22.1",
              "18.8 19.0 19.3 19.6 19.8 20.1 20.3 20.6 20.8 21.1 21.3 21.6 21.8",
              "18.2 18.5 18.8 19.0 19.3 19.6 19.8 20.1 20.3 20.6 20.8 21.0 21.3"]
_M34_MAX_F = ["21.4 21.6 21.7 21.8 21.9 22.0 22.2 22.3 22.5 22.6 22.8 22.9 23.1",
              "20.8 20.9 21.0 21.1 21.3 21.4 21.5 21.7 21.8 22.0 22.1 22.3 22.4",
              "20.4 20.5 20.6 20.8 20.9 21.0 21.2 21.3 21.5 21.6 21.8 21.9 22.1",
              "20.1 20.2 20.3 20.5 20.6 20.7 20.9 21.0 21.2 21.3 21.4 21.6 21.7",
              "19.6 19.8* 19.9 20.1 20.2 20.3 20.5 20.6 20.8 20.9 21.0 21.2 21.3",
              "19.2 19.4 19.5 19.7 19.8 19.9 20.1 20.2 20.4 20.5 20.6 20.8 20.9",
              "18.9 19.1 19.2 19.4 19.5 19.6 19.8 19.9 20.1 20.2 20.3 20.5 20.6",
              "18.5 18.7 18.8 19.0 19.1 19.3 19.4 19.6 19.7 19.8 20.0 20.1 20.2",
              "17.8 18.0 18.2 18.3 18.5 18.6 18.8 18.9 19.1 19.2 19.3 19.4 19.5"]

CHAPTERS = [
    {
        "id": "ortho_ch34_arch_width",
        "title": "Model Analysis: Definition, Types and Arch Width Indices (Pont, Linder Harth, Korkhaus)",
        "badge": "Long Essay Model",
        "category": "Habits and Space Management",
        "reading_time": "9 min read",
        "key_points": [
            "Model analysis studies both arches in all three planes: sagittal, vertical and transverse (TPD4 Reference, p436).",
            "Nine analyses for the permanent, six for the mixed and two for the primary dentition (TPD4 p436).",
            "Pont (1909): the width of four maxillary incisors gives the ideal arch width (TPD4 p436).",
            "Pont: premolar value = SI x 100 / 80, molar value = SI x 100 / 64 (TPD4 p437). The 3rd edition printed 84 (TPD Reference, p409).",
            "Linder Harth: SI x 100 / 85 and SI x 100 / 64 (TPD4 p437).",
            "Korkhaus adds the perpendicular from the interpremolar line to the incisors and the Orthometer (TPD4 p437)."
        ],
        "clinical_pearl": "Check any arch width answer with one look: the molar width must come out larger than the premolar width. This is how the divisor of 84 in the older edition gives itself away (extra).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Define model analysis and enumerate the mixed dentition analysis (*TPD4 questionnaire, p445*). Describe any one arch width index.
* **Short Notes (5 Marks each):** (a) Pont's index; (b) Korkhaus analysis; (c) Linder Harth index.
* **Brief Answers (2 Marks each):** (1) Sum of incisors; (2) Measured premolar value; (3) Orthometer; (4) Drawbacks of Pont's index."""
            },
            {
                "title": "2. Definition and Types",
                "content": """**Definition** *(TPD4 Reference, p436)*: "Model analysis can be defined as the study of maxillary and mandibular arches in all the three planes of space (sagittal, vertical, transverse) and is a valuable tool in orthodontic diagnosis and treatment planning."

* Shows the occlusion from all aspects; allows measurement of teeth, dental arches and basal bone for **space analysis**.
* Main advantage over other aids: a **three-dimensional view**.

| Permanent dentition | Mixed dentition | Primary dentition |
| :--- | :--- | :--- |
| Pont's index | Huckaba analysis | Boston University approach |
| Korkhaus analysis | Hixon and Oldfather method | Boston University approach using Tanaka-Johnston analysis |
| Linder Harth analysis | Moyers mixed dentition analysis | |
| Arch perimeter analysis | Nance Carey's analysis | |
| Carey's analysis | Total space analysis | |
| Bolton's analysis | Tanaka-Johnston analysis | |
| Ashley Howe's analysis | | |
| Peck and Peck index | | |
| Sanin-Savara tooth size analysis | | |

The primary dentition column is new in the 4th edition."""
            },
            {
                "title": "3. Pont's Index: Procedure",
                "content": """**Pont, 1909:** the measurement of the four maxillary incisors automatically establishes the width of the arch in the premolar and molar region *(TPD4 Reference, p436)*.

**Uses** *(p436)*: is the arch narrow or normal; is lateral expansion needed; how much expansion is possible at premolars and molars.

**Procedure** *(flow chart, p437; read from the page image)*

| Step | Value | How |
| :--- | :--- | :--- |
| **1** | **SI**, sum of incisors | Mesiodistal widths of the 4 maxillary incisors, added |
| **2** | **MPV**, measured premolar value | Distal pit of one upper first premolar to the first premolar of the opposite side |
| **3** | **MMV**, measured molar value | Mesial pit of one upper first molar to that of the other |
| **4** | **CPV**, calculated premolar value | **SI x 100 / 80** |
| **5** | **CMV**, calculated molar value | **SI x 100 / 64** |

**Inference** *(p436)*: measured value **less than** calculated value: **expansion needed**. The difference is the amount.

**Older print error:** the 3rd edition gave CMV = SI x 100 / **84** *(TPD Reference, p409)*, which would make the molar width smaller than the premolar width. The 4th edition prints **64**, as does the Orthodontics textbook *(OAS Reference, p196)*."""
            },
            {
                "title": "4. Pont's Index: Drawbacks",
                "content": """*(TPD4 Reference, p437)*

* Based on a **French population**; universal validity is questionable.
* Does not consider the **alignment** of teeth.
* Does not consider malformed teeth such as **peg laterals**."""
            },
            {
                "title": "5. Linder Harth Index and Korkhaus Analysis",
                "content": """**Linder Harth** *(TPD4 Reference, p437)*: as Pont's, with a new formula.

* Premolar value = **SI x 100 / 85**
* Molar value = **SI x 100 / 64**

**Korkhaus** *(p437)*: uses the Linder Harth formula, and also measures from the **midpoint of the interpremolar line** to a point between the two maxillary incisors. For a given incisor width, this distance should have a specific value.

* **Orthometer:** his instrument. For a given sum of incisors it shows the ideal premolar and molar width and the ideal perpendicular.
* **Inference** *(p438)*: perpendicular **more** than ideal: anteriors **proclined**; **less**: **retroclined**.
* **Advantage** *(p438)*: tells about the ideal arch width and also the ideal position of the anterior teeth."""
            },
            {
                "title": "6. Worked Example",
                "content": """*(Extra: numbers invented for practice, formulas from TPD4 Reference p437)*

SI = **32 mm**, MPV = **36 mm**, MMV = **46 mm**.

| Index | Premolar value | Molar value |
| :--- | :--- | :--- |
| **Pont** | 32 x 100 / 80 = **40.0 mm** | 32 x 100 / 64 = **50.0 mm** |
| **Linder Harth** | 32 x 100 / 85 = **37.6 mm** | 32 x 100 / 64 = **50.0 mm** |
| **Divisor 84 (TPD Reference)** | | 32 x 100 / 84 = 38.1 mm, less than the premolar width, so impossible |

**Answer by Pont:** premolar region 40 - 36 = **4 mm** narrow; molar region 50 - 46 = **4 mm** narrow. Expansion is needed."""
            },
            {
                "title": "7. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** upper or lower incisors for Pont? **Upper** *(TPD4 p436)*. Moyers and Tanaka-Johnston use the **lower**.
* **Catch question:** which pit? **Distal** pit of the premolar, **mesial** pit of the molar *(TPD4 p437)*.
* **Catch question:** 80 or 85? **Pont 80, Linder Harth 85** *(TPD4 p437)*.
* **Catch question:** what does Korkhaus add? The **anterior perpendicular** *(TPD4 p437)*."""
            },
            {
                "title": "8. Must-Draw Diagram: Arch Width Measurements",
                "content": """Draw an upper arch with **line A** between first premolars, **line B** between first molars, and **line C** from the midpoint of A to the incisors, with the formulas beside it. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Pont, Linder Harth and Korkhaus (TPD4 p436-438)",
                "headers": ["Feature", "Pont", "Linder Harth", "Korkhaus"],
                "rows": [
                    ["Premolar formula", "SI x 100 / 80", "SI x 100 / 85", "Linder Harth's"],
                    ["Molar formula", "SI x 100 / 64", "SI x 100 / 64", "Linder Harth's"],
                    ["Extra measurement", "None", "None", "Interpremolar line to incisors"],
                    ["Tells about", "Arch width", "Arch width", "Arch width and incisor position"]
                ]
            }
        ],
        "must_draw": "Upper arch with premolar width A, molar width B and Korkhaus perpendicular C.",
        "viva_questions": [
            "Define model analysis. (Answer: The study of the maxillary and mandibular arches in all three planes of space, a valuable tool in orthodontic diagnosis and treatment planning [TPD4 p436].)",
            "What is its main advantage? (Answer: A three-dimensional view [TPD4 p436].)",
            "Name six mixed dentition analyses. (Answer: Huckaba, Hixon and Oldfather, Moyers, Nance, total space and Tanaka-Johnston [TPD4 p436].)",
            "Who presented Pont's index and when? (Answer: Pont, 1909 [TPD4 p436].)",
            "What is SI? (Answer: The sum of the mesiodistal widths of the four maxillary incisors [TPD4 p437].)",
            "Where is the premolar width measured? (Answer: Between the distal pits of the upper first premolars [TPD4 p437].)",
            "Where is the molar width measured? (Answer: Between the mesial pits of the upper first molars [TPD4 p437].)",
            "Give Pont's premolar formula. (Answer: SI x 100 / 80 [TPD4 p437].)",
            "Give Pont's molar formula. (Answer: SI x 100 / 64; the 3rd edition misprints 84 [TPD4 p437; TPD p409].)",
            "Name the primary dentition analyses. (Answer: The Boston University approach, alone and with Tanaka-Johnston values [TPD4 p436].)",
            "What does a measured value less than calculated mean? (Answer: Expansion is needed [TPD4 p436].)",
            "Give the Linder Harth formulas. (Answer: SI x 100 / 85 for premolars and SI x 100 / 64 for molars [TPD4 p437].)",
            "What is the Orthometer? (Answer: Korkhaus's instrument for ideal arch widths and the anterior perpendicular [TPD4 p437].)",
            "What does an increased Korkhaus perpendicular mean? (Answer: Proclined anterior teeth [TPD4 p438].)",
            "Name three drawbacks of Pont's index. (Answer: French population, alignment ignored and malformed teeth ignored [TPD4 p437].)"
        ]
    },
    {
        "id": "ortho_ch34_carey_howe",
        "title": "Arch Perimeter, Carey's and Ashley Howe's Analyses",
        "badge": "Long Essay Model",
        "category": "Habits and Space Management",
        "reading_time": "8 min read",
        "key_points": [
            "Arch perimeter analysis is for the upper arch; Carey's is the same on the lower (TPD4 Reference, p438).",
            "Tooth material: second premolar to second premolar. Arch perimeter: brass wire, first molar to first molar (TPD4 p438).",
            "0 to 2.5 mm: stripping; 2.5 to 5 mm: second premolars; over 5 mm: first premolars (TPD4 p438).",
            "Ashley Howe: crowding is due to deficient arch width rather than arch length (TPD4 p439).",
            "PMBAW % = PMBAW / TTM x 100 (TPD4 p440).",
            "Below 37 percent extraction, 44 percent ideal, 37 to 44 borderline (TPD4 p439)."
        ],
        "clinical_pearl": "Use Carey's analysis to ask how much space is missing, and Howe's to ask whether the bone can take expansion (TPD4 p438-439).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** What is Carey's analysis? (*TPD4 questionnaire, p445*) Add the treatment plan by discrepancy and a worked example.
* **Short Notes (5 Marks each):** (a) Arch perimeter analysis; (b) Ashley Howe's analysis.
* **Brief Answers (2 Marks each):** (1) Arch length discrepancy; (2) PMBAW; (3) Which premolar is extracted at 4 mm?; (4) Canine fossa."""
            },
            {
                "title": "2. Arch Perimeter Analysis: Procedure",
                "content": """An **upper arch** analysis of the difference between basal bone and tooth material *(TPD4 Reference, p438; flow chart read from the page image)*. It gives the extent of the discrepancy.

1. **Tooth material:** add the mesiodistal widths of all teeth from **second premolar to second premolar** (54321/12345).
2. **Arch perimeter:** lay a **brass wire** from the buccal line angle of one upper first permanent molar, along the premolar contacts and through the **incisive papilla** on an imaginary repositioned arch form, through the opposite premolars, to the mesiobuccal line angle of the other first molar.
3. **Arch length discrepancy** = arch length minus tooth material.

**Print point:** the wire is said to start at the "mesiodistal buccal line angle" and end at the "mesiobuccal line angle". Use **mesiobuccal** on both sides."""
            },
            {
                "title": "3. Carey's Analysis and Inference",
                "content": """The same steps on the **mandibular** arch: tooth material (space required), arch perimeter (space available), discrepancy *(TPD4 Reference, p438)*. Most often used for **minor space issues** *(p444)*.

Tooth material more than space: **crowding**. Less: **spacing**.

| Discrepancy | Upper arch perimeter | Carey's (lower) |
| :--- | :--- | :--- |
| **0 to 2.5 mm** | Non-extraction | Minimal excess: **proximal stripping** |
| **2.5 to 5 mm** | Extract **second premolars** | Extract **second premolars** |
| **More than 5 mm** | Extract **first premolars** | Extract **first premolars** |"""
            },
            {
                "title": "4. Ashley Howe's Analysis: Idea and Procedure",
                "content": """**Idea** *(TPD4 Reference, p439)*: crowding is not only due to tooth size but also to an inadequate **apical base**: a deficiency in arch **width** rather than arch length. He devised a formula to see whether the **apical base** can accommodate the teeth: he related the total width of the **12 teeth anterior to the second molars** to the arch width at the first premolars. Done in **both arches**.

**Procedure** *(flow chart, p439-440; read from the page image)*

| Measure | How |
| :--- | :--- |
| **TTM**, total tooth material | Widths of all teeth mesial to the second permanent molars, measured with dividers and added |
| **PMD**, premolar diameter | Buccal cusp tip of one first premolar to that of the other |
| **PMBAW**, premolar basal arch width | **Canine fossa to canine fossa**. The fossa lies distal to the canine eminence. This is the width at the apical base, or the junction between the basal bone and the alveolar processes; or measure between the root apices of the first premolars |
| **BAL**, basal arch length | Perpendicular from the tangent on the distal of the first permanent molars to the anterior limit of the arch |
| **PMBAW %** | **PMBAW / TTM x 100**, compared with the standard table; PMD and PMBAW are also compared |"""
            },
            {
                "title": "5. Ashley Howe's Analysis: Inference",
                "content": """*(TPD4 Reference, p439)*

* **PMD more than PMBAW:** expansion is **contraindicated**.

| PMBAW % | Meaning |
| :--- | :--- |
| **Less than 37** | Basal arch deficiency: **extraction** |
| **37 to 44** | **Borderline**: may or may not need extraction |
| **44** | **Ideal**: no extraction |"""
            },
            {
                "title": "6. Worked Examples",
                "content": """*(Extra: numbers invented for practice, rules from TPD4 Reference p438-440)*

**Carey's.** Tooth material **66 mm**, arch perimeter **62 mm**.

* Discrepancy = 62 - 66 = **-4 mm**, so crowding of 4 mm.
* 4 mm lies between 2.5 and 5: **extract the second premolars**.

**Ashley Howe's.** TTM **96 mm**, PMBAW **40 mm**, PMD **42 mm**.

* PMBAW % = 40 / 96 x 100 = **41.7 percent**: **borderline**.
* PMD 42 is more than PMBAW 40: **do not expand**."""
            },
            {
                "title": "7. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** Carey's on the upper cast is called? **Arch perimeter analysis** *(TPD4 p438)*.
* **Catch question:** more than 5 mm: first or second premolars? **First** *(TPD4 p438)*.
* **Catch question:** is the first molar counted? In **Howe's** yes (12 teeth), in **Carey's** no (10 teeth) *(TPD4 p438-440)*.
* **Catch question:** width or length for Howe? **Width** *(TPD4 p439)*."""
            },
            {
                "title": "8. Must-Draw Diagram: Brass Wire and Basal Width",
                "content": """Draw an arch with the **brass wire** from first molar to first molar, the discrepancy scale (**2.5 and 5 mm**) and Howe's percentage bar (**37 and 44**). View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Carey's versus Ashley Howe's Analysis (TPD4 p438-440)",
                "headers": ["Feature", "Carey's", "Ashley Howe's"],
                "rows": [
                    ["Teeth added", "Second premolar to second premolar", "First molar to first molar"],
                    ["Compared with", "Arch perimeter", "Basal arch width at premolars"],
                    ["Cause of crowding", "Short arch length", "Narrow apical base"],
                    ["Cut-offs", "2.5 and 5 mm", "37 and 44 percent"],
                    ["Arch", "Lower", "Both"]
                ]
            }
        ],
        "must_draw": "Arch with the brass wire, plus scales for discrepancy and PMBAW percent.",
        "viva_questions": [
            "In which arch is arch perimeter analysis done? (Answer: The upper [TPD4 p438].)",
            "In which arch is Carey's analysis done? (Answer: The lower [TPD4 p438].)",
            "Which teeth are measured for tooth material? (Answer: Second premolar to second premolar [TPD4 p438].)",
            "What is used to measure arch perimeter? (Answer: A brass wire [TPD4 p438].)",
            "What is done for a 2 mm discrepancy? (Answer: Proximal stripping, no extraction [TPD4 p438].)",
            "What is done for a 4 mm discrepancy? (Answer: Extract the second premolars [TPD4 p438].)",
            "What is done for 7 mm? (Answer: Extract the first premolars [TPD4 p438].)",
            "What did Ashley Howe blame for crowding? (Answer: Deficient arch width, an inadequate apical base [TPD4 p439].)",
            "What is PMD? (Answer: Width between the buccal cusp tips of the first premolars [TPD4 p440].)",
            "What is PMBAW? (Answer: Width from one canine fossa to the other [TPD4 p440].)",
            "Give the formula for PMBAW percent. (Answer: PMBAW / TTM x 100 [TPD4 p440].)",
            "What does 35 percent mean? (Answer: Basal arch deficiency needing extraction [TPD4 p439].)",
            "When is expansion contraindicated? (Answer: When PMD is more than PMBAW [TPD4 p439].)",
            "What is basal arch length? (Answer: Perpendicular from the tangent at the distal of the first molars to the anterior limit of the arch [TPD4 p440].)"
        ]
    },
    {
        "id": "ortho_ch34_tooth_size",
        "title": "Tooth Size Analyses: Bolton, Peck and Peck, Sanin-Savara",
        "badge": "Short Notes Model",
        "category": "Habits and Space Management",
        "reading_time": "7 min read",
        "key_points": [
            "Bolton: a ratio exists between the widths of maxillary and mandibular teeth (TPD4 Reference, p438).",
            "Overall ratio 91.3 percent, using 12 teeth in each arch (TPD4 p439).",
            "Anterior ratio 77.2 percent, using 6 teeth in each arch (TPD4 p439).",
            "Low ratio: maxillary excess. High ratio: mandibular excess (TPD4 p439).",
            "Peck and Peck: MD / LL x 100 of lower incisors; central 88 to 92, lateral 90 to 95 (TPD4 p440).",
            "Sanin-Savara: precise crown widths, population tables and a chart (TPD4 p440)."
        ],
        "clinical_pearl": "If the arches will not fit after perfect alignment, suspect a tooth size mismatch and do a Bolton analysis (the use is extra; the ratio is TPD4 p439).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Short Notes (5 Marks each):** (a) Write a note on Bolton's analysis (*TPD4 questionnaire, p445*); (b) Peck and Peck index; (c) Sanin-Savara analysis.
* **Brief Answers (2 Marks each):** (1) Overall ratio; (2) Anterior ratio; (3) When is proximal stripping of lower incisors indicated?; (4) Boley gauge."""
            },
            {
                "title": "2. Bolton's Analysis: Procedure",
                "content": """Also called **Bolton's tooth size ratio analysis** *(TPD4 Reference, p438-439; flow chart read from the page image)*. He studied the interarch effects of tooth size discrepancy. An average proportion between upper and lower teeth creates a normal **overjet and overbite**.

1. **Sum of mandibular 12** and **sum of maxillary 12:** all teeth mesial to the second permanent molars.
2. **Overall ratio = mandibular 12 / maxillary 12 x 100**
3. **Sum of mandibular 6** and **sum of maxillary 6:** the anterior teeth.
4. **Anterior ratio = mandibular 6 / maxillary 6 x 100**"""
            },
            {
                "title": "3. Bolton's Analysis: Inference",
                "content": """*(TPD4 Reference, p439)*

| Ratio | Meaning | Ideal size to compare with |
| :--- | :--- | :--- |
| **Overall below 91.3** | Maxillary excess | Ideal maxillary 12 = mandibular 12 x 100 / 91.3 |
| **Overall above 91.3** | Maxillary lack, that is mandibular excess | Ideal mandibular 12 = maxillary 12 x 91.3 / 100 |
| **Anterior below 77.2** | Maxillary anterior excess | Ideal maxillary 6 = mandibular 6 x 100 / 77.2 |
| **Anterior above 77.2** | Mandibular anterior excess | Ideal mandibular 6 = maxillary 6 x 77.2 / 100 |

**Amount of excess** = actual size minus ideal size *(the subtraction is extra)*.

**Print points**

* The cut-off is printed "**<91.5%**" and "**>91.5%**", but every formula uses **91.3** *(TPD4 p439)*. The 3rd edition had 91.5 in one line and 91.3 in the next *(TPD Reference, p411)*. Quote **91.3**.
* **The formulas are printed with the wrong lines.** Beside maxillary excess the book gives "Sum of mandibular 12 = sum of maxillary 12 / 100 x 91.3", and beside maxillary lack "Sum of maxillary 12 = sum of mandibular 12 / 91.3 x 100"; the anterior pair is crossed in the same way. Each formula is right by itself, but the ideal size must be worked out for the arch that is **in excess**, as in the table above *(extra: reasoned from the formulas)*.
* The 3rd edition had the same arch on both sides of each formula *(TPD Reference, p411)*."""
            },
            {
                "title": "4. Bolton's Analysis: Worked Example",
                "content": """*(Extra: numbers invented for practice)*

**Overall.** Mandibular 12 = **95 mm**, maxillary 12 = **100 mm**.

* 95 / 100 x 100 = **95 percent**, above 91.3: mandibular excess.
* Ideal mandibular 12 = 100 x 91.3 / 100 = 91.3 mm. Excess = 95 - 91.3 = **3.7 mm**.

**Anterior.** Mandibular 6 = **34 mm**, maxillary 6 = **46 mm**.

* 34 / 46 x 100 = **73.9 percent**, below 77.2: maxillary anterior excess.
* Ideal maxillary 6 = 34 x 100 / 77.2 = 44.0 mm. Excess = 46 - 44.0 = **2.0 mm**."""
            },
            {
                "title": "5. Peck and Peck Index",
                "content": """*(TPD4 Reference, p440; flow chart read from the page image)*

* Done on the **lower arch**. Persons with ideal incisor alignment had a smaller mesiodistal and a comparatively larger labiolingual width than persons with crowding.
* Measure each lower incisor: mesiodistal (**MD**) and labiolingual or faciolingual (**LL/FL**) width.
* **Index = MD / LL x 100**

| Tooth | Mean |
| :--- | :--- |
| **Mandibular central incisor** | 88 to 92 percent |
| **Mandibular lateral incisor** | 90 to 95 percent |

**Inference:** above the mean, the tooth is too wide mesiodistally: **proximal stripping** is indicated.

**Example (extra, invented numbers):** central incisor MD 5.4 mm, LL 5.6 mm: 5.4 / 5.6 x 100 = **96.4 percent**, above 92: strip."""
            },
            {
                "title": "6. Sanin-Savara Tooth Size Analysis",
                "content": """*(TPD4 Reference, p440)*

* By **Sanin and Savara** and colleagues, **University of Oregon**.
* A simple and ingenious way to find **individual and group** tooth size disharmonies.
* Uses: precise mesiodistal crown measurements with a **Boley gauge**; **tables** of tooth size distribution in the population; a **chart** to plot the patient's measurements."""
            },
            {
                "title": "7. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** which arch is on top of the fraction? **Mandibular** *(TPD4 p439)*.
* **Catch question:** 12 teeth include which molar? The **first** *(TPD4 p439)*.
* **Catch question:** low Bolton ratio? **Maxillary** excess *(TPD4 p439)*.
* **Catch question:** Peck index of 97 percent? **Strip** *(TPD4 p440)*."""
            },
            {
                "title": "8. Must-Draw Diagram: Bolton Ratios",
                "content": """Draw two pairs of bars: **mandibular 12 over maxillary 12 (91.3)** and **mandibular 6 over maxillary 6 (77.2)**, with the meaning of a low and high ratio, and a lower incisor marked MD and LL. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Bolton versus Peck and Peck (TPD4 p439-440)",
                "headers": ["Feature", "Bolton", "Peck and Peck"],
                "rows": [
                    ["Compares", "Lower teeth with upper teeth", "Width with thickness of one tooth"],
                    ["Teeth", "12 or 6 in each arch", "Lower incisors"],
                    ["Normal", "91.3 and 77.2 percent", "88 to 92 and 90 to 95 percent"]
                ]
            }
        ],
        "must_draw": "Bars for the overall and anterior Bolton ratios and a lower incisor with MD and LL widths.",
        "viva_questions": [
            "What is the other name of Bolton's analysis? (Answer: Tooth size ratio analysis [TPD4 p438].)",
            "Give the overall ratio formula. (Answer: Mandibular 12 / maxillary 12 x 100 [TPD4 p439].)",
            "What is the normal overall ratio? (Answer: 91.3 percent [TPD4 p439].)",
            "What is the normal anterior ratio? (Answer: 77.2 percent [TPD4 p439].)",
            "What does a ratio of 88 percent mean? (Answer: Maxillary tooth material excess [TPD4 p439].)",
            "What does an anterior ratio of 80 percent mean? (Answer: Mandibular anterior excess [TPD4 p439].)",
            "Which teeth make up the 12? (Answer: All teeth mesial to the second permanent molars [TPD4 p439].)",
            "What does a correct ratio give? (Answer: Normal overjet and overbite [TPD4 p439].)",
            "On which teeth is the Peck index done? (Answer: Mandibular incisors [TPD4 p440].)",
            "Give the Peck formula. (Answer: Mesiodistal width / labiolingual width x 100 [TPD4 p440].)",
            "What is the mean for a lower lateral incisor? (Answer: 90 to 95 percent [TPD4 p440].)",
            "What is indicated if the value is above the mean? (Answer: Proximal stripping [TPD4 p440].)",
            "From which university is the Sanin-Savara analysis? (Answer: Oregon [TPD4 p440].)",
            "Which instrument is used in it? (Answer: A Boley gauge [TPD4 p440].)"
        ]
    },
    {
        "id": "ortho_ch34_mixed_dentition",
        "title": "Mixed and Primary Dentition Analyses: Huckaba, Hixon and Oldfather, Nance Carey, Tanaka-Johnston, Boston University",
        "badge": "Long Essay Model",
        "category": "Habits and Space Management",
        "reading_time": "10 min read",
        "key_points": [
            "All predict the size of unerupted canines and premolars (TPD4 Reference, p440-444).",
            "Huckaba: Y1 = X1 x Y2 / X2, which corrects radiographic enlargement (TPD4 p441).",
            "Hixon and Oldfather: lower incisors from the cast plus premolars from a paralleling film, then a chart (TPD4 p440).",
            "Nance Carey: erupted teeth measured directly, unerupted on IOPA films (TPD4 p440).",
            "Tanaka-Johnston (1974): half the lower incisor sum plus 10.5 mandibular or 11.0 maxillary (TPD4 p444).",
            "Tanaka-Johnston needs no chart, but errs outside Northwestern European descent (TPD4 p444).",
            "Boston University approach (Gianelly): primary canine + 2 x primary first molar, for the primary dentition (TPD4 p444)."
        ],
        "clinical_pearl": "With no radiograph and no chart you can still predict: halve the lower incisor sum and add 10.5 or 11 (TPD4 p444).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Describe Huckaba model analysis (*TPD4 questionnaire, p445*). Compare radiographic with non-radiographic methods.
* **Short Notes (5 Marks each):** (a) Tanaka-Johnston analysis; (b) Hixon and Oldfather's method; (c) Nance Carey's analysis; (d) Boston University approach; (e) Digital dental model analysis.
* **Brief Answers (2 Marks each):** (1) Radiographic enlargement; (2) Values 10.5 and 11.0; (3) Limitation of Tanaka-Johnston; (4) Huckaba formula; (5) Formula of the Boston University approach."""
            },
            {
                "title": "2. Huckaba's Analysis",
                "content": """*(TPD4 Reference, p440-441)*

* Uses both **study casts and radiographs** to find the width of an unerupted tooth.
* Radiographs enlarge. Measure an object seen on **both** film and cast, such as a **primary molar**.
* **Accuracy:** fair to good, depending on film quality and position in the arch.
* Works in **both arches** and in **all ethnic groups**.

**Actual primary molar (X1) / apparent primary molar (X2) = actual premolar (Y1) / apparent premolar (Y2)**

**Y1 = X1 x Y2 / X2**

TOP gives the same proportion as its radiographic method *(TOP Reference, p395)*."""
            },
            {
                "title": "3. Hixon and Oldfather's Method",
                "content": """*(TPD4 Reference, p440; flow chart read from the page image)*

1. Mesiodistal widths of the mandibular **central and lateral incisor** from the cast.
2. Width of the **premolars** from periapical radiographs, **paralleling technique**.
3. **Add** the incisors and unerupted premolars of that side.
4. Read the estimated width of the **canine and premolars** of that side from the standard chart.

The chart is not printed in TPD4 Reference. It is in TOP *(TOP Reference, p395)*, and is given in Chapter 35: a measured 26 mm gives 20.3 mm."""
            },
            {
                "title": "4. Nance Carey's Analysis",
                "content": """*(TPD4 Reference, p440; flow chart read from the page image)*

1. Measure the mesiodistal width of the **erupted** permanent teeth.
2. Measure each **unerupted** canine and premolar on **IOPA** radiographs.
3. The total for each quadrant is the **space required**.
4. Measure the arch perimeter with **brass wire**: **space available**.
5. Compare the two for the arch length discrepancy."""
            },
            {
                "title": "5. Tanaka-Johnston Analysis (1974)",
                "content": """*(TPD4 Reference, p443-444; flow chart read from the page image)*

1. From one first permanent molar to the other, measure the arch in **segments** over the contact points.
2. Add them: **total arch circumference**.
3. Measure the four mandibular incisors.
4. Divide their sum by **2** and add **10.5 mm** (mandible) or **11.0 mm** (maxilla): canine and two premolars of **one quadrant**.
5. **Double** it for both sides.
6. **Space = total arch length - (sum of incisors + 2 x predicted width)**

**Result:** positive, surplus; negative, deficit.

* **Advantages:** relatively accurate in children of European ancestry; simple, repeatable, few materials; no prediction charts.
* **Limitation:** errors if not of **Northwestern European** descent.

**Print points** *(p443)*: the formula is printed "Available arch length = total arch length - sum of incisors + predicted width", without brackets and without the 2 (the 3rd edition had "2 predicted width", *TPD Reference, p416*). Both widths must be **subtracted**, and the prediction **doubled**, as the flow chart itself says. The chart says "double the total in step 6", but the total comes one box earlier."""
            },
            {
                "title": "6. Boston University Approach (Primary Dentition)",
                "content": """*(TPD4 Reference, p444; new in the 4th edition)*

* Proposed by **Gianelly**, prepared at **Boston University (BU)**.
* Based on the mesiodistal widths (**MDW**) of the **primary mandibular canine and first molar**, for **early** prediction of the unerupted permanent mandibular teeth.
* **Requirement:** the primary canines and first molars must be present.

**MD width of permanent mandibular canines and premolars = MDW of primary mandibular canine + 2 (MDW of primary mandibular first molar)**

### Boston University Approach using Tanaka-Johnston Values

* A new approach for primary dentition analysis: canine and premolar widths are predicted by the BU approach and **compared with the Tanaka-Johnston (T/J) values**.
* The BU approach **cannot be suggested in boys** according to this method, although not much difference was found.
* The comparison of the **mean values** from the two approaches was encouraging."""
            },
            {
                "title": "7. Digital Dental Model Analysis",
                "content": """*(Box, TPD4 Reference, p444; new in the 4th edition)*

* Digital methods affect dentistry from **electronic record keeping** to newer **diagnostic tools**, and broaden access to dental facilities.
* Dental model analysis assesses **alignment and space**: whether the teeth are in appropriate positions, and whether there is space for orthodontic treatment or a need for extraction.
* The **traditional** method is tedious and time consuming. With **software**, tooth width, dental arch and other measurements are made directly."""
            },
            {
                "title": "8. Worked Examples",
                "content": """*(Extra: numbers invented for practice)*

**Huckaba.** Primary molar: cast X1 = **9.0**, film X2 = **10.0**. Premolar on film Y2 = **8.0**.

* Y1 = 9.0 x 8.0 / 10.0 = **7.2 mm**.

**Tanaka-Johnston, lower arch.** Lower incisors = **23 mm**, total arch length = **66 mm**.

* Predicted 3+4+5 = 23 / 2 + 10.5 = **22.0 mm** a side. Upper would be 11.5 + 11.0 = 22.5 mm.
* Needed = 23 + (2 x 22.0) = **67 mm**.
* 66 - 67 = **-1 mm**: a deficit of 1 mm.

**Nance Carey.** Erupted plus unerupted teeth = **68 mm**, brass wire = **65 mm**: deficit **3 mm**.

**Boston University.** Primary lower canine = **6.0 mm**, primary lower first molar = **8.0 mm**.

* Permanent canine and premolars = 6.0 + (2 x 8.0) = **22.0 mm** for that side *(one side is assumed; the book does not say)*."""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** lower incisors for predicting the upper canine? **Yes**, add 11.0 *(TPD4 p444)*.
* **Catch question:** per arch or per quadrant? **Quadrant** *(TPD4 p444)*.
* **Catch question:** which method suits all ethnic groups? **Huckaba** *(TPD4 p441)*.
* **Catch question:** analysis before any permanent tooth erupts? **Boston University** approach *(TPD4 p444)*.
* **Answer:** **Moyers** is the most used and needs no radiographs; **Hixon and Oldfather** is the most accurate. The books: most reliable: **Moyers** *(TPD4 p444)*; most accurate: **Hixon and Oldfather** *(TOP p395)*."""
            },
            {
                "title": "10. Must-Draw Diagram: Huckaba, Tanaka-Johnston and Boston University",
                "content": """Draw the cast and film of a **primary molar over a premolar** with X1, X2, Y1, Y2 and the formula; beside it the four lower incisors with **half the sum plus 10.5 or 11.0**; below, a **primary canine and two first primary molars** for the Boston University sum. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Five Prediction Methods (TPD4 p440-444)",
                "headers": ["Method", "Radiograph", "Chart", "Main measurement"],
                "rows": [
                    ["Huckaba", "Yes", "No", "Primary molar on cast and film"],
                    ["Hixon and Oldfather", "Yes, paralleling", "Yes", "Incisors plus premolars of one side"],
                    ["Nance Carey", "Yes, IOPA", "No", "Every tooth, then brass wire"],
                    ["Tanaka-Johnston", "No", "No", "Four lower incisors"],
                    ["Boston University", "No", "No", "Primary lower canine and first molar"]
                ]
            }
        ],
        "must_draw": "Huckaba proportion on cast and film, the Tanaka-Johnston prediction and the Boston University sum.",
        "viva_questions": [
            "What does Huckaba's analysis correct? (Answer: Enlargement of the radiographic image [TPD4 p440].)",
            "Give the Huckaba formula. (Answer: Y1 = X1 x Y2 / X2 [TPD4 p441].)",
            "Which reference object is used? (Answer: A tooth seen on both cast and film, such as a primary molar [TPD4 p440].)",
            "How accurate is it? (Answer: Fair to good [TPD4 p440].)",
            "Which film technique does Hixon and Oldfather use? (Answer: Periapical, paralleling technique [TPD4 p440].)",
            "Which teeth are added in it? (Answer: Lower central and lateral incisors and the unerupted premolars of one side [TPD4 p440].)",
            "How does Nance Carey find space available? (Answer: Brass wire arch perimeter [TPD4 p440].)",
            "When was the Tanaka-Johnston analysis described? (Answer: 1974 [TPD4 p443].)",
            "Give the lower arch prediction. (Answer: Half the lower incisor sum plus 10.5 mm [TPD4 p444].)",
            "Give the upper arch prediction. (Answer: Half the lower incisor sum plus 11.0 mm [TPD4 p444].)",
            "What does a negative result mean? (Answer: The unerupted teeth need more space than is available [TPD4 p444].)",
            "What is its limitation? (Answer: Error outside Northwestern European descent [TPD4 p444].)",
            "Name one advantage over Moyers. (Answer: No prediction chart is needed [TPD4 p444].)",
            "Who proposed the Boston University approach? (Answer: Gianelly [TPD4 p444].)",
            "Give its formula. (Answer: Primary mandibular canine width plus twice the primary mandibular first molar width [TPD4 p444].)",
            "In whom can the Boston University approach not be suggested when checked with Tanaka-Johnston values? (Answer: Boys [TPD4 p444].)",
            "Why digital model analysis? (Answer: The traditional method is tedious and time consuming; software measures tooth and arch widths [TPD4 p444].)"
        ]
    },
    {
        "id": "ortho_ch34_moyers",
        "title": "Moyer's Mixed Dentition Analysis with Probability Tables",
        "badge": "Long Essay Model",
        "category": "Habits and Space Management",
        "reading_time": "8 min read",
        "key_points": [
            "Sizes of different teeth in one person are highly correlated, so erupted teeth predict unerupted ones (TPD4 Reference, p441).",
            "The four mandibular incisors predict canines and premolars of both arches (TPD4 p442).",
            "Read the chart at the 75 percent level, not 50 (TPD4 p441-442).",
            "Space is measured from the distal of the aligned lateral incisor to the mesial of the first permanent molar (TPD4 p441).",
            "Predicted width greater than space: crowding expected (TPD4 p441).",
            "Stated to be the most reliable and comprehensive tool for space analysis (TPD4 p444)."
        ],
        "clinical_pearl": "The 75 percent level errs on the safe side: crowding is a more serious clinical problem than spacing (TPD4 p442).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Describe Moyer's mixed dentition analysis (*TPD4 questionnaire, p445*) with a worked example.
* **Short Notes (5 Marks each):** (a) Advantages of Moyer's analysis; (b) Moyer's probability chart.
* **Brief Answers (2 Marks each):** (1) Why the 75 percent level?; (2) Why are mandibular incisors used?; (3) Range of error in Moyer's analysis; (4) Inference."""
            },
            {
                "title": "2. Principle and Procedure",
                "content": """**Principle** *(TPD4 Reference, p441)*: there is a high correlation between the sizes of different teeth in the same individual, so the teeth present predict the unerupted ones.

**Procedure** *(flow chart, p441; read from the page image)*

1. Measure the mesiodistal width of the **mandibular incisors**.
2. **Lower space:** distal of the **aligned** lateral incisor to mesial of the first permanent molar.
3. **Upper space:** the same in the maxilla.
4. From the probability chart, at **75 percent**, read the summed width of the canine and premolars for upper and lower.
5. Compare space available with space required in **all four quadrants**.

**Inference:** predicted value greater than available arch length: **crowding** is expected."""
            },
            {
                "title": "3. Advantages",
                "content": """*(TPD4 Reference, p441)*

* Minimal error, and the range of possible error is **precisely known**.
* Equal reliability for a **beginner or an expert**.
* Not time consuming; no special equipment.
* Can be done **in the mouth** as well as on the cast.
* Can be used on **both arches**."""
            },
            {
                "title": "4. Mandibular Canine and Premolars (Table 34.1 A)",
                "content": """*(TPD4 Reference, p442; checked on the page image.)* The top row is the sum of the four **mandibular** incisors in mm; the first column is the probability level.

**Males**

""" + _m34(_M34_MAND_M) + """

**Females**

""" + _m34(_M34_MAND_F)
            },
            {
                "title": "5. Maxillary Canine and Premolars (Table 34.1 B)",
                "content": """*(TPD4 Reference, p442.)* The top row is again the sum of the **mandibular** incisors.

**Males**

""" + _m34(_M34_MAX_M) + """

**Females**

""" + _m34(_M34_MAX_F) + """

**Cells marked with an asterisk are misprinted in both editions.** The value shown is from the same table in the Orthodontics textbook *(OAS Reference, p198)*, and it fits the row.

| Table | Level, incisor sum | Printed in TPD4 and TPD | Shown here |
| :--- | :--- | :--- | :--- |
| **Mandibular, males** | 35 percent, 23.0 | 20.67 | 20.7 |
| **Mandibular, females** | 75 percent, 20.5 | 20.7 | 20.1 |
| **Mandibular, females** | 75 percent, 24.0 | 2.9 | 21.9 |
| **Maxillary, females** | 50 percent, 20.0 | 19.3 | 19.8 |

One more small difference: maxillary males, 35 percent, 20.0 is **19.5** in TPD4 *(shown)* and 19.6 in OAS."""
            },
            {
                "title": "6. Why 75 Percent",
                "content": """**Footnote to the table** *(TPD4 Reference, p442)*: "Ordinarily, I use the 75% of probability rather than the mean of 50% since, although the values distribute normally toward crowding and spacing, crowding is a much more serious clinical problem, and the 75% predictive values thus protects the clinician on the safe side."

The mandibular incisors are used for predicting **both** the mandibular and maxillary teeth."""
            },
            {
                "title": "7. Worked Example",
                "content": """*(Extra: patient numbers invented for practice; predicted widths from Table 34.1)*

A **boy**, four lower incisors = **23.0 mm**. Space per side: lower **20.5 mm**, upper **23.0 mm**.

| Arch | Predicted at 75 percent | Space | Result per side |
| :--- | :--- | :--- | :--- |
| **Mandible** | **21.9 mm** | 20.5 mm | 20.5 - 21.9 = **-1.4 mm**, crowding |
| **Maxilla** | **22.0 mm** | 23.0 mm | 23.0 - 22.0 = **+1.0 mm**, enough space |

Both lower sides together: a deficit of **2.8 mm**."""
            },
            {
                "title": "8. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** which incisors predict the maxillary teeth? The **mandibular** *(TPD4 p442)*.
* **Catch question:** 50 or 75 percent? **75** *(TPD4 p442)*.
* **Catch question:** boys and girls, one chart? **No, separate** *(TPD4 p442)*.
* **Catch question:** radiograph needed? **No special equipment** *(TPD4 p441)*."""
            },
            {
                "title": "9. Must-Draw Diagram: Moyer's Analysis",
                "content": """Draw the lower arch with the **four incisors** bracketed and the **space** from lateral incisor to first molar on each side, then a small chart row showing **23.0 mm gives 21.9 lower and 22.0 upper**. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Moyer's versus Tanaka-Johnston (TPD4 p441-444)",
                "headers": ["Feature", "Moyer's", "Tanaka-Johnston"],
                "rows": [
                    ["Based on", "Four lower incisors", "Four lower incisors"],
                    ["Prediction", "Probability chart, 75 percent", "Half the sum plus 10.5 or 11.0"],
                    ["Sex", "Separate tables", "One formula"],
                    ["Lower incisors 23 mm, boy", "21.9 lower, 22.0 upper", "22.0 lower, 22.5 upper"]
                ]
            }
        ],
        "must_draw": "Lower arch with incisor sum and lateral-to-molar spaces, and the 75 percent reading.",
        "viva_questions": [
            "What is the principle of Moyer's analysis? (Answer: High correlation between sizes of different teeth in the same person [TPD4 p441].)",
            "Which teeth are measured? (Answer: The four mandibular incisors [TPD4 p441].)",
            "Between which points is the space measured? (Answer: Distal of the aligned lateral incisor to mesial of the first permanent molar [TPD4 p441].)",
            "Which probability level is used? (Answer: 75 percent [TPD4 p441].)",
            "Why not 50 percent? (Answer: Crowding is a more serious problem, so 75 percent keeps the clinician on the safe side [TPD4 p442].)",
            "What does a predicted value greater than the space mean? (Answer: Crowding is expected [TPD4 p441].)",
            "How many quadrants are compared? (Answer: All four [TPD4 p441].)",
            "Can it be done in the mouth? (Answer: Yes, as well as on the cast [TPD4 p441].)",
            "Is it reliable for a beginner? (Answer: Yes, equally with an expert [TPD4 p441].)",
            "Lower prediction for a boy with incisors of 23 mm? (Answer: 21.9 mm at 75 percent [TPD4 p442].)",
            "Upper prediction for the same boy? (Answer: 22.0 mm [TPD4 p442].)",
            "How does TPD4 rate this analysis? (Answer: The most reliable and comprehensive tool for space analysis [TPD4 p444].)"
        ]
    },
    {
        "id": "ortho_ch34_total_space",
        "title": "Total Space Analysis (Merrifield)",
        "badge": "Short Notes Model",
        "category": "Habits and Space Management",
        "reading_time": "7 min read",
        "key_points": [
            "Developed by Leven Merrifield (TPD4 Reference, p441).",
            "The lower arch is split into anterior, middle and posterior areas (TPD4 p441).",
            "Uses both study models and cephalograms (TPD4 p441).",
            "Anterior: TMIA difference x 0.8 gives mm (TPD4 p441).",
            "Posterior: estimated increase 3 mm a year until 14 in girls and 16 in boys (TPD4 p443).",
            "It shows exactly where the discrepancy lies (TPD4 p443)."
        ],
        "clinical_pearl": "Two children may both lack 6 mm, one in front and one behind. Only an area by area analysis shows which (TPD4 p443).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Short Notes (5 Marks each):** (a) Total space analysis; (b) Anterior area in total space analysis; (c) Estimated increase in the posterior area.
* **Brief Answers (2 Marks each):** (1) Three areas; (2) Z angle; (3) Wheeler's method; (4) Curve of occlusion."""
            },
            {
                "title": "2. Principle",
                "content": """*(TPD4 Reference, p441, p443)*

* By **Leven Merrifield** (spelt Levenn in the 3rd edition). The **lower arch** is divided into **anterior, middle and posterior** areas.
* Measurements from **study models and cephalograms**.
* Discrepancy of each area = space required compared with space available. Add the three for the arch.
* Tells **precisely where** the discrepancy is."""
            },
            {
                "title": "3. Anterior Area",
                "content": """**Space required** *(TPD4 Reference, p441)*

1. **Teeth:** mandibular incisors on the cast, canines on the radiographs.
2. **Cephalometric correction:** by Tweed's method, using **TMIA instead of IMPA**. Difference between actual and proposed TMIA in degrees **x 0.8** = mm.
3. **Soft tissue modification:** upper lip thickness (vermilion border to the greatest curvature of the labial surface of the central incisor) against total chin thickness (soft tissue chin to the NB line).
   * Lip **thicker** than chin: difference **x 2** is added to the space required.
   * Lip **equal or thinner**: no modification.
4. **Z angle of Merrifield:** add the cephalometric correction. Corrected angle **above 80 degrees**: modify the lower incisor angulation, up to an IMPA of about **92 degrees**. **Below 75 degrees**: upright the lower incisors further.

**Space available** *(p443)*: brass wire from the mesiobuccal line angle of the first primary molar of one side to the other."""
            },
            {
                "title": "4. Middle Area",
                "content": """*(TPD4 Reference, p443)*

**Space required**

1. **Teeth:** first permanent molars on the cast, unerupted premolars on the radiographs.
2. **Curve of occlusion:** lay a flat object on the lower teeth, touching the incisors and first permanent molars. Measure the deepest point down to the primary molars on both sides.

**Space to level the curve = (depth right + depth left + 0.5 mm) / 2** *(as printed)*

**Space available:** brass wire from the mesiobuccal line angle of the first primary molar to the distobuccal line angle of the first permanent molar, each side."""
            },
            {
                "title": "5. Posterior Area",
                "content": """*(TPD4 Reference, p443)*

**Space required:** widths of the **second and third molars** from radiographs. If not visible, use **Wheeler's method** for the third molar.

* X = third molar of the patient; Y = actual first molar; X1 = Wheeler's third molar; Y1 = Wheeler's first molar.
* **Print error:** the formula is printed with a minus sign, "X = Y - X1" over "Y1" *(p443)*; the 3rd edition had "X = Y - X1 / Y2" *(TPD Reference, p415)*. As a proportion it should read **X = Y x X1 / Y1** *(extra: worked out from the key)*.

**Space available** = present space + estimated increase

* **Present space:** lateral cephalogram, along the occlusal plane, from the distal of the first permanent molar to the **anterior border of the ramus**.
* **Estimated increase:** **3 mm a year (1.5 mm each side)** until **14 in girls** and **16 in boys**.

**Increase = (14 or 16 - age) x 3**"""
            },
            {
                "title": "6. Worked Example",
                "content": """*(Extra: numbers invented for practice)* A girl of **12 years**.

| Step | Working | Result |
| :--- | :--- | :--- |
| **TMIA correction** | Actual 60, proposed 65: 5 x 0.8 | **4 mm** |
| **Lip and chin** | Lip 14 mm, chin 12 mm: 2 x 2 | **4 mm** |
| **Curve of occlusion** | (2.0 + 1.5 + 0.5) / 2 | **2 mm** |
| **Posterior increase** | (14 - 12) x 3 | **6 mm** |

**Adding up:** anterior deficit 5 mm, middle surplus 1 mm, posterior deficit 4 mm: total deficit **8 mm**, mostly in front."""
            },
            {
                "title": "7. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** which Tweed angle? **TMIA**, not IMPA *(TPD4 p441)*.
* **Catch question:** 3 mm a year on each side? No, **1.5 mm** each side *(TPD4 p443)*.
* **Catch question:** 0.8 converts what? **Degrees to mm** *(TPD4 p441)*.
* **Catch question:** which arch? The **lower** *(TPD4 p441)*."""
            },
            {
                "title": "8. Must-Draw Diagram: Three Areas of the Lower Arch",
                "content": """Draw a lower arch coloured in **three areas**, with what is measured in each: incisors and canines; premolars and first molar; second and third molars. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Three Areas (TPD4 p441, p443)",
                "headers": ["Area", "Teeth", "Extra correction", "Space available"],
                "rows": [
                    ["Anterior", "Incisors, canines", "TMIA x 0.8, lip and chin, Z angle", "Brass wire, first primary molar to first primary molar"],
                    ["Middle", "Premolars, first molar", "Curve of occlusion", "Brass wire, first primary molar to first permanent molar"],
                    ["Posterior", "Second and third molars", "Wheeler's method if not visible", "First molar to ramus, plus growth"]
                ]
            }
        ],
        "must_draw": "Lower arch divided into anterior, middle and posterior areas.",
        "viva_questions": [
            "Who developed total space analysis? (Answer: Leven Merrifield [TPD4 p441].)",
            "Which arch is divided? (Answer: The lower [TPD4 p441].)",
            "Name the three areas. (Answer: Anterior, middle and posterior [TPD4 p441].)",
            "Which records are needed? (Answer: Study models and cephalograms [TPD4 p441].)",
            "How is TMIA change converted to mm? (Answer: Multiply the degrees by 0.8 [TPD4 p441].)",
            "When is soft tissue modification added? (Answer: When the upper lip is thicker than the chin [TPD4 p441].)",
            "By what is the lip and chin difference multiplied? (Answer: 2 [TPD4 p441].)",
            "What is done if the corrected Z angle is below 75 degrees? (Answer: Further uprighting of the lower incisors [TPD4 p441].)",
            "How is the curve of occlusion measured? (Answer: Flat object on incisors and first molars, deepest point on both sides [TPD4 p443].)",
            "How is present posterior space measured? (Answer: Distal of the first molar to the anterior border of the ramus on a cephalogram [TPD4 p443].)",
            "What is the estimated yearly increase? (Answer: 3 mm, 1.5 mm on each side [TPD4 p443].)",
            "Until what age? (Answer: 14 in girls and 16 in boys [TPD4 p443].)",
            "What is the main benefit? (Answer: It shows where the discrepancy lies [TPD4 p443].)"
        ]
    }
]
