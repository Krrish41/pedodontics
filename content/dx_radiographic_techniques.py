# -*- coding: utf-8 -*-
"""
Pedodontics Pro - Section 2: Diagnosis in Pediatric Dentistry
Chapter 8: Radiographic Techniques
Sources: TPD4 Reference Ch 8 (PDF p100-116) merged with TOP Reference 1.3 (PDF p26-35).
Tables, flowcharts and angulations read from page images. CT, MRI, ultrasound and digital
radiography of TOP 1.3 are in dx_digital_radiographic_diagnosis (Chapter 9).
The 3rd edition (TPD Reference p60-77) has nothing beyond the 4th for this chapter.

Essay topics:
1. X-Rays, X-Ray Machine, Films and the Ideal Radiograph
2. Intraoral Periapical Radiography: Paralleling and Bisecting Angle Techniques
3. Bitewing, Occlusal, Bent Film and Localization Techniques
4. Radiographic Protocol, Survey and Interpretation
5. Panoramic, Extraoral and Specialized Radiography
6. Radiation Protection and Infection Control
7. Behavioral Considerations in Pedodontic Radiography
"""

CHAPTERS = [
    {
        "id": "dx_ch08_xray_basics",
        "title": "X-Rays, X-Ray Machine, Films and the Ideal Radiograph",
        "badge": "Long Essay Model",
        "category": "Diagnosis and Radiology",
        "reading_time": "11 min read",
        "key_points": [
            "X-rays: Wilhelm Conrad Roentgen, November 8, 1895 (TOP Reference, p26; November 1895 in TPD4 Reference, p100).",
            "First dental radiograph: Dr Otto Walkhoff, January 1896, exposure 25 minutes (TPD4 p101).",
            "First Nobel Prize in physics, 1901, to Roentgen (TPD4 p102).",
            "Hot cathode tube: William D Coolidge, 1913 (TPD4 p102).",
            "Cathode gives electrons; tungsten target of the anode turns them into X-rays; copper stem removes heat (TPD4 p103).",
            "Ideal radiograph: density, latitude, contrast, speed, sharpness, resolution, image quality (TPD4 p102).",
            "Film: base, adhesive layer, emulsion of silver bromide with some silver iodide (TOP p27).",
            "Size 0 for small children; occlusal film 57 x 76 mm (TOP p27)."
        ],
        "clinical_pearl": "Radiography for a child depends on three factors: age, size of the oral cavity and level of cooperation (TPD4 p100).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe the X-ray unit with a diagram, and the ideal requisites of a radiograph (*TPD4 questionnaire, p116*).
* **Short Notes (5 Marks each):** (a) History and discovery of X-rays (*TPD4 questionnaire, p116*); (b) Uses of X-rays (*TPD4 questionnaire, p116*); (c) Properties of X-rays; (d) Composition and sizes of films.
* **Brief Answers (2 Marks each):** (1) Define radiology; (2) First dental radiograph; (3) Density and contrast; (4) Function of the copper stem; (5) Latent image."""
            },
            {
                "title": "2. Definitions",
                "content": """*(TPD4 p101; quoted word for word)*

> **Radiation:** "A form of energy carried by waves or a stream of particles".

> **X-radiation:** "A high energy radiation produced by the collision of a beam of electrons with a metal target in an X-ray tube".

> **X-ray:** "A beam of energy that has the power to penetrate substances and record image shadows on photographic film".

> **Radiology:** "The science or study of radiation as used in medicine, a branch of medical science that deals with the use of X-rays, radioactive substances, and other form of radiant energy in the diagnosis and treatment of disease".

> **Dental radiograph:** "A photographic image produced on film by the passage of X-ray through teeth and related structure".

> **Dental radiography:** "The making of radiographs of the teeth and the adjacent structures by the exposure of film to X-ray".

> **Dental radiographer:** "A person, who positions, exposes, and processes dental X-ray film".

> **Density:** "The overall degree of darkening of exposed film".

> **Latitude:** "Measure of range of exposure that will produce distinguishable densities on film".

> **Film speed:** "Amount of radiation needed to produce a standard density".

> **Contrast:** "The difference in densities between various areas on radiograph".

> **Resolution:** "Ability to distinguish between small objects that are close together".

> **Radiographic mottle:** "Appearance of uneven densities of an exposed film".

> **Sharpness:** "Ability of a radiograph to define an edge"."""
            },
            {
                "title": "3. History",
                "content": """**Discovery** *(TPD4 p100-101)*: Roentgen, professor of physics at **Wurzburg**, worked with a **Crookes tube** covered with black cardboard in a dark room. A fluorescent plate across the room glowed. He named the unknown ray **X** and imaged his wife Bertha's hand and his shotgun.

*(TPD4 p102; read from page image)*

| Year | Event | Name |
| :--- | :--- | :--- |
| 1895 | Discovery of X-rays | WC Roentgen |
| 1896 | First dental radiograph (lower premolar; glass plate in black paper and rubber, **25 minutes**) | Otto Walkhoff, Germany |
| 1896 | First dental radiograph in the USA, skull | WJ Morton |
| 1896 | First dental radiograph in the USA, live patient | CE Kells |
| 1901 | First paper on the dangers of X-radiation | WH Rollins |
| 1904 | Bisecting technique | WA Price |
| 1913 | First prewrapped dental films | Eastman Kodak |
| 1913 | First (hot cathode) X-ray tube | WD Coolidge |
| 1920 | First machine made film packets | Eastman Kodak |
| 1923 | First dental X-ray machine | Victor X-ray Corporation, later General Electric |
| 1925 | First dental text; bitewing technique | HR Raper |
| 1947 | Long cone paralleling technique (printed "11th technique") | FG Fitzgerald |
| 1957 | First variable kilovoltage machine | General Electric |

**Roentgen** received the first Nobel Prize in physics in **1901**; the unit of exposure carries his name.

**Early victims:** Rollins reported burns on his hands. Kells "set the tube" by viewing his own hand on a fluoroscope and lost three fingers, then his arm."""
            },
            {
                "title": "4. Properties and Uses of X-Rays",
                "content": """**Properties** *(TPD4 p103)*

1. Invisible.
2. Travel at the speed of light, **3 x 10^8 m/s**.
3. Travel in a straight line.
4. Cannot be deflected.
5. Affect photographic plates.
6. Produce fluorescence with some substances (printed "bario-palladium crystals"; usually barium platinocyanide, *extra*).
7. Penetrate opaque objects.

**Uses** *(TPD4 p103)*

| General | Dental | Pedodontic |
| :--- | :--- | :--- |
| Diagnosis and therapy | Detect lesions not seen clinically | Caries, pulp pathology, trauma |
| Casting and welding in industry | Confirm or classify suspected disease | Eruption problems, developmental anomalies |
| Preservation of food | Localize lesions or foreign objects | Orthodontic evaluation, altered occlusion, spacing or migration |
| Spectroscopy: elements, atomic number | Information during procedures, for example root canal therapy | Pain, swelling, fistula |
| Photochemistry: ionization for oxidation and reduction | Growth and development | Unexplained mobility, bleeding or sensitivity |
| Radiobiology | Changes from caries, disease, trauma | Deep periodontal pocket, sinus condition |
| Crystallography: analysis of molecules | Document the patient's condition at a point of time | No response to conventional treatment |
| Sterilization of instruments | | Unusual morphology, calcification or color; growth abnormality |
| Autoradiography | | Systemic disease, family history of anomalies, postoperative evaluation |"""
            },
            {
                "title": "5. X-Ray Machine",
                "content": """*(TPD4 p102-103)*

| Part | What it is | Function |
| :--- | :--- | :--- |
| **Control panel** | On/off switch, indicator lights, exposure button, time, kVp and mA controls | Regulates the beam |
| **Extension arm** | Wall mounted | Suspends the tube head, houses the wires |
| **Cathode (negative)** | **Tungsten filament** and **molybdenum cup** | Filament gives electrons when heated; cup focuses them on the target |
| **Anode (positive)** | Wafer thin **tungsten** plate in a solid **copper** rod | Converts electrons into X-ray photons |
| **Tungsten target** | Plate in the anode | **Focal spot** |
| **Copper stem** | Rod | Dissipates heat |

> **Amperage:** "It is the measurement of the number of electrons moving through a conductor."

> **Voltage:** "It is the measurement of electrical force that causes electrons to move from negative pole to a positive one.\""""
            },
            {
                "title": "6. Characteristics of an Ideal Radiograph",
                "content": """*(TPD4 p102)*

| Characteristic | Meaning |
| :--- | :--- |
| **Radiographic density** | Overall degree of darkening; not very dark or very light |
| **Latitude** | Range of exposure recorded as distinguishable density |
| **Contrast** | Difference in density of regions; demarcates structures |
| **Speed** | Amount of radiation needed for a standard density |
| **Sharpness** | Precisely marks the edge |
| **Resolution** | Records separate structures that are close together |
| **Image quality** | Overall appearance |

It should also be free from **technical or processing errors** and give sufficient information on the area *(TOP p27)*."""
            },
            {
                "title": "7. Films: Composition and Sizes",
                "content": """**Composition** *(TOP p27)*

1. **Base:** polyester (polyethylene terephthalate); supports the emulsion and gives rigidity.
2. **Adhesive layer:** attaches the emulsion to the base.
3. **Emulsion:** the image receptor, sensitive to light and X-rays; mainly **silver bromide** with some **silver iodide**.

Exposure forms an invisible **latent image**; chemical processing makes it visible.

**Sizes** *(TOP p27; read from page image)*

| Film | Use |
| :--- | :--- |
| **Size 0** | Bitewing and periapical in small children |
| **Size 1** | Anterior teeth in adults; not routine |
| **Size 2** | Standard: anterior occlusal, periapical, bitewing in mixed and permanent dentition |
| **Occlusal, 57 x 76 mm** | Whole maxillary or mandibular arch |
| **Extraoral 5 x 7 inch** | TMJ and lateral oblique (printed "1.5 x 7" on p27, 5 x 7 on p32) |
| **Extraoral 8 x 10 inch** | Lateral cephalogram, paranasal sinus view |
| **Extraoral 6 x 12 inch** | Orthopantomography |

Most extraoral films are used with **intensifying screens**."""
            },
            {
                "title": "8. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** who took the first dental radiograph? Walkhoff *(TPD4 p101)*. In a live patient in the USA? Kells *(TPD4 p102)*.
* **Catch question:** which part is the focal spot? The tungsten target *(TPD4 p103)*.
* **Catch question:** density or contrast? Density is overall darkening; contrast the difference between areas *(TPD4 p101)*."""
            },
            {
                "title": "9. Must-Draw Diagram: X-Ray Tube",
                "content": """Draw the **X-ray tube**: glass envelope, cathode with filament and molybdenum cup, electron beam, tungsten target in the copper stem, useful beam downward through filter and collimator. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Cathode versus Anode (TPD4 p103)",
                "headers": ["Feature", "Cathode", "Anode"],
                "rows": [
                    ["Charge", "Negative", "Positive"],
                    ["Parts", "Tungsten filament, molybdenum cup", "Tungsten target, copper stem"],
                    ["Function", "Supplies and focuses electrons", "Converts electrons to X-rays, removes heat"]
                ]
            }
        ],
        "must_draw": "X-ray tube with envelope, filament, molybdenum cup, tungsten target, copper stem, electron beam and X-ray beam.",
        "viva_questions": [
            "Who discovered X-rays and when? (Answer: Wilhelm Conrad Roentgen, November 8, 1895 [TOP p26; TPD4 p100].)",
            "Why the name X? (Answer: X is the algebraic designation for the unknown [TPD4 p100].)",
            "Who took the first dental radiograph? (Answer: Otto Walkhoff, January 1896, 25 minutes exposure [TPD4 p101].)",
            "Define dental radiograph. (Answer: A photographic image produced on film by the passage of X-ray through teeth and related structure [TPD4 p101].)",
            "Who invented the hot cathode tube? (Answer: William D Coolidge, 1913 [TPD4 p102].)",
            "Give four properties of X-rays. (Answer: Invisible, speed of light, straight line, not deflected [TPD4 p103].)",
            "What is the cathode made of? (Answer: Tungsten filament and molybdenum cup [TPD4 p103].)",
            "Function of the molybdenum cup? (Answer: Focuses the electrons into a narrow beam towards the target [TPD4 p103].)",
            "Function of the copper stem? (Answer: Dissipates heat [TPD4 p103].)",
            "Characteristics of an ideal radiograph? (Answer: Density, latitude, contrast, speed, sharpness, resolution, image quality [TPD4 p102].)",
            "Components of an X-ray film? (Answer: Base, adhesive layer, emulsion [TOP p27].)",
            "What is in the emulsion? (Answer: Silver bromide crystals with some silver iodide [TOP p27].)",
            "What is a latent image? (Answer: Invisible image formed on exposure, made visible by chemical processing [TOP p27].)",
            "Which film for a small child? (Answer: Size 0 [TOP p27].)",
            "Size of an occlusal film? (Answer: 57 x 76 mm [TOP p27].)",
            "Three factors in radiography for children? (Answer: Age, size of the oral cavity, cooperation [TPD4 p100].)"
        ]
    },
    {
        "id": "dx_ch08_periapical_techniques",
        "title": "Intraoral Periapical Radiography: Paralleling and Bisecting Angle Techniques",
        "badge": "Long Essay Model",
        "category": "Diagnosis and Radiology",
        "reading_time": "9 min read",
        "key_points": [
            "Paralleling: film parallel to the long axis of the tooth, central ray perpendicular to it (TPD4 Reference, p103).",
            "Also called right angle, long cone, MacCormack's or Fitzgerald technique (TPD4 p103).",
            "Bisecting: Weston Price, 1904; Cieszynski's rule of isometry (TPD4 p104).",
            "Central ray at right angles to the line bisecting the angle between film and tooth (TPD4 p104).",
            "Primary teeth, bisecting: maxillary anterior +45, posterior +30; mandibular anterior -15, posterior -10 degrees (TPD4 p104).",
            "In children, film within 20 degrees of parallel still beats the bisecting technique (TPD4 p104).",
            "TOP: paralleling cannot be used with a shallow palate and floor of the mouth (TOP Reference, p27)."
        ],
        "clinical_pearl": "A shallow palate makes true parallelism impossible in a child; within 20 degrees of parallel is acceptable (TPD4 p104).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Discuss paralleling and bisecting angle radiographic techniques (*TPD4 questionnaire, p116*).
* **Short Notes (5 Marks each):** (a) Vertical angulations for primary and permanent teeth; (b) Advantages of the paralleling technique; (c) Indications of periapical radiographs in children; (d) Common technical errors.
* **Brief Answers (2 Marks each):** (1) Cieszynski's rule; (2) XCP; (3) Cone cut; (4) Angulation for a primary maxillary molar; (5) Elongation and foreshortening."""
            },
            {
                "title": "2. Indications of Periapical Radiographs",
                "content": """*(TOP p28)*

1. Status of the periapical region in primary and young permanent teeth.
2. Evaluation of pulp or endodontic treatment.
3. Developmental anomalies: supernumerary, unerupted, malformed teeth.
4. Pathology of primary teeth: periapical lesion, internal resorption.
5. Status of the periodontal ligament.
6. Pulp calcification, root resorption, root development.
7. **Space analysis** in the mixed dentition.
8. Traumatic injuries causing pathologic changes.

**Film:** size 0 in small children with primary dentition; size 1 in older children or for a larger area *(TOP p27)*."""
            },
            {
                "title": "3. Paralleling Technique",
                "content": """**Names:** right angle, **long cone**, MacCormack's, Fitzgerald technique. Pioneer: **Dr Gordon Fitzgerald**, "father of modern radiology" *(TPD4 p103-104)*.

> **Principle:** "central ray should be focused perpendicular to long axis of the film with the X-ray film being parallel to long axis of tooth" *(TPD4 p103)*.

**Purpose:** a true radiographic orientation of teeth and supporting structures *(TPD4 p103)*.

**Method** *(TPD4 p104)*

1. Place the film **away from the teeth**, toward the center of the mouth, where the palate is highest.
2. A **long source to object distance** reduces the apparent focal spot: less magnification, more definition.
3. Use a **film holder**: XCP (Extended Cone Positioner), precision X-ray instruments, stable bite block, versatile intraoral positioner.
4. **Maxilla:** upper border of the film at the height of the palatal vault in the midline.
5. **Mandible:** film displaces the tongue; its lower border is depressed into the floor of the mouth, away from the lingual mucosa.

**In children** high muscle activity in the mandible and a shallow palate prevent parallel placement. Film **within 20 degrees** of parallel is still far superior to bisecting *(TPD4 p104)*. TOP says it **cannot be employed** when palate and floor are shallow *(p27)*.

| Advantages *(TPD4 p104)* | Disadvantages *(TPD4 p104)* |
| :--- | :--- |
| Accurate image, minimum magnification | Uncomfortable, often causes **gagging**, mostly posterior |
| Interdental bone levels well shown | Holder is difficult for inexperienced operators |
| Periapical tissue with minimal foreshortening or elongation | Anatomy of the mouth may make it difficult |
| Angulations set by the positioning device | Lower third molar region very difficult |
| Beam centered: no cone cut | Special holders needed *(TOP p27)* |"""
            },
            {
                "title": "4. Bisecting Angle Technique",
                "content": """**Names:** **short cone**, isometric triangulation technique. Promoted by **Weston Price, 1904** *(TPD4 p104)*. The book also prints "Millers Right angle technique" here; that name belongs to localization in the mandible *(p108; extra)*.

> **Cieszynski's rule of isometry:** "two triangles are equal when they share one complete side and have two equal angles" *(TPD4 p104)*.

> **Principle:** "the film is placed close to the teeth and central ray is directed at right angles to the line bisecting the angle formed by the plane of the film and the long axis of the tooth" *(TPD4 p104)*.

* Holders are not needed, but **Renn-Snap** or **Snap-A-Ray** prevent exposure of the patient's hand, film slippage and cone cut.
* **Head** upright for maxillary teeth; the tooth in the center of the film *(TOP p28)*.
* **Lower anterior:** film on the floor of the mouth, lingual to the teeth. **Lower posterior:** in the lingual sulcus. Avoid injury from the sharp film edge *(TOP p28)*.

| Advantages *(TPD4 p106)* | Disadvantages *(TPD4 p106)* |
| :--- | :--- |
| Comfortable for patient and operator in all areas | Wrong vertical angle: shortening or lengthening |
| Film placement simple and quick | Interdental bone level poorly shown |
| No distortion if angulation is right | **Zygomatic shadow** over upper molar roots |
| | Angles assessed every time: skill needed |
| | Cone cut if the tube is badly placed |
| | Wrong horizontal angle: overlapping of crowns and roots |
| | Crowns distorted, so proximal caries is missed |

The box on p106 calls this technique "more accurate" and repeats the 20 degree rule. Both lines belong to the paralleling technique *(p104)*."""
            },
            {
                "title": "5. Angulation of the Tube Head",
                "content": """Horizontal angulation is **0 degrees** as printed *(TPD4 p104)*; in practice the beam passes through the contacts *(extra)*.

**Vertical angulation in degrees** *(TPD4 p104; TOP p28; both read from page images)*

| Teeth | TPD4 | TOP |
| :--- | :--- | :--- |
| **Maxillary incisor** | +40 | Anterior **+50** |
| **Maxillary canine** | +45 | Anterior +50 |
| **Maxillary premolar** | +30 | +30 |
| **Maxillary molar** | +20 | **+25** |
| **Primary maxillary anterior** | **+45** | - |
| **Primary maxillary posterior** | **+30** | - |
| **Mandibular incisor** | -15 | Anterior **-20** |
| **Mandibular canine** | -20 | Anterior -20 |
| **Mandibular premolar** | -10 | -10 |
| **Mandibular molar** | -5 | First and second -5, third 0 |
| **Primary mandibular anterior** | **-15** | - |
| **Primary mandibular posterior** | **-10** | - |

TOP Fig. 1.6 *(p29)* prints **50 degrees (-)** for mandibular posterior teeth. The text gives -5, so 50 is a misprint."""
            },
            {
                "title": "6. Technical Errors in Children",
                "content": """There is no scientific difference from the adult technique, but errors are more likely *(TOP p34)*.

| Error | Result |
| :--- | :--- |
| Improper film placement | Area of interest missed (extra) |
| **Cone cutting** | Part of the film unexposed (extra) |
| **Incorrect horizontal angulation** | Contacts overlap; interproximal caries cannot be diagnosed |
| **Improper vertical angulation** | Enamel cap projected over the interproximal surface hides the lesion |
| Defective devices | Overexposure |
| Uncooperative child | Repeated films, high exposure |"""
            },
            {
                "title": "7. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** which technique is of choice? Paralleling *(TPD4 p104)*.
* **Catch question:** too much vertical angulation? Foreshortening; too little, elongation *(direction extra)*.
* **Catch question:** sign of the angle: plus points down to the maxilla, minus points up to the mandible *(TOP p29, figure)*."""
            },
            {
                "title": "8. Must-Draw Diagram: Two Techniques",
                "content": """Draw a **tooth, film and central ray** for each technique: parallel film with the ray at right angles to both, and film touching the crown with the bisector dotted and the ray at right angles to it. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Paralleling versus Bisecting Angle Technique (TPD4 p103-106; TOP p27-28)",
                "headers": ["Feature", "Paralleling", "Bisecting angle"],
                "rows": [
                    ["Other name", "Long cone, right angle", "Short cone, isometric triangulation"],
                    ["Pioneer", "Fitzgerald", "Weston Price, 1904"],
                    ["Film", "Parallel to the tooth, away from it", "Close to the tooth"],
                    ["Central ray", "Perpendicular to tooth and film", "Perpendicular to the bisector"],
                    ["Holder", "Required (XCP)", "Optional (Snap-A-Ray)"],
                    ["Image", "Accurate, little magnification", "Shortened or lengthened if angle is wrong"],
                    ["Comfort", "Less, gagging", "More"]
                ]
            }
        ],
        "must_draw": "Paralleling and bisecting angle techniques side by side: tooth axis, film, bisector and central ray.",
        "viva_questions": [
            "Principle of the paralleling technique? (Answer: Film parallel to the long axis of the tooth, central ray perpendicular to it [TPD4 p103].)",
            "Other names of the paralleling technique? (Answer: Right angle, long cone, MacCormack's, Fitzgerald [TPD4 p103].)",
            "Why is the film placed away from the tooth? (Answer: To obtain parallelism and use the maximum height of the palate [TPD4 p104].)",
            "How is magnification controlled? (Answer: Long source to object distance [TPD4 p104].)",
            "Expand XCP. (Answer: Extended Cone Positioner, a film holder [TPD4 p104].)",
            "State Cieszynski's rule. (Answer: Two triangles are equal when they share one complete side and have two equal angles [TPD4 p104].)",
            "Who promoted the bisecting technique? (Answer: Weston Price, 1904 [TPD4 p104].)",
            "Where is the central ray aimed in the bisecting technique? (Answer: At right angles to the bisector of the angle between film and tooth [TPD4 p104].)",
            "Vertical angulation for primary maxillary anterior teeth? (Answer: +45 degrees [TPD4 p104].)",
            "For primary mandibular posterior teeth? (Answer: -10 degrees [TPD4 p104].)",
            "Maxillary molar angulation in both books? (Answer: +20 [TPD4 p104]; +25 [TOP p28].)",
            "Why is true parallelism hard in children? (Answer: Shallow palate and high mandibular muscle activity [TPD4 p104].)",
            "How far from parallel is acceptable? (Answer: Within 20 degrees [TPD4 p104].)",
            "Which shadow covers upper molar roots? (Answer: Zygomatic bone, in the bisecting technique [TPD4 p106].)",
            "Effect of wrong horizontal angulation? (Answer: Overlapping of contacts [TPD4 p106; TOP p34].)",
            "Film size for a small child? (Answer: Size 0 [TOP p27].)"
        ]
    },
    {
        "id": "dx_ch08_bitewing_occlusal_localization",
        "title": "Bitewing, Occlusal, Bent Film and Localization Techniques",
        "badge": "Short Notes Model",
        "category": "Diagnosis and Radiology",
        "reading_time": "7 min read",
        "key_points": [
            "Bitewing: Howard Raper, 1925; interproximal caries and bone level (TPD4 Reference, p106).",
            "Bitewing film: size 1 in children, 2 in adults (TPD4 p106); 0 or 1 younger, 2 older children (TOP Reference, p29).",
            "Occlusal angulation: maxilla +45, mandible -55 degrees (TPD4 p107).",
            "Bent film technique: only for children who cannot tolerate a holder (TPD4 p107).",
            "Clark's tube shift, 1910: SLOB, same side lingual, opposite buccal (TPD4 p107).",
            "Miller's right angle technique does the same job in the mandible (TPD4 p108)."
        ],
        "clinical_pearl": "SLOB: if the unerupted tooth moves the Same way as the tube it is Lingual; if Opposite, Buccal (TPD4 p107).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Short Notes (5 Marks each):** (a) Radiographic localization procedures (*TPD4 questionnaire, p116*); (b) Bitewing radiograph; (c) Occlusal radiograph; (d) Bent film technique.
* **Brief Answers (2 Marks each):** (1) SLOB rule; (2) Miller's technique; (3) Who introduced the bitewing? (4) Occlusal film angulation; (5) Film size for bitewing in children."""
            },
            {
                "title": "2. Bitewing Radiography",
                "content": """**Developed by Howard Raper, 1925.** One film records the **coronal portions of maxillary and mandibular teeth** *(TPD4 p106)*.

* **Film:** size 1 in children and 2 in adults *(TPD4 p106)*; size **0 or 1** in younger and **2** in older children *(TOP p29)*.
* **Holder:** paper holder with a tab. The central ray passes **between the contact points** *(TOP p29)*.

**Indications** *(TOP p29)*

1. Interproximal caries: depth and relation to the pulp.
2. Incipient interproximal caries.
3. Boundaries of the pulp chamber and height of the pulp horns.
4. Resorption pattern of primary teeth.
5. Retained primary roots.
6. Relationship of opposing teeth.
7. Permanent tooth bud and its relation to the primary root.

TPD4 adds the **level of bone** *(p106)*."""
            },
            {
                "title": "3. Occlusal Radiography",
                "content": """* **Uses:** large lesions, fractures, impactions, supernumerary teeth, foreign bodies *(TPD4 p106)*; localization, **cortical plate expansion**, displaced fractures (printed "fraction displacement"), maxillary sinus, **submandibular salivary calculi** *(TOP p29-30)*.
* **Position:** film held partly between the teeth and partly by the patient *(TPD4 p107)*.
* **Vertical angulation: maxilla +45 degrees, mandible -55 degrees** *(TPD4 p107)*.
* **Film:** 57 x 76 mm, whole arch *(TOP p27)*.

**Cross-sectional occlusal** *(TPD4 p108)*: the views are at right angles to each other. For the maxilla the **sagittal plane is perpendicular** and the **ala-tragus line parallel** to the floor."""
            },
            {
                "title": "4. Bent Film Technique",
                "content": """*(TPD4 p107)* Used **exclusively for children** who do not tolerate a film holder.

1. Take a **size 1 or 2** film.
2. Bend its top portion at a **right angle**: this is the bite block.
3. The child bites slowly and holds the film.
4. Expose, with the paralleling or bisecting technique.
5. **Straighten the film before processing.**

It needs little skill, as the patient simply bites."""
            },
            {
                "title": "5. Localization: Clark's Technique",
                "content": """**Names:** SLOB rule, **tube shift** technique, **buccal object rule**. **Clark, 1910** *(TPD4 p107)*.

**Purpose:** buccolingual relation of an impacted tooth or foreign body **in the maxilla**.

> **Buccal object rule:** "the image of a buccally oriented object appears to move in the opposite direction from a moving X-ray source. And the image of any lingually oriented object appears to move in the same direction as a moving X-ray source." *(TPD4 p107)*

**Steps** *(TPD4 Fig. 8.14, p107; read from page image)*

1. Two radiographs are made of the unerupted tooth.
2. Sagittal plane perpendicular and ala-tragus line parallel to the floor.
3. Expose the first film.
4. Place the second film in the **same position**, with the same head position and **vertical** angulation.
5. Shift the **horizontal** angle anteriorly or posteriorly for the second film, then compare.

| Image moves | Object lies |
| :--- | :--- |
| Same direction as the tube | **Lingual or palatal** |
| Opposite direction | **Buccal** |
| No movement | In line with the reference tooth (extra) |

The legend inside Fig. 8.14 says "no change in position of object" for a **lingual** object after the tube shift. This does not agree with the rule; learn the rule."""
            },
            {
                "title": "6. Miller's Technique",
                "content": """*(TPD4 p108)* Also called the **right angle technique**. Same goal as Clark's, for the **mandible**.

Two views at right angles: a periapical for the mesiodistal and vertical position, an occlusal for the buccolingual position *(description extra)*."""
            },
            {
                "title": "7. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** maxilla or mandible? Clark for the maxilla, Miller for the mandible *(TPD4 p107-108)*.
* **Catch question:** does a bitewing show the apex? No, only coronal portions *(TPD4 p106)*.
* **Catch question:** what is forgotten in the bent film technique? Straightening before processing *(TPD4 p107)*."""
            },
            {
                "title": "8. Must-Draw Diagram: SLOB Rule",
                "content": """Draw the teeth **from above** with a buccal and a lingual object, two tube positions, and the two films below showing how each image moves. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Clark versus Miller (TPD4 p107-108)",
                "headers": ["Feature", "Clark", "Miller"],
                "rows": [
                    ["Other name", "Tube shift, SLOB, buccal object rule", "Right angle technique"],
                    ["Used in", "Maxilla", "Mandible"],
                    ["Method", "Change of horizontal angle", "Two views at right angles"]
                ]
            },
            {
                "title": "Bitewing versus Periapical (TPD4 p106; TOP p28-29)",
                "headers": ["Feature", "Bitewing", "Periapical"],
                "rows": [
                    ["Shows", "Crowns of both arches", "Whole tooth and periapical tissue"],
                    ["Best for", "Interproximal caries", "Periapical and root changes"],
                    ["Holder", "Paper tab", "XCP or other holder"]
                ]
            }
        ],
        "must_draw": "SLOB rule: buccal and lingual objects, two tube positions and the shift of each image.",
        "viva_questions": [
            "Who developed the bitewing technique? (Answer: Howard Raper, 1925 [TPD4 p106].)",
            "Main uses of a bitewing? (Answer: Interproximal caries and level of bone [TPD4 p106].)",
            "Bitewing film sizes in children? (Answer: Size 1 [TPD4 p106]; 0 or 1 in younger, 2 in older children [TOP p29].)",
            "Where is the beam aimed in a bitewing? (Answer: Between the contact points [TOP p29].)",
            "Give four uses of an occlusal film. (Answer: Large lesions, fractures, impactions, supernumerary teeth [TPD4 p106].)",
            "Which salivary stones are seen on it? (Answer: Submandibular gland calculi [TOP p30].)",
            "Occlusal vertical angulations? (Answer: Maxilla +45, mandible -55 degrees [TPD4 p107].)",
            "What is the bent film technique? (Answer: The top of the film is bent at a right angle as a bite block for children [TPD4 p107].)",
            "Expand SLOB. (Answer: Same side lingual, opposite buccal [TPD4 p107].)",
            "Who gave the tube shift technique? (Answer: Clark, 1910 [TPD4 p107].)",
            "In Clark's technique, what is kept constant? (Answer: Film position, head position and vertical angulation [TPD4 p107].)",
            "Head position for the maxilla? (Answer: Sagittal plane perpendicular and ala-tragus line parallel to the floor [TPD4 p107-108].)",
            "Which technique is used in the mandible? (Answer: Miller's right angle technique [TPD4 p108].)",
            "The image moves with the tube: where is the tooth? (Answer: Lingual or palatal [TPD4 p107].)"
        ]
    },
    {
        "id": "dx_ch08_protocol_interpretation",
        "title": "Radiographic Protocol, Survey and Interpretation",
        "badge": "Long Essay Model",
        "category": "Diagnosis and Radiology",
        "reading_time": "9 min read",
        "key_points": [
            "Protocol: baseline films for a new patient without previous radiographs (TPD4 Reference, p108).",
            "3-5 years: none with open contacts; two bitewings with closed contacts (TPD4 p108).",
            "6-7 years: 8-film; 8-9 years: 12-film; 10-12 years: 12- or 16-film survey (TPD4 p108).",
            "4-film series: two anterior occlusals and two posterior bitewings (TPD4 p108).",
            "TOP: before the first permanent tooth, two bitewings; recall every 6 months, or 12-24 months if no caries (TOP Reference, p30).",
            "Facial and lingual incipient lesions are not seen on a radiograph (TOP p30)."
        ],
        "clinical_pearl": "Examine first, then prescribe films. A 4-year-old with open contacts and no abnormality needs none (TPD4 p108; TOP p30).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe the role of radiographs in pediatric dentistry (*TPD4 questionnaire, p116*).
* **Short Notes (5 Marks each):** (a) Radiographic protocol (*TPD4 questionnaire, p116*); (b) Radiographic survey, or "12-film survey" (*TPD4 questionnaire, p116*); (c) Clinical significance of radiographs in children; (d) Recommended radiographs for children and adolescents.
* **Brief Answers (2 Marks each):** (1) 4-film series; (2) Films for a child aged 3-5 with closed contacts; (3) 16-film survey; (4) What is checked at periodic visits?"""
            },
            {
                "title": "2. Radiographic Protocol",
                "content": """When a new patient has no previous radiographs, a **baseline series** may be necessary. The choice is governed by the protocol *(TPD4 p108, Table 8.1; read from page image)*.

| Age (years) | Considerations | Radiographs |
| :--- | :--- | :--- |
| **3-5** | No apparent abnormalities, **open contacts** | **None** |
| | No apparent abnormalities, **closed contacts** | 2 posterior bitewings |
| | Extensive caries | 4-film survey |
| | Deep caries | 2 bitewings of size 0 and 1 selected periapical, in addition to the 4-film survey |
| **6-7** | No apparent abnormalities / extensive caries | 8-film survey / selected periapical and 8-film survey |
| **8-9** | No apparent abnormalities / extensive caries | 12-film survey |
| **10-12** | No apparent abnormalities / extensive caries | 12- or 16-film survey |"""
            },
            {
                "title": "3. Radiographic Survey",
                "content": """The entire set of films is the **radiographic survey**: 4-, 8-, 12- or 16-film series, individualized by age and caries *(TPD4 p108, Table 8.2 and Fig. 8.15; read from page image)*.

| Series | Films |
| :--- | :--- |
| **4-film** | Maxillary and mandibular anterior occlusal; 2 posterior bitewings |
| **8-film** | Maxillary and mandibular anterior occlusal (or periapical); right and left maxillary posterior occlusal (or periapical); right and left mandibular posterior periapical; 2 posterior bitewings |
| **12-film** | Primary molar-premolar periapicals; 4 canine periapicals; 2 incisor periapicals; 2 posterior bitewings |
| **16-film** | 12-film survey and **4 permanent molar** films |

**Misprint to know:** for the 12-film series the table prints "**two** primary molar-premolar periapical radiographs". That adds up to **10**. Fig. 8.15 shows four posterior periapical films, so **four** makes 12."""
            },
            {
                "title": "4. Recommended Examination (TOP)",
                "content": """Take radiographs judiciously, **only after a thorough clinical examination** *(TOP p30-31)*.

| Patient | New | Recall | No caries clinically | Deep caries |
| :--- | :--- | :--- | :--- | :--- |
| **Before the first permanent tooth** | 2 posterior bitewings | Bitewings at **6 months** | Bitewings at **12-24 months** | Selected IOPA |
| **After the first permanent tooth** | Selected IOPA, posterior bitewings, occlusal views, OPG | Bitewings and selected IOPA if indicated | Posterior bitewings | Selected IOPA |
| **Adolescent, before third molars** | Posterior bitewings and a selected IOPA | Posterior bitewings at **6-12 months** | Posterior bitewings | Selected IOPA and/or bitewing |"""
            },
            {
                "title": "5. Clinical Significance",
                "content": """*(TPD4 p115)*

1. **Pathologic evaluation**
   * **Caries** detection.
   * **Trauma:** fractured roots or crowns, fractured alveolar bone, displaced tooth, tooth or bone embedded in soft tissue.
   * **Pulp involvement:** proximity of caries to the pulp horn, internal resorption, calcific degeneration.
   * **Periodontal disease:** thickened periodontal membrane, furcation involvement, periapical infection, bone loss, external resorption.
2. **Developmental factors:** stages of development, root formation, physiologic root resorption, bony support, eruption and exfoliation.
3. **Degree of pulp maturity:** size of pulp chamber and canals, apical closure, location of pulp horns.
4. **Developmental anomalies:** widely divergent roots, sharply curved canals, number and length of roots, ectopic roots, ankylosis, supernumerary, congenitally missing and malformed teeth (microdontia, macrodontia, dens in dente, taurodontism, gemination, fusion, dilaceration).
5. **Postoperative results:** accuracy of restoration, success of pulp treatment, postsurgical healing, treatment failure."""
            },
            {
                "title": "6. Viewing and Interpretation",
                "content": """*(TOP p30)*

**Viewing:** a good light source, knowledge of normal anatomy, a quiet area free of distraction.

**Evaluated routinely**

* Calcification, size, shape, position and angulation of unerupted teeth.
* Presence or absence of teeth, anomalies of number, delayed eruption, impaction.
* **Caries**, mainly interproximal. It appears only after **substantial decalcification**. Incipient facial and lingual lesions are not seen and are found clinically.
* Root resorption of primary and root development of permanent teeth.
* Periapical pathosis or bone lesion.

**Added at periodic visits**

1. Ectopic eruption.
2. Residual primary roots.
3. Need to remove a primary tooth that interferes with eruption.
4. Sequence of eruption.
5. Old restorations and recurrent lesions.
6. In emergencies: pulpal involvement, bone loss, periapical pathosis.
7. In trauma: root fracture, its type and area."""
            },
            {
                "title": "7. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** closed or open contacts, which needs bitewings? Closed *(TPD4 p108)*.
* **Catch question:** what turns a 12-film into a 16-film survey? Four permanent molar films *(TPD4 p108)*.
* **Catch question:** why does the radiograph underestimate caries? Substantial decalcification must occur first *(TOP p30)*."""
            },
            {
                "title": "8. Must-Draw Diagram: Survey Layouts",
                "content": """Draw the **four mounts** (4, 8, 12 and 16 films) with the bitewings on the sides, and write the age beside each. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Recall Bitewings: Caries versus No Caries (TOP p30-31)",
                "headers": ["Stage", "Recall patient", "Clinically no caries"],
                "rows": [
                    ["Before first permanent tooth", "6 months", "12-24 months"],
                    ["After first permanent tooth", "Bitewing, selected IOPA if indicated", "Posterior bitewings"],
                    ["Adolescent", "6-12 months", "Posterior bitewings"]
                ]
            }
        ],
        "must_draw": "Layouts of the 4-, 8-, 12- and 16-film surveys with the ages at which each is advised.",
        "viva_questions": [
            "What is a radiographic survey? (Answer: The entire set of films, 4-, 8-, 12- or 16-film series [TPD4 p108].)",
            "Films in the 4-film series? (Answer: Two anterior occlusals and two posterior bitewings [TPD4 p108].)",
            "Films for a 4-year-old with open contacts and no abnormality? (Answer: None [TPD4 p108].)",
            "With closed contacts? (Answer: Two posterior bitewings [TPD4 p108].)",
            "Survey at 6-7 years? (Answer: 8-film [TPD4 p108].)",
            "Survey at 8-9 years? (Answer: 12-film [TPD4 p108].)",
            "What does the 16-film survey add? (Answer: Four permanent molar films [TPD4 p108].)",
            "Recall bitewings before the first permanent tooth? (Answer: Every 6 months; 12 to 24 months if no caries [TOP p30].)",
            "Films for a new child after the first permanent tooth erupts? (Answer: Selected IOPA, posterior bitewings, occlusal views, OPG [TOP p30].)",
            "When does caries appear on a radiograph? (Answer: After substantial decalcification [TOP p30].)",
            "Which incipient lesions are not seen? (Answer: Facial and lingual [TOP p30].)",
            "Name the five heads of clinical significance. (Answer: Pathology, development, pulp maturity, anomalies, postoperative results [TPD4 p115].)",
            "What shows pulp maturity? (Answer: Size of chamber and canals, apical closure, pulp horns [TPD4 p115].)",
            "What is looked for in trauma? (Answer: Root fracture, its type and area [TOP p30].)"
        ]
    },
    {
        "id": "dx_ch08_panoramic_specialized",
        "title": "Panoramic, Extraoral and Specialized Radiography",
        "badge": "Long Essay Model",
        "category": "Diagnosis and Radiology",
        "reading_time": "11 min read",
        "key_points": [
            "Panoramic radiography: Numata, 1933 (TPD4 Reference, p108).",
            "Film and source move simultaneously in opposite directions at the same speed (TPD4 p108).",
            "Lacks detail for early caries (TPD4 p109).",
            "Reverse-Towne: condylar neck fracture; Waters: paranasal sinuses; submentovertex: condyles, sphenoid sinus (TOP Reference, p34).",
            "Xeroradiography: Chester Carlson, 1937; selenium plate, no wet processing (TPD4 p109).",
            "Sialography pictures: tree (parotid), bush (submandibular), filling defect (calculus), cherry blossom (Sjogren) (TPD4 p110).",
            "Wrist film: left wrist, Greulich and Pyle, bone age (TOP p32)."
        ],
        "clinical_pearl": "Do not inject contrast in acute infection or iodine allergy, or when the stone lies in the anterior part of the duct (TPD4 p110).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Discuss panoramic radiography in children: principle, indications, advantages and disadvantages.
* **Short Notes (5 Marks each):** (a) Xeroradiography (*TPD4 questionnaire, p116*); (b) Sialography and its appearances (*TPD4 questionnaire, p116*); (c) Extraoral projections; (d) Hand-wrist radiograph.
* **Brief Answers (2 Marks each):** (1) Zone of image layer; (2) Waters projection; (3) Cherry blossom appearance; (4) Contrast media; (5) View for condylar neck fracture."""
            },
            {
                "title": "2. Panoramic Radiography: Principle",
                "content": """* Developed by **Numata, 1933** *(TPD4 p108)*.
* **Names:** orthopantomography, maxillomandibular radiography, pantomography, rotational tomography.
* **Principle:** the film and the X-ray source move **simultaneously in opposite directions at the same speed** *(TPD4 p108)*.
* Structures within the **"zone of image layer"** are clear; those outside are blurred *(TOP p31)*. (Focal trough, *extra*.)
* Both jaws appear on one film with much less exposure than a full-mouth survey *(TOP p31)*.
* **Panoramic scanography** programs image selected areas such as the maxillary sinus and nasal fossae *(TOP p31)*."""
            },
            {
                "title": "3. Panoramic Radiography: Indications, Merits, Uses",
                "content": """**Indications** *(TPD4 p108)*: condylar fracture; traumatic cysts; tooth development in the mixed dentition; developmental anomalies; disabled child. TOP adds **dental age** and patient education *(p31)*.

| Advantages *(TPD4 p108)* | Disadvantages *(TPD4 p109)* |
| :--- | :--- |
| Broad anatomic region | Lacks detail for **early caries** |
| Relatively low dose | Cost of the machine |
| Convenient, fast, easy | Overlaps images of teeth |
| Useful if the mouth cannot open | Child must be **immobile for 15 s** |

**Uses** *(TPD4 p109)*: gross caries; advanced bone heights; large cysts and tumors; mixed dentition; overall bone pattern; fractures; preliminary view of maxillary sinus disease; condyle morphology; before and after oral surgery and orthodontics; bone changes in systemic disease (leukemia, Paget disease); third molars; edentulous jaws; implant site; gagging patients; **TMJ ankylosis**; restricted opening; tooth development.

**Two values to know:** immobility is **15 s** on p109 and **18 s** on p113, where OPG is advised against for children with disabilities, although p108 lists the disabled child as an indication. The answer depends on whether the child can sit still *(extra)*."""
            },
            {
                "title": "4. Extraoral Projections",
                "content": """**Extraoral radiography** has the film outside the mouth: panoramic, skull projections, hand and wrist, cephalometric *(TPD4 p109)*.

*(TOP p31-34)*

| View | Beam and position | Shows |
| :--- | :--- | :--- |
| **Lateral oblique** | 5 x 7 inch; right and left taken separately | Body or ramus of the mandible; disease spreading from body to ramus |
| **Postero-anterior (PA)** | 8 x 10; beam from behind through the skull | Skull pathology, trauma, anomalies; mediolateral view |
| **Paranasal sinus (Waters)** | Variation of PA; beam enters tangentially, exits at the chin | Sinuses, orbits, zygomaticofrontal sutures |
| **Reverse-Towne** | 8 x 10; **mouth open**; like PNS but head tilted downward | **Condylar neck fracture** |
| **Submentovertex** | 8 x 10; beam through the floor of the mouth to the vertex | Condyles, sphenoid sinus, curvature of the mandible |
| **Lateral cephalogram** | 8 x 10, on a cephalostat | Facial and jaw growth |"""
            },
            {
                "title": "5. Hand-Wrist and Cephalometric Radiographs",
                "content": """**Hand-wrist** *(TPD4 p111; TOP p32)*

* Many small bones appear, ossify and unite on a **predictable schedule** from birth to maturity.
* Plain film of the **left wrist**; carpal and metacarpal bones compared with the **Greulich and Pyle** standards for skeletal age.
* Compare with **Demirjian's dental age** from crown and root development.
* Details in Chapter 13.

**Cephalometrics:** "It is the study of the dental and skeletal relationships in the head" *(TPD4 p111)*. Used before, during and after treatment. Traced by hand or digitized. TOP says cephalograms are for conventional measurements and **cannot be used** to evaluate craniofacial anomalies *(p31)*. Details in Chapter 31.

**Planes on the TOP tracing** *(Fig. 1.7, p31; read from page image)*: facial, basion-nasion, Frankfort horizontal, anterior nasal spine-Xi, functional occlusal, corpus axis, mandibular (Ricketts), mandibular vertical, facial axis, condylar, sella-articulare, pterygoid root vertical, nasion-sella."""
            },
            {
                "title": "6. Xeroradiography",
                "content": """*(TPD4 p109-110; principle read from page image)*

* Records X-ray images by the **xerographic copying process**, with **no wet chemicals and no dark room**.
* **Chester Carlson, 1937.** First dental use (cephalometry, sialography, panoramic): **Pogorzelska-Stronczak**.

**Principle**

1. An amorphous **selenium** photoconductor is vacuum deposited on an **aluminum** plate, in a light tight cassette.
2. The plate is sensitized with a uniform **positive charge** by a corona-emitting **scorotron**.
3. The cassette goes into a thin polyethylene bag against saliva.
4. On exposure the photoconductor loses charge to the grounded base **in proportion to the exposure**: a latent image.
5. **Electrophoretic development** with liquid toner: negative toner particles are attracted to the residual positive charge.
6. The image is transferred to a transparent plastic sheet or paper, and the toner is **fixed**.

| Advantages | Disadvantages |
| :--- | :--- |
| No accidental film exposure: photoconduction needs a large light intensity | Charge may be lost in the **humid mouth** |
| High resolution | Technical difficulties |
| Several tissues in one exposure | Fragile selenium coat |
| Viewed by reflected or transmitted light | Transient image retention |
| Within **60 seconds**, no special skill | Slower speed |
| Cost **one-eighth** of halide film | |
| Less exposure: tissues of different density need no repeat | |
| Laryngopharyngeal neoplasm, breast, joints, cephalometrics | |"""
            },
            {
                "title": "7. Sialography",
                "content": """> **Sialography:** "It is the radiographic examination of the salivary glands." *(TPD4 p110)*

A small amount of contrast is injected into the duct of a single gland, then routine projections are taken *(TPD4 p110)*. The dye runs **retrograde** *(TOP p32)*.

**Procedure** *(TPD4 p110; read from page image)*

1. Preoperative radiographs.
2. Fill the gland with contrast until **discomfort or back pressure** is felt.
3. Take the radiograph.
4. The patient **chews lemon** to stimulate secretion.
5. Final radiographs.

**Contrast media** *(TPD4 p110)*: water-soluble: Conray 480, Hypaque, Renografin (printed "Renagraffin"); fat-soluble: Ethiodol, Lipiodol. Usual view: lateral oblique.

| Indications *(TPD4 p110)* | Contraindications *(TPD4 p110)* |
| :--- | :--- |
| Functional integrity of the gland | Allergy to iodine or contrast |
| Obstruction, calculus, foreign body | **Acute infection** *(also TOP p32)* |
| Ductal pattern | Patients due for thyroid function tests |
| Facial swelling, to rule out gland disease | Calculus in the **anterior part** of the duct |
| Intraglandular neoplasm; Sjogren syndrome *(TOP p32)* | |

| Condition *(TPD4 p110)* | Appearance |
| :--- | :--- |
| Normal parotid | Branching like a **tree** |
| Normal submandibular | **Bush** like |
| Calculus | **Filling defect** |
| Sialadenitis | **Dots** of media between the branches |
| Sjogren syndrome | Huge dots, **cherry blossom** |"""
            },
            {
                "title": "8. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** is OPG good for early caries? No, take bitewings *(TPD4 p106, p109)*.
* **Catch question:** mouth open or closed for Reverse-Towne? Open *(TOP p34)*.
* **Catch question:** why lemon in sialography? To aid secretion and see how the gland empties *(second part extra; TPD4 p110)*."""
            },
            {
                "title": "9. Must-Draw Diagram: Panoramic Principle and Sialograms",
                "content": """Draw the **head from above** with source and film moving in opposite directions around it and the zone of image layer, and beside it four sialographic patterns: tree, bush, filling defect, cherry blossom. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Panoramic versus Full-Mouth Periapical Survey (TPD4 p108-109; TOP p31)",
                "headers": ["Feature", "Panoramic", "Intraoral survey"],
                "rows": [
                    ["Area", "Both jaws, one film", "Tooth by tooth, 4-16 films"],
                    ["Dose", "Considerably less", "More"],
                    ["Detail", "Poor for early caries", "Good"],
                    ["Mouth opening", "Not needed", "Needed"],
                    ["Movement", "Still for 15-18 s", "Short exposures (extra)"]
                ]
            },
            {
                "title": "Xeroradiography versus Halide Film (TPD4 p109-110)",
                "headers": ["Feature", "Xeroradiography", "Halide film"],
                "rows": [
                    ["Receptor", "Charged selenium plate", "Silver halide emulsion"],
                    ["Processing", "Dry, toner, within 60 s", "Wet, chemical"],
                    ["Dark room", "Not needed", "Needed"],
                    ["Cost", "One-eighth", "Higher"]
                ]
            }
        ],
        "must_draw": "Panoramic principle with source and film in opposite directions, and the four sialographic patterns.",
        "viva_questions": [
            "Who developed panoramic radiography? (Answer: Numata, 1933 [TPD4 p108].)",
            "Principle of OPG? (Answer: Film and source move simultaneously in opposite directions at the same speed [TPD4 p108].)",
            "What is the zone of image layer? (Answer: The zone in which structures are clearly seen; outside it they blur [TOP p31].)",
            "Disadvantages of OPG? (Answer: Poor detail for early caries, cost, overlap, child must stay still [TPD4 p109].)",
            "View for a condylar neck fracture? (Answer: Reverse-Towne, mouth open [TOP p34].)",
            "View for the paranasal sinuses? (Answer: Waters or PNS view [TOP p34].)",
            "Uses of a submentovertex view? (Answer: Condyles, sphenoid sinus, curvature of the mandible [TOP p34].)",
            "Which wrist is radiographed? (Answer: Left [TOP p32].)",
            "Which standards give bone age? (Answer: Greulich and Pyle [TOP p32].)",
            "Who discovered xeroradiography? (Answer: Chester Carlson, 1937 [TPD4 p109].)",
            "Material of the xeroradiographic plate? (Answer: Amorphous selenium on aluminum [TPD4 p109].)",
            "Main drawback of xeroradiography in the mouth? (Answer: Loss of electrostatic charge in the humid environment [TPD4 p110].)",
            "Define sialography. (Answer: Radiographic examination of the salivary glands [TPD4 p110].)",
            "Contraindications of sialography? (Answer: Iodine allergy, acute infection, thyroid function tests, calculus in the anterior duct [TPD4 p110].)",
            "Sialogram of a normal parotid? (Answer: Branching like a tree [TPD4 p110].)",
            "Cherry blossom appearance? (Answer: Sjogren syndrome [TPD4 p110].)",
            "Name fat-soluble contrast media. (Answer: Ethiodol and Lipiodol [TPD4 p110].)"
        ]
    },
    {
        "id": "dx_ch08_protection_infection",
        "title": "Radiation Protection and Infection Control in Radiography",
        "badge": "Long Essay Model",
        "category": "Diagnosis and Radiology",
        "reading_time": "8 min read",
        "key_points": [
            "ALARA: as low as reasonably achievable (TPD4 Reference, p111).",
            "Aluminum filter: absorbs long wavelength rays, reduces somatic exposure by up to 57% (TPD4 p111).",
            "Rectangular cone irradiates 80-85% less tissue than a short circular cone (TPD4 p111).",
            "Thyroid collar: 50% less thyroid exposure (TPD4 p111).",
            "Fast film is the single most effective way to reduce exposure; E-speed is twice as fast as D-speed (TPD4 p112).",
            "Operator: 6 feet away, at 90-135 degrees to the beam, never holds the film (TPD4 p112).",
            "Film badge at waist level (TPD4 p112).",
            "Gloves for all radiographic procedures (TPD4 p112)."
        ],
        "clinical_pearl": "The cheapest protection is not taking an unnecessary film; the most effective equipment change is fast film (TPD4 p111-112).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe the patient and operator radiation protection guidelines (*TPD4 questionnaire, p116*).
* **Short Notes (5 Marks each):** (a) ALARA; (b) Collimation and filtration; (c) Radiographic infection control; (d) Operator protection.
* **Brief Answers (2 Marks each):** (1) Position indicating device; (2) Thyroid collar; (3) Film badge; (4) Operator's angle to the beam; (5) E-speed film."""
            },
            {
                "title": "2. ALARA",
                "content": """Rigid rules have been replaced by a philosophy: **as low as reasonably achievable** *(TPD4 p111)*.

> "The concept is one of minimum exposure without specifying a specific dose or level of exposure to radiation that is unacceptable or deemed potentially harmful." *(TPD4 p111)*"""
            },
            {
                "title": "3. Protection of the Patient",
                "content": """*(TPD4 p111-112)*

| Measure | What it is | Why it matters |
| :--- | :--- | :--- |
| **Prescribing** | Professional judgment on number, type, frequency | **First** important step |
| **Proper equipment** | Aluminum filter, lead collimator, PID, no leakage | Clean, limited beam |
| **Aluminum filtration** | Absorbs **long wavelength**, poorly penetrating rays | Somatic exposure less by up to **57%** |
| **Lead collimation** | Lead plate with a central hole over the tube opening | Restricts size and shape of the beam |
| **PID (cone)** | Conical, rectangular or round; long or short | Long: less divergence. Rectangular: **80-85%** less tissue than a short circular cone |
| **Thyroid collar** | Flexible lead shield for the neck; **all intraoral films** | Thyroid exposure less by **50%** |
| **Lead apron** | Shield over chest and lap; **all intraoral and extraoral films** | Protects reproductive and blood forming tissue |
| **Fast film** | **E-speed twice as fast as D-speed** | **Single most effective** method; half the exposure time |
| **Film holder** | Stabilizes the film | Patient's finger is not exposed |
| **Film handling, processing** | Dark room without light leaks, safe light, time-temperature method | No repeat films |

The book prints that the apron reduces scattered radiation "**to 98%**"; read **by** 98% *(extra; p112)*.

**Radiation hygiene in TOP** *(p34-35)*: registration and maintenance of units; trained personnel; dosage monitoring; apron with thyroid collar; long lead-lined cylinders and cone positioning devices; electronic timer; high speed films; automatic processing; proper technique to avoid repeats; sterilization of objects contaminated by saliva."""
            },
            {
                "title": "4. Protection of the Operator",
                "content": """*(TPD4 p112)* Rests on **distance, position and shielding**.

1. Avoid the **primary beam**.
2. Stay **6 feet** from the tube.
3. Stand at **90-135 degrees** to the beam.
4. Stand behind a **protective barrier** such as a lead screen.
5. **Never hold the film** for a patient.
6. **Never hold the tube head** during exposure.
7. Monitor the machine for **leakage**.
8. Wear a **film badge at waist level**; return it to the service company for dose calculation."""
            },
            {
                "title": "5. Infection Control",
                "content": """The main concern is **saliva** on work areas and equipment *(TPD4 p112)*.

**Diseases that can spread** *(TPD4 p113)*: hepatitis B and C; HIV disease; cold sores (herpes simplex); rubella; tuberculosis; syphilis; diphtheria; mumps; influenza.

**Precautions** *(TPD4 p112-113)*

1. Train staff; **vaccinate** all clinical staff.
2. Cover open wounds with waterproof dressings.
3. **Latex gloves** for all procedures; eye protection and masks are not usually necessary. Wash gloved hands under running water.
4. Before and after every patient use **povidone iodine 7.5%** scrub (Betadine) or **chlorhexidine 4%** (Hydrex).
5. Film packets and holders on **disposable trays**.
6. Film packets in **barrier envelopes**, emptied on a clean surface.
7. Only clean hands or washed gloves in daylight loading processors.
8. Holders, bite blocks and bite pegs: rinse, then **autoclave** or discard.
9. Wipe tube head, control panel, timer and cassettes after each patient with **sodium hypochlorite, quaternary ammonium aldehyde or peroxidase** (as printed)."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** filter or collimator? Filter removes weak rays; collimator limits beam size *(TPD4 p111)*.
* **Catch question:** can the dentist hold the film for a restless child? Never *(TPD4 p112)*. An apron-clad parent may support the child in the lap *(p114; apron extra)*.
* **Catch question:** where is the film badge worn? Waist *(TPD4 p112)*."""
            },
            {
                "title": "7. Must-Draw Diagram: Safe Position",
                "content": """Draw the **patient from above** with apron and collar, the tube and primary beam, and the operator's zone at **90-135 degrees and 6 feet**, with filter and collimator in an inset. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Filtration versus Collimation (TPD4 p111)",
                "headers": ["Feature", "Filtration", "Collimation"],
                "rows": [
                    ["Material", "Aluminum", "Lead plate with a hole"],
                    ["Action", "Absorbs long wavelength rays", "Restricts size and shape of the beam"],
                    ["Result", "Up to 57% less somatic exposure", "Less tissue exposed"]
                ]
            },
            {
                "title": "Thyroid Collar versus Lead Apron (TPD4 p111-112)",
                "headers": ["Feature", "Thyroid collar", "Lead apron"],
                "rows": [
                    ["Place", "Neck", "Chest and lap"],
                    ["Used in", "All intraoral films", "All intraoral and extraoral films"],
                    ["Reduction", "50%", "98%"]
                ]
            }
        ],
        "must_draw": "Safe operator zone (90-135 degrees, 6 feet) around a patient with apron and collar, with filter and collimator inset.",
        "viva_questions": [
            "Expand ALARA. (Answer: As low as reasonably achievable [TPD4 p111].)",
            "First step in limiting exposure? (Answer: Proper prescribing of radiographs [TPD4 p111].)",
            "Purpose of the aluminum filter? (Answer: Absorbs long wavelength, poorly penetrating X-rays; up to 57% less somatic exposure [TPD4 p111].)",
            "What is a collimator? (Answer: A lead plate with a hole that restricts the size and shape of the beam [TPD4 p111].)",
            "Types of PID? (Answer: Conical, rectangular, round; long or short [TPD4 p111].)",
            "Best PID and why? (Answer: Long rectangular; less divergence and 80-85% less tissue irradiated [TPD4 p111].)",
            "Thyroid collar reduces exposure by? (Answer: 50% [TPD4 p111].)",
            "Which tissues does the apron protect? (Answer: Reproductive and blood forming tissues [TPD4 p112].)",
            "Single most effective method of reducing exposure? (Answer: Fast film [TPD4 p112].)",
            "E-speed versus D-speed? (Answer: Twice as fast, half the exposure time [TPD4 p112].)",
            "Safe distance and angle for the operator? (Answer: 6 feet, 90-135 degrees to the beam [TPD4 p112].)",
            "Where is the film badge worn? (Answer: At waist level [TPD4 p112].)",
            "Who holds the film for the patient? (Answer: Never the radiographer [TPD4 p112].)",
            "Main infection risk in radiography? (Answer: Saliva contamination [TPD4 p112].)",
            "Hand scrub concentrations? (Answer: Povidone iodine 7.5% or chlorhexidine 4% [TPD4 p113].)",
            "How are film holders treated? (Answer: Rinsed, then autoclaved or discarded [TPD4 p113].)"
        ]
    },
    {
        "id": "dx_ch08_behavioral_considerations",
        "title": "Behavioral Considerations in Pedodontic Radiography",
        "badge": "Short Notes Model",
        "category": "Diagnosis and Radiology",
        "reading_time": "6 min read",
        "key_points": [
            "Radiographs are a pleasant and painless introduction to dental treatment (TPD4 Reference, p113).",
            "Euphemisms: apron is a blanket, X-ray unit a camera (TPD4 p113).",
            "Preset the tube angulation before placing the film (TPD4 p113; TOP Reference, p28).",
            "Easiest areas first: upper anterior films (TPD4 p114; TOP p28).",
            "Dampen, curve, then rotate the film from horizontal to vertical (TPD4 p114).",
            "Very uncooperative child: seated in the parent's lap (TPD4 p114).",
            "Disability: avoid panoramic films, 18 seconds still; oblique lateral is the extraoral view of choice (TPD4 p113)."
        ],
        "clinical_pearl": "Set the timer and tube first and the film last: the film then stays in the child's mouth for the shortest time (TOP p28; reason extra).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Short Notes (5 Marks each):** (a) Behavior modification for radiography in children (*TPD4 questionnaire, p116*); (b) Radiography for children with disabilities; (c) Obtaining cooperation for radiographs.
* **Brief Answers (2 Marks each):** (1) Two euphemisms in radiography; (2) Why dampen the film? (3) Which films are taken first? (4) Extraoral view of choice in a disabled child; (5) Parent lap technique."""
            },
            {
                "title": "2. Why the Child is Anxious",
                "content": """*(TPD4 p113)*

* New surroundings, **separation** from parents and **intimidating machinery**.
* Balance the child's inner resources against the demands of the appointment.
* Radiographs are a **pleasant and painless** introduction to treatment; demonstration removes subjective fears.

**Four aims**

1. Reduce sources of unnecessary anxiety.
2. Motivate the child to do his best.
3. Use the **minimum number of films in the shortest time**.
4. Use **tell-show-do and modeling**."""
            },
            {
                "title": "3. Step by Step",
                "content": """**Before the film** *(TPD4 p113-114)*

1. Invite the child "**to come in while we take pictures of your teeth**". Inviting the parent depends on the assessment of the child.
2. Give a **ride in the chair** up to filming level.
3. Introduce the apron as a **blanket** and the unit as a **camera**. Demonstrate the clicking and buzzing.
4. Biting on the packet may be **modeled** by the parent, the assistant or a child of similar age. Modeling works best when the model succeeds and is rewarded.
5. Touch the tube to **your own face**.
6. **Preset** the angulation and place the tube beside the child's face. Preset the timer too *(TOP p28)*.

**Placing the film** *(TPD4 p114)*

7. Let the child inspect and touch the packet.
8. **Dampen** it if the child rejects it: this takes away the taste.
9. Do not insert it directly: place it **horizontally**, then rotate gently to **vertical**.
10. **Curve** it slightly to spare the lingual tissue. Never force it into the floor of the mouth.
11. **Easiest areas first**, the anterior films. Use a **holder** for posterior films.

**Exposure** *(TPD4 p114)*

12. The child looks at an object on the wall so that the eyes do not follow the operator.
13. The dentist slowly **counts to 10** while the operator positions the cone, moves to safety and exposes.
14. A very uncooperative child sits in the **parent's lap**.

**TOP adds** *(p28)*: use words the child understands; talk to distract and establish rapport."""
            },
            {
                "title": "4. Children with Disabilities",
                "content": """*(TPD4 p113)*

1. Attempt only films that suit the child's **age, cooperation or disability**.
2. Use film of appropriate size; modify the standard technique.
3. **Assistants** may help to hold the film (as printed). The radiographer never holds it *(p112)*, so a holder or an accompanying adult in an apron is safer *(extra)*.
4. **Avoid panoramic** films: the patient must sit still for **18 seconds**.
5. **Oblique lateral** is the extraoral view of choice.
6. Use the **paralleling technique** if possible: film, teeth and beam keep their relation whatever the head position."""
            },
            {
                "title": "5. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** which film first in a new child? Upper anterior *(TOP p28)*.
* **Catch question:** why paralleling in a disabled child? The relation holds even if the head moves *(TPD4 p113)*.
* **Catch question:** gagging child who needs a survey? Panoramic, if the child can stay still *(TPD4 p109)*."""
            },
            {
                "title": "6. Must-Draw Diagram: Film Placement Steps",
                "content": """Draw a **five-step strip**: show and touch, dampen, curve, insert flat, rotate upright, with the count to 10 at the end. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Routine Child versus Child with a Disability (TPD4 p108, p113)",
                "headers": ["Point", "Routine child", "Child with a disability"],
                "rows": [
                    ["Number of films", "By protocol", "Only what the limits allow"],
                    ["Extraoral view", "Panoramic", "Oblique lateral"],
                    ["Periapical", "Paralleling or bisecting", "Paralleling if possible"],
                    ["Help", "Tell-show-do, modeling", "Assistant or lap support"]
                ]
            }
        ],
        "must_draw": "Five-step strip of film placement in a child: touch, dampen, curve, insert flat, rotate upright.",
        "viva_questions": [
            "Why are radiographs a good first procedure? (Answer: They are pleasant and painless [TPD4 p113].)",
            "What makes a child anxious in the X-ray room? (Answer: New surroundings, separation from parents, intimidating machinery [TPD4 p113].)",
            "Euphemisms for the apron and the machine? (Answer: Blanket and camera [TPD4 p113].)",
            "Which behavior techniques are used? (Answer: Tell-show-do and modeling [TPD4 p113].)",
            "What is preset before the film is placed? (Answer: Timer and tube angulation [TOP p28].)",
            "Which films are taken first? (Answer: The easiest, upper anterior [TOP p28; TPD4 p114].)",
            "Why dampen the packet? (Answer: To take away its taste [TPD4 p114].)",
            "How is the packet inserted? (Answer: Horizontally, then rotated gently to vertical [TPD4 p114].)",
            "Why curve the film? (Answer: So that it does not impinge on lingual tissue [TPD4 p114].)",
            "How are movements reduced? (Answer: The child looks at an object on the wall while the dentist counts to 10 [TPD4 p114].)",
            "What if the child is very uncooperative? (Answer: Radiograph in the parent's lap [TPD4 p114].)",
            "Extraoral view of choice in disability? (Answer: Oblique lateral [TPD4 p113].)",
            "Why avoid panoramic films in disability? (Answer: The patient must sit still for 18 seconds [TPD4 p113].)",
            "Periapical technique preferred in disability? (Answer: Paralleling [TPD4 p113].)"
        ]
    }
]
