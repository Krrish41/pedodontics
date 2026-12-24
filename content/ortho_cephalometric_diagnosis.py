# -*- coding: utf-8 -*-
"""
Pedodontics Pro - Section 7: Pediatric Orthodontics
Chapter 31: Cephalometric Diagnosis
Source: TPD4 Reference Ch 31 (PDF p399-410), read in full; the 3rd edition (TPD Reference, PDF p371-383) has the same
clinical content. TOP Reference has no cephalometric chapter.

Essay topics:
1. Cephalometrics: History, Technique and Methods of Analysis
2. Cephalometric Landmarks and Planes
3. Downs Analysis
4. Steiner Analysis, Tweed Triangle and Wits Appraisal
"""

CHAPTERS = [
    {
        "id": "ortho_ch31_cephalometric_technique",
        "title": "Cephalometrics: History, Technique and Methods of Analysis",
        "badge": "Short Notes Model",
        "category": "Habits and Space Management",
        "reading_time": "7 min read",
        "key_points": [
            "Primary aim: to assess the dental, skeletal and facial relationships as seen on a radiograph (TPD4 Reference, p399).",
            "B Holly Broadbent (1931) is the pioneer; TW Todd developed the first cephalometer at Western Reserve University (TPD4 p399, p410).",
            "The Frankfort horizontal plane is kept parallel to the floor (TPD4 p399).",
            "The beam is at the level of the ear rods and perpendicular to the film; the cassette is as close to the patient as possible (TPD4 p399).",
            "Two valid groups of analysis: landmark-based techniques and boundary outline techniques (TPD4 p403, p410).",
            "Its main limitation is error in identifying and recording structures (TPD4 p403)."
        ],
        "clinical_pearl": "Check the head position before exposure: ear rods in, nasal piece seated, Frankfort plane parallel to the floor. A film taken with the head tilted cannot be corrected by careful tracing (first part TPD4 p399; the last sentence is extra, not in the source).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Explain lateral cephalometric assessment (*TPD4 questionnaire, p410*). Describe the technique, landmarks, planes and one analysis.
* **Short Notes (5 Marks each):** (a) Technique of lateral cephalometry; (b) History of cephalometrics; (c) Landmark-based versus boundary outline techniques.
* **Brief Answers (2 Marks each):** (1) Aim of cephalometrics; (2) Who is the pioneer of cephalometrics?; (3) Position of the Frankfort plane during exposure; (4) Limitations of cephalometry; (5) What is EDMA?"""
            },
            {
                "title": "2. Aim and Uses",
                "content": """**Aim:** "The primary aim of cephalometrics is to assess the dental, skeletal and facial relationships as seen on radiograph." *(TPD4 Reference, p399)*

It is an integral part of orthodontics as well as pedodontics.

**What it gives information on** *(TPD4 p400)*

* Facial types.
* Growth.
* Case diagnosis.
* Functional analysis.
* Progress reports.
* All other treatment aspects of the patient.

**How measurements are made** *(TPD4 p400)*: linear assessment is by joining **two** lines, and angular assessment by joining **three** lines *(as printed)*. Linear and angular measurements are combined."""
            },
            {
                "title": "3. History",
                "content": """*(TPD4 Reference, p399)*

| Date | Name | Contribution |
| :--- | :--- | :--- |
| **4th century BC** | Greeks | Earliest reference to the shape and morphology of the face |
| **1922** | Simon | Photographic technique to evaluate facial morphology |
| **1926** | Rancini and Carrera *(spelling as printed)* | First lateral view of the skull |
| **1931** | B Holly Broadbent | Recognized the need to assess craniofacial morphology; **pioneer of cephalometrics** (p410) |
| **Later** | TW Todd | First **cephalometer**, based on the anthropometer used at Case Western Reserve University |
| **1946** | CH Tweed | Tweed triangle (p409) |"""
            },
            {
                "title": "4. Cephalometric Technique",
                "content": """*(TPD4 Reference, p399-400)*

**Exposure**

1. Position the patient next to the X-ray apparatus.
2. Adjust the **ear rods** and **nasal piece** so that the **Frankfort horizontal plane is parallel to the floor**.
3. Place the film cassette **as close as possible** to the patient.
4. Direct the beam at the **level of the ear rods, perpendicular to the film**.

**Tracing**

1. Place the radiograph on a **view-box**.
2. Trace it with **tracing paper** and a **drawing pencil**.
3. Mark all the reference points and planes. Tracing is needed because multiple structures sometimes make it difficult to assess the relationship on the radiograph alone.
4. Join the points, then measure the lines and angles."""
            },
            {
                "title": "5. Methods of Evaluating Craniofacial Form",
                "content": """**Methods available** *(TPD4 Reference, p403)*: anthropometry, cephalometry, ultrasound, computed tomographic (CT) scanning, magnetic resonance imaging (MRI) and optical surface scanning.

**Why cephalometry remains the most versatile** *(p403)*

* Validity and practicality.
* High diagnostic yield at a **low physiological cost**, compared with newer imaging techniques, despite inherent distortion and differential magnification.

**Limitations** *(p403)*

* Inherent cephalometric **distortion** and **differential magnification** of the craniofacial complex.
* Form is the combination of **size and shape**, and separating shape from size is complex.
* Most important: **errors in identifying and recording** the structures."""
            },
            {
                "title": "6. Landmark-Based and Boundary Outline Techniques",
                "content": """Conventional cephalometric analysis (**CCA**) has been supplemented by morphometric methods. These have mathematical and statistical advantages, but each has limitations *(TPD4 Reference, p403)*.

| Group | What it is | Techniques |
| :--- | :--- | :--- |
| **Landmark-based** | Depends on landmarks: "discrete points defined intrinsically in terms of the surrounding anatomy to represent the craniofacial form" | CCA; Procrustes superimposition; Euclidean distance matrix analysis (**EDMA**); thin-plate spline analysis (**TPS**); biorthogonal grids (**BOG**); finite element morphometry/finite element scaling analysis (**FEM/FESA**) |
| **Boundary outline** | Needs no landmarks; investigates only the shape of the perimeter of a structure | Medial axis analysis (**MAA**); resistant-fit theta RHO analysis; Eigen shape analysis; elliptical Fourier functions (**EFF**) |

**Limits of landmarks** *(p403)*

* They convey only their **location**; nothing about the area between landmarks or the surrounding anatomy.
* They cannot represent **curving anatomy**.
* Not all are equally valid and reproducible."""
            },
            {
                "title": "7. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** pioneer, or first cephalometer? **Broadbent** is the pioneer; **Todd** developed the first cephalometer *(TPD4 p410)*.
* **Catch question:** which plane is parallel to the floor? **Frankfort horizontal** *(TPD4 p399)*.
* **Catch question:** which technique does not need landmarks? **Boundary outline** *(TPD4 p403)*.
* **Catch question:** form equals what? **Size plus shape** *(TPD4 p403)*."""
            },
            {
                "title": "8. Must-Draw Diagram: Lateral Cephalostat",
                "content": """Draw the X-ray source, the head with **ear rods** and **nasal piece**, the **Frankfort plane** parallel to the floor, and the **film** close to the face with the beam perpendicular to it. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Landmark-Based versus Boundary Outline Techniques (TPD4 p403)",
                "headers": ["Feature", "Landmark-based", "Boundary outline"],
                "rows": [
                    ["Landmarks", "Required", "Not required"],
                    ["What is studied", "Location of discrete points", "Shape of the perimeter"],
                    ["Examples", "CCA, Procrustes, EDMA, TPS, BOG, FEM/FESA", "MAA, theta RHO, Eigen shape, EFF"]
                ]
            }
        ],
        "must_draw": "Lateral cephalostat set-up: X-ray source, ear rods, nasal piece, Frankfort plane parallel to the floor and film perpendicular to the beam.",
        "viva_questions": [
            "What is the primary aim of cephalometrics? (Answer: To assess the dental, skeletal and facial relationships as seen on a radiograph [TPD4 p399].)",
            "Who is the pioneer of cephalometrics? (Answer: B Holly Broadbent, 1931 [TPD4 p399, p410].)",
            "Who developed the first cephalometer? (Answer: TW Todd, at Western Reserve University [TPD4 p410].)",
            "On which instrument was the first cephalometer based? (Answer: The anthropometer [TPD4 p399].)",
            "What did Simon introduce in 1922? (Answer: A photographic technique to evaluate facial morphology [TPD4 p399].)",
            "Who took the first lateral view of the skull? (Answer: Rancini and Carrera, 1926, as printed [TPD4 p399].)",
            "Which plane is kept parallel to the floor? (Answer: The Frankfort horizontal plane [TPD4 p399].)",
            "Where is the X-ray beam directed? (Answer: At the level of the ear rods, perpendicular to the film [TPD4 p399].)",
            "Where is the cassette placed? (Answer: As close as possible to the patient [TPD4 p399].)",
            "Why is a tracing made? (Answer: Multiple structures make it difficult to assess relationships on the radiograph alone [TPD4 p400].)",
            "What is the most important limitation of cephalometry? (Answer: Errors in identifying and recording the structures [TPD4 p403].)",
            "Name the two groups of analytical methods. (Answer: Landmark-based and boundary outline techniques [TPD4 p403].)",
            "Name two boundary outline techniques. (Answer: Medial axis analysis and elliptical Fourier functions [TPD4 p403].)",
            "Expand EDMA. (Answer: Euclidean distance matrix analysis [TPD4 p403].)"
        ]
    },
    {
        "id": "ortho_ch31_landmarks_planes",
        "title": "Cephalometric Landmarks and Reference Planes",
        "badge": "Long Essay Model",
        "category": "Habits and Space Management",
        "reading_time": "9 min read",
        "key_points": [
            "18 main reference points on the face and 12 reference planes, as stated in the chapter (TPD4 Reference, p400, p410).",
            "Reference points are lateral, frontal and soft tissue (TPD4 p400).",
            "Point A is subspinale; point B is supramentale (TPD4 p400).",
            "Frankfort horizontal plane runs from porion to orbitale (TPD4 p403).",
            "SN plane runs from sella to nasion; the palatal plane from ANS to PNS (TPD4 p403).",
            "The facial axis (Pt to Gn) crosses the basion-nasion plane at a right angle (TPD4 p403)."
        ],
        "clinical_pearl": "Learn each point with the plane it serves: Po and Or give Frankfort, S and N give the cranial base, ANS and PNS give the palate, N and Pog give the face (TPD4 p400, p403).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Describe the landmarks and reference planes used in lateral cephalometrics.
* **Short Notes (5 Marks each):** (a) What are lateral reference points? (*TPD4 questionnaire, p410*); (b) Reference planes; (c) Frontal and soft tissue reference points.
* **Brief Answers (2 Marks each):** (1) Point A and point B; (2) Frankfort horizontal plane; (3) Gonion; (4) Facial axis; (5) E-plane."""
            },
            {
                "title": "2. Lateral Reference Points: Cranial Base and Upper Face",
                "content": """*(TPD4 Reference, Table 31.1, p400; the use column is taken from p403-407)*

| Symbol | Point | Details in the book | Why it matters |
| :--- | :--- | :--- | :--- |
| **S** | Sella turcica | Midpoint of hypophyseal fossa | SN plane; SNA and SNB; Y-axis |
| **N** | Nasion | Intersection of internasal suture with nasofrontal suture | SN, BN and facial planes |
| **Ba** | Basion | Lowest point on anterior aspect of foramen magnum | Basion-nasion plane, the cranial base |
| **Bo** | Bolton point | Highest point of retrocondylar fossa | Bolton plane (used to define R) |
| **R** | Broadbent registration point | Midpoint of perpendicular from center of sella turcica to Bolton plane | Registration |
| **SO** | Spheno-occipital synchondrosis | Uppermost point of suture | Cranial base suture |
| **Po** | Porion | Most superior point on external auditory meatus | Back end of the FH plane |
| **Or** | Orbitale | Lowermost point on lower border of orbit | Front end of the FH plane |
| **Pt** | Pt point | Intersection of inferior border of foramen rotundum with posterior wall of Ptm | Facial axis; PTV plane |
| **Ptm** | Pterygomaxillary fissure | Projected tear drop shaped fissure created by anterior border of pterygoid plate and posterior border of maxilla | Locates the Pt point |
| **CF** | Center of face | Intersection of FH plane and a line perpendicular to Pt point | PTV plane meets FH here |"""
            },
            {
                "title": "3. Lateral Reference Points: Maxilla and Mandible",
                "content": """*(TPD4 Reference, Table 31.1, p400; the use column is taken from p403-410)*

| Symbol | Point | Details in the book | Why it matters |
| :--- | :--- | :--- | :--- |
| **ANS** | Anterior nasal spine | Tip of anterior nasal spine | Front of the palatal plane |
| **PNS** | Posterior nasal spine | Tip of posterior spine of palatine bone in hard palate. Denotes posterior limit of maxilla | Back of the palatal plane |
| **A** | Subspinale | Deepest point on maxilla | SNA; maxillary apical base |
| **B** | Supramentale | Most posterior point between infradentale and pogonion, anterior point of mandible | SNB; mandibular apical base |
| **Pog** | Pogonion | Anterior most point on contour of chin | Facial plane; A-Pog line |
| **Gn** | Gnathion | Inferior most point on contour of chin | Y-axis; facial axis; Go-Gn |
| **Me** | Menton | Inferior most point on mandibular symphysis | Lower border of the chin |
| **Go** | Gonion | Point on jaw angle that is inferiorly, posteriorly and outwardly directed | Go-Gn mandibular plane |
| **Ar** | Articulare | Point of intersection of dorsal contour of mandibular process and temporal bone | Condylar region |
| **Cd** | Condylion | Most superior point on articular head of condyle | Top of the condyle |

**Print point:** the book describes both gnathion and menton as an inferior most point *(p400)*. Fig. 31.2 *(p401)* shows gnathion **between** pogonion and menton, so draw it there."""
            },
            {
                "title": "4. Frontal and Soft Tissue Reference Points",
                "content": """**Frontal reference points** *(TPD4 Reference, Table 31.2, p400)*

| Symbol | Point | Details |
| :--- | :--- | :--- |
| **LZF/RZF** | Zygomaticofrontal | Bilateral points on medial aspect of zygomaticofrontal sutures at the intersection of orbit |
| **ANS** | Anterior nasal spine | Tip of anterior nasal spine |
| **LJ/RJ** | Jugal process | Bilateral points on jugal processes at the junction of maxillary tuberosity and zygomatic buttress |
| **LAG/RAG** | Antegonial points | Points at inferior margin of antegonial protuberances |
| **M** | Menton | Inferior point of mental protuberance |
| **I** | I point | Point at the junction of crown and gingiva in maxillary and mandibular region |

**Soft tissue reference points** *(Table 31.3, p400)*: glabella, soft tissue nasion, nasal tip, subnasale, upper lip point, stomion, lower lip point, supradentale, infradentale, soft tissue pogonion."""
            },
            {
                "title": "5. Reference Planes",
                "content": """*(TPD4 Reference, p403)*

| Plane | Definition in the book | Use |
| :--- | :--- | :--- |
| **A-Pog line** | Line from point A to Pogonion | Upper incisor position (Downs) |
| **Basion-Nasion (BN) plane** | From Nasion (N) to Basion (Ba) | Represents the cranial base |
| **E-plane** (esthetic plane) | Line between anterior point on nose and anterior point on chin | Lip profile |
| **Frankfort horizontal (FH) plane** | From Porion (Po) to Orbitale (O) | Head position; Downs and Tweed |
| **Facial plane (FP)** | Line through Nasion (N) perpendicular to FH plane | Facial angle |
| **Facial axis (FX)** | From Pt point (Pt) to Gnathion (Gn), which crosses BN plane at right angle | Growth direction of the chin |
| **Mandibular plane (MP)** | Tangent to inferior border of mandible | Steepness of the mandible |
| **Occlusal plane (OP)** | Separates the maxillary and mandibular teeth | Cant of occlusion |
| **Palatal plane (PP)** | Extends from ANS to PNS | Tilt of the maxilla |
| **Pterygoid vertical (PTV) plane** | Line perpendicular to FH plane through Pt point | Vertical reference |
| **Sella-Nasion (SN) plane** | From Sella (S) to Nasion (N) | Cranial base; Steiner |

**Answer: the facial plane is N-Pog.** The list defines it as a line through nasion **perpendicular to FH** *(p403)*. Under Downs analysis the facial plane is **N-Pog** *(p403)*. If it were always perpendicular, the facial angle would always be 90 degrees, so use N-Pog for Downs.

**Count:** the chapter states 12 reference planes *(p410)*; its list names the 11 above, and the S-line of Steiner is described separately *(p408)*."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** is gnathion the lowest point? The lowest point of the symphysis is **menton** *(TPD4 p400)*; gnathion lies between it and pogonion *(Fig. 31.2, p401)*.
* **Catch question:** which two planes meet at right angles? The **facial axis** and the **BN plane** *(TPD4 p403)*.
* **Catch question:** E-plane or S-line? The E-plane uses the **tip of the nose**; the S-line uses the **middle of the S** below the nose *(TPD4 p403, p408)*.
* **Catch question:** which point shows the posterior limit of the maxilla? **PNS** *(TPD4 p400)*."""
            },
            {
                "title": "7. Must-Draw Diagram: Lateral Tracing",
                "content": """Draw a lateral tracing with **S, N, Po, Or, Ba, ANS, PNS, A, B, Pog, Gn, Me and Go**, then the **SN, FH, palatal, occlusal and mandibular** planes. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Point A versus Point B (TPD4 p400, p406)",
                "headers": ["Feature", "Point A", "Point B"],
                "rows": [
                    ["Name", "Subspinale", "Supramentale"],
                    ["Site", "Deepest point on the maxilla", "Most posterior point between infradentale and pogonion"],
                    ["Angle", "SNA, mean 82 degrees", "SNB, mean 80 degrees"]
                ]
            },
            {
                "title": "E-Plane versus S-Line (TPD4 p403, p408)",
                "headers": ["Feature", "E-plane", "S-line"],
                "rows": [
                    ["Upper end", "Anterior point on the nose", "Middle of the S formed by the lower border of the nose"],
                    ["Lower end", "Anterior point on the chin", "Soft tissue contour of the chin"]
                ]
            }
        ],
        "must_draw": "Lateral cephalometric tracing with the main landmarks and the SN, FH, palatal, occlusal and mandibular planes.",
        "viva_questions": [
            "How many main reference points and planes does the book count? (Answer: 18 points and 12 planes [TPD4 p410].)",
            "Define point A. (Answer: Subspinale, the deepest point on the maxilla [TPD4 p400].)",
            "Define point B. (Answer: Supramentale, the most posterior point between infradentale and pogonion [TPD4 p400].)",
            "What is porion? (Answer: The most superior point on the external auditory meatus [TPD4 p400].)",
            "What is orbitale? (Answer: The lowermost point on the lower border of the orbit [TPD4 p400].)",
            "Which points form the Frankfort horizontal plane? (Answer: Porion and orbitale [TPD4 p403].)",
            "What is sella? (Answer: The midpoint of the hypophyseal fossa [TPD4 p400].)",
            "What is nasion? (Answer: The intersection of the internasal suture with the nasofrontal suture [TPD4 p400].)",
            "What is pogonion? (Answer: The anterior most point on the contour of the chin [TPD4 p400].)",
            "What is basion? (Answer: The lowest point on the anterior aspect of the foramen magnum [TPD4 p400].)",
            "What does PNS denote? (Answer: The posterior limit of the maxilla [TPD4 p400].)",
            "What is the shape of the pterygomaxillary fissure? (Answer: Tear drop [TPD4 p400].)",
            "Define the facial axis. (Answer: Pt point to gnathion, crossing the BN plane at a right angle [TPD4 p403].)",
            "Which plane extends from ANS to PNS? (Answer: The palatal plane [TPD4 p403].)",
            "Name three frontal reference points. (Answer: Zygomaticofrontal, jugal process and antegonial points [TPD4 p400].)"
        ]
    },
    {
        "id": "ortho_ch31_downs_analysis",
        "title": "Downs Analysis",
        "badge": "Long Essay Model",
        "category": "Habits and Space Management",
        "reading_time": "8 min read",
        "key_points": [
            "One of the most frequently used analyses; based on 20 Caucasian individuals aged 12 to 17 years of both sexes (TPD4 Reference, p403).",
            "Ten parameters: 5 skeletal and 5 dental (TPD4 p403).",
            "Skeletal: facial angle, angle of convexity, A-B plane angle, mandibular plane angle, Y-axis (TPD4 p403).",
            "Dental: cant of occlusal plane, interincisal, incisor-occlusal, incisor-mandibular, upper incisor to A-Pog (TPD4 p405).",
            "Facial angle 87.8 degrees; interincisal angle 135.4 degrees (TPD4 p403, p405).",
            "Only one of the ten is linear: upper incisor to A-Pog, 2.7 mm (TPD4 p406)."
        ],
        "clinical_pearl": "Read the skeletal five first. A large Y-axis with a steep mandibular plane means a vertical grower, whatever the teeth show (TPD4 p404-405).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** What is Down's analysis? (*TPD4 questionnaire, p410*). Describe its skeletal and dental parameters with their normal values.
* **Short Notes (5 Marks each):** (a) Skeletal parameters of Downs analysis; (b) Dental parameters of Downs analysis; (c) Y-axis.
* **Brief Answers (2 Marks each):** (1) Facial angle; (2) Angle of convexity; (3) A-B plane angle; (4) Interincisal angle; (5) Cant of the occlusal plane."""
            },
            {
                "title": "2. Basis of the Analysis",
                "content": """*(TPD4 Reference, p403)*

* One of the most frequently used cephalometric analyses.
* Sample: **20 Caucasian individuals, 12 to 17 years**, both sexes.
* **10 parameters:** 5 skeletal and 5 dental."""
            },
            {
                "title": "3. Skeletal Parameters",
                "content": """*(TPD4 Reference, p403-405)*

| Parameter | How it is formed | Mean | Range | Reading |
| :--- | :--- | :--- | :--- | :--- |
| **Facial angle** | Inferior posterior angle between FH plane and facial plane (N-Pog) | 87.8 | 82 to 95 | Anteroposterior position of the mandible to the upper face. **Increased** in Class III with prominent chin; **decreased** in Class II |
| **Angle of convexity** | Intersection of lines N-A and A-Pog | 0 | -8.5 to 10 | Convexity or concavity of the skeletal profile. **Positive:** convex, prominent maxilla. **Negative:** concave |
| **A-B plane angle** | Line A-B with the line N-Pog | -4.6 | -9 to 0 | Maxillomandibular relation to the facial plane. Usually **negative**, as B is behind A; **positive** in Class III |
| **Mandibular plane angle** | Anterior angle between FH plane and a tangent to the lower border of the mandible and symphysis | 21.9 | 17 to 28 | **Increased:** vertical grower, hyperdivergent face |
| **Y-axis** (growth axis) | S-Gn line with FH plane | 59 | 53 to 66 | **Larger:** Class II pattern, vertical growth. **Smaller:** Class III pattern, horizontal growth |

All values in degrees."""
            },
            {
                "title": "4. Dental Parameters",
                "content": """*(TPD4 Reference, p405-406)*

| Parameter | How it is formed | Mean | Range | Reading |
| :--- | :--- | :--- | :--- | :--- |
| **Cant of occlusal plane** | Occlusal plane with FH plane | 9.3 | 1.5 to 14 | Slope of the occlusal plane relative to FH |
| **Interincisal angle** | Posterior angle between the long axes of the maxillary and mandibular central incisors | 135.4 | 130 to 150.5 | **Decreased** in Class II division 1 and bimaxillary cases; **increased** in Class II division 2 |
| **Incisor-occlusal plane angle** | Inside inferior angle between the long axis of the lower central incisor and the occlusal plane, read as + or - from a right angle | 14.5 | 3.5 to 20 | **Increased:** lower incisor proclination |
| **Incisor-mandibular plane angle** | Long axis of the lower incisor with the mandibular plane | 1.4 | -8.5 to 7 | **Increased:** lower incisor proclination |
| **Upper incisor to A-Pog** | Linear: incisal edge of maxillary central incisor to line A-Pog | 2.7 mm | -1 to 5 mm | **More:** upper incisor proclination |

**Occlusal plane as Downs described it:** "A line passing through the cusp tips of the maxillary and mandibular first permanent molars and midway between the incisal edges of the maxillary and mandibular central incisors (bisecting the overbite)." *(p405)*

**Interincisal angle, as introduced by WB Downs:** "A measurement of the degree of procumbency of the incisor teeth" *(p405)*."""
            },
            {
                "title": "5. Reference Table and Print Points",
                "content": """*(Table, TPD4 Reference, p406)*

| Parameter | Minimum | Maximum | Mean |
| :--- | :--- | :--- | :--- |
| Facial angle | 82 | 95 | **87.0** |
| Angle of convexity | -8.5 | +10 | 0 |
| A-B plane angle | -9 | 0 | -4.6 |
| Mandibular plane angle | 17 | 28 | 21.9 |
| Y-axis | 53 | 66 | **59.4** |
| Cant of occlusal plane | +1.5 | +14 | +9.3 |
| 1 to 1 (interincisal) | 130 | 150.5 | 135.4 |
| 1 to occlusal plane | +3.5 | +20 | +14.5 |
| 1 to mandibular plane | -8.5 | +7 | +1.4 |
| 1 to A-P plane | -1 mm | +5 mm | +2.7 mm |

**Answers to give: facial angle 87.8, Y-axis 59.4, upper incisor to A-Pog minus 1 to 5 mm**

* **Facial angle:** 87.8 in the text *(p403)*, 87.0 in the table *(p406)*. `OAS Reference`, used in the Orthodontics portal, gives 87.8 (p169); write 87.8.
* **Y-axis:** 59 in the text *(p405)*, 59.4 in the table *(p406)*.
* **Upper incisor to A-Pog:** the lower limit is **minus 1 mm** in both the text and the table *(p406)*. The 3rd edition text printed the minus sign like a dash *(TPD Reference, p378)*, so it can be misread there as 1 to 5 mm."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** which skeletal angle is normally zero? **Angle of convexity** *(TPD4 p404)*.
* **Catch question:** which is normally negative? **A-B plane angle** *(TPD4 p404)*.
* **Catch question:** which value is in millimetres? **Upper incisor to A-Pog** *(TPD4 p406)*.
* **Catch question:** does the interincisal angle rise or fall with proclination? It **falls**, as in Class II division 1 *(TPD4 p405)*.
* **Catch question:** another name for the Y-axis? **Growth axis** *(TPD4 p405)*."""
            },
            {
                "title": "7. Must-Draw Diagram: Downs Angles",
                "content": """Draw a lateral tracing with the **FH plane, N-Pog, N-A, A-Pog, mandibular plane and S-Gn**, mark the five skeletal angles and write their means. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Downs Readings in Class II and Class III (TPD4 p403-405)",
                "headers": ["Parameter", "Class II", "Class III"],
                "rows": [
                    ["Facial angle", "Decreased", "Increased, prominent chin"],
                    ["A-B plane angle", "Negative", "Positive"],
                    ["Y-axis", "Larger", "Smaller"]
                ]
            },
            {
                "title": "Vertical versus Horizontal Grower (TPD4 p404-405, p407)",
                "headers": ["Feature", "Vertical", "Horizontal"],
                "rows": [
                    ["Mandibular plane angle", "Increased", "Lower"],
                    ["Y-axis", "Larger", "Smaller"]
                ]
            }
        ],
        "must_draw": "Lateral tracing showing the five skeletal angles of Downs analysis with their mean values.",
        "viva_questions": [
            "What sample did Downs study? (Answer: 20 Caucasian individuals, 12 to 17 years, both sexes [TPD4 p403].)",
            "How many parameters are there? (Answer: Ten: 5 skeletal and 5 dental [TPD4 p403].)",
            "Name the skeletal parameters. (Answer: Facial angle, angle of convexity, A-B plane angle, mandibular plane angle and Y-axis [TPD4 p403].)",
            "Name the dental parameters. (Answer: Cant of occlusal plane, interincisal angle, incisor-occlusal plane angle, incisor-mandibular plane angle, upper incisor to A-Pog [TPD4 p405].)",
            "What is the mean facial angle? (Answer: 87.8 degrees, range 82 to 95 [TPD4 p403].)",
            "When does the facial angle increase? (Answer: In Class III malocclusion with a prominent chin [TPD4 p403].)",
            "Which lines form the angle of convexity? (Answer: N-A and A-Pog [TPD4 p403].)",
            "What does a negative angle of convexity mean? (Answer: A concave profile [TPD4 p404].)",
            "Why is the A-B plane angle usually negative? (Answer: Point B lies behind point A [TPD4 p404].)",
            "What does a high mandibular plane angle suggest? (Answer: A vertical grower with a hyperdivergent face [TPD4 p404].)",
            "Which line and plane form the Y-axis angle? (Answer: S-Gn and the FH plane [TPD4 p405].)",
            "What is the mean interincisal angle in Downs analysis? (Answer: 135.4 degrees, range 130 to 150.5 [TPD4 p405].)",
            "In which malocclusion does the interincisal angle increase? (Answer: Class II division 2 [TPD4 p405].)",
            "What is the mean cant of the occlusal plane? (Answer: 9.3 degrees [TPD4 p405].)",
            "Which parameter is linear? (Answer: Upper incisor to A-Pog line, mean 2.7 mm [TPD4 p406].)"
        ]
    },
    {
        "id": "ortho_ch31_steiner_tweed_wits",
        "title": "Steiner Analysis, Tweed Triangle and Wits Appraisal",
        "badge": "Long Essay Model",
        "category": "Habits and Space Management",
        "reading_time": "9 min read",
        "key_points": [
            "Steiner has skeletal, dental and soft tissue parts (TPD4 Reference, p406).",
            "SNA 82, SNB 80, ANB 2 degrees (TPD4 p406).",
            "Upper incisor to N-A: 22 degrees and 4 mm; lower incisor to N-B: 25 degrees and 4 mm (TPD4 p408).",
            "S-line: chin to the middle of the S below the nose; the lips should fall on it (TPD4 p408).",
            "Tweed triangle (1946): FMA 25, IMPA 90, FMIA 65 degrees (TPD4 p409).",
            "Wits appraisal is used where ANB is not reliable; in Class II, BO is behind AO (TPD4 p410)."
        ],
        "clinical_pearl": "If ANB and the clinical picture disagree, do the Wits appraisal: it compares the jaws on the occlusal plane (TPD4 p410; the occlusal plane construction is shown in Fig. 31.11).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Explain Steiner's analysis (*TPD4 questionnaire, p410*).
* **Short Notes (5 Marks each):** (a) SNA and SNB angle (*TPD4 questionnaire, p410*); (b) Write a note on soft tissue assessment (*TPD4 questionnaire, p410*); (c) Tweed triangle; (d) Wits appraisal.
* **Brief Answers (2 Marks each):** (1) ANB angle; (2) S-line; (3) FMA, IMPA and FMIA; (4) When is ANB unreliable?"""
            },
            {
                "title": "2. Steiner: Parts of the Analysis",
                "content": """*(TPD4 Reference, p406)*

| Skeletal analysis | Dental parameters | Soft tissue analysis |
| :--- | :--- | :--- |
| SNA angle | Upper incisor to N-A (angle) | S-line |
| SNB angle | Upper incisor to N-A (linear) | |
| ANB angle | Lower incisor to N-B (angle) | |
| Mandibular plane angle | Lower incisor to N-B (linear) | |
| Occlusal plane angle | Interincisal angle | |"""
            },
            {
                "title": "3. Steiner: Skeletal Parameters",
                "content": """*(TPD4 Reference, p406-407)*

| Parameter | How it is formed | Mean | Reading |
| :--- | :--- | :--- | :--- |
| **SNA** | Inferior posterior angle between SN and NA | 82 | Anteroposterior position of the **maxilla** to the cranial base. Larger: prognathic maxilla (Class II) |
| **SNB** | Inferior posterior angle between SN and NB | 80 | Anteroposterior position of the **mandible** to the cranial base. Larger: prognathic mandible (Class III) |
| **ANB** | Difference between SNA and SNB; N-A with N-B | 2 | Relation of the maxillary and mandibular **apical bases**. Increased: Class II skeletal tendency |
| **Mandibular plane angle** | Anterior angle between SN and Go-Gn | 32 | Steepness of the mandibular plane to the cranial base. Lower: horizontal growth pattern |
| **Occlusal plane angle** | Occlusal plane with SN plane | 14.5 | Relation of the occlusal plane to the cranial base and face; growth pattern |

All values in degrees. **Steiner's occlusal plane:** a line through the occlusal surfaces of the maxillary and mandibular first permanent molars and first premolars *(p407)*.

**Print point:** the text says SNB is formed by "lines NA and NB" *(p406)*. Fig. 31.7B *(p407)* shows it between **SN and NB**; NA with NB is the ANB angle."""
            },
            {
                "title": "4. Steiner: Dental Parameters",
                "content": """*(TPD4 Reference, p408)*

| Parameter | How it is formed | Mean | Reading |
| :--- | :--- | :--- | :--- |
| **Upper incisor to N-A (angle)** | Long axis of upper central incisor with line N-A | 22 degrees | Relative **inclination**; increased in proclination |
| **Upper incisor to N-A (linear)** | Labial surface of upper central incisor to line N-A | 4 mm | **Position**; increased in proclination |
| **Lower incisor to N-B (angle)** | Long axis of lower central incisor with line N-B | 25 degrees | Relative inclination; increased in proclination |
| **Lower incisor to N-B (linear)** | Labial surface of lower central incisor to line N-B | 4 mm | Position; increased in proclination |
| **Interincisal angle** | Upper incisor to lower incisor | 130 degrees | Relative position of the upper and lower incisors |"""
            },
            {
                "title": "5. Steiner: Soft Tissue Analysis and Reference Table",
                "content": """**S-line (esthetic plane of Steiner)** *(TPD4 Reference, p408)*

* "Formed by a line extending from soft tissue contour of chin to the middle of 'S' formed by lower border of nose."
* The lips **should fall on this line**; any deviation shows prominence or flatness of the lips.
* Lips **beyond** the line: **protrusive lips, convex profile**.

**Reference measurements** *(table, p408)*

| Parameter | Reference measurement |
| :--- | :--- |
| SNA | 82 degrees |
| SNB | 80 degrees |
| ANB | 2 degrees |
| 1 to N-A | 4 mm; 22 degrees |
| 1 to N-B | 4 mm; 25 degrees |
| Po to N-B (mm) | Not established |
| Po and 1 to N-B (difference) | No value given |
| 1 to 1 (interincisal) | **131** degrees |
| Occlusal plane to S-N | **14** degrees |
| GoGn to S-N | 32 degrees |

**Answers to give: interincisal 131, occlusal plane 14.** The book: interincisal **130** in the text, **131** in the table *(both p408)*; occlusal plane **14.5** in the text *(p407)*, **14** in the table *(p408)*. In this table Po stands for the chin point, pogonion *(extra: the book does not expand it here)*."""
            },
            {
                "title": "6. Tweed Analysis",
                "content": """"A set of three angular measurements (which constitute what has come to be known as the **Tweed triangle**), introduced by CH Tweed in **1946**." *(TPD4 Reference, p409)*

| Angle | Formed by | Mean |
| :--- | :--- | :--- |
| **FMA** | Frankfort plane and mandibular plane | 25 degrees |
| **IMPA** | Lower incisor and mandibular plane | 90 degrees |
| **FMIA** | Frankfort plane and mandibular incisor | 65 degrees |

**Check:** 25 + 90 + 65 = **180**, the three angles of a triangle *(arithmetic, extra)*."""
            },
            {
                "title": "7. Wits Appraisal",
                "content": """*(TPD4 Reference, p410; printed as "Wit's appraisal")*

* Measures the **extent to which the maxilla and mandible are related to each other** in the anteroposterior or sagittal plane.
* Used where **ANB is not reliable**.
* Construction *(extra, from `OAS Reference` p176-178 as used in the Orthodontics portal)*: perpendiculars are dropped from points A and B to the functional occlusal plane; they meet it at **AO** and **BO**.

| Relation | Finding |
| :--- | :--- |
| **Class II** | BO **behind** AO |
| **Class III** | BO **ahead of** AO |"""
            },
            {
                "title": "8. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** SNA is large and SNB normal. Which jaw is at fault? The **maxilla** is prognathic *(TPD4 p406)*.
* **Catch question:** Steiner's mandibular plane, or Downs's? Steiner uses **Go-Gn to SN** (32); Downs uses a **tangent to FH** (21.9) *(TPD4 p404, p407)*.
* **Catch question:** angle or millimetres? The angle shows **inclination**, the linear value shows **position** *(TPD4 p407-408)*.
* **Catch question:** sum of the Tweed angles? **180 degrees**."""
            },
            {
                "title": "9. Must-Draw Diagrams: SNA-SNB-ANB, Tweed Triangle and Wits",
                "content": """Draw three sketches: **(1)** S, N, A and B with SNA 82, SNB 80 and ANB 2; **(2)** the **Tweed triangle** with FMA 25, FMIA 65 and IMPA 90; **(3)** **AO and BO** on the occlusal plane. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Downs versus Steiner (TPD4 p403-408)",
                "headers": ["Feature", "Downs", "Steiner"],
                "rows": [
                    ["Main reference plane", "Frankfort horizontal", "Sella-nasion"],
                    ["Mandibular plane", "Tangent to lower border; 21.9 degrees", "Go-Gn; 32 degrees"],
                    ["Occlusal plane", "9.3 degrees to FH", "14.5 degrees to SN (14 in the table)"],
                    ["Interincisal angle", "135.4 degrees", "130 degrees (131 in the table)"],
                    ["Soft tissue", "None", "S-line"]
                ]
            },
            {
                "title": "SNA versus SNB (TPD4 p406)",
                "headers": ["Feature", "SNA", "SNB"],
                "rows": [
                    ["Jaw assessed", "Maxilla", "Mandible"],
                    ["Mean", "82 degrees", "80 degrees"],
                    ["If larger", "Prognathic maxilla, Class II", "Prognathic mandible, Class III"]
                ]
            },
            {
                "title": "ANB versus Wits Appraisal (TPD4 p407, p410)",
                "headers": ["Feature", "ANB", "Wits"],
                "rows": [
                    ["Type", "Angle at nasion", "Distance between AO and BO"],
                    ["Class II", "Increased", "BO behind AO"],
                    ["When used", "Routine", "When ANB is not reliable"]
                ]
            }
        ],
        "must_draw": "Three sketches: SNA, SNB and ANB at nasion; the Tweed triangle; AO and BO on the occlusal plane.",
        "viva_questions": [
            "What are the three parts of Steiner's analysis? (Answer: Skeletal, dental and soft tissue [TPD4 p406].)",
            "What is the mean SNA and what does it show? (Answer: 82 degrees; the anteroposterior position of the maxilla to the cranial base [TPD4 p406].)",
            "What is the mean SNB? (Answer: 80 degrees [TPD4 p406].)",
            "What does an increased ANB indicate? (Answer: A Class II skeletal tendency [TPD4 p407].)",
            "What is the mean ANB? (Answer: 2 degrees [TPD4 p407].)",
            "How is Steiner's mandibular plane angle formed? (Answer: SN with Go-Gn; mean 32 degrees [TPD4 p407].)",
            "Give the values for the upper incisor to N-A. (Answer: 22 degrees and 4 mm [TPD4 p407-408].)",
            "Give the values for the lower incisor to N-B. (Answer: 25 degrees and 4 mm [TPD4 p408].)",
            "What is the S-line? (Answer: A line from the soft tissue contour of the chin to the middle of the S formed by the lower border of the nose [TPD4 p408].)",
            "What do lips beyond the S-line indicate? (Answer: Protrusive lips, convex profile [TPD4 p408].)",
            "Who introduced the Tweed triangle and when? (Answer: CH Tweed, 1946 [TPD4 p409].)",
            "Give the three Tweed angles. (Answer: FMA 25, IMPA 90 and FMIA 65 degrees [TPD4 p409].)",
            "When is the Wits appraisal used? (Answer: When ANB is not reliable [TPD4 p410].)",
            "What is the Wits finding in Class III? (Answer: BO lies ahead of AO [TPD4 p410].)"
        ]
    }
]
