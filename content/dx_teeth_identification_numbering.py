# -*- coding: utf-8 -*-
"""
Pedodontics Pro - Section 2: Diagnosis in Pediatric Dentistry
Chapter 7: Teeth Identification and Numbering Systems
Sources: TPD4 Reference Ch 7 (PDF p92-99; Table 7.1 and Figs 7.1 to 7.8 read from page
images) merged with the FDI paragraph of TOP Reference 1.2 (PDF p16).
The 3rd edition (TPD Reference p52-59) has nothing beyond the 4th for this chapter.

Essay topics:
1. Tooth Identification: Names, Traits and Dental Formula
2. Tooth Numbering Systems
"""

CHAPTERS = [
    {
        "id": "dx_ch07_traits_formula",
        "title": "Tooth Identification: Names, Traits and Dental Formula",
        "badge": "Short Notes Model",
        "category": "Diagnosis and Radiology",
        "reading_time": "5 min read",
        "key_points": [
            "Name a tooth in this order: dentition, arch, quadrant, tooth name (TPD4 Reference, p92).",
            "Trait: a distinguishing feature, characteristic, or an attribute (TPD4 p92).",
            "Four traits: set, arch, class, type (TPD4 p92-93).",
            "Premolars have no set trait; canines have no type trait (TPD4 p92-93).",
            "Primary formula I 2/2 C 1/1 M 2/2; permanent I 2/2 C 1/1 P 2/2 M 3/3 (TPD4 p93).",
            "The formula shows one side only; double it for the total (TPD4 p93)."
        ],
        "clinical_pearl": "Premolars lack a set trait because the primary dentition has none; canines lack a type trait because each quadrant has only one (TPD4 p92-93).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Short Notes (5 Marks each):** (a) Trait categories (*TPD4 questionnaire, p99*); (b) Mammalian dental formula (*TPD4 questionnaire, p99*).
* **Brief Answers (2 Marks each):** (1) Define trait; (2) Set trait; (3) Type trait; (4) Dental formula of the primary dentition; (5) Order for naming a tooth; (6) Origin of the word "molar"."""
            },
            {
                "title": "2. Naming a Tooth",
                "content": """**Order to follow** *(TPD4 p92)*

1. **Dentition:** deciduous or permanent.
2. **Arch:** maxillary or mandibular.
3. **Quadrant:** right or left.
4. **Tooth name:** incisor and so on.

Example: permanent mandibular right second premolar *(TPD4 p97)*.

**Origin of the names, all from Latin** *(TPD4 p92)*

| Name | Latin word | Meaning and function |
| :--- | :--- | :--- |
| **Incisor** | *incidere* | To cut into: incising and nipping |
| **Canine** | *canis* | Dog, hound: prominent teeth of the family Canidae |
| **Premolar** | - | Position in relation to the molars; **bicuspid**, as it commonly has two cusps |
| **Molar** | *molaris* | Millstone: triturating by substantial occlusal surfaces |"""
            },
            {
                "title": "3. Trait Categories",
                "content": """> **Trait:** "A trait can be defined as a distinguishing feature, characteristic, or an attribute." *(TPD4 p92)*

| Trait | Distinguishes | Example *(TPD4 p92-93)* | Exception |
| :--- | :--- | :--- | :--- |
| **Set (dentition) trait** | Primary from permanent dentition | Primary central incisors are wider mesiodistally than cervicoincisally | **Premolars** have none: they do not appear in the primary dentition |
| **Arch trait** | Maxillary from mandibular arch | Maxillary incisors are larger; maxillary molars are wider buccolingually, mandibular molars wider mesiodistally | - |
| **Class trait** | Incisors, canines, premolars, molars | Incisors have cutting edges; canines pointed cusps for tearing; premolar cusps for grinding; molars flat cusps for chewing | - |
| **Type trait** | Teeth **within** a class | Central from lateral incisor; first, second and third molars | **Canine** has none: single in each quadrant (printed "each arch") |

TPD4 prints that type traits are for "interclass" differentiation; the examples are within one class, so read intraclass *(extra)*."""
            },
            {
                "title": "4. Dental Formula",
                "content": """The **denomination and number of teeth** of mammals are expressed by a formula. Each tooth is an initial letter; the **maxillary** teeth stand above the line and the **mandibular** below. It gives **one side** only, so the total is **doubled** *(TPD4 p93)*.

*(TPD4 Table 7.1, p93; read from page image. Totals are worked out here, extra.)*

| Mammal | I | C | P | M | Total (extra) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Human, primary** | 2/2 | 1/1 | - | 2/2 | **20** |
| **Human, permanent** | 2/2 | 1/1 | 2/2 | 3/3 | **32** |
| Apes | 2/2 | 1/1 | 2/2 | 3/3 | 32 |
| Monkeys | 2/2 | 1/1 | 3/3 | 3/3 | 36 |
| Dogs | 3/3 | 1/1 | 4/4 | 2/3 | 42 |
| Cats | 3/3 | 1/1 | 3/2 | 1/1 | 30 |
| Cows | 0/3 | 0/1 | 3/3 | 3/3 | 32 |
| Horses | 3/3 | 1/1 | 4/4 | 3/3 | 44 |
| Rabbits | 2/1 | 0/0 | 3/2 | 3/3 | 28 |
| Elephants | 1/0 | 0/0 | DM 3/3 | 3/3 | 26 |
| Rats | 1/1 | 0/0 | 0/0 | 3/3 | 16 |

**Facts in the box** *(TPD4 p93)*

* Elephants have **deciduous molars** (DM) and **no premolars**. Tusks are **central incisors**, about 440 lb.
* Teeth of **shrews** wear out earliest: they feed every 1-2 h.
* **Whales** have no teeth (as printed; this is true of baleen whales only, *extra*)."""
            },
            {
                "title": "5. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** which tooth has no set trait? Premolar. No type trait? Canine *(TPD4 p92-93)*.
* **Catch question:** why is P missing from the primary formula? There are no primary premolars; primary molars are replaced by premolars *(second part extra)*.
* **Catch question:** another name for the set trait? Dentition trait *(TPD4 p92)*."""
            },
            {
                "title": "6. Must-Draw Diagram: Four Traits",
                "content": """Draw a **narrowing funnel**: set, arch, class, type, with the question each answers and one example. Write both human formulas below. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Class Trait versus Type Trait (TPD4 p92-93)",
                "headers": ["Feature", "Class trait", "Type trait"],
                "rows": [
                    ["Separates", "Incisor, canine, premolar, molar", "Teeth inside one class"],
                    ["Example", "Cutting edge versus pointed cusp", "Central versus lateral incisor"],
                    ["Not applicable to", "-", "Canine"]
                ]
            },
            {
                "title": "Primary versus Permanent Formula (TPD4 p93)",
                "headers": ["Feature", "Primary", "Permanent"],
                "rows": [
                    ["Formula", "I 2/2 C 1/1 M 2/2", "I 2/2 C 1/1 P 2/2 M 3/3"],
                    ["Premolars", "None", "Two in each quadrant"],
                    ["Total", "20", "32"]
                ]
            }
        ],
        "must_draw": "Funnel of set, arch, class and type traits with examples, and the two human dental formulas.",
        "viva_questions": [
            "In what order is a tooth named? (Answer: Dentition, arch, quadrant, tooth name [TPD4 p92].)",
            "Define trait. (Answer: A distinguishing feature, characteristic, or an attribute [TPD4 p92].)",
            "Name the trait categories. (Answer: Set, arch, class, type [TPD4 p92-93].)",
            "What is a set trait? (Answer: It distinguishes primary from permanent dentition [TPD4 p92].)",
            "Give an example of a set trait. (Answer: Primary central incisors are wider mesiodistally than cervicoincisally [TPD4 p92].)",
            "Which teeth have no set trait? (Answer: Premolars [TPD4 p92].)",
            "Give an arch trait of molars. (Answer: Maxillary wider buccolingually, mandibular wider mesiodistally [TPD4 p92].)",
            "Which tooth has no type trait? (Answer: Canine [TPD4 p93].)",
            "Primary dental formula? (Answer: I 2/2 C 1/1 M 2/2 [TPD4 p93].)",
            "Permanent dental formula? (Answer: I 2/2 C 1/1 P 2/2 M 3/3 [TPD4 p93].)",
            "Why is the formula doubled? (Answer: It shows one side only [TPD4 p93].)",
            "What are elephant tusks? (Answer: Central incisors [TPD4 p93].)",
            "Meaning of molaris? (Answer: Millstone [TPD4 p92].)",
            "Why are premolars called bicuspids? (Answer: They commonly possess two cusps [TPD4 p92].)"
        ]
    },
    {
        "id": "dx_ch07_numbering_systems",
        "title": "Tooth Numbering Systems",
        "badge": "Long Essay Model",
        "category": "Diagnosis and Radiology",
        "reading_time": "9 min read",
        "key_points": [
            "Zsigmondy, Vienna, 1861: first comprehensive system; permanent 1-8, primary A-E, with quadrant lines (TPD4 Reference, p93-94).",
            "Corydon Palmer, Ohio, presented the same system in 1870 (TPD4 p93).",
            "Viktor Haderup, Denmark: plus for one jaw and minus for the other (TPD4 p93).",
            "Universal: Julius Parreidt, 1882; permanent 1-32, primary A-T (TPD4 p93, p96).",
            "FDI two-digit: Dr Jochen Viohl, Berlin; introduced in 1970 (TPD4 p93, p95).",
            "FDI quadrants: permanent 1-4, primary 5-8, clockwise from the upper right (TPD4 p95; TOP Reference, p16).",
            "Universal A, J, K, T are second molars; E, F, O, P are central incisors (TPD4 p96)."
        ],
        "clinical_pearl": "Say FDI digits separately: the permanent canines are one-three, two-three, three-three and four-three (TPD4 p95).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe the tooth numbering systems with their advantages and disadvantages.
* **Short Notes (5 Marks each):** (a) Zsigmondy-Palmer system; (b) Universal system; (c) FDI system (*all in the TPD4 questionnaire, p99*).
* **Brief Answers (2 Marks each):** (1) FDI code of the primary upper left canine; (2) Haderup system; (3) Universal letters of primary central incisors; (4) Disadvantage of the Palmer notation; (5) Who proposed the two-digit system?"""
            },
            {
                "title": "2. Need for a Coding System",
                "content": """*(TPD4 p92, p97)*

* Full names are precise but **lengthy and cumbersome** in a busy clinic.
* Two motives: **conserve energy** and communicate briefly; **computerize** growing masses of data.
* Example: "permanent mandibular right second premolar" is simply **no. 29** (Universal) or **no. 45** (FDI).
* Globalization needs **standardization**: everyone uses the same rules."""
            },
            {
                "title": "3. History",
                "content": """*(TPD4 p93, p95-96)*

| Year | Event |
| :--- | :--- |
| **1861** | **Adolf Zsigmondy**, Vienna: first comprehensive system, eight teeth in each quadrant |
| **1870** | **Corydon Palmer**, Ohio, presents the same system to the ADA as his own. Zsigmondy's article then appears in the British Journal of Dental Science |
| **1882** | **Julius Parreidt**, Germany: consecutive counting, the Universal system |
| **1889** | Zsigmondy's work presented at the International Dental Congress, Paris |
| **1891** | Palmer writes a complete article for recognition; it is never made official |
| **1947** | Committee on nomenclature recommends the 1-8 quadrant system, primary teeth A-E |
| **1968** | FDI two-digit system developed by **Dr Jochen Viohl**, Berlin |
| **1970** | Passed as a resolution of the FDI General Assembly, **Bucharest, Romania** |
| **1975** | ADA Council on Dental Care Programs adopts the Universal system, April 18 |

**Viktor Haderup**, a Danish dentist, added **"+" and "-"** beside the tooth number to designate the jaws. (Plus for the upper and minus for the lower jaw, *extra*.) None of the modifications lasted.

**Dates that do not agree in the book:** ADA endorsement is 1968 in one line and April 18, 1975 in another *(both p96)*. The reference list dates Zsigmondy's British article 1874, while the text says 1870 *(p93, p99)*."""
            },
            {
                "title": "4. Zsigmondy-Palmer System",
                "content": """*(TPD4 p93-95; Figs 7.1 and 7.2 read from page image)*

* The most popular system for much of the 20th century. Also called the **angular, grid or quadrant system**.
* An **L-shaped mark** shows the quadrant: the **vertical line is the midline**, the **horizontal line the occlusal plane**.
* **Permanent:** 1 central incisor, 2 lateral incisor, 3 canine, 4 first premolar, 5 second premolar, 6 first molar, 7 second molar, 8 third molar (*dens sapientiae*, wisdom tooth).
* **Primary:** A central incisor, B lateral incisor, C canine, D first molar, E second molar.

| | Right | Left |
| :--- | :--- | :--- |
| **Upper permanent** | 8 7 6 5 4 3 2 1 | 1 2 3 4 5 6 7 8 |
| **Lower permanent** | 8 7 6 5 4 3 2 1 | 1 2 3 4 5 6 7 8 |
| **Upper primary** | E D C B A | A B C D E |
| **Lower primary** | E D C B A | A B C D E |

* Some systems use lower-case letters or **Roman numerals I-V** for primary teeth. Roman numerals confuse, as they have also been used for permanent quadrants.

**Advantage:** easy to sketch. **Disadvantage:** tedious to **type or verbalize**."""
            },
            {
                "title": "5. FDI Two-Digit System",
                "content": """*(TPD4 p95-96; TOP p16)*

* By **Dr Jochen Viohl** of Berlin, through a "Special Committee on Uniform Dental Recording". Used all over the world except by dentists of the United States.
* **First digit = quadrant. Second digit = position**, counted from the front to the back.
* Quadrants run **clockwise from the upper right**, viewing the subject from the front. Most dentists are right handed, so quadrant 1 is closest to them.

| Quadrant | Permanent | Primary |
| :--- | :--- | :--- |
| **Upper right** | 1: 18 17 16 15 14 13 12 11 | 5: 55 54 53 52 51 |
| **Upper left** | 2: 21 22 23 24 25 26 27 28 | 6: 61 62 63 64 65 |
| **Lower left** | 3: 31 32 33 34 35 36 37 38 | 7: 71 72 73 74 75 |
| **Lower right** | 4: 48 47 46 45 44 43 42 41 | 8: 85 84 83 82 81 |

**Pronounce the digits separately:** "one-three", not "thirteen".

**Advantages** *(TPD4 p95)*

1. Simple to understand and to teach.
2. Easy to pronounce in conversation and dictation.
3. Readily communicable in print.
4. Easy to translate into computer output.
5. Easily adapted to standard charts used in general practice.

**Why primary teeth got 5-8 although they develop first:** they function for a short time, so most dental data would concern permanent teeth *(TPD4 p95)*."""
            },
            {
                "title": "6. Universal System",
                "content": """*(TPD4 p96; Figs 7.5 and 7.6 read from page image)*

* Proposed by **Julius Parreidt** (also printed "Perreidt") in 1882, who disliked the repetition of 1-8 in all four quadrants. It did not cover primary teeth and he abandoned it in **2 months** *(p93)*.
* A **misnomer**: it is used only in the United States.
* **Permanent 1-32:** start at the upper right third molar (1), go to the upper left third molar (16), drop to the lower left third molar (17), end at the lower right third molar (32).
* **Primary A-T:** same path.

| | Right | Left |
| :--- | :--- | :--- |
| **Upper permanent** | 1 2 3 4 5 6 7 8 | 9 10 11 12 13 14 15 16 |
| **Lower permanent** | 32 31 30 29 28 27 26 25 | 24 23 22 21 20 19 18 17 |
| **Upper primary** | A B C D E | F G H I J |
| **Lower primary** | T S R Q P | O N M L K |

**Memory aid:** **A, J, K, T** are the second molars; **E, F, O, P** the central incisors.

**Alternative for primary teeth:** 1d to 20d along the same path *(TPD4 Fig. 7.7, p97)*.

**Advantage:** ease of computerization. **Disadvantage:** no anatomic parallel *(TPD4 p96)*."""
            },
            {
                "title": "7. All Systems Side by Side",
                "content": """*(TPD4 Figs 7.7 and 7.8, p97-98; read from page image)*

| Tooth | FDI | Palmer | Universal |
| :--- | :--- | :--- | :--- |
| Permanent upper right first molar | 16 | 6, upper right | 3 |
| Permanent upper left central incisor | 21 | 1, upper left | 9 |
| Permanent lower left first molar | 36 | 6, lower left | 19 |
| Permanent lower right second premolar | 45 | 5, lower right | 29 |
| Primary upper right second molar | 55 | E, upper right | A (1d) |
| Primary upper left canine | 63 | C, upper left | H (8d) |
| Primary lower left first molar | 74 | D, lower left | L (12d) |
| Primary lower right central incisor | 81 | A, lower right | P (16d) |

**Conclusion** *(TPD4 p97)*: FDI seems to be the solution. The Universal system remains as a US parallel. More journals require FDI."""
            },
            {
                "title": "8. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** is the Universal system universal? No, only the USA *(TPD4 p96)*.
* **Catch question:** tooth E? Palmer: any primary second molar, by its quadrant. Universal: upper right primary central incisor *(TPD4 p94, p96)*.
* **Catch question:** tooth 28? FDI: upper left third molar. Universal: lower right first premolar *(TPD4 p98)*."""
            },
            {
                "title": "9. Must-Draw Diagram: Numbering Grids",
                "content": """Draw a **cross for each system** (Palmer, FDI, Universal), permanent and primary, with an arrow for the direction of counting. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Zsigmondy-Palmer versus FDI versus Universal (TPD4 p93-97)",
                "headers": ["Feature", "Zsigmondy-Palmer", "FDI", "Universal"],
                "rows": [
                    ["Author", "Zsigmondy 1861; Palmer 1870", "Viohl; introduced 1970", "Parreidt 1882"],
                    ["Permanent", "1-8 with quadrant mark", "11-48", "1-32"],
                    ["Primary", "A-E with quadrant mark", "51-85", "A-T"],
                    ["Advantage", "Easy to sketch", "Simple, spoken, printed, computerized", "Computerized"],
                    ["Disadvantage", "Hard to type or say", "Primary quadrants numbered 5-8, an oddity", "No anatomic parallel"],
                    ["Use", "Popular for much of the 20th century", "Worldwide", "United States"]
                ]
            }
        ],
        "must_draw": "Quadrant crosses for the Palmer, FDI and Universal systems, permanent and primary, with the direction of counting.",
        "viva_questions": [
            "Who gave the first comprehensive tooth numbering system? (Answer: Adolf Zsigmondy of Vienna, 1861 [TPD4 p93].)",
            "Who claimed the same system in America? (Answer: Corydon Palmer, 1870 [TPD4 p93].)",
            "What do the lines of the Palmer mark mean? (Answer: Vertical is the midline, horizontal the occlusal plane [TPD4 p94].)",
            "Other names of the Palmer system? (Answer: Angular, grid or quadrant system [TPD4 p94].)",
            "Disadvantage of the Palmer notation? (Answer: Tedious to type or verbalize [TPD4 p94].)",
            "What did Haderup add? (Answer: Plus and minus signs to designate the jaws [TPD4 p93].)",
            "Who developed the FDI system? (Answer: Dr Jochen Viohl of Berlin; introduced in 1970 [TPD4 p93, p95].)",
            "What do the two digits mean? (Answer: First the quadrant, second the position of the tooth from front to back [TPD4 p95].)",
            "Quadrant numbers for primary teeth? (Answer: 5 upper right, 6 upper left, 7 lower left, 8 lower right [TPD4 p95; TOP p16].)",
            "Why were primary quadrants given 5 to 8? (Answer: Primary teeth function for a short time, so most data would concern permanent teeth [TPD4 p95].)",
            "Give the advantages of FDI. (Answer: Simple, easy to pronounce, communicable in print, computer friendly, fits standard charts [TPD4 p95].)",
            "Who proposed the Universal system? (Answer: Julius Parreidt, 1882 [TPD4 p96].)",
            "Universal number of the lower left third molar? (Answer: 17 [TPD4 p96].)",
            "Universal letters of the primary second molars? (Answer: A, J, K, T [TPD4 p96].)",
            "Universal letters of the primary central incisors? (Answer: E, F, O, P [TPD4 p96].)",
            "FDI and Universal codes of the primary upper left canine? (Answer: 63 and H [TPD4 p97].)",
            "How do you say 13 in FDI? (Answer: One-three [TPD4 p95].)"
        ]
    }
]
