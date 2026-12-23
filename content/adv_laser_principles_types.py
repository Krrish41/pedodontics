# -*- coding: utf-8 -*-
"""
Pedodontics Pro - Section 17: Lasers in Pediatric Dentistry
Chapter 78: Introduction, Principle and Types of Laser
Source: TPD4 Reference Ch 78 (PDF p1003-1011). TOP Reference has no laser chapter.
The 3rd edition (TPD Reference p941-950) was compared: same content, nothing extra.

Essay topics:
1. Laser: Definition, History, Principle, Components and Delivery Systems
2. Laser Tissue Interaction
3. Types of Lasers: Classification and Properties
"""

CHAPTERS = [
    {
        "id": "adv_ch78_principle_components",
        "title": "Laser: Definition, History, Principle, Components and Delivery Systems",
        "badge": "Long Essay Model",
        "category": "Advances and Research",
        "reading_time": "12 min read",
        "key_points": [
            "LASER: Light Amplification by Stimulated Emission of Radiation (TPD4 Reference, p1003).",
            "Bohr: quantum theory, early 1900s. Einstein: stimulated emission, 1916 (TPD4 p1003-1004).",
            "Schawlow and Townes, 1958; Maiman's pulsed ruby laser, 1960 (TPD4 p1003).",
            "Laser light is monochromatic and coherent (TPD4 p1004).",
            "Population inversion is the necessary condition for lasing (TPD4 p1005).",
            "Three parts: active medium, pumping source, optical resonating chamber (TPD4 p1006).",
            "Two delivery systems: flexible hollow waveguide and glass fiberoptic cable (TPD4 p1006).",
            "Dental lasers emit from about 500 nm to 10,600 nm: visible or invisible, but nonionizing (TPD4 p1004)."
        ],
        "clinical_pearl": "With a fiberoptic laser, moving the tip a little away defocuses the beam and covers a wider area, which helps hemostasis. Farther away the energy is lost (TPD4 p1006).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Define laser and give the principle of laser radiation. Describe the components and delivery systems *(TPD4 questionnaire, p1011)*.
* **Short Notes (5 Marks each):** (a) Laser delivery systems *(p1011)*; (b) Components of laser *(p1011)*; (c) Laser emission modes; (d) Stimulated emission.
* **Brief Answers (2 Marks each):** (1) Expand LASER; (2) Population inversion; (3) Monochromatic and coherent; (4) Active medium; (5) First working laser."""
            },
            {
                "title": "2. Definition and History",
                "content": """> **LASER** "is an acronym for Light Amplification by Stimulated Emission of Radiation." *(TPD4 p1003)*

| Who | When | Contribution |
| :--- | :--- | :--- |
| **Bohr** (Danish physicist) | Early 1900s | Theories of quantum mechanics on which lasers rest; first to talk about the concept *(p1003, p1011)* |
| **Albert Einstein** | **1916** | Postulated stimulated emission *(p1004)* |
| **Schawlow and Townes** | **1958** | Discovered LASER *(p1003)* |
| **Maiman**, Hughes Research Laboratories | **1960** | First working laser, a **pulsed ruby** instrument *(p1003)* |
| **Goldman, Stern and Sognnaes** (printed "Stem and Segnnaes") | 1960s | Original dental research *(p1004)* |
| **Vahl** | - | Ruby laser: extensive deep destruction of carious areas, crater formation and melting of dentin *(p1004)* |
| **Kantola** | 1972 *(p1009)* | Experimented with a CO2 laser *(p1004)* |
| **Yamamoto**, Japan | 1974 | First dental report of the neodymium laser on vital oral tissue in animals *(p1010)* |
| **Paghdiwala**, United States | **1988** | First tested the ability of Er:YAG to ablate dental hard tissues *(p1004)* |
| **US FDA** | **May 1997** | Er:YAG (2.94 microns) cleared for marketing *(p1004)* |"""
            },
            {
                "title": "3. Basic Laser Science: the Name Explained",
                "content": """**Light.** A form of electromagnetic energy that exists as a particle and travels in waves at a constant velocity *(TPD4 p1004)*. Two properties separate laser light from ordinary light:

| Property | Meaning |
| :--- | :--- |
| **Monochromatic** | A beam of a single color, sometimes invisible |
| **Coherent** | Waves identical in physical size and shape (same phase, *p1005*) |

**Amplification.** Happens inside the laser *(p1004)*:

* An **optical cavity** is at the center of the device.
* Its core, the **active medium**, is made of chemical elements, molecules or compounds. **Lasers are named after this material.** It can be a container of gas, a crystal or a solid-state semiconductor.
* Around the core is the **excitation source**: a flash lamp strobe, an electrical circuit or an electrical coil. It pumps energy into the medium.
* **Two mirrors**, one at each end and parallel (two polished surfaces in a semiconductor), act as **resonators** and help to **collimate and amplify** the beam.
* A cooling system, focusing lenses and other controls complete the machine.

**Stimulated emission.** An atom that is already energized absorbs one more quantum of energy and releases **two quanta**. They leave as identical photons traveling as a coherent wave, energize more atoms in geometric progression, and so amplify the light.

**Radiation.** Laser light is a specific form of electromagnetic energy. The spectrum runs from gamma rays (about 10^-12 m; the text prints "10-12 m") to radio waves (thousands of meters). Dental lasers lie at about **0.5 micron (500 nm) to 10.6 microns (10,600 nm)**, in the visible or the invisible **nonionizing** portion."""
            },
            {
                "title": "4. Principle of Laser Radiation, Step by Step",
                "content": """*(TPD4 p1005)*

1. Energy is pumped into the medium and atoms rise to the **excited state**.
2. When more atoms are excited than resting, a **population inversion** exists. "This is a necessary condition for lasing."
3. A photon of **exactly the right energy (wavelength)** enters the electromagnetic field of an excited atom.
4. It triggers the decay of the excited electron to the lower energy state **before this happens spontaneously**.
5. The stored energy is released as a **second photon**. The first photon is not absorbed; it goes on to meet another excited atom.
6. The result is **two photons of identical wavelength, traveling in the same direction and oscillating together in phase**.
7. Chain reaction: 2 photons yield 4, 4 yield 8, 8 yield 16 and so on.
8. In a small space, at the speed of light, this gives a **brief, intense flash of monochromatic and coherent light**.

**Condition:** stimulated emission occurs only when the incident photon has exactly the same energy as the released photon."""
            },
            {
                "title": "5. Components of a Laser",
                "content": """*(TPD4 p1006-1007)*

| Part | What it is | What it does |
| :--- | :--- | :--- |
| **Lasing or active medium** | Solid (crystal or semiconductor), liquid or gas | Absorbs energy from an external source through the subatomic configuration of its molecules, and gives off the excess as photons |
| **Energy or pumping source** | Electrical, chemical, thermal or optical energy | Excites (pumps) the atoms to the higher energy levels needed for laser radiation |
| **Optical or resonating chamber** | Cylinder holding the medium, with a **fully reflecting mirror** at one end and a **partially reflecting mirror** at the other, exactly parallel | Photons reflect back and forth and build an intense photoresonance. The partial mirror lets some light escape: it is the **output device** |"""
            },
            {
                "title": "6. Emission Modes",
                "content": """*(TPD4 p1006)*

| Mode | How the energy comes out |
| :--- | :--- |
| **Continuous wave** | One power level continuously, as long as the device is activated |
| **Gated-pulse** | Periodic alternation of the energy being on and off |
| **Free-running pulsed** | Large peak energies for an extremely short time, usually microseconds, followed by a relatively long time with the laser off |

| Mode | Lasers that use it *(TPD4 p1009-1011)* |
| :--- | :--- |
| Continuous or gated-pulse | CO2, argon, diode |
| Free-running pulsed | Nd:YAG, Ho:YAG, Er:YAG, Er-Cr:YSGG |"""
            },
            {
                "title": "7. Delivery Systems",
                "content": """The coherent, collimated beam must reach the tissue in an ergonomic and precise manner *(TPD4 p1006)*.

| Feature | Flexible hollow waveguide | Glass fiberoptic cable |
| :--- | :--- | :--- |
| **Structure** | Tube with an interior mirror finish | Pliant glass fiber in a resilient sheath, **200-1,000 microns** in diameter (the text prints "m") |
| **Path** | Energy is reflected along the tube, exits through a handpiece | Fits snugly in a handpiece; bare end protrudes, or a glass-like tip is attached |
| **Contact** | **Noncontact** | Contact or noncontact, **mostly contact** |
| **Focus** | Focused onto the site from a distance *(p1009)* | Focal point at or near the tip |
| **Drawback** | Loss of tactile sensation *(p1009)* | Somewhat fragile, cannot be bent to a sharp angle |
| **Used by** | CO2 *(p1009)* | Argon, Nd:YAG, Ho:YAG, Er:YAG, Er-Cr:YSGG, diode *(p1010-1011)* |

**Defocusing the fiber:** away from the tissue the beam becomes more divergent.

* **Small distance:** wider area covered, useful for **hemostasis**.
* **Greater distance:** energy dissipates and the beam loses its effectiveness."""
            },
            {
                "title": "8. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** who discovered the laser and who built it? Schawlow and Townes in 1958; Maiman in 1960 *(TPD4 p1003)*.
* **Catch question:** is dental laser light ionizing? No, all of it is nonionizing *(p1004)*.
* **Catch question:** what gives a laser its name? The active medium *(p1004)*.
* **Catch question:** where does the beam leave the chamber? Through the partially reflecting mirror *(p1007)*."""
            },
            {
                "title": "9. Must-Draw Diagram: Laser Chamber and Chain Reaction",
                "content": """Draw the **resonating chamber** with the active medium, pumping source, full mirror, partial mirror and output beam. Beside it draw one photon becoming two, four and eight. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Hollow Waveguide versus Fiberoptic Cable (TPD4 p1006)",
                "headers": ["Feature", "Hollow waveguide", "Fiberoptic cable"],
                "rows": [
                    ["Inside", "Mirror finish", "Glass fiber in a sheath"],
                    ["Contact", "Noncontact", "Usually contact"],
                    ["Tactile sense", "Lost", "Kept in contact mode (extra)"],
                    ["Weakness", "No touch feedback", "Fragile, no sharp bends"],
                    ["Example", "CO2", "Nd:YAG, diode, argon, erbium"]
                ]
            },
            {
                "title": "Laser Light versus Ordinary Light (TPD4 p1004)",
                "headers": ["Feature", "Laser", "Ordinary light"],
                "rows": [
                    ["Color", "Single (monochromatic)", "Many wavelengths (extra)"],
                    ["Waves", "Coherent, in phase", "Not in phase (extra)"],
                    ["Beam", "Collimated", "Spreads in all directions (extra)"]
                ]
            }
        ],
        "must_draw": "Laser resonating chamber with active medium, pumping source and two mirrors, and the photon chain reaction.",
        "viva_questions": [
            "Expand LASER. (Answer: Light Amplification by Stimulated Emission of Radiation [TPD4 p1003].)",
            "Who built the first working laser? (Answer: Maiman, a pulsed ruby laser, 1960 [TPD4 p1003].)",
            "Who postulated stimulated emission? (Answer: Albert Einstein, 1916 [TPD4 p1004].)",
            "Two properties of laser light? (Answer: Monochromatic and coherent [TPD4 p1004].)",
            "What is the active medium? (Answer: The gas, crystal, liquid or semiconductor that gives off photons; it names the laser [TPD4 p1004, p1006].)",
            "What is population inversion? (Answer: More atoms in the excited than in the resting state; necessary for lasing [TPD4 p1005].)",
            "Three components of a laser? (Answer: Active medium, pumping source, resonating chamber [TPD4 p1006].)",
            "Forms of pumping energy? (Answer: Electrical, chemical, thermal or optical [TPD4 p1006].)",
            "What do the two mirrors do? (Answer: Reflect photons back and forth, collimate and amplify; the partial mirror lets the beam out [TPD4 p1004, p1007].)",
            "Three emission modes? (Answer: Continuous wave, gated-pulse, free-running pulsed [TPD4 p1006].)",
            "Two delivery systems? (Answer: Flexible hollow waveguide and glass fiberoptic cable [TPD4 p1006].)",
            "Range of dental laser wavelengths? (Answer: About 500 nm to 10,600 nm [TPD4 p1004].)",
            "Why defocus the beam slightly? (Answer: It covers a wider area and helps hemostasis [TPD4 p1006].)",
            "When was Er:YAG cleared by the FDA? (Answer: May 1997 [TPD4 p1004].)"
        ]
    },
    {
        "id": "adv_ch78_tissue_interaction",
        "title": "Laser Tissue Interaction",
        "badge": "Short Note Model",
        "category": "Advances and Research",
        "reading_time": "9 min read",
        "key_points": [
            "Four interactions of light with tissue: absorption, transmission, scattering, reflection (TPD4 Reference, p1007).",
            "They depend on the optical properties of the tissue and the wavelength (TPD4 p1007).",
            "Absorption is the usual desirable effect (TPD4 p1007).",
            "Short wavelengths, 500-1,000 nm: absorbed by pigmented tissue. Longer: by water and hydroxyapatite (TPD4 p1007).",
            "Four tissue effects: photochemical, photothermal, photomechanical, photoelectrical (TPD4 p1008).",
            "Heat ladder: 60 C coagulation, 100 C vaporization, 150 C carbonization, 300 C melting (TPD4 p1008).",
            "Reflected beams can injure the eyes; some keep their energy beyond 3 m (TPD4 p1007)."
        ],
        "clinical_pearl": "In a wet field choose Nd:YAG, because water is relatively transparent to it. CO2 is less effective there because saliva and tissue fluid absorb it (TPD4 p1007).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Explain laser tissue interactions *(TPD4 questionnaire, p1011)*.
* **Short Notes (5 Marks each):** (a) Absorption of laser energy; (b) Photothermal and photochemical effects; (c) Transmission and reflection.
* **Brief Answers (2 Marks each):** (1) Chromophore; (2) Photoacoustic effect; (3) Photoplasmolysis; (4) Scattering; (5) Danger of reflection."""
            },
            {
                "title": "2. Governing Principle",
                "content": """* The effect of a laser on tissue is what happens when **radiant light energy reacts with matter** *(TPD4 p1007)*.
* Light energy can have **four different interactions** with the target. They depend on the **optical properties of the tissue** and the **wavelength** used.
* Knowing the biology of the tissue and the physics of the light lets the clinician **control the outcome**."""
            },
            {
                "title": "3. The Four Interactions of Light",
                "content": """*(TPD4 p1007-1008)*

| Interaction | What happens | Clinical meaning |
| :--- | :--- | :--- |
| **Absorption** | Intended target takes up the energy | "This effect is the usual desirable effect". Amount depends on pigmentation, water content, wavelength and emission mode |
| **Transmission** | Energy passes directly through with **no effect on the target tissue** | Highly dependent on wavelength. Nd:YAG passes through lens, iris, cornea, anterior and posterior chambers, vitreous and aqueous humors, yet is easily absorbed by the **retina** |
| **Scattering** | Energy is weakened, possibly with no useful biologic effect | Heat may pass to adjacent tissue and cause **unwanted thermal damage**. Beams deflected in different directions help the **curing of composite resins** |
| **Reflection** | Beam redirects itself off the surface with no effect on the target | May stay collimated in a narrow beam or become diffuse. **Dangerous to eyes: a major safety concern**. Some lasers keep adequate energy at more than **3 m** |"""
            },
            {
                "title": "4. Who Absorbs Which Laser",
                "content": """*(TPD4 p1007, p1009-1011)*

| Laser | Absorbed by | Note |
| :--- | :--- | :--- |
| **Argon** | High affinity for **melanin and hemoglobin** | Soft tissue; 514 nm peaks in red pigment |
| **Diode and Nd:YAG** | High affinity for **melanin**, less for hemoglobin | Diode poorly absorbed by tooth structure |
| **KTP** | Hemoglobin and melanin | Penetrates 1-3 mm |
| **Erbium** | **Hydroxyapatite and water** | Hard tissue |
| **CO2** | **Water**; greatest affinity for tooth structure | Absorbed at the outer surface, so little energy reaches adjacent tissue |

**Rule:** about **500-1,000 nm** goes to pigment; **longer wavelengths** go to water and hydroxyapatite.

**Water:** relatively transparent to Nd:YAG. An Nd:YAG laser works better where it is difficult to keep dry; a CO2 laser is less effective because of absorption by saliva, water and tissue fluids."""
            },
            {
                "title": "5. The Four Tissue Effects",
                "content": """*(Table of tissue interactions, TPD4 p1008)*

| Effect | Mechanism |
| :--- | :--- |
| **Photochemical** | Specific wavelengths are absorbed by **naturally occurring chromophores**, which induce biochemical reactions at the cellular level. Derivatives of chromophores, or dyes, serve as **photosensitizers** for diagnosis and therapy |
| **Photothermal** | Radiant light energy is absorbed and transformed into **heat**, which produces the tissue effect |
| **Photomechanical** | **Photodisruption or photodissociation:** breaking apart of structures by laser light. **Photoacoustic:** removal of tissue with shock wave generation |
| **Photoelectrical** | **Photoplasmolysis:** removal of tissue by the formation of electrically charged ions and particles in a semi-gaseous high-energy state |

**Thermal interaction** revolves around the **water content** of the tissue and its **temperature rise** *(p1007)*.

| Temperature | Tissue change *(Fig. 78.5, p1008)* |
| :--- | :--- |
| **37 C** | Normal |
| **45 C** | Hyperthermia |
| **50 C** | Reduction in enzyme activity, cell immobility |
| **60 C** | Denaturation of proteins and collagens; **coagulation** |
| **80 C** | Permeabilization of membranes |
| **100 C** | **Vaporization**, thermal decomposition (ablation) |
| **150 C** | **Carbonization** |
| **300 C** | **Melting** |"""
            },
            {
                "title": "6. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** which interaction do we want? Absorption *(TPD4 p1007)*.
* **Catch question:** which interaction cures composite? Scattering helps it *(p1007)*.
* **Catch question:** why goggles for Nd:YAG? It passes through the front of the eye and is absorbed by the retina *(p1008; eye protection, p1020)*."""
            },
            {
                "title": "7. Must-Draw Diagram: Four Interactions",
                "content": """Draw a **block of tissue with four beams**: one stopping inside (absorption), one passing through (transmission), one spreading (scattering) and one bouncing off (reflection). View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Shorter versus Longer Wavelengths (TPD4 p1007)",
                "headers": ["Feature", "About 500-1,000 nm", "Longer"],
                "rows": [
                    ["Absorbed by", "Pigmented tissue", "Water, hydroxyapatite"],
                    ["Examples", "Argon, diode", "Erbium, CO2"],
                    ["Main field", "Soft tissue", "Erbium: hard tissue; CO2: soft tissue"]
                ]
            },
            {
                "title": "Nd:YAG versus CO2 in a Wet Field (TPD4 p1007)",
                "headers": ["Feature", "Nd:YAG", "CO2"],
                "rows": [
                    ["Water", "Relatively transparent", "Absorbs readily"],
                    ["Wet field", "Works better", "Less effective"],
                    ["Energy to deeper tissue", "Transmitted", "Little"]
                ]
            }
        ],
        "must_draw": "Tissue block with beams showing absorption, transmission, scattering and reflection.",
        "viva_questions": [
            "Four laser tissue interactions? (Answer: Absorption, transmission, scattering, reflection [TPD4 p1007].)",
            "On what do they depend? (Answer: Optical properties of the tissue and the wavelength [TPD4 p1007].)",
            "Which is the desirable one? (Answer: Absorption [TPD4 p1007].)",
            "What absorbs 500-1,000 nm light? (Answer: Pigmented tissue [TPD4 p1007].)",
            "What absorbs erbium light? (Answer: Hydroxyapatite and water [TPD4 p1007].)",
            "What has high affinity for argon? (Answer: Melanin and hemoglobin [TPD4 p1007].)",
            "Why is CO2 less effective in a wet field? (Answer: Saliva, water and tissue fluids absorb it [TPD4 p1007].)",
            "Harm from scattering? (Answer: Heat transfer and thermal damage to adjacent tissue [TPD4 p1007].)",
            "Use of scattering? (Answer: Helps cure composite resins [TPD4 p1007].)",
            "Why is reflection dangerous? (Answer: Energy may reach an unintended target such as the eye, even beyond 3 m [TPD4 p1007].)",
            "What is a photothermal effect? (Answer: Light energy absorbed and turned into heat [TPD4 p1008].)",
            "At what temperature do proteins coagulate, and tissue vaporize? (Answer: 60 C and 100 C [TPD4 p1008].)",
            "What is a photoacoustic effect?(Answer: Removal of tissue with shock wave generation [TPD4 p1008].)",
            "What is photoplasmolysis? (Answer: Removal of tissue by forming charged ions in a semi-gaseous high-energy state [TPD4 p1008].)",
            "Which eye tissue absorbs Nd:YAG? (Answer: The retina [TPD4 p1008].)"
        ]
    },
    {
        "id": "adv_ch78_types_of_lasers",
        "title": "Types of Lasers: Classification, Wavelengths and Properties",
        "badge": "Long Essay Model",
        "category": "Advances and Research",
        "reading_time": "14 min read",
        "key_points": [
            "Classified by wavelength (hard, soft), active medium and emission (visible, invisible) (TPD4 Reference, p1008-1009).",
            "Argon 488 nm blue and 514 nm blue-green; 488 nm activates camphorquinone (TPD4 p1009-1010).",
            "KTP 532 nm: frequency doubled Nd:YAG (TPD4 p1010).",
            "Nd:YAG 1,064 nm: first laser designed exclusively for dentistry, largest market share (TPD4 p1010).",
            "Er:YAG 2,940 nm; Er-Cr:YSGG 2,780 nm (p1009) or 2,790 nm (p1010): caries removal and tooth preparation.",
            "CO2 10,600 nm: rapid soft tissue remover, hollow waveguide, noncontact (TPD4 p1009).",
            "Diode 800-980 nm: smallest, portable, lowest priced; soft tissue (TPD4 p1011).",
            "Soft lasers: under about 450 nm, cold thermal, healing and analgesia (TPD4 p1008)."
        ],
        "clinical_pearl": "Erbium lasers remove caries in preference to sound tooth because carious tissue holds more water (TPD4 p1011).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Classify and compare lasers *(TPD4 questionnaire, p1011)*.
* **Short Notes (5 Marks each):** (a) CO2 laser; (b) Argon laser; (c) Nd:YAG laser; (d) Erbium lasers; (e) Diode laser; (f) Hard and soft lasers.
* **Brief Answers (2 Marks each):** (1) KTP laser; (2) Excimer; (3) Ho:YAG; (4) Wavelength of Er:YAG; (5) Laser that activates camphorquinone."""
            },
            {
                "title": "2. Classification",
                "content": """**Based on wavelength** *(TPD4 p1008)*

| Type | Description |
| :--- | :--- |
| **Hard lasers** | Longer wavelength; **thermal effect** that cuts tissue by coagulation, vaporization and carbonization. Surgical soft tissue application |
| **Soft or low level lasers** | "cold thermal low-energy wavelengths of less than about 450 nm". Believed to stimulate circulation and cellular activity: anti-inflammatory, vascular, muscle relaxation, analgesia, tissue healing |

**Based on active lasing medium** *(p1009)*: CO2, argon, Nd:YAG, potassium titanyl phosphate (KTP), helium-neon (He-Ne), ruby, Er:YAG, Er-Cr:YSGG.

**Based on emission** *(p1009)*

| Visible light | Invisible (near, middle and far infrared) |
| :--- | :--- |
| Argon blue **488 nm** | Diode |
| Argon blue-green **514 nm** | Er-Cr:YSGG **2,780 nm** |
| KTP **532 nm** | Er:YAG **2,940 nm** |
| Red nonsurgical **635 nm** | CO2 **10,600 nm** |

**[NOTE]** The p1009 list puts Nd:YAG under visible light, but p1010 of the same chapter places its 1,064 nm in the near-infrared **invisible** part. Write invisible. Likewise the red nonsurgical 635 nm beam does not fit "less than about 450 nm" for soft lasers; the book gives both."""
            },
            {
                "title": "3. Lasers and Their Properties (Table)",
                "content": """*(TPD4 p1009)*

| Laser | Wavelength | Waveform | Applications |
| :--- | :--- | :--- | :--- |
| **Carbon dioxide** | 10.6 microns | Gated (interrupted) or continuous | Soft tissue incision and ablation; de-epithelialization of gingiva during periodontal regenerative procedures |
| **Nd:YAG** | 1.064 microns | Pulsed | Soft tissue incision and ablation; incipient caries removal |
| **Er:YAG** | 2.94 microns | Pulsed | Caries removal; cavity preparation in enamel and dentin; FDA clearance for cementum and bone; root canal preparation |
| **Er-Cr:YSGG** | 2.78 microns | Pulsed | Enamel etching; caries removal; cavity preparation; cutting bone in vitro with no burning, melting or change in the calcium:phosphorus ratio; root canal preparation |
| **Argon** | 457-502 nm | Pulsed or continuous | Curing resins; soft tissue incision and ablation; bleaching |
| **Ho:YAG** | 2.1 microns | Pulsed | Soft tissue incision and ablation |
| **Gallium-arsenide (diode)** | 904 nm | Pulsed or continuous | Soft tissue incision and ablation |

YSGG is printed yttrium-**selenium**-gallium-garnet on p1009 and yttrium-**scandium**-gallium-garnet on p1010; scandium is the element in the crystal (extra). The argon range 457-502 nm in the table does not include the 514 nm line described in the text."""
            },
            {
                "title": "4. Carbon Dioxide Laser",
                "content": """*(TPD4 p1009)*

* **History:** Stern (UCLA) and Lobene (Forsyth Dental Center, Boston) turned to it because 10.6 microns is well absorbed by enamel. SEM, X-ray diffraction and electron probe microanalysis showed the chemical and physical changes in enamel and dentin **(Kantola 1972)**.
* It made enamel **resistant to acid penetration**, but sealing pits and fissures and fusing hydroxyapatite to enamel **failed** because surface temperatures were excessively high.
* **Melcer** and others vaporized caries successfully in over **1,000 patients**.
* **Medium and mode:** gas; continuous or gated-pulse; hollow tube-like waveguide with handpiece; **noncontact**.
* **Place in spectrum:** 10,600 nm, end of the mid-infrared invisible nonionizing portion (the p1009 emission list says near, middle and far infrared).
* **Absorption:** well by water; **highest in hydroxyapatite of any dental laser, about 1,000 times the erbium series**.

| Advantages | Disadvantage |
| :--- | :--- |
| Rapid soft tissue remover; shallow penetration, important in mucosal lesions; cuts **dense fibrous tissue**; large lesions with a simple back-and-forth motion | **Loss of tactile sensation**, though ablation can be precise with careful technique |"""
            },
            {
                "title": "5. Argon and KTP Lasers",
                "content": """**Argon** *(TPD4 p1010)*

* Rare gas ion laser; several watts of continuous output in the visible green and blue.
* Fiberoptic; continuous-wave and gated-pulse. The short wavelength can be focused to an **extremely small spot**.

| Emission | Use |
| :--- | :--- |
| **488 nm, blue** | Exactly the wavelength that activates **camphorquinone**, the commonest photoinitiator in light-cured composite |
| **514 nm, blue-green** | Peak absorption in **red pigment**: hemoglobin, hemosiderin, melanin. Excellent **hemostasis**, used in contact. Acute inflammatory periodontal disease and vascular lesions such as **hemangioma** |

* Other uses: excitation of tissue fluorescence, diagnostic measurements, polymerization and stereolithography.

**Potassium titanyl phosphate (KTP)** *(p1010)*

* A **frequency doubled Nd:YAG** laser: the beam passes through a potassium-titanyl-phosphate crystal and becomes a **532 nm visible green** beam.
* Absorbed by hemoglobin and melanin; tissue penetration **1-3 mm**."""
            },
            {
                "title": "6. Neodymium and Holmium Lasers",
                "content": """**Nd:YAG** *(TPD4 p1010)*

* First dental report: **Yamamoto, Japan, 1974**, on vital oral tissue in animals. He found it effective in **inhibiting incipient caries** in vitro and in vivo.
* Solid crystal of yttrium-aluminum-garnet **doped with neodymium**; fiberoptic; free-running pulsed; mostly contact.
* **First laser designed exclusively for dentistry; largest market share.**
* **1,064 nm**, near-infrared, invisible, nonionizing. Highly absorbed by pigmented tissue and about **10,000 times more absorbed by water than argon**.

**Ho:YAG** *(p1010)*

* Man-made, holmium doped crystal rod of yttrium, aluminum and garnet. Erbium and thulium improve the efficiency of its optical pumping.
* **2,120 nm** (2.1 microns), mid-infrared. Energy source: high intensity flash lamp. Pulse of **250 microseconds**.
* Fiberoptic (quartz). One bullet says free-running pulsed **in contact**, the next says **noncontact** free beam: both are printed."""
            },
            {
                "title": "7. Erbium Lasers",
                "content": """*(TPD4 p1010-1011)*

| Feature | Er:YAG | Er-Cr:YSGG |
| :--- | :--- | :--- |
| **Medium** | Yttrium-aluminum-garnet with erbium | Yttrium-scandium-gallium-garnet doped with erbium and chromium |
| **Wavelength** | **2,940 nm** | **2,790 nm** (p1010); **2,780 nm** (p1009) |

* Er:YAG is a **4 level energy system** whose lower level has a long lifetime. Erbium ions accumulate there and interrupt the population inversion, which **limits it to pulsed operation**.
* **Both:** fiberoptic, free-running pulsed. Fibers are **air-cooled** and of larger diameter, so less flexible. A handpiece and small glass tips concentrate the energy to about **0.5 mm** (the text prints "0.5 m").
* **Ideal for caries removal and tooth preparation with a water spray.** Sound tooth is better preserved because caries has more water.
* **Advantage in restorative dentistry:** a lesion close to the gingiva can be treated and the soft tissue recontoured with the same instrument."""
            },
            {
                "title": "8. Diode, Ruby and Excimer Lasers",
                "content": """**Diode** *(TPD4 p1011)*

* Solid-state semiconductor of **aluminum, gallium and arsenide**; turns electric energy into light energy.
* About **800-980 nm**, beginning of near-infrared (the p1009 table gives 904 nm for gallium-arsenide).
* Fiberoptic; continuous-wave and gated-pulse; ordinarily contact.
* **Poorly absorbed by tooth**, so soft tissue surgery is safe close to enamel, dentin and cementum.
* Cutting and coagulating gingiva and mucosa, soft tissue curettage, sulcular debridement.
* **Chief advantage: small size.** Portable, compact, minimum setup time, **lowest priced**.

**Ruby** *(p1010)*: first laser developed, by Maiman in 1960; solid state, optically pumped, visible range. **Taylor** first reported its histologic effects on the pulp.

**Excimer** *(p1010)*: a molecule of a **halogen atom combined with a noble gas atom**, existing only while the atoms are excited and ionized. After emitting radiation it decomposes to its atoms in their ground states. Lifetime in nanoseconds; 2 level energy system. The **XeCl** laser can deliver **180 mJ in a 30 ns pulse**.

**He-Ne:** named in the list only *(p1009)*."""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** which laser cures composite? Argon at 488 nm *(TPD4 p1010)*.
* **Catch question:** which laser is the cheapest? Diode *(p1011)*.
* **Catch question:** diode for hard tissue? The text says it is poorly absorbed by tooth and is a soft tissue laser *(p1011)*, but the Points to Remember say "both for hard and soft tissues" *(p1011)*. Answer: a soft tissue laser.
* **Catch question:** why is CO2 kept off teeth although hydroxyapatite absorbs it best? Excessively high surface temperatures *(p1009)*."""
            },
            {
                "title": "10. Must-Draw Diagram: Wavelength Scale",
                "content": """Draw a **horizontal scale from 400 nm to 10,600 nm** with each laser marked, the visible part on the left and what absorbs each group below. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Hard versus Soft Lasers (TPD4 p1008)",
                "headers": ["Feature", "Hard", "Soft (low level)"],
                "rows": [
                    ["Wavelength", "Longer", "Less than about 450 nm"],
                    ["Effect", "Thermal: cuts", "Cold thermal: stimulates"],
                    ["Action", "Coagulation, vaporization, carbonization", "Circulation, cell activity"],
                    ["Use", "Soft tissue surgery", "Pain relief, healing, inflammation"]
                ]
            },
            {
                "title": "CO2 versus Erbium versus Diode (TPD4 p1009-1011)",
                "headers": ["Feature", "CO2", "Erbium", "Diode"],
                "rows": [
                    ["Wavelength", "10,600 nm", "2,780-2,940 nm", "800-980 nm"],
                    ["Medium", "Gas", "Crystal", "Semiconductor"],
                    ["Delivery", "Hollow waveguide", "Fiberoptic, air-cooled", "Fiberoptic"],
                    ["Mode", "Continuous, gated", "Free-running pulsed", "Continuous, gated"],
                    ["Best for", "Dense soft tissue", "Caries, cavity preparation", "Gingiva, curettage"]
                ]
            }
        ],
        "must_draw": "Wavelength scale from 488 nm to 10,600 nm with each dental laser and its absorbing tissue.",
        "viva_questions": [
            "Three bases for classifying lasers? (Answer: Wavelength, active medium, emission [TPD4 p1008-1009].)",
            "What are hard lasers? (Answer: Longer wavelength lasers with a thermal, cutting effect [TPD4 p1008].)",
            "Effects of soft lasers? (Answer: Anti-inflammatory, vascular, muscle relaxation, analgesia, healing [TPD4 p1008].)",
            "Wavelength of CO2 laser? (Answer: 10,600 nm or 10.6 microns [TPD4 p1009].)",
            "Wavelength of Nd:YAG? (Answer: 1,064 nm [TPD4 p1010].)",
            "Wavelength of Er:YAG? (Answer: 2,940 nm [TPD4 p1009-1010].)",
            "Two argon wavelengths? (Answer: 488 nm blue and 514 nm blue-green [TPD4 p1010].)",
            "Why does argon cure composite? (Answer: 488 nm activates camphorquinone [TPD4 p1010].)",
            "What is a KTP laser? (Answer: Frequency doubled Nd:YAG giving 532 nm green light [TPD4 p1010].)",
            "First laser designed only for dentistry? (Answer: Nd:YAG [TPD4 p1010].)",
            "Which laser is best for caries removal? (Answer: Erbium, with a water spray [TPD4 p1011].)",
            "Disadvantage of CO2? (Answer: Loss of tactile sensation [TPD4 p1009].)",
            "Chief advantage of the diode? (Answer: Small, portable and lowest priced [TPD4 p1011].)",
            "Medium of a diode laser? (Answer: Aluminum, gallium and arsenide semiconductor [TPD4 p1011].)",
            "What is an excimer? (Answer: A halogen atom combined with a noble gas atom, existing only when excited [TPD4 p1010].)",
            "Why is Er:YAG only pulsed? (Answer: Ions accumulate in the long-lived lower level and interrupt population inversion [TPD4 p1010].)"
        ]
    }
]
