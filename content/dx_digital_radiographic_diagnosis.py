# -*- coding: utf-8 -*-
"""
Pedodontics Pro - Section 2: Diagnosis in Pediatric Dentistry
Chapter 9: Digital Radiographic Diagnosis
Sources: TPD4 Reference Ch 9 (PDF p117-123) merged with the digital radiography, CT, TACT,
MRI and ultrasound parts of TOP Reference 1.3 (PDF p32, p34).
Tables 9.1 and 9.2 and Flowchart 9.1 read from page images.
The 3rd edition (TPD Reference) has nothing beyond the 4th for this chapter.

Essay topics:
1. Digital Imaging: Principle, Receptors and the Digora System
2. Radiovisiography (RVG)
3. Advanced Imaging: MRI, Nuclear Imaging, CT, Spiral CT, CBCT and Ultrasound
"""

CHAPTERS = [
    {
        "id": "dx_ch09_digital_imaging",
        "title": "Digital Imaging: Principle, Receptors and the Digora System",
        "badge": "Long Essay Model",
        "category": "Diagnosis and Radiology",
        "reading_time": "8 min read",
        "key_points": [
            "Two types: direct (CCD) and indirect (PSP) (TPD4 Reference, p117).",
            "Direct: X-rays, scintillation screen, CCD, analog signal, computer (TPD4 p118).",
            "Indirect: phosphor plate stores energy, a scan releases blue light, a photomultiplier tube reads it (TPD4 p118).",
            "Resolution in lp/mm: film 16-20, CCD 8-10, PSP 6-8 (TPD4 p117).",
            "Only 5-50% of the film dose is needed (TPD4 p118).",
            "PSP plate is thin, flexible and cordless; CCD sensor is thick and rigid (TPD4 p117-118).",
            "Digora 1994; DenOptix 1997 (TPD4 p120).",
            "Digora plate is read in under 30 seconds (TPD4 p120)."
        ],
        "clinical_pearl": "Film still has the best resolution. Digital wins on dose, speed and enhancement (TPD4 p117-118).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Explain the principle of digital imaging, with its types, advantages and disadvantages (*TPD4 questionnaire, p123*).
* **Short Notes (5 Marks each):** (a) Types of intraoral receptors (*TPD4 questionnaire, p123*); (b) Digora system (*TPD4 questionnaire, p123*); (c) Film versus CCD versus PSP.
* **Brief Answers (2 Marks each):** (1) CCD; (2) PSP; (3) Dynamic range; (4) Contrast resolution; (5) DenOptix."""
            },
            {
                "title": "2. Definitions",
                "content": """*(TPD4 p117; quoted word for word)*

> **Brightness:** "Digital equivalent to density or overall degree of image darkening".

> **Dynamic range:** "Numerical range of each pixel or shades of gray that can be represented".

> **Linearity:** "Direct relation between exposure and image density".

> **Contrast resolution:** "Ability to differentiate small differences in density as displayed on image".

> **Spatial frequency:** "Measure of resolution".

**Background** *(TPD4 p117)*: digital imaging became known to dentistry in **1984** with radiovisiography, and was described in the literature in **1989**. Early images were films digitized by camera or scanner, with considerable loss of image properties."""
            },
            {
                "title": "3. Principle",
                "content": """*(TPD4 Flowchart 9.1, p118; read from page image)*

**Direct imaging (CCD, charge-coupled device)**

1. Each **pixel** is an electron well into which X-ray or light energy is deposited.
2. A **scintillation screen**, fiberoptically coupled to the **CCD**, receives the X-rays; the CCD stores the image.
3. Data go to the computer in **analog** form.
4. They are converted to numbers on the **binary digit** system.
5. The image appears on the screen.

**Indirect imaging (PSP, photostimulable phosphor)**

1. The image is captured on a **phosphor plate** as an analog signal.
2. The plate base is coated with **BaFBr:Eu** (europium-activated barium fluorobromide, *name extra*), which changes X-rays to **stored energy**.
3. On scanning, the energy is released as **blue fluorescent light**.
4. A **photomultiplier tube** captures and intensifies the light.
5. The signal becomes digital when the plate is processed."""
            },
            {
                "title": "4. Intraoral Receptors Compared",
                "content": """*(TPD4 Table 9.1, p117; read from page image)*

| Feature | Film | CCD | PSP |
| :--- | :--- | :--- | :--- |
| **Radiation dose** | High | Low | Low |
| **Generation of image** | Chemical | Computer | Scanner, computer |
| **Viewing** | Delayed, on an illuminator view box | **Instant**, on computer | Delayed, on computer |
| **Resolution** | **16-20 lp/mm** | 8-10 lp/mm | 6-8 lp/mm |
| **Construction** | Thin, flexible | **Thick, rigid** | Thin, flexible |
| **Lifespan** | Single | Reusable | Reusable after erasure |
| **Infection control** | Dropout | Barrier | Barrier |
| **Image enhancement** | Fixed | Multiple operations | Multiple operations |
| **Storage** | Patient record | CPU, CD | CPU, CD |

(lp/mm: line pairs per millimeter, *extra*. The table footnote prints "CCP" for CCD.)"""
            },
            {
                "title": "5. Advantages and Disadvantages",
                "content": """| Advantages *(TPD4 p117-118)* | Disadvantages *(TPD4 p118)* |
| :--- | :--- |
| **Dynamic image:** contrast and density can be changed for the task | Rigid, thick sensor in CCD |
| **Wider latitude**, so fewer retakes in principle | Unknown lifespan of the sensor |
| PSP is flexible and cordless, easy to place | High cost |
| Only **5-50%** of the dose | Care of usage |
| No processing chemicals | Complete infection control is not possible |
| Instant image, less working time | |
| Patient education | |
| Easy storage | |

The book also calls it the "safest method with reduced exposure" *(p118)*."""
            },
            {
                "title": "6. Digora and DenOptix Systems",
                "content": """**Digora** *(TPD4 p120)*

* **Image plate** system, introduced in **1994**; acquisition is fundamentally different from CCD systems.
* Two plate sizes, comparable to **size 0 and 2** film. The anatomic area shown is almost the same as on film.
* Read-out takes **less than 30 seconds**; the image appears gradually on the monitor.
* Exposure range is **wide and linear**. With sensitive plates and good photomultiplier tubes, it covers many orders of magnitude in exposure compared with CCD or film.
* Runs in Microsoft Windows. Brightness is changed by **moving** a line on a coordinate system and contrast by **angulating** it (X-axis and Y-axis: gray levels).
* **Edge enhancement** and **gray-scale inversion**.
* **Measurements:** linear distances in tenths of a millimeter, and angles.
* **Histogram** of gray levels in a chosen area, with the mean and the deviation.

**DenOptix** *(TPD4 p120)*: **1997**; **five** plate sizes, in a carousel that holds up to **29** plates for scanning."""
            },
            {
                "title": "7. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** which has the best resolution? Film *(TPD4 p117)*.
* **Catch question:** which gives an instant image? CCD, not PSP *(TPD4 p117)*.
* **Catch question:** which plate suits a small child? PSP: thin, flexible, cordless *(TPD4 p118; use in the small child extra)*."""
            },
            {
                "title": "8. Must-Draw Diagram: Direct and Indirect Imaging",
                "content": """Draw **two flow lines**: X-ray to scintillation screen to CCD to computer, and X-ray to phosphor plate to scanner to photomultiplier tube to computer. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Direct versus Indirect Digital Imaging (TPD4 p117-118)",
                "headers": ["Feature", "Direct (CCD)", "Indirect (PSP)"],
                "rows": [
                    ["Receptor", "Scintillation screen with CCD", "Phosphor plate, BaFBr:Eu"],
                    ["Image", "Instant", "Delayed, after scanning"],
                    ["Shape", "Thick, rigid", "Thin, flexible, cordless"],
                    ["Resolution", "8-10 lp/mm", "6-8 lp/mm"],
                    ["Example", "RVG", "Digora, DenOptix"]
                ]
            },
            {
                "title": "Digora versus DenOptix (TPD4 p120)",
                "headers": ["Feature", "Digora", "DenOptix"],
                "rows": [
                    ["Year", "1994", "1997"],
                    ["Plate sizes", "Two (0 and 2)", "Five"],
                    ["Scanning", "Single plate, under 30 s", "Carousel, up to 29 plates"]
                ]
            }
        ],
        "must_draw": "Flow of direct (CCD) and indirect (PSP) digital imaging from X-ray to screen.",
        "viva_questions": [
            "Types of digital imaging? (Answer: Direct, CCD; indirect, PSP [TPD4 p117].)",
            "Expand CCD and PSP. (Answer: Charge-coupled device; photostimulable phosphor [TPD4 p117].)",
            "Define dynamic range. (Answer: Numerical range of each pixel or shades of gray that can be represented [TPD4 p117].)",
            "Define contrast resolution. (Answer: Ability to differentiate small differences in density as displayed on image [TPD4 p117].)",
            "Digital equivalent of density? (Answer: Brightness [TPD4 p117].)",
            "Resolution of film, CCD and PSP? (Answer: 16-20, 8-10 and 6-8 lp/mm [TPD4 p117].)",
            "What coats the PSP plate? (Answer: BaFBr:Eu [TPD4 p118].)",
            "What light does the PSP plate release on scanning? (Answer: Blue fluorescent light [TPD4 p118].)",
            "Function of the photomultiplier tube? (Answer: Captures and intensifies the released light [TPD4 p118].)",
            "How much dose does digital imaging need? (Answer: 5-50% [TPD4 p118].)",
            "Three disadvantages of digital imaging? (Answer: Rigid thick CCD sensor, high cost, incomplete infection control [TPD4 p118].)",
            "Why fewer retakes? (Answer: Digital receptors have wider latitude [TPD4 p117].)",
            "When was Digora introduced? (Answer: 1994 [TPD4 p120].)",
            "Digora plate sizes? (Answer: Two, comparable to size 0 and 2 film [TPD4 p120].)",
            "How many plates does the DenOptix carousel hold? (Answer: Up to 29 [TPD4 p120].)",
            "What can Digora measure? (Answer: Linear distances in tenths of a millimeter, and angles [TPD4 p120].)"
        ]
    },
    {
        "id": "dx_ch09_rvg",
        "title": "Radiovisiography (RVG)",
        "badge": "Long Essay Model",
        "category": "Diagnosis and Radiology",
        "reading_time": "7 min read",
        "key_points": [
            "Invented by Dr Francis Mouyen, 1981; commercial in 1989 (TPD4 Reference, p118). The introduction prints 1984 (p117).",
            "Four components: X-ray set with electronic timer, intraoral sensor, display processing unit, printer (TPD4 p118).",
            "Sensor: rare-earth intensifying screen optically coupled to CCDs (TPD4 p119).",
            "Exposure time 0.02 second at 70 kVp (TPD4 p119).",
            "Dose: 23% of D-speed, 41% of E-speed film (TPD4 p119).",
            "256 gray levels; gray-window or X-function expands 60 of them (TPD4 p118).",
            "Mark 3 resolution 9 lp/mm (TPD4 p119)."
        ],
        "clinical_pearl": "RVG helps most in endodontics: instant image, enlargement and a millimeter grid for instrument position (TPD4 p118-119, p123).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Discuss in detail the components, functions and uses of RVG (*TPD4 questionnaire, p123*).
* **Short Notes (5 Marks each):** (a) Components of RVG; (b) Image enhancement in RVG; (c) Advantages and disadvantages of RVG.
* **Brief Answers (2 Marks each):** (1) Who invented RVG? (2) X-function; (3) ZHR; (4) RVG dose; (5) Pseudocolor."""
            },
            {
                "title": "2. What RVG Is",
                "content": """* **Direct digital radiography**, or digital intraoral radiography, is popularly called **radiovisiography** *(TOP p34)*.
* It uses the X-ray machine, but the receptor is an **intensifying screen with a charge-coupled device** in place of film. The CCD signal is digitized to form an image on the monitor *(TOP p34)*.
* Image is **immediate**; contrast can be enhanced; it can be stored and printed *(TOP p34)*.

**Inventor:** **Dr Francis Mouyen, 1981**; commercial in **1989** *(TPD4 p118, p123)*. The chapter introduction gives **1984** as the year it was invented and made known *(p117)*. Answer 1981 and mention 1984.

**Uses** *(TPD4 p118)*: the original system helped only with **occlusal and approximal caries**. Periodontal assessment came with the second generation. Now there is high use in **endodontics** *(p123)*."""
            },
            {
                "title": "3. Components",
                "content": """*(TPD4 Table 9.2, p119; read from page image)*

| Component | Details |
| :--- | :--- |
| **1. X-ray set** | Conventional tube at **70 kVp**; microprocessor-controlled timer, exposure as short as **0.02 second**; also usable for conventional films |
| **2. Intraoral sensor** | **Rare-earth intensifying screen** optically coupled to an array of **CCDs**; Mark 1 size **40 x 22 x 14 mm**; Mark 2 had normal and ZHR modes; Mark 3 has 25% larger sensitive area and 16% less thickness; waterproof type allows **cold sterilization** |
| **3. Display processing unit (DPU)** | Stores the **analog** CCD signal and converts it **pixel by pixel** into gray levels; 256 x 256 pixels, 480 x 380 in Mark 3; **8-bit** processor, **256** gray levels; Mark 2 can send data to a microcomputer; Mark 3 has a 13-inch color VGA monitor |
| **4. Video printer** | Sony with Mark 1; dry silver imager (3M) with the Mark 2 mobile unit; Sony digital graphic printer with Mark 3 |"""
            },
            {
                "title": "4. Generations",
                "content": """*(TPD4 p118-119)*

| Generation | Features |
| :--- | :--- |
| **Mark 1** | Digital hardware **without a microprocessor**; 256 gray levels |
| **First Mark 2** | 32-bit software-driven processor; too little memory for the sensor; only **64** gray levels shown; did not match Mark 1 |
| **Second Mark 2** | Improved; mobile unit in some countries |
| **Mark 3** | Third generation: "**stand-alone**" and "**PC**" versions; millimeter grid; pseudocolor; ZHR deleted |

The stand-alone version works as such or can be connected to a compatible PC *(p119)*."""
            },
            {
                "title": "5. Features: Enhancement, Dose, Resolution",
                "content": """**Image enhancement** *(TPD4 p118-119)*

* **Gray-window effect ("X-function"):** selects and expands **60** of the 256 gray levels; may help to find **accessory root canals**. In this mode RVG is as sensitive as conventional films for occlusal and approximal caries in non-cavitated teeth, in vitro.
* **Smoothing, edge enhancement, edge detection.**
* **Millimeter grid** (Mark 3): helps to position instruments in root canal therapy.
* **Pseudocolor** (Mini-Julie software): gives colors to certain gray levels; also helps to explain to patients.

**Radiation dose** *(TPD4 p119)*: Horner and Walker found Mark 1 needs **23%** of the D-speed dose, or **41%** of the E-speed dose.

**Resolution** *(TPD4 p119)*

| System | lp/mm |
| :--- | :--- |
| Mark 1, normal | 5-6 |
| Mark 1, zoom | 7-8.5 |
| Zoom high resolution (ZHR) | **11** |
| Mark 3 | **9** |

This is below film, but adequate for most diagnostic tasks.

**Collimation:** a rectangular collimator matched to the sensor would lower the dose further *(TPD4 p119)*."""
            },
            {
                "title": "6. Advantages and Disadvantages",
                "content": """| Advantages *(TPD4 p119)* | Disadvantages *(TPD4 p120)* |
| :--- | :--- |
| Substantial **dose reduction** | Sensor is bigger and **thicker** than film |
| **Instant** images | Resolution lost from the screen to the **videoprint** |
| Control of contrast | **Cost** |
| Enlargement of specific areas, for example instrument position in endodontics | |
| Computer storage and transmission | |

The book adds that full clinical evaluation over a range of dental uses is still required *(p119)*."""
            },
            {
                "title": "7. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** does RVG still need X-rays? Yes, only the receptor changes *(TOP p34)*.
* **Catch question:** which mark lacks a microprocessor? Mark 1 *(TPD4 p118)*.
* **Catch question:** can the sensor be autoclaved? The book mentions only cold sterilization, for the waterproof sensor *(TPD4 p119)*."""
            },
            {
                "title": "8. Must-Draw Diagram: RVG System",
                "content": """Draw the **four components in line**: X-ray set with timer, sensor (screen and CCD), display processing unit with monitor, printer. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "RVG versus Conventional Film (TPD4 p117-120)",
                "headers": ["Feature", "RVG", "Film"],
                "rows": [
                    ["Receptor", "Screen with CCD", "Silver halide emulsion"],
                    ["Dose", "23% of D-speed, 41% of E-speed", "Full"],
                    ["Image", "Instant, can be enhanced", "Delayed, fixed"],
                    ["Resolution", "Up to 9-11 lp/mm", "16-20 lp/mm"],
                    ["In the mouth", "Thick, rigid", "Thin, flexible"]
                ]
            },
            {
                "title": "Mark 1, Mark 2 and Mark 3 (TPD4 p118-119)",
                "headers": ["Feature", "Mark 1", "Mark 2", "Mark 3"],
                "rows": [
                    ["Processing", "Hardware, no microprocessor", "32-bit software-driven", "Stand-alone or PC"],
                    ["Gray levels shown", "256", "64 at first", "Up to 256"],
                    ["Resolution", "5-6; zoom 7-8.5", "ZHR 11", "9 lp/mm"]
                ]
            }
        ],
        "must_draw": "RVG: X-ray set with timer, intraoral sensor, display processing unit, video printer.",
        "viva_questions": [
            "Who invented RVG? (Answer: Dr Francis Mouyen, 1981; commercial in 1989 [TPD4 p118].)",
            "Which other year is printed? (Answer: 1984, in the chapter introduction [TPD4 p117].)",
            "Four components of RVG? (Answer: X-ray set with electronic timer, intraoral sensor, display processing unit, printer [TPD4 p118].)",
            "What is inside the sensor? (Answer: A rare-earth intensifying screen optically coupled to CCDs [TPD4 p119].)",
            "Exposure time and kVp? (Answer: 0.02 second, 70 kVp [TPD4 p119].)",
            "Size of the Mark 1 sensor? (Answer: About 40 x 22 x 14 mm [TPD4 p119].)",
            "Function of the DPU? (Answer: Stores the analog signal and converts it pixel by pixel into gray levels [TPD4 p119].)",
            "How many gray levels? (Answer: Up to 256 [TPD4 p119].)",
            "What is the X-function? (Answer: Gray-window effect; expands 60 of the 256 gray levels [TPD4 p118].)",
            "RVG dose compared with film? (Answer: 23% of D-speed, 41% of E-speed [TPD4 p119].)",
            "Resolution of Mark 3? (Answer: 9 lp/mm [TPD4 p119].)",
            "Resolution in ZHR mode? (Answer: 11 lp/mm [TPD4 p119].)",
            "Use of the millimeter grid? (Answer: Positioning instruments in root canal therapy [TPD4 p118].)",
            "Give three advantages of RVG. (Answer: Less dose, instant image, contrast control [TPD4 p119].)",
            "Give three disadvantages. (Answer: Thick sensor, loss of resolution in the print, cost [TPD4 p120].)"
        ]
    },
    {
        "id": "dx_ch09_advanced_imaging",
        "title": "Advanced Imaging: MRI, Nuclear Imaging, CT, Spiral CT, CBCT and Ultrasound",
        "badge": "Long Essay Model",
        "category": "Diagnosis and Radiology",
        "reading_time": "10 min read",
        "key_points": [
            "CT: basis by Radon, 1917; first clinical unit by GN Hounsfield, 1972 (TPD4 Reference, p121).",
            "Dental CT or Dentascan: Schwartz et al, 1987 (TPD4 p121).",
            "CBCT: cone-shaped beam, single 360 degree scan, 10-70 seconds (TPD4 p121-122).",
            "First CBCT system: NewTom QR DVT 9000 (TPD4 p122).",
            "CBCT in children: TMJ, growth, cleft cases (TPD4 p122).",
            "MRI: no radiation; signal from hydrogen nuclei of water and lipid (TPD4 p120; TOP Reference, p32).",
            "Nuclear imaging: subtle bone fractures; PET with CT for recurrent malignancy (TPD4 p121).",
            "TACT: external root resorption (TOP p32)."
        ],
        "clinical_pearl": "Avoid CT when a conventional radiograph will answer the question (TOP p32).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Discuss cone-beam computed tomography: principle, advantages, disadvantages and uses in dentistry.
* **Short Notes (5 Marks each):** (a) Computed tomography; (b) Newer techniques for radiographic diagnosis (*TOP self-assessment, p35*); (c) MRI; (d) Nuclear imaging.
* **Brief Answers (2 Marks each):** (1) Hounsfield; (2) Dentascan; (3) TACT; (4) Basis images; (5) CBCT uses in pediatric dentistry."""
            },
            {
                "title": "2. Magnetic Resonance Imaging",
                "content": """**Principle** *(TOP p32)*: non-invasive; a strong **static magnetic field, pulsed radio waves and switched gradient fields** create the image. The signal comes mainly from **hydrogen nuclei** of water and lipid molecules.

* **No radiation dose**; can analyze cellular functions in vivo, virtually noninvasively *(TPD4 p120)*.

**Uses**

* Extracranial head and neck; tumors of the skull base, paranasal sinuses, nasopharynx, parapharyngeal space; carcinoma of the oral cavity, pharynx, larynx *(TPD4 p120)*.
* Neoplasms of the jaws, vascular structures, lymph nodes, musculoskeletal system *(TOP p32)*.

**Merit:** superior sensitivity for small lesions, more accurate staging, "narrowing the diagnostic possibilities" *(TPD4 p120)*. **Limit:** cannot distinguish **benign from malignant** neoplasms *(TOP p32)*."""
            },
            {
                "title": "3. Nuclear Imaging",
                "content": """*(TPD4 p120-121)*

* Began in the early **1950s**: radiopharmaceuticals localize radioactive molecules in organs.
* **Bone-seeking** agents show **bone metabolism and blood flow**. A standard radiograph shows only absorption of X-rays.

**Uses**

1. Disease of the oral and maxillofacial region.
2. **PET with CT:** good predictive value for **recurrent malignancy** of the head and neck.
3. Early detection of **subtle fractures** not seen on radiographs.
4. Bone metabolism in the **TMJ**, to assess facial skeletal growth."""
            },
            {
                "title": "4. Computed Tomography",
                "content": """**History** *(TPD4 p121)*: **Radon, 1917**, foundation; **GN Hounsfield, 1972**, first clinical unit, in England.

**Principle** *(TPD4 p121)*: many projections are made; detectors measure **X-ray attenuation** at each; the computer reconstructs a **cross-sectional slice** without superimposition.

**Applications** *(TPD4 p121)*: anatomy and pathology; craniofacial anomalies (diagnosis, planning, follow-up); estimation of bone mass; salivary gland disease; skeletal trauma; implant planning.

**TOP adds** *(p32)*: high resolution; disorders of the **auditory ossicles, neonatal maxillae and TMJ**; position of **supernumerary teeth**; extent of cysts and tumors.

**Disadvantages** *(TPD4 p121)*: high dose compared with plain films; high cost; long acquisition time.

**Spiral CT (SCT), volume acquisition CT** *(TPD4 p121)*

* The patient moves through the X-ray source **while** the source-detector assembly rotates **continuously**: a **spiral** path.
* Short time. Data can be shown as transaxial, multiplanar or **3D** images, with no extra scanning.
* Overlapping reconstruction resolves **small objects** better.

**Dental CT, "Dentascan":** Schwartz et al, **1987**; curved multiplanar reconstructions of the jaw *(TPD4 p121)*.

**TACT, tuned aperture computed tomography** *(TOP p32)*: digital and subtraction radiographs; for **external root resorption**; less superimposition of overlying structures."""
            },
            {
                "title": "5. Cone-Beam CT",
                "content": """> **CBCT:** "an imaging technique consisting of X-ray CT where the X-rays are divergent, forming a cone" *(TPD4 p121)*.

**Pioneers:** Attilio Tacconi, Piero Mozzo, Daniele Godi, Giordano Ronca *(TPD4 p121)*.

**Principle** *(TPD4 p121-122)*

1. 3D cone beam with a **2D area detector**.
2. A **single 360 degree scan**: source and detector move together around the head, held in a head holder.
3. Single projections at set intervals are the **basis images**; the series is the **projection data**.
4. Software (**back-filtered projection**) builds a **3D volume**.
5. Images are shown in the axial, sagittal and coronal planes. Oblique and curved planes are also possible: **multiplanar reformation**.

**Systems** *(TPD4 p122)*: first **NewTom QR DVT 9000** (Verona, Italy; April 2001 as printed); then **3D Accuitomo** (Kyoto, Japan) and **i-CAT** (USA).

| Advantages *(TPD4 p122)* | Disadvantages *(TPD4 p122)* |
| :--- | :--- |
| Well suited to the craniofacial area | More **movement artifacts** |
| Clear images of high contrast structures; very useful for **bone** | No appropriate **bone density** determination |
| Dose close to a film-based periapical survey | Gray levels are not standardized |
| Rapid scan, **10-70 seconds** (printed "see") | |
| Works on a personal computer; chairside display | |
| Low level of metal artifact | |"""
            },
            {
                "title": "6. Uses of CBCT",
                "content": """*(TPD4 p122)*

| Field | Uses |
| :--- | :--- |
| **Pediatric dentistry** | **TMJ evaluation, evaluation of growth, cleft cases** |
| **Implantology** | Osseointegration, quality of bone, relation of the implant, surgical guidance |
| **Maxillofacial surgery** | Tumors, impacted teeth, fractures; relation to nerve canals; cysts; traumatic injuries to teeth |
| **Orthodontics** | Orthognathic surgery planning, cephalometric analysis |
| **Endodontics** | Periapical lesions, identification of canals, endodontic surgery |
| **Periodontology** | Bone lesions and healing |

**Contradiction on one page:** "to determine quality of bone" is listed as a use, while the disadvantages say the gray levels "do not allow for assessment of bone quality" *(p122)*. Safe answer: good for bone **shape and dimensions**, not for true density *(extra)*."""
            },
            {
                "title": "7. Ultrasound",
                "content": """*(TOP p32)*

* **Sound waves** generate the image; common in obstetrics.
* Now used for the **floor of the mouth and salivary glands**.
* No ionizing radiation *(extra)*."""
            },
            {
                "title": "8. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** Radon or Hounsfield? Radon laid the foundation; Hounsfield built the first clinical unit *(TPD4 p121)*.
* **Catch question:** which methods use no X-rays? MRI and ultrasound *(TPD4 p120; TOP p32)*.
* **Catch question:** what are basis images? Single projections taken during the CBCT rotation *(TPD4 p122)*."""
            },
            {
                "title": "9. Must-Draw Diagram: CT versus CBCT",
                "content": """Draw a **fan beam with a detector arc** giving one slice, and a **cone beam with a flat detector** giving a volume in one 360 degree turn. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "CT versus CBCT (TPD4 p121-122)",
                "headers": ["Feature", "CT", "CBCT"],
                "rows": [
                    ["Beam", "Fan shaped (extra)", "Cone shaped"],
                    ["Data", "Slices", "Volume from basis images"],
                    ["Dose", "High", "Near a periapical survey"],
                    ["Time", "Relatively long", "10-70 s"],
                    ["Weak point", "Dose, cost, time", "Movement artifact, bone density"]
                ]
            },
            {
                "title": "Choice of Advanced Imaging (TPD4 p120-122; TOP p32)",
                "headers": ["Method", "Energy", "Best for"],
                "rows": [
                    ["MRI", "Magnetic field, radio waves", "Soft tissue tumors, lymph nodes"],
                    ["Nuclear", "Radiopharmaceutical", "Bone metabolism, subtle fractures"],
                    ["CT", "X-ray", "Craniofacial anomalies, trauma"],
                    ["CBCT", "X-ray, cone beam", "Teeth, jaws, TMJ, clefts"],
                    ["TACT", "X-ray, digital", "External root resorption"],
                    ["Ultrasound", "Sound waves", "Salivary glands, floor of the mouth"]
                ]
            }
        ],
        "must_draw": "CT fan beam giving slices beside CBCT cone beam giving a volume.",
        "viva_questions": [
            "Who laid the foundation of CT? (Answer: Radon, 1917 [TPD4 p121].)",
            "Who developed the first clinical CT unit? (Answer: GN Hounsfield, England, 1972 [TPD4 p121].)",
            "Principle of CT? (Answer: Attenuation is measured in many projections and a computer builds a cross-sectional slice [TPD4 p121].)",
            "Disadvantages of CT? (Answer: High dose, high cost, long acquisition [TPD4 p121].)",
            "What is spiral CT? (Answer: Patient moves through the source while the source-detector assembly rotates continuously [TPD4 p121].)",
            "What is Dentascan? (Answer: Dental CT, Schwartz et al, 1987 [TPD4 p121].)",
            "Define CBCT. (Answer: An imaging technique consisting of X-ray CT where the X-rays are divergent, forming a cone [TPD4 p121].)",
            "CBCT scan time? (Answer: 10-70 seconds [TPD4 p122].)",
            "First CBCT system? (Answer: NewTom QR DVT 9000 [TPD4 p122].)",
            "Uses of CBCT in pediatric dentistry? (Answer: TMJ, growth, cleft cases [TPD4 p122].)",
            "Disadvantages of CBCT? (Answer: Movement artifacts and no reliable bone density [TPD4 p122].)",
            "Source of the MRI signal? (Answer: Hydrogen nuclei of water and lipid molecules [TOP p32].)",
            "One limit of MRI? (Answer: Cannot distinguish benign from malignant neoplasms [TOP p32].)",
            "Use of PET with CT? (Answer: Recurrent malignancies in the head and neck [TPD4 p121].)",
            "What does nuclear bone imaging detect early? (Answer: Subtle bone fractures [TPD4 p121].)",
            "Expand TACT and give its use. (Answer: Tuned aperture computed tomography; external root resorption [TOP p32].)",
            "Dental use of ultrasound? (Answer: Floor of the mouth and salivary glands [TOP p32].)"
        ]
    }
]
