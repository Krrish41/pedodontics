# -*- coding: utf-8 -*-
"""
Pedodontics Pro - Section 10: Pediatric Endodontics
Chapter 52: Diagnostic Pulp Testing
Sources: TPD4 Reference (4th edition) Ch 52 (PDF p664-674) merged with the pulp testing part of TOP
Reference 8.1 (PDF p339-341; Table 8.2 read from the page image). The 3rd edition (TPD Reference, PDF
p623-632) has nothing that the 4th lacks; the two 2015 studies and topic 5 are new in the 4th.

Essay topics:
1. Classification of Pulp Tests and Thermal Tests
2. Electric Pulp Testing
3. Vitality Tests and Experimental Tests
4. Limitations of Pulp Testing, with Children
5. Recent Developments in Pulp Testing
"""

CHAPTERS = [
    {
        "id": "pulp_ch52_classification_thermal",
        "title": "Pulp Testing: Classification and Thermal Tests",
        "badge": "Long Essay Model",
        "category": "Pulp Therapy",
        "reading_time": "13 min read",
        "key_points": [
            "Vitality = blood supply; sensibility = nerve response; sensitivity = over-responsive pulp (TPD4 Reference, p664).",
            "Thermal and electric tests are sensibility tests, not vitality tests (TPD4 p664).",
            "Thermal test first reported by Jack, 1899 (TPD4 p665).",
            "Normal and reversible: pain subsides in 1 to 2 seconds; irreversible: lingers for several seconds (TPD4 p665).",
            "Cold is more reliable than heat, and the colder the better (TPD4 p665).",
            "Ice for 5 seconds on the facial surface; heat for no more than 5 seconds (TPD4 p665-666).",
            "Heat needs a lubricant; it stimulates A delta, then C fibers (TPD4 p666)."
        ],
        "clinical_pearl": "A tooth that answers cold has a live nerve; you only assume that it has blood. A traumatized tooth may have blood and no answer (TPD4 p664).",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Define and classify pulp testing (*TPD4 questionnaire, p673*). Describe thermal tests in detail.
* **Short Notes (5 Marks each):** (a) Write a note on thermal tests of pulp vitality (*TPD4 questionnaire, p673*); (b) Cold tests; (c) Carbon dioxide snow; (d) Conventional pulp testing methods.
* **Brief Answers (2 Marks each):** (1) Sensibility versus sensitivity; (2) Hydrodynamic forces; (3) DDM; (4) Odontotest; (5) Dangers of the heat test.

### Definitions (TPD4 Reference, p664)

* **Dental pulp tests:** "Dental pulp tests are investigations that provide valuable diagnostic and treatment planning information to the dental clinician."
* **Pulp vitality testing:** "Assessment of the pulp's blood supply."
* **Pulp sensibility testing:** "Assessment of the pulp's sensory response."
* **Sensibility:** "Sensibility is defined as the ability to respond to a stimulus"
* **Pulp sensitivity:** "Condition of the pulp being very responsive to a stimulus.\""""
            },
            {
                "title": "2. Classification of Pulp Tests",
                "content": """### By the Component Tested (TPD4 Reference, p664)

| Group | Tests | Point |
| :--- | :--- | :--- |
| **Vitality** (blood supply) | Laser Doppler, pulse oximeter | A pulp may have blood but **no nerve response**, as in a recently traumatized tooth |
| **Sensibility** (nerve supply) | Thermal, electric | Do not detect or measure blood supply |
| **Sensitivity** | Thermal and electric, when used to find **pulpitis** | Such teeth respond more than normal |

### Whole Chapter at a Glance (TPD4 p664-673)

1. **Thermal:** cold (ice, refrigerant spray, carbon dioxide snow); heat.
2. **Electric pulp test.**
3. **Vitality tests:** laser Doppler flowmetry, pulse oximetry.
4. **Experimental noninvasive:** transmitted laser light, transillumination, ultraviolet photography, surface temperature, photoplethysmography, thermography, transmitted light photoplethysmography, dual wavelength spectrometry, Hughes Probeye camera.
5. **Experimental invasive:** test cavity, anesthetic testing, pulp hemogram.
6. **Recent developments (p672-673):** interleukins, gas desaturation, thermographic imaging, optical reflection vitalometry, cholesteric liquid crystals, color power Doppler, radiolabeled microspheres, xenon 133.

### Conventional Methods, Table 8.2 (TOP Reference, p340, read from page image)

| Method | Technique or material | Interpretation |
| :--- | :--- | :--- |
| **Thermal** (cold, heat) | Ethyl chloride, ice, air blast, hot water, heated gutta percha (to locate the symptomatic tooth) | **Lingering pain:** irreversible pulpitis. **Hypersensitivity or subsiding pain:** reversible pulpitis |
| **Electric** | Instrument such as the **odontometer** | **Higher current** needed: nonvital or chronic inflammation. **Lower current:** acute pulpitis. Unreliable in children, recently traumatized teeth, multirooted teeth |
| **Percussion** | Vertical | Apical periodontitis (irreversible pulpitis if due to caries) |
| | Lateral | Lateral periodontal space inflammation |
| **Radiograph** | IOPA | Furcation involvement; thickened ligament space means periapical infection, usually with irreversible pulpitis |"""
            },
            {
                "title": "3. Reading the Response",
                "content": """### Three Types of Response to Sensibility Tests (TPD4 Reference, p664)

1. **Normal:** responds, not exaggerated, does **not linger**.
2. **Pulpitis:** exaggerated and painful. **Mild and short:** reversible. **Severe and lingering:** irreversible.
3. **No response:** likely **necrosis**, a pulpless tooth, or previous root canal therapy.

### Responses to Thermal Test (TPD4 p665, box)

| Response | Diagnosis |
| :--- | :--- |
| No response | **Nonvital pulp** |
| Mild to moderate pain, subsides in **1 to 2 seconds** | **Normal** |
| Strong, momentary pain, subsides in **1 to 2 seconds** | **Reversible pulpitis** |
| Moderate to strong pain that **lingers for several seconds** after removal | **Irreversible pulpitis** |"""
            },
            {
                "title": "4. Cold Tests: Principle and Value",
                "content": """*(TPD4 Reference, p665)*

* **History:** thermal tests first reported by **Jack in 1899**. Agents raise or lower the temperature and stimulate the pulp by thermal conduction.
* **Principle:** cold **contracts the dentinal fluid**, causing a rapid **outward flow** in patent tubules. These **hydrodynamic forces** act on the A delta nerve fibers (symbol misprinted) in the pulp-dentine complex: a **sharp sensation** lasting as long as the test.
* Use it **with an electric pulp tester**, so that one verifies the other.
* A **mature, nontraumatized** tooth that answers **neither** test may be considered **nonvital**.
* **Multirooted teeth** may respond even if only one root has vital pulp.
* Cold alone may separate **reversible from irreversible pulpitis**.
* Cold is **more reliable than heat**; the **colder** the stimulus, the better the assessment."""
            },
            {
                "title": "5. Cold Agents and Technique",
                "content": """*(TPD4 Reference, p665-666, Figs 52.1 and 52.2)*

| Agent | How it is used | Remarks |
| :--- | :--- | :--- |
| **Ice** | Frozen in empty **local anesthetic cartridges** to make pencil sticks; applied for **5 seconds** on the **facial** surface | Simplest, almost no cost. Less effective |
| **Refrigerant spray** | On a **cotton pellet** as carrier, as described by **Jones** | Easy storage, cheap, widely used. Responses faster by **1 to 3 seconds** |
| **Carbon dioxide snow (dry ice)** | Liquid carbon dioxide forced through a small orifice in the **Odontotest**; collected as a **pencil stick**, applied to one tooth at a time with the plunger | Effective, superior to ice and ethyl chloride |

### Refrigerants

* **Ethyl chloride:** traditional, now superseded.
* **Dichlorodifluoromethane (DDM):** more effective, but a **chlorofluorocarbon**; less used because of **ozone** depletion.
* **Replacements:** tetrafluoroethane (TFE), or a propane, butane and isobutane mixture in a pressurized can (Endo Frost)."""
            },
            {
                "title": "6. Heat Test",
                "content": """*(TPD4 Reference, p666, Fig 52.3)*

**Methods**

1. **Gutta-percha sticks** or **compound** heated to melting temperature, applied to the tooth **with a lubricant** so that they can be removed.
2. Heated **ball-ended metal instrument** placed near the tooth **without touching** it.
3. Battery powered controlled heating instrument such as **Touch n' Heat**.

**Limits**

* Difficult on **posterior teeth** because of limited access.
* Excessive heating may **damage the pulp**.
* Prolonged heat gives **biphasic** stimulation: **A delta** fibers first, then pulpal **C fibers**, which may leave a lingering pain. So apply heat for **no more than 5 seconds**."""
            },
            {
                "title": "7. Safety of Thermal Tests",
                "content": """*(TPD4 Reference, p668)*

| Test | Concern | Evidence |
| :--- | :--- | :--- |
| **Heat** | Melting gutta-percha is about **78 to 150 degrees C** | **Zach:** a rise of **11 degrees C** during restorative procedures without cooling can harm the pulp. **Fuss:** gutta-percha for less than 5 seconds raised pulp temperature by **less than 2 degrees C**, unlikely to cause damage |
| **Cold** | Possible enamel cracks | **Lutz:** cracks from direct carbon dioxide snow contact. **Peters, and Fuss:** concerns insignificant |"""
            },
            {
                "title": "8. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Vitality is blood, sensibility is nerve** *(TPD4 p664)*.
* **Catch question:** normal and reversible pulpitis both stop in 1 to 2 seconds. What differs? The **strength** of the pain *(TPD4 p665)*.
* **Catch question:** which carrier for a refrigerant spray? A **cotton pellet** *(TPD4 p666)*.
* **5 seconds** for ice, and **5 seconds at most** for heat *(TPD4 p665-666)*."""
            },
            {
                "title": "9. Must-Draw Diagram: Thermal Response Chart",
                "content": """Draw **four curves** of pain against time: none, normal, reversible and irreversible, with the stimulus marked; and a small sketch of an **ice stick on a facial surface**. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Cold Test versus Heat Test (TPD4 p665-666)",
                "headers": ["Feature", "Cold", "Heat"],
                "rows": [
                    ["Reliability", "More reliable", "Less reliable"],
                    ["Agents", "Ice, refrigerant spray, carbon dioxide snow", "Gutta-percha, compound, ball-ended instrument, Touch n' Heat"],
                    ["Fibers", "A delta", "A delta, then C if prolonged"],
                    ["Time", "Ice for 5 seconds", "Not more than 5 seconds"],
                    ["Danger", "Enamel cracks, thought insignificant", "Pulp damage"]
                ]
            },
            {
                "title": "Vitality, Sensibility and Sensitivity (TPD4 p664)",
                "headers": ["Feature", "Vitality", "Sensibility", "Sensitivity"],
                "rows": [
                    ["Meaning", "Blood supply", "Ability to respond to a stimulus", "Very responsive to a stimulus"],
                    ["Tests", "Laser Doppler, pulse oximeter", "Thermal, electric", "Thermal or electric in a tooth with pulpitis"]
                ]
            }
        ],
        "must_draw": "Pain against time for normal, reversible, irreversible and nonvital pulp after a cold stimulus; ice stick on the facial surface.",
        "viva_questions": [
            "Define pulp vitality testing. (Answer: Assessment of the pulp's blood supply [TPD4 p664].)",
            "Define sensibility. (Answer: The ability to respond to a stimulus [TPD4 p664].)",
            "What is pulp sensitivity? (Answer: Condition of the pulp being very responsive to a stimulus [TPD4 p664].)",
            "Do thermal tests measure vitality? (Answer: No, they test the nerve response [TPD4 p664].)",
            "Who first reported thermal tests? (Answer: Jack, 1899 [TPD4 p665].)",
            "How does cold cause pain? (Answer: Dentinal fluid contracts and flows outward; hydrodynamic forces excite A delta fibers [TPD4 p665].)",
            "Response of a normal pulp? (Answer: Mild to moderate pain that subsides in 1 to 2 seconds [TPD4 p665].)",
            "Response in irreversible pulpitis? (Answer: Pain that lingers for several seconds after removal [TPD4 p665].)",
            "How long is ice applied? (Answer: 5 seconds on the facial surface [TPD4 p665].)",
            "How are ice sticks made? (Answer: Water frozen in empty local anesthetic cartridges [TPD4 p665].)",
            "Why has DDM declined? (Answer: It is a chlorofluorocarbon that depletes ozone [TPD4 p665].)",
            "What replaced it? (Answer: Tetrafluoroethane or a propane, butane and isobutane mixture [TPD4 p665].)",
            "Apparatus for carbon dioxide snow? (Answer: Odontotest [TPD4 p666].)",
            "Why use a lubricant with heated gutta-percha? (Answer: To help its removal from the tooth [TPD4 p666].)",
            "Maximum time for heat? (Answer: 5 seconds [TPD4 p666].)",
            "What temperature rise can harm the pulp? (Answer: 11 degrees C, Zach [TPD4 p668].)",
            "Melting temperature of gutta-percha used in testing? (Answer: About 78 to 150 degrees C [TPD4 p668].)",
            "Meaning of pain on lateral percussion? (Answer: Lateral periodontal space inflammation [TOP p340].)"
        ]
    },
    {
        "id": "pulp_ch52_electric_pulp_test",
        "title": "Electric Pulp Testing",
        "badge": "Long Essay Model",
        "category": "Pulp Therapy",
        "reading_time": "11 min read",
        "key_points": [
            "Magitot, 1867: use of electricity in dentistry (TPD4 Reference, p666).",
            "Principle: ionic change across the neural membrane, action potential hopping at the nodes of Ranvier (TPD4 p667).",
            "Circuit: probe, enamel prisms and tubules, pulp, patient, lip clip or hand (TPD4 p667).",
            "Probe flat on the labial surface, in the incisal or occlusal two-thirds, with a conducting medium such as toothpaste (TPD4 p667).",
            "End point: tingling sensation at the pain threshold (TPD4 p667).",
            "False positive: nonvital tooth responds; false negative: vital tooth does not (TPD4 p668).",
            "Acute pulpitis needs less current; chronic inflammation or a nonvital pulp needs more (TOP Reference, p340)."
        ],
        "clinical_pearl": "The electric pulp tester says 'nerve present' or 'no answer'. It never says how healthy the pulp is and never proves blood flow (TPD4 p667).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Explain electric pulp testing with its principle and procedure (*TPD4 questionnaire, p673*).
* **Short Notes (5 Marks each):** (a) Why electrical pulp tester is unreliable in children (*TOP self-assessment, p341*)?; (b) False positive and false negative responses; (c) History of electric pulp testing.
* **Brief Answers (2 Marks each):** (1) Conducting medium; (2) Site of the probe tip; (3) Plexus of Raschkow; (4) Pacemaker and pulp tester; (5) Odontometer."""
            },
            {
                "title": "2. History",
                "content": """*(TPD4 Reference, p666)*

| Year | Name | Contribution |
| :--- | :--- | :--- |
| **1867** | **Magitot** | Use of electricity in dentistry, in *Treatise on Dental Caries* (cited in Prinz 1919) |
| 1891 | Marshall | Electricity to show vital and nonvital pulps |
| 1895 | Roentgen | Probably the first clinical use for pulp disease (Grossman 1976) |
| 1896 | Woodward | Vital and nonvital pulps |
| 1901 | Investigators in Europe | Attempted to standardize the instrument |
| 1901 | **Futy** | Induction coil with two electrodes: one in the hand, one on the tooth with a platinum pin and wet cotton |
| 1936, 1937, 1945 | Kaletsky and Furedi; Stephan; Ziskin and Zegarelli | Studies of its effect |
| 1963 | **Seltzer** | "of some value in suggesting the possibility of an inflammatory state, but it was far from definitive" |
| 1970s | - | Popular again: **monopolar, battery operated** |
| 1986 | Dummer | Different impulses, **digital readout** |

### What Futy Observed

1. Normal teeth reacted **when moist**.
2. **Devitalized** teeth did not react, even to much greater current.
3. **Inflamed** pulps had a much **lower threshold**.
4. Teeth with normal enamel responded best **near the neck**.

**Answer:** place the tip on the **incisal edge or cusp tip side**, away from the gingiva. The studies: Futy found the neck best; Jacobson found the incisal or occlusal two-thirds most consistent *(p667)*."""
            },
            {
                "title": "3. Working Principle",
                "content": """*(TPD4 Reference, p667, Fig 52.5)*

* Electrical stimuli cause an **ionic change across the neural membrane**, inducing an **action potential** with rapid hopping at the **nodes of Ranvier** in **myelinated** nerves.
* **Pathway:** probe tip, tooth surface, along the lines of the **enamel prisms and dentine tubules**, then the pulp.
* **Circuit** completed by a **lip clip**, or by the patient touching the probe handle.
* **Sensation:** a **tingling** once the rising voltage reaches the pain threshold.
* **Threshold varies** between patients and teeth, with **age, pain perception, tooth surface conduction and resistance**."""
            },
            {
                "title": "4. Procedure",
                "content": """1. Explain the tingling to the child, so that fear does not give a false answer *(inference from TPD4 p667)*.
2. **Isolate and dry** the tooth. Failure to isolate, or inadequate drying, gives a false positive *(TPD4 p668, p671)*.
3. Put a **conducting medium such as toothpaste** on the probe tip *(TPD4 p667)*.
4. Place the tip **flat** against the contact area, **labially**, within the **incisal or occlusal two-thirds** of the crown *(Jacobson, incisors and premolars in vitro; TPD4 p667)*.
5. Keep it off **metal restorations and gingiva** *(TPD4 p668)*.
6. Complete the circuit by **lip clip** or the patient's hand on the handle *(TPD4 p667)*.
7. Raise the current until **tingling** is felt and note the reading *(TPD4 p667)*.
8. Test a **control tooth** on the opposite side *(TPD4 p671)*, and verify with a **cold test** *(TPD4 p665)*.

### Interpretation (TOP Reference, p340)

* **Higher current required:** nonvital pulp or chronic inflammation.
* **Lower current required:** acute pulpitis."""
            },
            {
                "title": "5. Limitations",
                "content": """*(TPD4 Reference, p667-668)*

* Depends on **vital sensory fibers**; gives **no information on vascular supply**, the true determinant of vitality.
* **Immature teeth:** may take **up to five years** before the maximum number of myelinated fibers reaches the pulp-dentin border at the **plexus of Raschkow**. **TOP (p340):** full innervation not until **4 to 5 years** after eruption, in primary and immature permanent teeth.
* **Trauma:** pulps may need a minimum of **4 to 6 weeks** to recover sensation. **Ohman's** theories: pressure or tension on nerve fibers, blood vessel rupture, ischemic injury. **Pileggi:** 10 to 12 days before the sensory component starts to respond.
* **Not recommended** for **crowned teeth** or patients with **orthodontic bands**.
* Anxious or young patients may respond **prematurely**.

**Three figures for trauma:** 10 to 12 days to begin *(p668)*, 4 to 6 weeks minimum for a valid test *(p667, and Points to Remember p673)*, and 8 weeks or longer for a normal response *(p672)*.

### Two Studies in Children's Teeth (TPD4 p668)

| Study | Compared | Result |
| :--- | :--- | :--- |
| **Nagarathna et al., 2015** | Thermal and electric tests in **primary teeth** | Accuracy: **electric 0.814**, then **cold 0.777**, then **heat 0.759** |
| **Shahi et al., 2015** (in vivo) | Pulse oximeter and electric test in **primary second molars and young permanent first molars** | The **pulse oximeter** was more **sensitive and specific** |"""
            },
            {
                "title": "6. False Responses",
                "content": """*(TPD4 Reference, p668)*

| | False positive | False negative |
| :--- | :--- | :--- |
| **Meaning** | Pulp is **necrotic**, yet the patient signals sensation | Pulp is **vital**, yet there is no response |
| **Causes** | Electrode touching a **metal restoration or gingiva** | Inadequate contact of electrode and enamel |
| | Patient's **anxiety** | **Recently traumatized** tooth |
| | **Liquefaction necrosis** | **Calcified** root canal |
| | Failure to **isolate** the tooth | Recently erupted tooth, **immature apex** |
| | | **Partial necrosis** (as printed) |
| | | Heavy premedication: analgesics, narcotics, alcohol, tranquillizers |"""
            },
            {
                "title": "7. Safety",
                "content": """*(TPD4 Reference, p668)*

* The current may interfere with a **cardiac pacemaker**, with a risk of **arrhythmia**.
* **More recent studies** have shown **no interference** from pulp testers or similar electrical dental devices."""
            },
            {
                "title": "8. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Toothpaste** is the usual conducting medium *(TPD4 p667)*.
* **Catch question:** what does a low reading mean? **Acute pulpitis**: the threshold is lower *(TOP p340; TPD4 p666)*.
* **Catch question:** why test a tooth dry but with a paste? The **tooth** must not leak current to the gingiva, while the **tip** needs contact *(TPD4 p668, p671)*.
* **Catch question:** can you test a crowned tooth? **Not recommended** *(TPD4 p668)*."""
            },
            {
                "title": "9. Must-Draw Diagram: Circuit of the Electric Pulp Test",
                "content": """Draw the **circuit**: tester, probe with paste, enamel and dentin, pulp, patient, lip clip. Beside it list **false positive and false negative** causes. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "False Positive versus False Negative (TPD4 p668, p671)",
                "headers": ["Feature", "False positive", "False negative"],
                "rows": [
                    ["Pulp", "Nonvital", "Vital"],
                    ["Response", "Present", "Absent"],
                    ["Typical cause", "Metal contact, wet tooth, anxiety, liquefaction", "Trauma, open apex, calcification, drugs"],
                    ["Risk (inference)", "A dead pulp is missed", "A live pulp is removed"]
                ]
            },
            {
                "title": "Electric Test versus Cold Test (TPD4 p665-672)",
                "headers": ["Feature", "Electric", "Cold"],
                "rows": [
                    ["Stimulus", "Ionic change in the nerve", "Movement of dentinal fluid"],
                    ["Sensation", "Tingling", "Sharp"],
                    ["Open apex", "Unreliable", "Carbon dioxide snow gives consistent responses"],
                    ["Pulpitis type", "Threshold only", "May separate reversible from irreversible"]
                ]
            }
        ],
        "must_draw": "Circuit of the electric pulp test from probe tip through enamel prisms, tubules and pulp to the lip clip, with the correct probe site.",
        "viva_questions": [
            "Who first used electricity in dentistry? (Answer: Magitot, 1867 [TPD4 p666].)",
            "What did Futy find in inflamed pulps? (Answer: A much lower threshold, needing less current [TPD4 p666].)",
            "Principle of the electric pulp test? (Answer: Ionic change across the neural membrane causing an action potential [TPD4 p667].)",
            "Where does the impulse hop? (Answer: Nodes of Ranvier in myelinated nerves [TPD4 p667].)",
            "How is the circuit completed? (Answer: Lip clip, or the patient's hand on the probe handle [TPD4 p667].)",
            "What does the patient feel? (Answer: Tingling [TPD4 p667].)",
            "Conducting medium? (Answer: Toothpaste [TPD4 p667].)",
            "Best site of the probe tip? (Answer: Labially in the incisal or occlusal two-thirds, Jacobson [TPD4 p667].)",
            "Main disadvantage of the test? (Answer: No information about vascular supply [TPD4 p667].)",
            "Which test was most accurate in primary teeth in the study of Nagarathna, 2015? (Answer: Electric 0.814, then cold 0.777, then heat 0.759 [TPD4 p668].)",
            "What did Shahi, 2015, conclude? (Answer: The pulse oximeter was more sensitive and specific than the electric test in primary second and young permanent first molars [TPD4 p668].)",
            "Why is it unreliable in immature teeth? (Answer: Up to five years before the maximum myelinated fibers reach the plexus of Raschkow [TPD4 p667].)",
            "How long after trauma should you wait? (Answer: At least 4 to 6 weeks [TPD4 p667].)",
            "Three causes of a false positive? (Answer: Metal or gingival contact, anxiety, liquefaction necrosis [TPD4 p668].)",
            "Three causes of a false negative? (Answer: Recent trauma, immature apex, calcified canal [TPD4 p668].)",
            "In which patients is it avoided? (Answer: Crowned teeth and orthodontic bands [TPD4 p668].)",
            "Is a pacemaker a contraindication? (Answer: Risk was feared, but recent studies show no interference [TPD4 p668].)",
            "Higher current needed means? (Answer: Nonvital pulp or chronic inflammation [TOP p340].)",
            "Lower current needed means? (Answer: Acute pulpitis [TOP p340].)"
        ]
    },
    {
        "id": "pulp_ch52_vitality_experimental",
        "title": "Pulp Vitality Tests and Experimental Tests",
        "badge": "Long Essay Model",
        "category": "Pulp Therapy",
        "reading_time": "14 min read",
        "key_points": [
            "Laser Doppler flowmetry: velocity of red blood cells; Gazelius 1986; 632.8 nm, 1 mW (TPD4 Reference, p668).",
            "Probe 2 to 3 mm from the gingival margin, tooth and probe splinted still (TPD4 p668).",
            "Pulse oximetry: Aoyagi, early 1970s; red 640 nm and infrared 940 nm (TPD4 p669).",
            "Physiometric tests: term by Taylor, 1960 (TPD4 p670).",
            "Photoplethysmography: Reich, 1952 (TPD4 p670).",
            "Dual wavelength spectrometry does not depend on pulsatile flow (TPD4 p670; TOP Reference, p340-341).",
            "Test cavity: Seltzer and Bender 1975; anesthetic test: Grossman 1978; hemogram: Guthrie and Baume 1966 (TPD4 p670-671)."
        ],
        "clinical_pearl": "For a child with a knocked incisor, a blood flow test is the one to want: painless, objective and right even while the nerve is silent (TOP p339-340).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Describe pulp vitality tests (*TPD4 questionnaire, p673*). What are the recent modifications in the area of pulp testing (*TPD4 questionnaire, p673*)?
* **Short Notes (5 Marks each):** (a) Laser Doppler flowmetry; (b) Pulse oximetry; (c) Test cavity; (d) Anesthetic test; (e) Thermography.
* **Brief Answers (2 Marks each):** (1) Perfusion units; (2) Physiometric tests; (3) Hughes Probeye camera; (4) Dual wavelength spectrometry; (5) Pulp hemogram."""
            },
            {
                "title": "2. Why Test Blood Flow?",
                "content": """* Pulp vitality is purely a function of **vascular health**. A vital pulp may test nonvital if only its nerve is injured, as in a recently traumatized tooth *(TOP Reference, p339)*.
* **Direct measurement of pulp circulation is the only real measure of pulp vitality** *(TOP p340)*.
* Blood circulation, not innervation, is the most accurate determinant, as it objectively separates necrotic from vital pulp *(TPD4 Reference, p673)*."""
            },
            {
                "title": "3. Laser Doppler Flowmetry",
                "content": """*(TPD4 Reference, p668-669, Fig 52.6; TOP Reference, p339)*

* **Measures:** velocity of red blood cells in capillaries.
* **History:** first described in dental literature by **Gazelius, 1986** *(TPD4)*; developed in the **1970s** *(TOP)*.
* **Light:** wavelength **632.8 nm**, from a **1 mW helium neon** laser; carried by a flexible fiber optic conductor inside a round dental probe **2 mm** in diameter. The book calls it "near infrared".
* **Principle:** light travels to the pulp along the **dentinal tubules**. Light scattered back from moving blood cells is **Doppler-shifted**; light from static tissue is not. The output is the **flux** (concentration and velocity of cells) in **perfusion units**; **2.5 volts = 250 PU**.

### Technique

1. Probe and tooth must be **completely still**: use a **splint of polyvinyl siloxane or acrylic**.
2. Probe tip **2 to 3 mm from the gingival margin**: best balance of noise and signal.

### Reading (TOP p339)

* **Vital:** regular signal fluctuations.
* **Nonvital:** no synchronous signal; irregular fluctuations or steep spikes, due to movement artifact.

| Merits | Limits |
| :--- | :--- |
| Noninvasive, objective, painless; promising in young children *(TOP)* | False "no flow" if the laser path is obstructed *(TPD4)* |
| Follow-up of traumatized permanent incisors *(TOP)* | False "flow" from the **periodontium** *(TPD4)* |
| | Costlier than pulse oximeters *(TPD4 p669)* |"""
            },
            {
                "title": "4. Pulse Oximetry",
                "content": """*(TPD4 Reference, p669, Fig 52.7; TOP Reference, p339-340)*

* **What:** oxygen saturation monitor used in medicine during intravenous anesthesia. Invented by **Aoyagi**, early **1970s**.
* **Sensor:** two light-emitting diodes, **red 640 nm** and **infrared 940 nm**, with a **photodetector** on the opposite side of the vascular bed.
* **Principle:** oxygenated and deoxygenated hemoglobin absorb different amounts of red and infrared light. **Pulsatile change** in blood volume changes the absorption; the ratio gives arterial **oxygen saturation**.
* **Merits:** entirely objective, no response needed from the patient; relatively **inexpensive**. **Noblett** compared it with blood gas saturation in vitro, with promising results. In children's molars **Shahi et al. (2015)** found it more sensitive and specific than the electric test *(p668)*.
* **Limit:** dependence on a **pulsatile** blood flow *(TOP p340)*."""
            },
            {
                "title": "5. Experimental Noninvasive Tests",
                "content": """*(TPD4 Reference, p669-670)*

| Test | Principle | Limits or remarks |
| :--- | :--- | :--- |
| **Transmitted laser light (TLL)** | Variation of laser Doppler with **separate** sending and receiving probes: labial or buccal to palatal or lingual. Aims to remove nonpulp signals | Obstruction within the tooth |
| **Transillumination** | Strong light shows color changes of pulp pathosis | Not useful in large posterior teeth or large restorations; helps to find **cracks** |
| **Ultraviolet light photography** | Different fluorescence patterns add contrast | Adjunct only |
| **Surface temperature** | Teeth with healthy pulps differ over time | Patient's breathing; long time; no practical use |
| **Photoplethysmography (Reich, 1952)** | Light through the tooth, read by a **photocell and galvanometer**; warming dilates vessels and registers a current | - |
| **Thermography** | Infrared radiation of a warm object; thermistors, infrared, liquid crystals. Vital teeth are **warmer** | Rubber dam, acclimatization, **1 hour rest** before testing |
| **Transmitted light photoplethysmography (TLP)** | Monitors pulpal flow; less periodontal contamination than laser Doppler | More studies needed |
| **Dual wavelength spectrometry** | Oxygenation change in the **capillary bed** | **Not dependent on pulsatile flow** |
| **Hughes Probeye camera** | Detects temperature change as small as **0.1 degree C** | Experimental. The **4300 Thermal Hughes Probeye Video System** was reported in **1989 by Pogrel et al.**; newer models are less cumbersome and easier to use |

* **Physiometric tests:** word coined by **Taylor, 1960**, for tests of the state of **pulpal circulation** rather than of nerve integrity."""
            },
            {
                "title": "6. Experimental Invasive Tests",
                "content": """*(TPD4 Reference, p670-671)*

### Test Cavity (Seltzer and Bender, 1975)

* **Last resort**, when all other tests are inconclusive.
* Drill to the **enamel dentin junction** of an **unanesthetized** tooth, with a **slow speed** handpiece and **no water coolant**. Sensitivity indicates vitality.
* Value is largely **anecdotal**; no evidence base. May cause iatrogenic damage.

### Anesthetic Testing (Grossman, 1978)

For vague, diffuse, strong pain that is poorly localized or referred.

1. Use **infiltration or intraligamentary** injection.
2. Anesthetize the **most posterior** tooth of the suspected area.
3. If pain persists, anesthetize the tooth **immediately mesial**, and so on until pain disappears.
4. If even the jaw is uncertain, give an **inferior alveolar nerve block**: if pain stops, a **mandibular** tooth is involved.

* **Advantage** over the test cavity: no iatrogenic damage.

### Pulp Hemogram (Guthrie and Baume, 1966)

* **Differential white cell count** of the **first drop of blood** from an exposed pulp."""
            },
            {
                "title": "7. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** laser Doppler or pulse oximeter: which reads **velocity** and which reads **oxygen**? Doppler velocity, oximeter oxygen *(TPD4 p668-669)*.
* **Catch question:** which test works without a pulse? **Dual wavelength spectrometry** *(TPD4 p670)*.
* **Catch question:** which tooth do you anesthetize first? The **most posterior** *(TPD4 p670)*.
* **Two methods** detect temperature: thermography and the Probeye camera *(TPD4 p670)*."""
            },
            {
                "title": "8. Must-Draw Diagram: Laser Doppler and Pulse Oximeter",
                "content": """Draw a tooth with a **single probe** and splint for laser Doppler, and a tooth with a **two-sided sensor** for the pulse oximeter, marking the wavelengths. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Laser Doppler Flowmetry versus Pulse Oximetry (TPD4 p668-669; TOP p339-340)",
                "headers": ["Feature", "Laser Doppler", "Pulse oximetry"],
                "rows": [
                    ["Measures", "Velocity (flux) of red blood cells", "Oxygen saturation"],
                    ["Light", "632.8 nm helium neon laser", "Red 640 nm and infrared 940 nm diodes"],
                    ["Detector", "Same probe, backscattered light", "Opposite side of the tooth"],
                    ["Name", "Gazelius, 1986", "Aoyagi, early 1970s"],
                    ["Cost", "Higher", "Relatively inexpensive"],
                    ["Weak point", "Movement, periodontal signal", "Needs pulsatile flow"]
                ]
            },
            {
                "title": "Test Cavity versus Anesthetic Test (TPD4 p670)",
                "headers": ["Feature", "Test cavity", "Anesthetic test"],
                "rows": [
                    ["By", "Seltzer and Bender, 1975", "Grossman, 1978"],
                    ["Use", "Is this tooth vital?", "Which tooth hurts?"],
                    ["Method", "Drill without anesthesia or water", "Anesthetize from the most posterior tooth forwards"],
                    ["Damage", "Iatrogenic", "None to the tooth"]
                ]
            }
        ],
        "must_draw": "Laser Doppler probe with splint 2 to 3 mm from the gingival margin, and a pulse oximeter sensor with diodes on one side and detector on the other.",
        "viva_questions": [
            "What does laser Doppler flowmetry measure? (Answer: Velocity of red blood cells in capillaries [TPD4 p668].)",
            "Who described it in dental literature? (Answer: Gazelius, 1986 [TPD4 p668].)",
            "Wavelength and power of the laser? (Answer: 632.8 nm, 1 mW helium neon [TPD4 p668].)",
            "Unit of the output? (Answer: Perfusion units; 2.5 volts equal 250 PU [TPD4 p668].)",
            "Where is the probe placed? (Answer: 2 to 3 mm from the gingival margin [TPD4 p668].)",
            "Why is a splint needed? (Answer: Probe and tooth must be completely still [TPD4 p668].)",
            "Who invented the pulse oximeter? (Answer: Aoyagi, early 1970s [TPD4 p669].)",
            "Wavelengths used in it? (Answer: Red 640 nm and infrared 940 nm [TPD4 p669].)",
            "Why is it good for children? (Answer: Objective, needs no response from the patient [TPD4 p669; TOP p340].)",
            "Its disadvantage? (Answer: Depends on pulsatile blood flow [TOP p340].)",
            "Which test does not need pulsatile flow? (Answer: Dual wavelength spectrometry [TPD4 p670; TOP p340-341].)",
            "Who coined the word physiometric? (Answer: Taylor, 1960 [TPD4 p670].)",
            "Who gave photoplethysmography? (Answer: Reich, 1952 [TPD4 p670].)",
            "Sensitivity of the Hughes Probeye camera? (Answer: 0.1 degree C [TPD4 p670; TOP p341].)",
            "How is a test cavity cut? (Answer: To the enamel dentin junction, slow speed, no anesthesia and no water [TPD4 p670].)",
            "Order of teeth in the anesthetic test? (Answer: Most posterior first, then mesially [TPD4 p670].)",
            "What is a pulp hemogram? (Answer: Differential white cell count of the first drop of blood from an exposed pulp [TPD4 p671].)"
        ]
    },
    {
        "id": "pulp_ch52_limitations",
        "title": "Limitations of Pulp Testing, with Special Reference to Children",
        "badge": "Short Notes Model",
        "category": "Pulp Therapy",
        "reading_time": "11 min read",
        "key_points": [
            "Sensitivity: ability to identify nonvital teeth; specificity: ability to identify vital teeth (TPD4 Reference, p671).",
            "Vitality responses correlate poorly with histology (TPD4 p671).",
            "Erupting teeth have a raised electric threshold or give no response (TPD4 p672).",
            "Carbon dioxide snow responds consistently at every stage of root development: Fulling and Andreasen (TPD4 p672).",
            "After trauma a normal response may take 8 weeks or longer (TPD4 p672).",
            "Below 10 years pulp testing is unreliable: Mumford (TPD4 p672).",
            "Bhaskar and Rappaport: delay endodontics in traumatized teeth unless there is a sinus tract or periapical radiolucency (TPD4 p672)."
        ],
        "clinical_pearl": "Never open a child's traumatized tooth because of one silent pulp test. Wait, repeat, and look for a sinus tract or a radiolucency (TPD4 p671-672).",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Enumerate and explain the limitations of pulp testing (*TPD4 questionnaire, p673*).
* **Short Notes (5 Marks each):** (a) Why electrical pulp tester is unreliable in children (*TOP self-assessment, p341*)?; (b) Sensitivity and specificity of pulp tests; (c) Pulp testing after trauma.
* **Brief Answers (2 Marks each):** (1) False positive result; (2) False negative result; (3) Control tooth; (4) Effect of drugs on pulp testing.

### Definitions (TPD4 Reference, p671)

* **False positive:** "A false-positive response is where a nonvital tooth appears to respond positively to testing."
* **False negative:** "A false-negative result means that a vital tooth has not responded positively to testing."
* **Sensitivity:** "Sensitivity denotes the ability of a test to detect disease in patients who actually have the disease."
* **Specificity:** "describes the ability of a test to detect the absence of disease.\""""
            },
            {
                "title": "2. False Results",
                "content": """*(TPD4 Reference, p671)*

### False Positive

* **Anxious or young** patients anticipating an unpleasant sensation.
* **Necrotic breakdown products** in one part of the canal system conduct current to viable nerve in adjacent areas.
* **Metal restorations** conduct current to the periodontium; so do **inadequately dried** teeth.

### False Negative

* **Incomplete root development:** higher threshold, stronger stimulus needed.
* **Trauma:** nerves rupture, but vessels may be intact or revascularized. Monitor periodically; nerve fibers may regain function.
* **Psychotic disorders:** patients may not respond."""
            },
            {
                "title": "3. Sensitivity and Specificity",
                "content": """*(TPD4 Reference, p671)*

| | Sensitivity | Specificity |
| :--- | :--- | :--- |
| **Identifies** | **Nonvital** teeth | **Vital** teeth |
| **Ratio** | Persons with a positive result who have the disease, divided by all tested persons **with** the disease | Patients with a negative result who do not have the disease, divided by all tested patients **without** the disease |
| **Value of 0.80** | 80 percent chance of a positive result when the disease is present | 80 percent chance of a negative result when it is absent |

**Note:** "disease" here means a nonvital pulp, so a "positive" test result is **no response** *(inference from the definitions)*."""
            },
            {
                "title": "4. Limits of the Method",
                "content": """*(TPD4 Reference, p671)*

| Heading | Point |
| :--- | :--- |
| **Histopathology** | Responses correlate **poorly** with histological findings, yet conservative treatment depends on knowing the pulp status |
| **Objectivity** | **Ingle and Beveridge:** responses may be considered objective. A **control tooth** on the opposite side has been proposed, but the control may itself be abnormal |
| **Reproducibility** | **Reiss and Furedi:** patients respond differently on different days and at different hours of the same day. State of mind and inaccuracy of testers |
| **Unpleasant sensation** | **Naylor and Greenwood:** pain is the only sensation. **Mumford and Newton:** patients use many other words, mostly "unpleasant" |"""
            },
            {
                "title": "5. Limits from the Tooth and the Patient",
                "content": """*(TPD4 Reference, p672)*

| Factor | Effect |
| :--- | :--- |
| **Dental development** | Erupting teeth: raised threshold or no electric response though vital. **Fulling and Andreasen:** **carbon dioxide snow** consistently positive at every stage |
| **Drugs** | Sedatives, tranquillizers, analgesics raise the threshold in some patients |
| **Periodontal disease** | Conflicting reports; no increase in threshold reported |
| **Trauma** | Temporary loss from injury, inflammation, pressure or tension on apical nerve fibers. **8 weeks or longer** for a normal response |

### Bhaskar and Rappaport on Traumatized Teeth

* Found **vital pulp in a series of 25 traumatized teeth** (the text prints "did respond" to vitality tests; the argument needs "did not respond").
* Conventional tests are "simply tests of sensitivity" with questionable value for vitality.
* **Advice:** delay endodontic therapy; consider the pulp vital in the absence of a **sinus tract or periapical radiolucency**."""
            },
            {
                "title": "6. Limitations in Children",
                "content": """* **Mumford:** unreliable **below 10 years**, as children may not cooperate *(TPD4 Reference, p672)*.
* **Incomplete innervation** of newly erupted teeth; in primary teeth neural sensitivity varies with root development **and resorption** *(TPD4 p672)*.
* **Leading questions** by the dentist bring false positive or negative answers *(TPD4 p672)*.
* The unpleasant stimulus may cause **behavior management** problems *(TPD4 p672)*.
* **TOP Reference (p340):** primary and immature permanent teeth may lack full alpha myelinated axon innervation until **4 to 5 years after eruption**; fewer pain receptors, less response. Thermal and electric tests "cannot be considered reliable vitality tests for children".
* **Accuracy in primary teeth, Nagarathna et al., 2015:** electric 0.814, cold 0.777, heat 0.759 *(TPD4 p668)*. **Answer:** useful but **not fully reliable in children**; confirm with history and a radiograph. The chapter gives these figures and also calls the same tests not completely reliable in children *(p672)*.
* **Better option:** tests based on the **pulpal vasculature** *(TPD4 p673)*; the pulse oximeter did better than the electric test in children's molars (**Shahi et al., 2015**, *p668*)."""
            },
            {
                "title": "7. High-Yield Viva Pearls & Rapid Review",
                "content": """* **SeNsitivity finds Nonvital; sPecificity finds the pulp that is Present** *(memory aid; definitions TPD4 p671)*.
* **Catch question:** which conventional test still works with an open apex? **Carbon dioxide snow** *(TPD4 p672)*.
* **Catch question:** is the control tooth foolproof? No, it may not be normal *(TPD4 p671)*.
* **Age 10** is Mumford's limit *(TPD4 p672)*."""
            },
            {
                "title": "8. Must-Draw Diagram: Two by Two Table of Results",
                "content": """Draw a **two by two table**: pulp vital or nonvital against response or no response, and mark the false results; add the **time line after trauma**. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Sensitivity versus Specificity (TPD4 p671)",
                "headers": ["Feature", "Sensitivity", "Specificity"],
                "rows": [
                    ["Detects", "Disease when present", "Absence of disease"],
                    ["In pulp testing", "Nonvital teeth", "Vital teeth"],
                    ["Value of 0.80", "80 percent chance of a positive result with disease", "80 percent chance of a negative result without disease"]
                ]
            },
            {
                "title": "Pulp Testing in a Child versus an Adult (child: TPD4 p662, p671-672, TOP p340; adult: by contrast)",
                "headers": ["Feature", "Child", "Adult with mature teeth"],
                "rows": [
                    ["Innervation", "Incomplete for 4 to 5 years after eruption", "Complete"],
                    ["Cooperation", "Poor below 10 years", "Usually good"],
                    ["Answers", "Changed by fear and leading questions", "More dependable"],
                    ["Best choice", "Blood flow tests, history and signs", "Cold with electric test"]
                ]
            }
        ],
        "must_draw": "Two by two table of vital and nonvital pulp against response, with false positive and false negative; trauma time line of 10 to 12 days, 4 to 6 weeks, 8 weeks.",
        "viva_questions": [
            "Define a false positive response. (Answer: A nonvital tooth appears to respond positively [TPD4 p671].)",
            "Define a false negative result. (Answer: A vital tooth has not responded positively [TPD4 p671].)",
            "How can a necrotic pulp give a response? (Answer: Breakdown products conduct current to viable nerve tissue [TPD4 p671].)",
            "What does the sensitivity of a pulp test show? (Answer: Its ability to identify nonvital teeth [TPD4 p671].)",
            "What does its specificity show? (Answer: Its ability to identify vital teeth [TPD4 p671].)",
            "Do pulp tests match histology? (Answer: No, they correlate poorly [TPD4 p671].)",
            "What is a control tooth? (Answer: A tooth on the opposite side tested for comparison [TPD4 p671].)",
            "What did Reiss and Furedi report? (Answer: Responses differ on different days and hours [TPD4 p671].)",
            "Which test is reliable at all stages of root development? (Answer: Carbon dioxide snow, Fulling and Andreasen [TPD4 p672].)",
            "Effect of sedatives? (Answer: Raise the threshold in some patients [TPD4 p672].)",
            "Does periodontal disease change the threshold? (Answer: No increase has been reported [TPD4 p672].)",
            "How long may a normal response take after trauma? (Answer: 8 weeks or longer [TPD4 p672].)",
            "Advice of Bhaskar and Rappaport? (Answer: Delay endodontics; treat the pulp as vital unless there is a sinus tract or radiolucency [TPD4 p672].)",
            "Age below which testing is unreliable? (Answer: 10 years, Mumford [TPD4 p672].)",
            "How long may innervation take after eruption? (Answer: 4 to 5 years [TOP p340].)",
            "Most accurate determinant of vitality? (Answer: Blood circulation [TPD4 p673].)"
        ]
    },
    {
        "id": "pulp_ch52_recent_developments",
        "title": "Recent Developments in Pulp Testing",
        "badge": "Short Notes Model",
        "category": "Pulp Therapy",
        "reading_time": "10 min read",
        "key_points": [
            "Interleukin-1 beta: active in periapical samples (mean 604.4, SD 563.0 pg per mg protein), no activity in normal pulp (TPD4 Reference, p672).",
            "Goho: tooth oxygen saturation 93 to 94 percent, index finger about 97 percent, root-filled teeth 0 percent (TPD4 p672).",
            "Thermographic imaging: computer-controlled infrared color image of surface temperature (TPD4 p672).",
            "Optical reflection vitalometry: Oikarinen, 1997; one can see the pulse of the pulp (TPD4 p672).",
            "Cholesteric liquid crystals: Howell, 1970; color change with temperature; nonvital teeth are cooler (TPD4 p672-673).",
            "Color power Doppler: flow towards the transducer red, away from it blue (TPD4 p673).",
            "Xenon 133: 0.2 mCi in saline by buccal intraligament injection; washout shows blood flow (TPD4 p673)."
        ],
        "clinical_pearl": "Every method in this list looks for blood, warmth or chemistry and none asks the child what is felt. That is the direction in which pulp testing is moving (TPD4 p672-673; grouping is an inference).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** What are the recent modifications in the area of pulp testing (*TPD4 questionnaire, p673*)?
* **Short Notes (5 Marks each):** (a) Cholesteric liquid crystals; (b) Xenon 133 washout; (c) Color power Doppler; (d) Thermographic imaging; (e) Gas desaturation.
* **Brief Answers (2 Marks each):** (1) Interleukin-1 in periapical lesions; (2) Optical reflection vitalometry; (3) Goho's study; (4) Normal pulpal blood flow; (5) Why is blood circulation the best determinant of vitality?"""
            },
            {
                "title": "2. Overview",
                "content": """*(TPD4 Reference, p672-673; the grouping is added for memory)*

| What is detected | Methods |
| :--- | :--- |
| **Inflammatory mediator** | Interleukins |
| **Oxygen** | Gas desaturation (pulse oximetry study of Goho) |
| **Surface temperature** | Thermographic imaging; cholesteric liquid crystals |
| **Pulse and blood flow** | Optical reflection vitalometry; color power Doppler; radiolabeled microspheres; xenon 133 |

**Print point:** *Points to Remember (p673)* gives a different list as "recent advancements": transmitted laser light, transillumination, ultraviolet light photography, surface temperature measurement, photoplethysmography, thermography, transmitted light photoplethysmography, dual wavelength spectrometry and the Hughes Probeye camera. The text calls these the **experimental noninvasive** tests *(p669-670)*. For a full answer give both lists."""
            },
            {
                "title": "3. Detection of Interleukins",
                "content": """*(TPD4 Reference, p672)*

* Interleukins modulate **bone cell activity**. **Interleukin-1 (IL-1)** is a potent stimulus of **bone resorption** in organ culture.
* It is a hormone-peptide produced mainly by **monocytes and macrophages**; many inflammatory cell types are present in periapical lesions.
* **Finding:** periapical samples showed significant activity of **IL-1 beta, mean 604.4, plus or minus 563.0 pg per mg protein**; **normal pulp had none**."""
            },
            {
                "title": "4. Oxygen and Light Methods",
                "content": """*(TPD4 Reference, p672)*

### Gas Desaturation (Goho)

| Site | Oxygen saturation |
| :--- | :--- |
| Permanent and deciduous teeth | **93 to 94 percent** on average |
| Index finger | About **97 percent** |
| Ten root-filled teeth (controls) | **0 percent** in all |

### Optical Reflection Vitalometry (ORV)

* Work began in the late 1990s; preliminary report by **Oikarinen et al., 1997**.
* **Noninvasive.** One can "see" the **pulse** of the pulp or of the oral mucosa.
* Not yet clinically accepted or commercially available."""
            },
            {
                "title": "5. Temperature Methods",
                "content": """*(TPD4 Reference, p672-673)*

**Principle of both:** teeth with an intact pulp blood supply have a **higher surface temperature** than teeth with none.

### Thermographic Imaging (TI)

* **Computer-controlled infrared** imaging records surface temperature and gives a **color image** of the relative differences in superficial and deep areas.
* Noninvasive and **highly sensitive**; much used in nonmedical, military work.
* Still **under investigation** for pulp vitality in human teeth.

### Cholesteric Liquid Crystals

* A "liquid" crystal: an **ordered fluid with a helical structure** along the long axis (**chiral-nematic**). Being fluid, it is easily influenced by **temperature or pressure**.
* **Howell et al., Lexington, 1970:** nonvital teeth have a **lower temperature** than vital teeth.
* **Method:** cholesteric compounds in a **10 percent** solution in a **chlorinated hydrocarbon solvent** are applied to the tooth surface; the **color changes** are compared with **adjacent or contralateral** teeth."""
            },
            {
                "title": "6. Blood Flow Methods",
                "content": """*(TPD4 Reference, p673)*

### Color Power Doppler

* Shows the **presence and direction** of blood flow in the tissue. The Doppler signal appears as a **graph in real time** and as **color spots** on the gray-scale image.
* **Positive shift, red:** blood moving **towards** the transducer. **Negative shift, blue:** blood moving the **opposite** way.
* **Power Doppler** is added for **low flow rates**: it uses the integrated power spectrum and can show the **minor vessels**.

### Radiolabeled Microspheres

* Pulpal blood flow in intact teeth: **20 to 60 mL per minute per 100 g** of tissue.
* In exposed pulp the **tissue fluid pressure is high and pulsatile**.
* Micropuncture studies: **arteriolar pressure is lower and venular pressure higher** than in other tissues.

### Xenon 133 Washout

1. Inject **0.2 mCi xenon 133 in saline** by a **buccal intraligament** injection.
2. Count the radiation from the tooth with a small **cadmium telluride** probe.
3. Read the **washout**, which measures pulpal blood flow.

| Tooth | Counts |
| :--- | :--- |
| **Pulpless** | Relatively **constant, 200 to 300**, through the experiment |
| **Vital** | Much higher at first, **718 to 981**, then a **gradual decrease** |"""
            },
            {
                "title": "7. Conclusion of the Chapter",
                "content": """*(TPD4 Reference, p673)*

* **Blood circulation, not innervation, is the most accurate determinant** of pulp vitality: it separates necrotic from vital pulp objectively.
* The nerve response of a tooth is **unpredictable**. When sensation is inhibited or abolished, traditional tests are of little value and a test of the **pulpal vasculature** is better.
* Consider recent methods that measure the condition of the pulp **objectively**."""
            },
            {
                "title": "8. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** a root-filled tooth under the oximeter reads? **0 percent** *(TPD4 p672)*.
* **Catch question:** is red in a color Doppler picture arterial blood? No, it is flow **towards the transducer** *(TPD4 p673)*.
* **Catch question:** in the xenon test, which tooth shows a falling count? The **vital** tooth, because blood washes the tracer out *(TPD4 p673)*.
* **Order of years:** Howell 1970, Oikarinen 1997 *(TPD4 p672-673)*."""
            },
            {
                "title": "9. Must-Draw Diagram: Reading the New Tests",
                "content": """Draw the **xenon 133 curves** (vital falling, pulpless flat), the **oxygen saturation bars** (finger, tooth, root-filled tooth) and the **red and blue** directions of color Doppler. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Vital versus Nonvital Tooth in the Recent Tests (TPD4 p672-673)",
                "headers": ["Test", "Vital", "Nonvital"],
                "rows": [
                    ["Oxygen saturation (Goho)", "93 to 94 percent", "0 percent in root-filled teeth"],
                    ["Surface temperature", "Higher", "Lower"],
                    ["Xenon 133 counts", "718 to 981, then falling", "200 to 300, constant"],
                    ["Interleukin-1 beta", "None in normal pulp", "Active in periapical lesions"]
                ]
            },
            {
                "title": "Thermographic Imaging versus Cholesteric Crystals (TPD4 p672-673)",
                "headers": ["Feature", "Thermographic imaging", "Cholesteric crystals"],
                "rows": [
                    ["Detector", "Computer-controlled infrared", "Crystals painted on the tooth"],
                    ["Reading", "Color image", "Color change beside a control tooth"],
                    ["Name", "None given in the text", "Howell, 1970"]
                ]
            }
        ],
        "must_draw": "Xenon 133 washout curves of a vital and a pulpless tooth, oxygen saturation bars, and red and blue flow in color Doppler.",
        "viva_questions": [
            "Which interleukin is studied in periapical lesions? (Answer: Interleukin-1 beta [TPD4 p672].)",
            "What does interleukin-1 do to bone? (Answer: It is a potent stimulus of bone resorption [TPD4 p672].)",
            "Its activity in normal pulp? (Answer: None [TPD4 p672].)",
            "Average oxygen saturation of a tooth in Goho's study? (Answer: 93 to 94 percent, against about 97 percent in the index finger [TPD4 p672].)",
            "Reading of root-filled teeth? (Answer: 0 percent in all ten controls [TPD4 p672].)",
            "What does thermographic imaging record? (Answer: Surface temperature, by computer-controlled infrared, as a color image [TPD4 p672].)",
            "Who reported optical reflection vitalometry? (Answer: Oikarinen and co-workers, 1997 [TPD4 p672].)",
            "What does it show? (Answer: The pulse of the pulp or oral mucosa [TPD4 p672].)",
            "What are cholesteric crystals? (Answer: Ordered fluids with a helical structure, or chiral-nematic liquid crystals [TPD4 p672].)",
            "Who used them on teeth? (Answer: Howell and co-workers, Lexington, 1970, as a 10 percent solution in a chlorinated hydrocarbon solvent [TPD4 p673].)",
            "Meaning of red and blue in color Doppler? (Answer: Red is flow towards the transducer, blue is flow in the opposite direction [TPD4 p673].)",
            "Why add power Doppler? (Answer: To improve sensitivity to low flow rates and show minor vessels [TPD4 p673].)",
            "Normal pulpal blood flow by radiolabeled microspheres? (Answer: 20 to 60 mL per minute per 100 g of tissue [TPD4 p673].)",
            "Dose and route of xenon 133? (Answer: 0.2 mCi in saline by buccal intraligament injection [TPD4 p673].)",
            "Counts in a pulpless tooth? (Answer: Constant at 200 to 300 [TPD4 p673].)",
            "Counts in a vital tooth? (Answer: 718 to 981 at first, then a gradual decrease [TPD4 p673].)",
            "Which probe counts the radiation? (Answer: A small cadmium telluride probe [TPD4 p673].)"
        ]
    },
]
