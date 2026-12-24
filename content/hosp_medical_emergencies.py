# -*- coding: utf-8 -*-
"""
Pedodontics Pro - Section 13: Hospital Dentistry
Chapter 66: Medical Emergencies in Dental Practice
Source: TPD4 Reference Ch 66 (PDF p859-868); the adrenal crisis steroid schedule is only in
the 3rd edition (TPD Reference, PDF p801). TOP Reference has no chapter on emergencies;
its lines on diabetic crisis and the asthmatic attack (PDF p559-560) are merged where they apply.

Essay topics:

1. Medical Emergencies: Definition, Prevention, the Child Patient and the Quick Reference Table
2. Syncope, Shock, Hypotension and Hypertension
3. Allergic Reaction and Anaphylaxis
4. Respiratory Emergencies: Airway Obstruction, Bronchospasm and Hyperventilation
5. Cardiac Emergencies and Stroke
6. Diabetic Emergencies, Adrenal Insufficiency and Epilepsy
7. Toxic Reactions to Local Anesthetic and Epinephrine, and the Hypochlorite Accident
"""

CHAPTERS = [
    # ------------------------------------------------------------------
    # TOPIC 1
    # ------------------------------------------------------------------
    {
        "id": "hosp_ch66_principles_quick_reference",
        "title": "Medical Emergencies in the Child Dental Patient: Definition, Prevention, Principles and Quick Reference Table",
        "badge": "15-Mark Essay Model",
        "category": "Hospital Dentistry and Drugs",
        "reading_time": "11 min read",
        "key_points": [
            "Dorland: an emergency is a sudden, urgent, usually unforeseen occurrence requiring immediate action (TPD4 Reference, p859).",
            "The best form of emergency therapy is prevention: medical history, consultation and stress control (TPD4 Reference, p867).",
            "Order of care: airway, breathing and circulation first, then treat symptomatically (TPD4 Reference, p865).",
            "Never give a drug without a definite indication; avoid multiple drug therapy (TPD4 Reference, p865).",
            "Child doses are given as a range: first figure for a 30-pound child, second for a 60-pound child; adult dose for 150 pounds (TPD4 Reference, p865).",
            "Anaphylaxis in a child: epinephrine 1:1000, 0.125 to 0.25 cc (TPD4 Reference, p867).",
            "The office needs a Basic Emergency Kit for the Pedodontist and a written emergency manual (TPD4 Reference, p865, p867)."
        ],
        "clinical_pearl": "In an emergency nobody can calculate milligrams per kilogram. Write the child doses on the kit lid as a range from 30 to 60 pounds, and rehearse who does what.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definition",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Define a medical emergency. Discuss the prevention and general management of medical emergencies in the child dental patient, and tabulate the common emergencies with their signs and treatment.
* **Short Notes (5 Marks each):** (a) Prevention of medical emergencies; (b) Pediatric dosage schedule for emergency drugs; (c) Emergency preparedness of a pedodontic office.
* **Brief Answers (2 Marks each):** (1) Define emergency; (2) First three concerns in any emergency; (3) Why are child doses listed as a range? (4) Epinephrine dose for a child in anaphylaxis; (5) Treatment of insulin shock in an unconscious child.

### Formal Verbatim Definitions *(TPD4 Reference, p859)*
> **Emergency (textbook):** "Emergency is a condition that warrants for immediate attention by the doctor. This situation is an unexpected one under unforeseen circumstances and calls for an urgent treatment."

> **Emergency (Dorland's Medical dictionary):** "A sudden, urgent, usually unforeseen occurrence requiring immediate action."

*TOP Reference* has no chapter on medical emergencies. Its lines on diabetic crisis and the asthmatic attack *(p559-560)* are merged in the topics below."""
            },
            {
                "title": "2. Prevention and Preparedness",
                "content": """### Simple Preventive Measures *(TPD4 Reference, p859)*
1. A careful **medical history**.
2. **General physical examination** of the patient's health status.
3. Proper **preoperative preparation** of the patient.

### Office Preparedness *(TPD4 Reference, p867)*
* **"The best form of emergency therapy is prevention."**
* Thorough histories and follow-up consultations for underlying disease states help to avoid emergencies. There can be no argument against practicing defensively.
* Good rapport and proper consultation with the **local medical personnel** is a valuable adjunct.
* Keep a **manual** on the treatment of potential emergencies. It includes the **duties of each member of the office staff** and is available for periodic review.
* Keep a **quick reference** on emergency therapy readily available."""
            },
            {
                "title": "3. Medical Emergencies in the Pediatric Dental Patient",
                "content": """*(TPD4 Reference, p865)*

* Most recommendations for dental office emergencies are oriented to the **adult**; those for the child are not readily available.
* The pedodontist must have equipment specifically for the child: the **"Basic Emergency Kit for the Pedodontist"**.
* Both the **dosages** of emergency drugs and the **techniques** of supportive therapy have to be altered for a child.
* People in the reception room, and patients who approach adult age and size, may need adult therapy. The pedodontist must be able to treat emergencies in **adults as well as children**.

### Conduct During an Emergency
1. Remain **calm**; act **swiftly and definitively**, without causing undue panic in the patient or the auxiliary personnel.
2. Maintain **airway, breathing and circulation**.
3. Then treat **symptomatically**.
4. **Never** administer a drug without a definite indication for its use.
5. **Avoid multiple drug therapy:** it complicates the diagnosis for medical personnel."""
            },
            {
                "title": "4. Pediatric Dosage Schedule",
                "content": """*(TPD4 Reference, p865)*

| Dose given | Stands for |
| :--- | :--- |
| **First dose in the range** | Approximate dose for a **30-pound** child |
| **Second dose in the range** | Approximate dose for a **60-pound** child |
| **Adult dose** | Based on a **150-pound** adult |

* The milligrams per kilogram dose is listed along with the maximum dose.
* A concise reference chart in the emergency kit should list doses **as a range**. Working out milligrams per kilogram during an emergency is too time-consuming and impractical, especially if the exact weight of the child is unknown."""
            },
            {
                "title": "5. Medical Emergency: Quick Reference Table",
                "content": """*(TPD4 Reference, p867)*

| Emergency | Signs and symptoms | Treatment |
| :--- | :--- | :--- |
| **Anaphylaxis** | Acute anxiety, rash, itching, respiratory distress, wheezing, cyanosis, severe drop in blood pressure | **Epinephrine 1:1000** IV or intralingual, **0.125-0.25 cc (child)**, 0.5 cc (adult); oxygen; Benadryl IM 25-50 mg (child), 50-100 mg (adult); hospitalization |
| **Allergic reaction** | Itching; swelling of face, hands and eyelids; rash | **Mild:** Benadryl orally 25-50 mg (child), 50-100 mg (adult); physician. **Moderate:** Benadryl IM, same doses; physician |
| **Acute asthmatic attack** | Wheezing, rapid and full pulse, prolonged expirations | **Mild:** patient's own inhaler, oxygen. **Severe:** epinephrine 1:1000 subcutaneously 0.125-0.25 cc (child), 0.25-0.5 cc (adult); semierect position; oxygen; physician |
| **Syncope** | Slow, weak pulse; drop in blood pressure; cold, clammy skin; dilated pupils; loss of consciousness | Trendelenburg position, oxygen, loosen clothing, cold towel on forehead, ammonia stimulant |
| **Respiratory obstruction** | Choking, coughing, wheezing, violent attempts to breathe, cyanosis | Blows on back, Heimlich maneuver, suction, ventilate, attempt removal with forcep, cricothyrotomy |
| **Epileptic seizure** | Grand mal: clonic convulsions, frothing at mouth, unconsciousness | Patient on floor, protect from injury, loosen clothing; physician |
| **Insulin shock** | Hunger, weakness, dizziness, mental confusion, disorientation, irritability | Oral sugar if conscious. If unconscious, **50% dextrose IV 20-30 cc (child)**, 50 cc (adult); physician |
| **Diabetic acidosis** | Thirst, frequent urination, loss of appetite, fruity (acetone) breath, vertigo, coma | Keep warm until hospitalized |
| **Drug toxicity** | Central nervous system excitement, then depression; convulsions; unconsciousness | Supportive treatment until hospitalized |
| **Cerebrovascular accident** | Hemiplegia; slow, deep breathing; eyes deviate to one side; speech impairment | Avoid unnecessary movements, keep warm, oxygen until hospitalized |
| **Angina pectoris** | Substernal and precordial pain radiating to arm, rapid pulse | Oxygen; sublingual nitroglycerin tablet, repeat 3 minutes (x 3); hospitalization |
| **Myocardial infarction** | Severe, persistent substernal pain (printed "gain") radiating to left arm; possible cyanosis; cold clammy skin; no relief with nitroglycerin | Oxygen, supportive therapy, keep warm until hospitalized |
| **Cardiac arrest** | 20-30 seconds of gasping respirations, respiratory arrest, no pulse, cyanosis, pupils dilated, centric and fixed | Place patient on floor, CPR until hospitalization |
| **Adrenal crisis** | Past history of episodes, weakness, pallor, perspiration, weak and rapid pulse | Oxygen and supportive therapy until hospitalized; **Decadron IV or IM 1-4 mg (child)**, 4-6 mg (adult) |

[WARNING] Extra, not in the book: the table prints "IV or intralingual" for epinephrine in anaphylaxis. Current guidelines give the first dose **intramuscularly** into the outer thigh: **0.01 mg/kg of 1:1000** (0.01 mL/kg), up to 0.3 mg in a child and 0.5 mg in an adult. Undiluted 1:1000 is not given as an IV bolus."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Rapid Review",
                "content": """* **30, 60 and 150 pounds:** the weights behind the dose table *(TPD4 p865)*.
* **0.125 to 0.25 cc** of 1:1000 epinephrine: child in anaphylaxis or severe asthma *(TPD4 p867)*.
* **Catch question:** what is the best emergency treatment? Prevention *(TPD4 p867)*.
* **Catch question:** why not give several drugs at once? It confuses the diagnosis for the medical team *(TPD4 p865)*.
* **Catch question:** must a pedodontist know adult doses? Yes: parents in the waiting room and adolescents *(TPD4 p865)*."""
            },
            {
                "title": "7. Must-Draw Diagram: Emergency Response Pathway",
                "content": """Draw a **flowchart**: prevention (history, examination, preparation), then stop treatment and stay calm, then airway, breathing, circulation, then symptomatic drug with a definite indication, then physician or hospital. Beside it draw the **dose range bar** from 30 to 60 pounds with the epinephrine figures. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Insulin Shock versus Syncope versus Anaphylaxis (TPD4 p867)",
                "headers": ["Feature", "Insulin shock", "Syncope", "Anaphylaxis"],
                "rows": [
                    ["Key sign", "Hunger, confusion, irritability", "Slow, weak pulse; cold, clammy skin", "Rash, itching, wheezing"],
                    ["First drug", "Sugar by mouth or 50% dextrose IV", "Oxygen, ammonia stimulant", "Epinephrine 1:1000"],
                    ["Send to", "Physician", "Recovers with position", "Hospital"]
                ]
            }
        ],
        "must_draw": "Emergency response flowchart (prevention; stop and stay calm; airway, breathing, circulation; symptomatic drug; physician or hospital) with a dose range bar from 30 to 60 pounds.",
        "viva_questions": [
            "Define emergency as in Dorland's dictionary. (Answer: A sudden, urgent, usually unforeseen occurrence requiring immediate action [TPD4 p859].)",
            "Name three simple preventive measures. (Answer: Careful medical history, general physical examination, proper preoperative preparation [TPD4 p859].)",
            "What is the best form of emergency therapy? (Answer: Prevention [TPD4 p867].)",
            "What comes before symptomatic treatment? (Answer: Airway, breathing and circulation [TPD4 p865].)",
            "Two rules about drugs in an emergency? (Answer: Never without a definite indication; avoid multiple drug therapy [TPD4 p865].)",
            "What does the first dose in the range stand for? (Answer: The approximate dose for a 30-pound child [TPD4 p865].)",
            "What does the second dose stand for? (Answer: A 60-pound child [TPD4 p865].)",
            "Adult dose is based on which weight? (Answer: 150 pounds [TPD4 p865].)",
            "Why list a range and not milligrams per kilogram? (Answer: Calculation is too slow, and the exact weight may be unknown [TPD4 p865].)",
            "Epinephrine for a child in anaphylaxis? (Answer: 1:1000, 0.125 to 0.25 cc [TPD4 p867].)",
            "Benadryl for a child? (Answer: 25 to 50 mg, orally if mild and IM if moderate [TPD4 p867].)",
            "IV dextrose for an unconscious child in insulin shock? (Answer: 50 percent dextrose, 20 to 30 cc [TPD4 p867].)",
            "Decadron for a child in adrenal crisis? (Answer: 1 to 4 mg IV or IM [TPD4 p867].)",
            "What should the emergency manual contain? (Answer: Treatment of potential emergencies and the duties of each staff member [TPD4 p867].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 2
    # ------------------------------------------------------------------
    {
        "id": "hosp_ch66_syncope_shock_pressure",
        "title": "Syncope, Shock, Hypotension and Hypertension in the Dental Chair",
        "badge": "15-Mark Essay Model",
        "category": "Hospital Dentistry and Drugs",
        "reading_time": "12 min read",
        "key_points": [
            "Syncope is a transient loss of consciousness due to cerebral anoxia, and perhaps the most common untoward accident in the dental clinic (TPD4 Reference, p866).",
            "Early signs: warmth, pallor, perspiration, nausea, tachycardia of 80 to 120 per minute. Late signs: bradycardia, hypotension, yawning, dilated pupils (TPD4 Reference, p866).",
            "Treatment of syncope: head lower than the feet, loosen clothes, clear airway, ammonia, 100 percent oxygen (TPD4 Reference, p866).",
            "Atropine 0.6 mg in 5 mL of water, slowly IV, for bradycardia (TPD4 Reference, p862, p866).",
            "Shock: circulatory deficiency, cardiac or vasomotor in origin, with marked hypotension (TPD4 Reference, p859).",
            "Shock position: head lower than the feet, 15 degree Trendelenburg (TPD4 Reference, p859).",
            "Hypertensive in the preoperative phase: blood pressure above 160/100 (TPD4 Reference, p861)."
        ],
        "clinical_pearl": "Lower the head before you reach for a drug. Most faints end when the blood returns to the brain; if the child does not wake quickly, think of something other than syncope (last clause is extra).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Define syncope. Describe its predisposing factors, stages, clinical features, management and prevention in the dental office. (Questionnaire item 4, *TPD4 Reference, p867*: "How do you manage syncope?")
* **Short Notes (5 Marks each):** (a) Shock and its management in the dental setting (questionnaire item 1, *TPD4 Reference, p867*); (b) Hypotension during oral surgery; (c) Hypertensive episode in the dental chair.
* **Brief Answers (2 Marks each):** (1) Define shock; (2) Shock position; (3) Dose of atropine; (4) Early signs of syncope; (5) When may dental treatment restart after syncope?

### Formal Verbatim Definitions
> **Syncope:** "It is a transient loss of consciousness due to cerebral anoxia. It is perhaps the most common untoward accident seen in the dental clinic." *(TPD4 Reference, p866)*

> **Shock:** "It is a phenomenon marked by circulatory deficiency which is either cardiac or vasomotor in origin exhibiting marked hypotension." *(TPD4 Reference, p859)*

> **Hypertensive patient:** "When a patient exhibits blood pressure above 160/100 mm Hg is in the preoperative phase, he is labeled as hypertensive." *(TPD4 Reference, p861)*"""
            },
            {
                "title": "2. Syncope: Causes and Mechanism",
                "content": """*(TPD4 Reference, p866)*

**Predisposing factors:** anxiety, fear, sight of blood, pain, fasting, hot environment.

**Mechanism:**

1. Emotional stress releases **catecholamine**.
2. **Peripheral resistance falls** and blood pools in the periphery.
3. **Blood pressure falls**.
4. Cerebral blood flow suddenly decreases; the patient loses consciousness."""
            },
            {
                "title": "3. Syncope: Signs and Stages",
                "content": """### Course *(TPD4 Reference, p866)*
* First: weakness, warmth, nausea, pain in the epigastrium, hunger.
* Then: sweating, dizziness, pallor, light headedness, low pulse pressure.
* If not treated at this stage: unconsciousness with ashen gray skin, shallow respiration, low blood pressure and weak pulse.

### Early and Late Manifestations *(TPD4 Reference, p866)*
| Early | Late |
| :--- | :--- |
| Warmth | Pupillary dilation |
| Pallor | Yawning |
| Perspiration | Hyperpnea |
| Nausea | Cold peripheries |
| Blood pressure may be normal | **Hypotension** |
| **Significant tachycardia (80-120 beats/min)** | **Bradycardia** |
| | Visual disturbances, dizziness, finally syncope |

### Clinical Stages *(TPD4 Reference, p866)*
| Stage | Presents as |
| :--- | :--- |
| **1. Presyncope** | The early and late signs above; precedes syncope by about **30 seconds** |
| **2. Syncope** | Jerky, irregular or shallow, imperceptible breathing or apnea; dilated pupils; convulsions; bradycardia; asystole; hypotension; weak pulse |
| **3. Postsyncope** | Regains consciousness; short period of disorientation; blood pressure begins to rise; heart rate comes to base line; pulse becomes stronger |

[NOTE] The book prints no list under "Presyncope", only the 30 second figure. The reading that the early and late signs belong there is added."""
            },
            {
                "title": "4. Syncope: Treatment and Prevention",
                "content": """### Treatment, Step by Step *(TPD4 Reference, p866)*
1. **Position:** supine with legs raised. In the dental chair, lower the back at once so that the **head is lower than the feet**. This helps venous return to the heart and oxygenated blood to the brain.
2. **Loosen** tight clothing.
3. **Patent airway:** remove any foreign body by hand or with suction.
4. **Aromatic spirit of ammonia** by inhalation, or **cold sponges** to the face, for reflex stimulation.
5. **100 percent oxygen.**
6. **Bradycardia:** atropine **0.6 mg in 5 mL of water**, slowly, intravenously.
7. **Persistent hypotension:** drugs like phenylephrine.

### Dental Treatment Considerations *(TPD4 Reference, p866-867)*
* Delay further dental treatment for **24 hours**, especially if the patient lost consciousness.
* A patient who lost consciousness must **not leave unescorted or drive** a motor vehicle.
* Determine the **cause** of the episode before completing further treatment.
* **Stress** is the major cause; prevention is the key: complete medical history and thorough evaluation.
* Use stress management protocols and **morning appointments**; consider sedation.
* Ensure that patients **do not miss meals** before treatment."""
            },
            {
                "title": "5. Shock",
                "content": """### Signs and Symptoms *(TPD4 Reference, p859)*
* Unconscious, with **ashen gray face** and **cold, clammy skin**.
* Mucous membrane pale; lips, nails, finger tips and ear lobules **grayish blue**.
* Face expressionless with sunken eyes.
* Pupils **dilated**, react feebly to light.
* Pulse **weak and thready**; respiration shallow and irregular; temperature **subnormal**.

### Treatment *(TPD4 Reference, p859)*
1. **Position:** head lower than the feet, **15 degree Trendelenburg**.
2. **Body heat:** blanket, and a hot water bottle between the thighs.
3. **Airway:** check for obstruction and keep it patent.
4. **Blood loss:** in hemorrhagic shock control it with pressure packs.
5. **Fluids:** plasma expanders or Ringer's lactate, to maintain the intravenous line and restore volume.
6. **100 percent oxygen.**
7. **Monitor** blood pressure, pulse rate and respiratory rate constantly.
8. **Hydrocortisone** sodium hemisuccinate **100 mg in 5 mL** of water IV, as the stress bearing factor.
9. **Mephentermine** to raise the blood pressure.
10. **Atropine** for bradycardia.
11. **Broad spectrum antibiotics.**
12. **Narcotic analgesic** for pain."""
            },
            {
                "title": "6. Hypotension",
                "content": """*(TPD4 Reference, p862)*

A fall in blood pressure during oral surgical procedures can be due to a simple common fainting attack.

* **Signs:** weak pulse, bradycardia, confusion, restlessness, nausea, stupor.

**Treatment:**

1. Supine position with **legs raised**.
2. 100 percent oxygen.
3. IV line maintained with Ringer lactate.
4. **Atropine 0.6 mg in 5 mL** of sterile water, slowly IV, if the pulse is "less than 6 per minute". Stop when a good volume radial pulse of **72 per minute** appears.
5. **Mephentermine 15 mg** intramuscularly.
6. **Hydrocortisone succinate 100 mg** to combat stress.

[NOTE] "Less than 6 per minute" is as printed on p862; it is a probable misprint for 60 per minute (extra)."""
            },
            {
                "title": "7. Hypertension",
                "content": """*(TPD4 Reference, p861-862)*

* **Label:** blood pressure above **160/100** in the preoperative phase.
* **Symptoms:** headache, dizziness, nausea, even vomiting.
* **Fundus:** hemorrhages or blood spots over the retina, with increased intracranial tension.

**Treatment:**

1. Avoid it by **proper premedication**.
2. During an operation: let the patient rest in a **semi sitting** position.
3. Oxygen may be given to bring down the blood pressure.
4. Injection **diazepam**: normally settles stress related hypertension.
5. Injection **furosemide IV**, maintained as preparation for any serious emergency.
6. **Nifedipine 10 mg** capsule sublingually to bring the pressure down."""
            },
            {
                "title": "8. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Tachycardia first, bradycardia later** in syncope *(TPD4 p866)*.
* **30 seconds:** warning before syncope *(TPD4 p866)*. **24 hours:** delay before more treatment *(TPD4 p866)*.
* **15 degrees:** Trendelenburg tilt in shock *(TPD4 p859)*.
* **Catch question:** which patient sits semi upright, and which lies flat? Hypertensive sits; hypotensive lies with legs raised *(TPD4 p862)*.
* **Catch question:** why must a child eat before a visit? Fasting predisposes to syncope *(TPD4 p866-867)*."""
            },
            {
                "title": "9. Must-Draw Diagram: Supine Position and Syncope Stages",
                "content": """Draw the **dental chair lowered** with the head below the level of the feet and an arrow for venous return. Under it draw the **three stages**: presyncope (30 seconds), syncope, postsyncope, with the heart rate line rising and then falling. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Syncope versus Shock (TPD4 p859, p866)",
                "headers": ["Feature", "Syncope", "Shock"],
                "rows": [
                    ["Basis", "Cerebral anoxia, transient", "Circulatory deficiency, cardiac or vasomotor"],
                    ["Common cause", "Fear, pain, fasting, heat", "Blood or fluid loss and others"],
                    ["Pulse", "Fast, then slow and weak", "Weak and thready"],
                    ["Temperature", "Early warmth", "Subnormal"],
                    ["Position", "Supine, legs raised", "15 degree Trendelenburg"],
                    ["Main treatment", "Position, ammonia, oxygen", "Fluids, oxygen, hydrocortisone, mephentermine"]
                ]
            },
            {
                "title": "Hypotension versus Hypertension in the Chair (TPD4 p861-862)",
                "headers": ["Feature", "Hypotension", "Hypertension"],
                "rows": [
                    ["Symptoms", "Confusion, restlessness, nausea, stupor", "Headache, dizziness, nausea, vomiting"],
                    ["Position", "Supine, legs raised", "Semi sitting"],
                    ["Drugs", "Atropine 0.6 mg, mephentermine 15 mg, hydrocortisone 100 mg", "Diazepam, furosemide, nifedipine 10 mg sublingual"]
                ]
            }
        ],
        "must_draw": "Dental chair lowered with the head below the feet, and the three stages of syncope with a heart rate line that rises and then falls.",
        "viva_questions": [
            "Define syncope. (Answer: A transient loss of consciousness due to cerebral anoxia [TPD4 p866].)",
            "Most common untoward accident in the dental clinic? (Answer: Syncope [TPD4 p866].)",
            "Name four predisposing factors for syncope. (Answer: Anxiety, fear, sight of blood, pain; also fasting and a hot environment [TPD4 p866].)",
            "Heart rate in early syncope? (Answer: Tachycardia, 80 to 120 beats per minute [TPD4 p866].)",
            "Heart rate in late syncope? (Answer: Bradycardia [TPD4 p866].)",
            "How long is presyncope? (Answer: It precedes syncope by about 30 seconds [TPD4 p866].)",
            "First step in syncope? (Answer: Lower the head below the feet [TPD4 p866].)",
            "Dose of atropine for bradycardia? (Answer: 0.6 mg in 5 mL of water, slowly IV [TPD4 p862, p866].)",
            "When is atropine stopped? (Answer: When a good volume radial pulse of 72 per minute appears [TPD4 p862].)",
            "How long is treatment delayed after syncope? (Answer: 24 hours [TPD4 p866].)",
            "Define shock. (Answer: Circulatory deficiency, cardiac or vasomotor in origin, exhibiting marked hypotension [TPD4 p859].)",
            "Position in shock? (Answer: Head lower than the feet, 15 degree Trendelenburg [TPD4 p859].)",
            "Hydrocortisone dose in shock? (Answer: 100 mg in 5 mL of water IV [TPD4 p859].)",
            "Which drug raises blood pressure in shock? (Answer: Mephentermine [TPD4 p859]; 15 mg IM in hypotension [p862].)",
            "Preoperative blood pressure that labels a patient hypertensive? (Answer: Above 160/100 [TPD4 p861].)",
            "Sublingual drug for a hypertensive episode? (Answer: Nifedipine 10 mg [TPD4 p862].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 3
    # ------------------------------------------------------------------
    {
        "id": "hosp_ch66_allergy_anaphylaxis",
        "title": "Allergic Reaction and Anaphylaxis: Gell and Coombs Classification, Signs and Management",
        "badge": "Short Note Model",
        "category": "Hospital Dentistry and Drugs",
        "reading_time": "8 min read",
        "key_points": [
            "Gell and Coombs: type 1 IgE, type 2 cytotoxic, type 3 immune complex, type 4 delayed (TPD4 Reference, p859).",
            "Type 1 is the most life threatening and appears in a few minutes (TPD4 Reference, p859).",
            "Cutaneous reactions are the most common (TPD4 Reference, p859).",
            "Epinephrine is the drug of choice in a severe reaction (TPD4 Reference, p860).",
            "Adult IM epinephrine 1:1000: 0.3 to 0.5 mg, repeated in 10 to 20 minutes (TPD4 Reference, p860).",
            "Child: epinephrine 1:1000, 0.125 to 0.25 cc (TPD4 Reference, p867).",
            "Corticosteroids are too slow acting for the emergency itself (TPD4 Reference, p860)."
        ],
        "clinical_pearl": "A rash alone gets an antihistamine. A rash with a wheeze or a falling blood pressure gets epinephrine, at once.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Classify hypersensitivity reactions. Describe the signs, symptoms and management of anaphylaxis in the dental office.
* **Short Notes (5 Marks each):** (a) Management of anaphylaxis in the dental operatory (questionnaire item 2, *TPD4 Reference, p867*); (b) Gell and Coombs classification; (c) Angioedema.
* **Brief Answers (2 Marks each):** (1) Drug of choice in anaphylaxis; (2) Child dose of epinephrine; (3) Which type is IgE mediated? (4) Two antihistamines with doses; (5) Why are corticosteroids not the first drug?

### Formal Verbatim Definitions
> **Allergic reaction:** "It is an unwanted response of the body to a complete dose of the drug. It is the result of immunological response of/in the individual." *(TPD4 Reference, p859)*

> **Anaphylaxis:** "This is a severe systemic type allergic reaction and is a medical emergency." *(TPD4 Reference, p860)*"""
            },
            {
                "title": "2. Gell and Coombs Classification",
                "content": """*(TPD4 Reference, p859)*

| Type | Name | Mediator | Time |
| :--- | :--- | :--- | :--- |
| **Type 1** | IgE-mediated hypersensitivity; **most life threatening** | IgE | Few minutes |
| **Type 2** | Cytotoxic or cytolytic, antibody mediated | IgM or IgG antibodies | Not given |
| **Type 3** | Immune complex mediated | IgM, IgG; soluble metabolite | 1-4 weeks |
| **Type 4** | Delayed hypersensitivity | Sensitized T cell lymphocytes | Not given |"""
            },
            {
                "title": "3. Signs and Symptoms",
                "content": """### Allergic Reaction *(TPD4 Reference, p859-860)*
* **Cutaneous (most common):** urticarial, exanthematous and eczematoid reactions. Itching is common. Exfoliative dermatitis and bullous dermatosis can also occur.
* **Angioedema (swelling):** from slight swelling of the lips, eyelids and face to more uncomfortable swelling of the mouth, throat and extremities.
* **Respiratory:** tightness in chest, sneezing, **bronchospasm**. Bronchospasm is a generalized contraction of bronchial smooth muscles that restricts airflow, sometimes with edema of the bronchiolar mucosa. It is more common with asthma or infection, and can follow inhalation of a foreign substance.
* **Ocular:** conjunctivitis and watering of eyes.
* **Hypotension** can occur with any allergic reaction.

### Anaphylaxis *(TPD4 Reference, p860)*
| System | Signs |
| :--- | :--- |
| **Cardiovascular shock** | Pallor, syncope, palpitations, tachycardia, hypotension, arrhythmias, convulsions |
| **Respiratory** | Sneezing, cough, wheezing, tightness in chest, bronchospasm, laryngospasm |
| **Skin** | Warm and flushed, with itching, urticaria and angioedema |
| **Gastrointestinal** | Nausea, vomiting, abdominal cramps, diarrhea |"""
            },
            {
                "title": "4. Management",
                "content": """### General Treatment *(TPD4 Reference, p860)*
1. **ABCs.** Maintain airway, give oxygen, and determine possible need for intubation or a surgical airway.
2. Monitor vital signs.
3. If in shock: horizontal or slight Trendelenburg position.

### Mild Reactions *(TPD4 Reference, p860)*
* **Antihistamines** are usually effective: **Benadryl 50-100 mg** or **chlorpheniramine maleate 4-12 mg**, PO, IV or IM (child: Benadryl 25-50 mg, *p867*).
* Identify and remove the allergen.
* Follow-up medications in **4-6 hours**.

### Severe Reactions *(TPD4 Reference, p860)*
1. If available, start IV fluids.
2. **Epinephrine is the drug of choice**, usually prepackaged 1:1,000 in 1 mg vials or syringe.

| Route or situation | Dose as printed |
| :--- | :--- |
| **IV in place** | Titrate 1:1,000 solution to effect |
| IV, drop in blood pressure minimal | Start with 0.5 mL (0.5 mg) |
| IV, drop in blood pressure severe | Start with 2 mL (2 mg) |
| IV repeat | After 2 minutes if needed |
| **No IV: IM** | 1:1,000 (1 mg/cc), **0.3 to 0.5 mg (0.3-0.5 cc)** |
| IM repeat, adult | In 10 to 20 minutes |
| **Intubated patient** | Can be given endotracheally |
| **Child** *(p867)* | 1:1000, **0.125-0.25 cc** |

[WARNING] The IV doses of 0.5 to 2 mg of undiluted 1:1,000 epinephrine are printed on p860 and are adult figures. Current practice prefers the IM route for the first dose (extra). For a child quote the 0.125-0.25 cc figure.

### Corticosteroids *(TPD4 Reference, p860)*
* For asthma, edema or pruritus. **Too slow acting** for an emergency situation.
* Hydrocortisone sodium succinate (Solu-Cortef) **100-500 mg** IV or IM, or dexamethasone (Decadron) **4-12 mg** IV or IM.
* Repeat at **1, 3, 6 and 10 hours** as the severity of symptoms requires."""
            },
            {
                "title": "5. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Epinephrine first**, antihistamine second, steroid last *(order from TPD4 p860)*.
* **0.3 to 0.5 mg IM** adult; **0.125 to 0.25 cc** child *(TPD4 p860, p867)*.
* **Catch question:** which type of reaction comes 1 to 4 weeks later? Type 3 *(TPD4 p859)*.
* **Catch question:** which type needs no antibody? Type 4, sensitized T cells *(TPD4 p859)*.
* **Catch question:** most common allergic sign? A skin reaction *(TPD4 p859)*."""
            },
            {
                "title": "6. Must-Draw Diagram: Allergy Decision Chart",
                "content": """Draw **two columns** from one box "allergic signs": mild (skin only) leads to antihistamine; severe (wheeze or low blood pressure) leads to epinephrine 1:1000, oxygen and hospital. Add a strip with the **four Gell and Coombs types**. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Mild Allergic Reaction versus Anaphylaxis (TPD4 p859-860, p867)",
                "headers": ["Feature", "Mild allergic reaction", "Anaphylaxis"],
                "rows": [
                    ["Extent", "Skin, eyelids, face", "Whole body"],
                    ["Breathing", "Normal", "Wheeze, bronchospasm, laryngospasm"],
                    ["Blood pressure", "Usually kept", "Severe drop"],
                    ["First drug", "Benadryl 25-50 mg child, 50-100 mg adult", "Epinephrine 1:1000, 0.125-0.25 cc child, 0.5 cc adult"],
                    ["Next step", "Physician", "Hospitalization"]
                ]
            }
        ],
        "must_draw": "Allergy decision chart: skin signs only to antihistamine; wheeze or low blood pressure to epinephrine 1:1000, oxygen and hospital; with a strip of the four Gell and Coombs types.",
        "viva_questions": [
            "Define an allergic reaction. (Answer: An unwanted response of the body to a complete dose of the drug, the result of immunological response of/in the individual [TPD4 p859].)",
            "Define anaphylaxis. (Answer: A severe systemic type allergic reaction and a medical emergency [TPD4 p860].)",
            "Who classified hypersensitivity into four types? (Answer: Gell and Coombs [TPD4 p859].)",
            "Which type is IgE mediated? (Answer: Type 1, the most life threatening [TPD4 p859].)",
            "What mediates type 2? (Answer: IgM or IgG cytotoxic antibodies [TPD4 p859].)",
            "When does type 3 appear? (Answer: 1 to 4 weeks [TPD4 p859].)",
            "What mediates type 4? (Answer: Sensitized T cell lymphocytes [TPD4 p859].)",
            "Most common allergic manifestation? (Answer: Cutaneous reactions [TPD4 p859].)",
            "What is angioedema? (Answer: Swelling of the lips, eyelids and face, up to the mouth, throat and extremities [TPD4 p859].)",
            "Drug of choice in a severe reaction? (Answer: Epinephrine [TPD4 p860].)",
            "Adult IM dose of epinephrine? (Answer: 0.3 to 0.5 mg of 1:1,000 [TPD4 p860].)",
            "When is the IM dose repeated? (Answer: In 10 to 20 minutes [TPD4 p860].)",
            "Child dose? (Answer: 0.125 to 0.25 cc of 1:1000 [TPD4 p867].)",
            "Dose of chlorpheniramine? (Answer: 4 to 12 mg PO, IV or IM [TPD4 p860].)",
            "Why are corticosteroids not used first? (Answer: They are too slow acting [TPD4 p860].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 4
    # ------------------------------------------------------------------
    {
        "id": "hosp_ch66_respiratory_emergencies",
        "title": "Respiratory Emergencies: Airway Obstruction, Aspirated Objects, Asthma and Hyperventilation",
        "badge": "15-Mark Essay Model",
        "category": "Hospital Dentistry and Drugs",
        "reading_time": "13 min read",
        "key_points": [
            "Acute airway obstruction is the major cause of nontraumatic cardiac arrest in infants and children (TPD4 Reference, p860).",
            "Prevention: rubber dam, 4 x 4 inch pharyngeal gauze curtain, floss ligature on small instruments (TPD4 Reference, p860).",
            "Infant under 1 year: back slaps combined with chest thrusts (TPD4 Reference, p861).",
            "Aspirated object: left lateral decubitus position and cough; if not retrieved, radiographs and bronchoscopy (TPD4 Reference, p860).",
            "Asthma attack: stop, upright, albuterol 2 puffs every 2 minutes, oxygen 10 L/minute (TPD4 Reference, p861).",
            "Hyperventilation gives respiratory alkalosis; rebreathe in a paper bag 6 to 10 times a minute (TPD4 Reference, p861).",
            "TOP: asthmatic attack, sit leaning forward, 100 percent oxygen, 0.3 ml of 1:1000 epinephrine subcutaneously (TOP Reference, p560)."
        ],
        "clinical_pearl": "A child who coughs loudly is still moving air: let the child cough. A child who is silent, blue and struggling is not: act at once (reading added from the partial and complete obstruction lists).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Discuss acute airway obstruction in the pediatric dental patient: causes, prevention, signs and management.
* **Short Notes (5 Marks each):** (a) Management of an asthmatic attack in the dental chair; (b) Hyperventilation; (c) Swallowed and aspirated objects; (d) Dental considerations for the asthmatic child.
* **Brief Answers (2 Marks each):** (1) Three ways to prevent aspiration; (2) Maneuver for an infant; (3) Phases of complete obstruction; (4) Extrinsic asthma; (5) Globus hystericus.

### Formal Verbatim Definitions
> **Bronchospasm:** "Bronchospasm is a generalized contraction of bronchial smooth muscles resulting in the restriction of airflow." *(TPD4 Reference, p860)*

> **Hyperventilation:** "It denotes the increase in alveolar ventilation disturbing the optimum levels of oxygen and carbon dioxide. It is caused by abnormally rapid and deep breathing leading to respiratory alkalosis." *(TPD4 Reference, p861)*

> **Asthma:** "Asthma is a disease of airways that is characterized by an increased responsiveness of the tracheobronchial tree to a multiplicity of stimuli." *(TOP Reference, p560)*"""
            },
            {
                "title": "2. Airway Obstruction: Importance and Prevention",
                "content": """*(TPD4 Reference, p860)*

* **Acute airway obstruction is the major cause of nontraumatic cardiac arrest in infants and children.**
* **Sit down dentistry** (supine or semisupine) increases the incidence of airway obstruction.

| Object | Consequences |
| :--- | :--- |
| **Swallowed** | GI blockage, peritoneal abscess, perforations, peritonitis |
| **Aspirated** | Lung abscess, pneumonia, atelectasis |

### Prevention
| Measure | Detail |
| :--- | :--- |
| **Rubber dam** | Closes off the throat (reason added) |
| **Oral packing** | Pharyngeal curtain: 4 x 4 inch gauze pack, usually in sedated patients |
| **Ligature** | Dental floss tied to rubber dam clamps, endodontic instruments, cotton rolls, gauze pads and others |"""
            },
            {
                "title": "3. An Object Lost in the Mouth",
                "content": """*(TPD4 Reference, p860)*

1. **Assistant present:** supine or Trendelenburg position; remove the object with **Magill intubation forceps** or suction.
2. **Assistant not present:** patient bends over the arm of the chair with the **head down** and is encouraged to cough.

### Swallowed Object
* Consult a radiologist; radiographs to determine the location; medical consultation with the appropriate specialist.

### Aspirated Object
1. **Left lateral decubitus** position; encourage the patient to cough.
2. **Retrieved:** medical consultation before discharge.
3. **Not retrieved:** consult the radiologist, obtain radiographs, and perform **bronchoscopy** to visualize and retrieve it."""
            },
            {
                "title": "4. Complete and Partial Obstruction",
                "content": """### Complete Upper Airway Obstruction *(TPD4 Reference, p860)*
| Phase | Time | Signs |
| :--- | :--- | :--- |
| **First** | 1-3 minutes | Conscious; universal choking; struggling, paradoxical respirations without air movement or voice; increased blood pressure and heart rate |
| **Second** | 2-5 minutes | Loss of consciousness; decreased respiration, blood pressure and heart rate |
| **Third** | More than 3-5 minutes | Coma, absent vital signs, dilated pupils |

### Partial Obstruction *(TPD4 Reference, p860)*
| Good air flow | Poor air exchange |
| :--- | :--- |
| Forceful cough | Weak, ineffectual cough |
| Wheezing between coughs | "Crowing" sound on inspiration |
| Ability to breathe | Absent or altered voice sounds |
| | Possible cyanosis, lethargy, disorientation |

### Management *(TPD4 Reference, p861)*
1. **Position:** supine with feet elevated.
2. **Head tilt-chin lift.**
3. **A + B:** look, listen, feel. (3a) **Jaw-thrust** maneuver if indicated.
4. Repeat A + B.
5. **Rescue breathing**, if indicated.

### Establishing an Emergency Airway *(TPD4 Reference, p861)*
| Type | Procedures |
| :--- | :--- |
| **Noninvasive** | Back blows; manual thrust; abdominal thrust (**Heimlich maneuver**); chest thrust; finger sweep |
| **Infant under 1 year** | **Combination of back slaps and chest thrust** is the recommended protocol |
| **Surgical (invasive)** | **Tracheostomy and cricothyrotomy** |"""
            },
            {
                "title": "5. Bronchospasm and the Asthmatic Attack",
                "content": """Patients with bronchial asthma may develop acute bronchospasm, triggered by emotional stress and anxiety during treatment *(TPD4 Reference, p861)*.

### Types of Asthma *(TPD4 Reference, p861)*
| Type | Features |
| :--- | :--- |
| **Extrinsic** | Allergic; younger patients; type 1 hypersensitivity |
| **Intrinsic** | Older patients; nonallergic factors: cold temperatures, exercise, stress |

*TOP Reference (p560):* mostly allergic; dust, pollen, chocolate, respiratory infection, emotional disturbances, exhaustion, change of climate. About **10 percent** of children; male to female **2:1** in childhood, equal by 30 years.

### Signs of an Attack *(TPD4 Reference, p861)*
* Sense of suffocation; patient sits up as if fighting for air.
* Pressure or tightness in chest; chest distended.
* Nonproductive cough; expiratory and inspiratory wheezes.
* **Expiration prolonged** and harder than inspiration.
* Thick stringy mucus, expectorated at the end of a period of intense coughing.

**Severe attack:** cyanosis of the nail beds; perspiration and flushing; use of accessory muscles (sternocleidomastoid, shoulder, abdominal); confusion and agitation.

### Management of the Attack
| Step | *TPD4 Reference (p861)* | *TOP Reference (p560)* |
| :--- | :--- | :--- |
| Position | Easiest to breathe: usually upright, arms outstretched | Sitting, **leaning forward** |
| Inhaler | **Albuterol (Proventil) 2 puffs every 2 minutes** | Bring own inhaler to the visit |
| Oxygen | **10 L/minute** | **100 percent** |
| Epinephrine 1:1000 | Consider "0.3 g" every 20 minutes (as printed); child 0.125-0.25 cc subcutaneously *(p867)* | **0.3 ml subcutaneously** |
| Others | Stop treatment, monitor vital signs, call EMS if no improvement, start IV | |

[NOTE] "0.3 g" on p861 is a misprint for 0.3 mg, that is 0.3 mL of 1:1000 (working added; it agrees with *TOP Reference*).

### Dental Considerations for the Asthmatic Child
* History: how often the attacks come and what precipitates them *(TPD4 p861)*; severity and medication *(TOP p560)*.
* Morning appointments; inhaler on hand; consider prophylactic use before treatment *(TPD4 p861)*.
* Seat upright; treat soon after a dose of medication *(TOP p560)*.
* On corticosteroids: at risk from stress; *TOP* advises double or triple the steroid dosage *(TOP p560)*.
* **Aspirin, NSAIDs and penicillin are contraindicated** *(TOP p560)*. Local anesthesia can be given; nitrous oxide-oxygen sedation is most desirable *(TOP p560)*."""
            },
            {
                "title": "6. Hyperventilation",
                "content": """*(TPD4 Reference, p861)*

* Precipitated by anxiety, fear, nervousness and emotional stress, in a hysterical form at the conscious level. More common in **females**. It **lowers carbon dioxide** in the blood.

### Signs and Symptoms
* Dizziness; light-headed, giddy, impaired consciousness.
* Hard to breathe; uncontrolled overbreathing, respiratory rate **25-30 per minute**.
* Shaking and trembling; cold clammy hands (diaphoresis).
* Tight feeling in chest, chest pain, palpitations.
* **Globus hystericus:** feeling of a lump in the throat and suffocating.
* **Tingling** in hands, feet and perioral areas.
* Increase in blood pressure and heart rate.

### Treatment
1. Discontinue treatment and remove foreign objects from the mouth.
2. Position **upright**; assess the airway.
3. Reassure and calm the patient.
4. Breathe slowly and shallowly into a **paper bag or mask, 6-10 times per minute**.
5. Monitor vital signs.
6. If available, **Versed (midazolam)** IV 1 mg/minute up to 4-6 mg, or IM 5 mg, to calm the patient.
7. Determine what precipitated the attack.

[NOTE] The midazolam figures are adult doses. Oxygen is not in the list: the problem is too little carbon dioxide (reason added)."""
            },
            {
                "title": "7. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Under 1 year:** back slaps and chest thrusts, not abdominal thrusts *(TPD4 p861; last words added)*.
* **2 puffs every 2 minutes; 10 L/minute** *(TPD4 p861)*.
* **6 to 10 breaths a minute** into a paper bag *(TPD4 p861)*.
* **Catch question:** which side does the patient lie on after aspiration? Left lateral decubitus *(TPD4 p860)*.
* **Catch question:** which breath is longer in asthma? Expiration *(TPD4 p861)*.
* **Catch question:** acid-base change in hyperventilation? Respiratory alkalosis *(TPD4 p861)*."""
            },
            {
                "title": "8. Must-Draw Diagram: Choking Child Flowchart",
                "content": """Draw a **flowchart**: can the child cough and speak? Yes: encourage coughing. No: infant under 1 year, back slaps and chest thrusts; older child, back blows and Heimlich maneuver; still blocked, cricothyrotomy. Beside it draw an **infant face down on the forearm**. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Asthma versus Hyperventilation versus Airway Obstruction (TPD4 p860-861)",
                "headers": ["Feature", "Asthma", "Hyperventilation", "Airway obstruction"],
                "rows": [
                    ["Trigger", "Allergy, stress, cold, exercise", "Anxiety, fear", "Foreign object"],
                    ["Breathing", "Long expiration, wheeze", "Rapid, deep, 25-30 per minute", "Choking, no air movement"],
                    ["Special sign", "Thick stringy mucus", "Tingling, globus hystericus", "Crowing sound, loss of voice"],
                    ["Position", "Upright", "Upright", "Supine, feet elevated"],
                    ["Treatment", "Albuterol, oxygen, epinephrine", "Paper bag, reassurance", "Back blows, thrusts, forceps, surgical airway"]
                ]
            },
            {
                "title": "Extrinsic versus Intrinsic Asthma (TPD4 p861)",
                "headers": ["Feature", "Extrinsic", "Intrinsic"],
                "rows": [
                    ["Age", "Younger patients", "Older patients"],
                    ["Basis", "Type 1 hypersensitivity", "Nonallergic: cold, exercise, stress"]
                ]
            }
        ],
        "must_draw": "Choking child flowchart (cough and voice present or absent; infant back slaps and chest thrusts; older child Heimlich maneuver; cricothyrotomy) with an infant held face down on the forearm.",
        "viva_questions": [
            "Major cause of nontraumatic cardiac arrest in children? (Answer: Acute airway obstruction [TPD4 p860].)",
            "Why has airway obstruction become more frequent? (Answer: Sit down dentistry with a supine or semisupine patient [TPD4 p860].)",
            "Three ways to prevent aspiration? (Answer: Rubber dam, oral packing, floss ligature [TPD4 p860].)",
            "Size of the pharyngeal curtain? (Answer: 4 x 4 inch gauze pack [TPD4 p860].)",
            "Which forceps removes an object from the throat? (Answer: Magill intubation forceps [TPD4 p860].)",
            "Position after aspiration of an object? (Answer: Left lateral decubitus, and cough [TPD4 p860].)",
            "What if the aspirated object is not retrieved? (Answer: Radiographs and bronchoscopy [TPD4 p860].)",
            "First phase of complete obstruction? (Answer: 1 to 3 minutes; conscious, universal choking, no air movement or voice [TPD4 p860].)",
            "Sign of poor air exchange? (Answer: Weak cough, crowing on inspiration, altered voice, cyanosis [TPD4 p860].)",
            "Protocol for a choking infant under 1 year? (Answer: Back slaps with chest thrust [TPD4 p861].)",
            "Two surgical airways? (Answer: Tracheostomy and cricothyrotomy [TPD4 p861].)",
            "Two types of asthma? (Answer: Extrinsic and intrinsic [TPD4 p861].)",
            "Inhaler dose in an attack? (Answer: Albuterol, 2 puffs every 2 minutes [TPD4 p861].)",
            "Epinephrine in an asthmatic attack? (Answer: 0.3 ml of 1:1000 subcutaneously [TOP p560]; child 0.125 to 0.25 cc [TPD4 p867].)",
            "Drugs contraindicated in asthma? (Answer: Aspirin, NSAIDs and penicillin [TOP p560].)",
            "Define hyperventilation. (Answer: Increase in alveolar ventilation disturbing the optimum levels of oxygen and carbon dioxide [TPD4 p861].)",
            "Treatment of hyperventilation? (Answer: Upright, reassure, breathe into a paper bag 6 to 10 times a minute [TPD4 p861].)",
            "What is globus hystericus? (Answer: A feeling of a lump in the throat and suffocating [TPD4 p861].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 5
    # ------------------------------------------------------------------
    {
        "id": "hosp_ch66_cardiac_stroke",
        "title": "Cardiac Emergencies and Stroke: Angina, Myocardial Infarction, Cardiopulmonary Arrest and Cerebrovascular Accident",
        "badge": "Short Note Model",
        "category": "Hospital Dentistry and Drugs",
        "reading_time": "10 min read",
        "key_points": [
            "Angina: short dull substernal pressure, promptly relieved by rest or nitroglycerin (TPD4 Reference, p863).",
            "Infarction: long lasting pain not relieved by rest or nitroglycerin (TPD4 Reference, p863).",
            "Nitroglycerin 0.5 mg sublingually every 5 minutes (TPD4 Reference, p863).",
            "Infarction: chew 162 to 325 mg of aspirin (TPD4 Reference, p863).",
            "No elective surgery for 6 months after a myocardial infarction (TPD4 Reference, p862).",
            "Cardiopulmonary arrest: no chest movement, breath sounds, carotid or femoral pulse; dilated pupils (TPD4 Reference, p862).",
            "A transient ischemic attack is a forewarning of a major stroke (TPD4 Reference, p865)."
        ],
        "clinical_pearl": "These are usually emergencies of the parent or grandparent in your waiting room. Sit chest pain up, lay arrest down.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Short Notes (5 Marks each):** (a) Management of angina pectoris in the dental office; (b) Differentiate angina from myocardial infarction; (c) Cardiopulmonary arrest; (d) Cerebrovascular accident.
* **Brief Answers (2 Marks each):** (1) Dose of nitroglycerin; (2) Aspirin in infarction; (3) Elective surgery after infarction; (4) Signs of cardiac arrest; (5) What is a TIA?

### Formal Verbatim Definitions
> **Ischemic heart disease:** "It denotes ischemia of the myocardium leading to arrhythmias, angina pectoris, myocardial infarction and sudden death." *(TPD4 Reference, p862)*

> **Cardiopulmonary arrest:** "There is sudden arrest of ventilation and circulation." *(TPD4 Reference, p862)*

> **Cerebrovascular accident:** "A cerebrovascular accident (CVA or stroke) or a transient ischemic attack (TIA) is caused by an interruption of blood flow to the brain." *(TPD4 Reference, p865)*"""
            },
            {
                "title": "2. Ischemic Heart Disease and Angina",
                "content": """### Features *(TPD4 Reference, p862-863)*
* Tightness in the chest, sensation of choking, and **referred pain in the left arm and shoulder**; it may be referred to the **jaw and neck** or the epigastric region.
* Precipitated by exertion or by the stress of dental treatment.
* **Mechanism of angina:** a coronary artery narrowed by atherosclerosis cannot supply enough oxygenated blood to the heart muscle.
* Angina is a **dull heavy pressure of short duration**, with prompt relief by rest or nitroglycerin.

### Treatment of an Acute Attack
1. Stop dental treatment immediately.
2. Semireclining *(p862)*, semi-upright or upright *(p863)* position.
3. **Nitroglycerin** sublingually: **0.5 mg every 5 minutes** *(p863)*.
4. Oxygen.
5. Call the patient's physician at once *(p862)*.
6. Monitor, assess and record vital signs *(p863)*.

[NOTE] The repeat interval is printed three ways: "can be repeated after 5 times" *(p862)*, every 5 minutes *(p863)*, and 3 minutes, three times *(p867)*. Quote every 5 minutes."""
            },
            {
                "title": "3. Acute Myocardial Infarction",
                "content": """### Signs *(TPD4 Reference, p863)*
* Central, substernal discomfort that may radiate to shoulder, neck, jaw or epigastric region.
* Dyspnea, syncope, diaphoresis, sudden death.
* Pain **not relieved** by rest or nitroglycerin and of **long duration**.
* Women may have different signs: **upper abdominal pain and fatigue**.

[NOTE] The list on p863 also repeats "short duration" from the angina list; it contradicts the "long duration" line and is probably a printing slip.

### Treatment *(TPD4 Reference, p862-863)*
1. Semi-upright or upright position; oxygen.
2. Nitroglycerin 0.5 mg SL every 5 minutes.
3. "Initiate fibrinolysis": if possible the patient **chews 162-325 mg of aspirin**.
4. Calm and reassure the patient.
5. Small amounts of **morphine** for pain *(p862)*.
6. **Atropine** if there is bradycardia *(p862)*.
7. **No elective surgery for 6 months** after a recent infarction *(p862)*."""
            },
            {
                "title": "4. Cardiopulmonary Arrest",
                "content": """### Causes and Signs *(TPD4 Reference, p862)*
* **Causes:** existing cardiovascular disease, anaphylaxis, toxic reactions of medicines, asphyxia and others.
* **Signs:** absent chest and abdominal movements, breath sounds, carotid and femoral pulse; unconscious with **dilated pupils**.

### Basic Life Support as Printed in This Chapter *(TPD4 Reference, p862)*
* **Airway:** for a suspected foreign body, roll the patient on one side and give **4-5 forceful blows** between the shoulder blades with the heel of the hand; then supine, with an abdominal thrust upward just below the sternum. Then lift with one hand under the neck and press the forehead with the other, so that the head tilts back.
* **Breathing:** seal the nostrils with thumb and index finger; deep inspiration, then exhale into the patient's mouth.
* **Circulation:** a sudden sharp thrust on the chest wall may restore the beating of the heart.
* **Cardiac massage:** heels of both hands one above the other, arms straight, kneeling; depress the lower sternum **1-1½ inch**, **60-80 per minute**.

### Advanced Life Support *(TPD4 Reference, p862)*
| Drug | Dose |
| :--- | :--- |
| **Adrenalin** | 1 mL of 1:1000 IV, followed by a bolus of dextrose |
| **Calcium** | 10 mL of 10 percent calcium gluconate IV |
| **Sodium bicarbonate** | 1 mEq/kg IV, to overcome acidosis |

**Sequence:** precordial thump, DC shock, DC shock, DC shock, endotracheal intubation, adrenalin, CPR in the ratio 5:1 (massage to ventilation), DC shock.

[WARNING] These figures (A-B-C order, 1-1½ inch, 60-80 per minute, 5:1) are **older** than those of the next chapter, which follows AHA 2010: C-A-B, at least 2 inches, at least 100 per minute, 30:2 *(TPD4 Reference, p870)*. In the exam give the Chapter 67 figures and mention this as the earlier method."""
            },
            {
                "title": "5. Cerebrovascular Accident and TIA",
                "content": """*(TPD4 Reference, p865)*

* Usually older patients, from atherosclerosis or untreated hypertension.
* **Causes:** blood clot, spasm of the arteries, or rupture of a blood vessel in the brain. Symptoms appear within seconds.
* **TIA:** short duration, resolves spontaneously. It is a **forewarning of a major ischemic CVA**, so a physician must evaluate the patient. A CVA may persist for months or years.

| Signs | Treatment |
| :--- | :--- |
| Altered level of consciousness | Maintain airway |
| Aphasia | Semi supine position |
| Unilateral muscle weakness or paralysis | Suction |
| Hemiplegia; slow, deep breathing; eyes deviate to one side; speech impairment *(p867)* | Monitor, assess and record vital signs; avoid unnecessary movements, keep warm, oxygen until hospitalized *(p867)* |"""
            },
            {
                "title": "6. High-Yield Viva Pearls & Rapid Review",
                "content": """* **0.5 mg every 5 minutes:** nitroglycerin *(TPD4 p863)*.
* **162 to 325 mg:** aspirin to chew *(TPD4 p863)*.
* **6 months:** no elective surgery after infarction *(TPD4 p862)*.
* **Catch question:** what tells infarction from angina? Pain that lasts and is not relieved by nitroglycerin *(TPD4 p863)*.
* **Catch question:** a stroke that clears in minutes, can it be ignored? No, a TIA warns of a major CVA *(TPD4 p865)*."""
            },
            {
                "title": "7. Must-Draw Diagram: Chest Pain Decision Chart",
                "content": """Draw a **chest outline** with pain spreading to the left arm, shoulder, neck and jaw. Beside it draw a **flowchart**: chest pain, sit up, oxygen, nitroglycerin 0.5 mg; relieved means angina, not relieved means infarction (aspirin 162 to 325 mg, hospital). View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Angina versus Myocardial Infarction (TPD4 p862-863)",
                "headers": ["Feature", "Angina", "Myocardial infarction"],
                "rows": [
                    ["Duration", "Short", "Long"],
                    ["Relief by rest or nitroglycerin", "Prompt", "None"],
                    ["Other signs", "Pressure sensation only", "Dyspnea, syncope, diaphoresis, sudden death"],
                    ["Extra drugs", "None", "Aspirin 162-325 mg, morphine"]
                ]
            },
            {
                "title": "Transient Ischemic Attack versus Stroke (TPD4 p865)",
                "headers": ["Feature", "TIA", "CVA"],
                "rows": [
                    ["Duration", "Short, resolves spontaneously", "Persists for months or years"],
                    ["Meaning", "Forewarning", "Established damage"]
                ]
            }
        ],
        "must_draw": "Chest outline with pain spreading to the left arm, shoulder, neck and jaw, and a flowchart from nitroglycerin to angina (relieved) or infarction (not relieved).",
        "viva_questions": [
            "What is ischemic heart disease? (Answer: Ischemia of the myocardium leading to arrhythmias, angina pectoris, myocardial infarction and sudden death [TPD4 p862].)",
            "Where is cardiac pain referred? (Answer: Left arm and shoulder; also jaw, neck and epigastric region [TPD4 p862-863].)",
            "Cause of anginal pain? (Answer: Coronary artery narrowed by atherosclerosis [TPD4 p863].)",
            "Dose of nitroglycerin? (Answer: 0.5 mg sublingually every 5 minutes [TPD4 p863].)",
            "How does infarction pain differ from angina? (Answer: Long lasting and not relieved by rest or nitroglycerin [TPD4 p863].)",
            "Different signs of infarction in women? (Answer: Upper abdominal pain and fatigue [TPD4 p863].)",
            "Dose of aspirin to chew? (Answer: 162 to 325 mg [TPD4 p863].)",
            "When is elective surgery allowed after infarction? (Answer: After 6 months [TPD4 p862].)",
            "Signs of cardiopulmonary arrest? (Answer: No chest movement, breath sounds, carotid or femoral pulse; dilated pupils [TPD4 p862].)",
            "Drugs of advanced life support? (Answer: Adrenalin 1 mL of 1:1000, 10 mL of 10 percent calcium gluconate, sodium bicarbonate 1 mEq/kg [TPD4 p862].)",
            "Why is sodium bicarbonate given? (Answer: To overcome acidosis [TPD4 p862].)",
            "Three causes of a stroke? (Answer: Blood clot, arterial spasm, rupture of a vessel [TPD4 p865].)",
            "Three signs of a stroke? (Answer: Altered consciousness, aphasia, unilateral weakness or paralysis [TPD4 p865].)",
            "Importance of a TIA? (Answer: Forewarning of a major ischemic CVA [TPD4 p865].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 6
    # ------------------------------------------------------------------
    {
        "id": "hosp_ch66_diabetic_adrenal_epilepsy",
        "title": "Diabetic Emergencies, Acute Adrenal Insufficiency and Epileptic Seizures",
        "badge": "15-Mark Essay Model",
        "category": "Hospital Dentistry and Drugs",
        "reading_time": "14 min read",
        "key_points": [
            "Hypoglycemia: pallor, sweating, tremor, hunger. Hyperglycemia: dry skin, acetone breath, rapid deep breathing (TPD4 Reference, p863).",
            "Conscious hypoglycemia: 20 gm of oral glucose; unconscious: 50 cc of 50 percent glucose IV (TPD4 Reference, p863).",
            "In doubt, treat as hypoglycemia, the life threatening condition (TOP Reference, p559).",
            "Normal cortisol production is about 20 mg a day (TPD4 Reference, p863).",
            "Acute adrenal insufficiency: hydrocortisone 100 mg IV, repeated every 6 hours for 24 hours (TPD Reference, p801).",
            "Most seizures last less than 2 minutes; beyond that establish IV and give a drug (TPD4 Reference, p865).",
            "Child: diazepam 0.2 to 0.5 mg/kg IV or IM (TPD4 Reference, p865)."
        ],
        "clinical_pearl": "A diabetic child who is confused gets sugar first. A little glucose does no harm if the sugar was already high, but waiting may kill if it was low.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Discuss the medical emergencies that may arise in a diabetic child in the dental office, with differential diagnosis and management.
* **Short Notes (5 Marks each):** (a) Management of an epileptic seizure in the dental chair; (b) Acute adrenal insufficiency; (c) Steroid supplementation before dental treatment; (d) Status epilepticus.
* **Brief Answers (2 Marks each):** (1) Kussmaul's respiration; (2) Dose of glucagon; (3) Pediatric dose of diazepam; (4) Addison's disease; (5) When is steroid supplementation not required?

### Formal Verbatim Definitions
> **Epilepsy:** "This is a central nervous system disturbance involving convulsions followed by loss of consciousness." *(TPD4 Reference, p865)*

> **Status epilepticus:** "When two or more seizures occur in succession, it is labeled as status epilepticus." *(TPD4 Reference, p865)*

> **Hyperglycemia (diabetic crisis):** "It develops when blood glucose levels rise over 11.1 mmol/l (fasting 8.0 mmol./litre). It develops more slowly than hypoglycemia." *(TOP Reference, p559)*"""
            },
            {
                "title": "2. Diabetic Emergencies: Signs",
                "content": """Two problems: **hypoglycemia (insulin shock)**, and **diabetic coma, ketoacidosis or hyperglycemia** *(TPD4 Reference, p863)*.

| Source | Hypoglycemia | Hyperglycemia |
| :--- | :--- | :--- |
| *TPD4 Reference (p863)* | Pallor, sweating, tremors, palpitation, generalized weakness, hunger pains, tachycardia, headache, confusion, visual and speech disturbances; ultimately coma | Dry skin, hypotension; history of polydipsia, polyuria and polyphagia; **acetone breath** with rapid deep breathing; looks ill and dehydrated, dry mouth, enophthalmos; ultimately diabetic coma |
| *TOP Reference (p559)* | Disorientation, blurred vision, lethargy, slurred speech, **strong bounding pulse**, nausea, stomach ache, sweaty skin, hunger, shaking, tingling around the mouth, increased gastric motility, hypothermia, loss of consciousness; seizures if treatment is delayed, which may be fatal | **Weak pulse**, rapid and deep breathing (**Kussmaul's respiration**), dry skin, acetone breath, frequent micturition, thirst, severe hypotension, abdominal pain and vomiting, loss of consciousness |

* **Diabetic (ketoacidotic) coma:** glucose between **300 and 600 mg/dl**, ketones in the urine, blood pH below **7.36** *(TOP Reference, p559)*."""
            },
            {
                "title": "3. Diabetic Emergencies: Management",
                "content": """### Hypoglycemia
| Situation | *TPD4 Reference (p863, p867)* | *TOP Reference (p559)* |
| :--- | :--- | :--- |
| **Conscious** | **20 gm of oral glucose** | Orange juice, soft drinks, candy |
| **Unconscious, IV** | **50 cc of 50 percent glucose** (child 20-30 cc) | Dextrose, 50 ml in "5%" concentration (as printed) |
| **Glucagon** | **1-2 mg IM** | **1 mg IM** |
| **Adrenalin 1:1000** | 0.5 cc subcutaneously; stimulates hepatic gluconeogenesis | 0.5 mg intramuscularly, after glucagon |
| **Steroid** | Hydrocortisone hemisuccinate 100 mg IV | Not given |

* *TOP Reference (p559):* give the injections if there is no recovery in **2-5 minutes** and the patient is unconscious. Recovery takes **5 to 10 minutes**. Give oral glucose when conscious, to prevent recurrence. No response after **five minutes**: start emergency procedures.

[NOTE] "5% concentration" is clear on the page image of *TOP* p559, but *TPD4* gives 50 percent twice (p863, p867). 5% is a probable misprint.

### Hyperglycemia
* *TPD4 Reference (p863):* circulating insulin is ineffective because tissue perfusion is poor, so **improve perfusion first: 1 liter of fluid in the first half hour**, then 1 liter per hour until dehydration is corrected. **Insulin** is the mainstay: it lowers blood sugar and prevents further lipolysis, so ketones and hydrogen ions do not accumulate.
* *TOP Reference (p559):* (1) open airway, in a hospital unit; (2) 100% oxygen and IV fluids to prevent vascular collapse; (3) finger stick glucose test; (4) insulin under controlled conditions, monitoring electrolytes and glucose; (5) recovery is slower than in insulin shock.
* The fluid volumes are adult figures (extra).

### If You Cannot Tell Which It Is *(TOP Reference, p559)*
**Treat as hypoglycemia**, which is life threatening. The small quantity of glucose will not worsen a hyperglycemic state."""
            },
            {
                "title": "4. Acute Adrenal Insufficiency",
                "content": """### Physiology *(TPD4 Reference, p863)*
* The adrenal cortex makes over **25 steroids** in three groups: **sex steroids, mineralocorticoids, glucocorticoids**. Glucocorticoids concern dentistry most.
* Physiologic cortisol is about **20 mg/day**. It lets the body adapt to stress and regulates blood pressure and glucose utilization.
* Stress (trauma, illness, fright, anesthesia) triggers cortisol. If the gland is suppressed, the link fails: **sudden shock and possibly death**.

| Type | Cause |
| :--- | :--- |
| **Primary (Addison's disease)** | TB, bacteremia, carcinoma, amyloidosis |
| **Secondary** | Pituitary disorder, hypothalamic disorder, **steroid therapy** |

* **Steroid therapy** suppresses the adrenal cortex and reduces natural cortisol. Patients on long-term steroids lose their ability to respond to stress; if stressed, symptoms of acute adrenal insufficiency may result.

### Signs and Symptoms *(TPD4 Reference, p863)*
Mental confusion; muscle weakness; fatigue; nausea and vomiting; hypotension; intense pains in abdomen, lower back or legs; mucocutaneous pigmentation; hypoglycemia; hyperkalemia; increased heart rate with decreased blood pressure.

### Management *(TPD4 Reference, p863; the steroid schedule in steps 5 and 6 is from TPD Reference, p801)*
1. Discontinue treatment; remove foreign objects from the mouth.
2. Initiate BLS and activate the emergency response system (ERS).
3. Place the patient **supine**; monitor and record vital signs.
4. Oxygen **5-10 L/minute**.
5. **Hydrocortisone 100 mg IV** (dexamethasone 4 mg) over **30 seconds**, or IM. Start on any suspicion.
6. Repeat **every 6 hours for 24 hours**. If stable, reduce to 50 mg (dexamethasone 4 mg) every 6 hours, then taper orally over **4-5 days**.
7. Quick reference dose, both editions: **Decadron IV or IM, 1-4 mg (child)**, 4-6 mg (adult), with oxygen and supportive therapy until hospitalized *(TPD4 Reference, p867)*.

[NOTE] The 4th edition stops its list at oxygen; it prints no hydrocortisone dose here. For dental treatment of a suppressed patient it asks for supplementation equivalent to **100 mg of cortisol** *(TPD4 Reference, p864)*.

### Is Steroid Supplementation Needed? *(TPD4 Reference, p864)*
Use stress reduction protocols and get a medical consult. These guidelines replace the old "rule of two's".

| Steroid history | Supplement? |
| :--- | :--- |
| More than 20 mg/day, stopped **more than 30 days** before | **No** |
| More than 20 mg/day, **within 30 days** | **Yes**, equivalent to 100 mg of cortisol |
| Alternate day dosing | **No**; treat on the off day |
| Currently on more than 20 mg daily | **Yes** |
| Currently on a subphysiologic daily dose | **No** |"""
            },
            {
                "title": "5. Epilepsy",
                "content": """### Features *(TPD4 Reference, p865)*
* Most patients know their problem; warn them of the importance of their long-term medicine.
* **Status epilepticus** is a serious emergency.
* **Other causes of convulsions:** high grade fever, brain tumor, head injury, hypoglycemia, drug toxicity. A careful history is therefore important.

### Classification of Seizures *(TPD4 Reference, p865)*
| Generalized | Partial |
| :--- | :--- |
| Tonic-clonic | Simple partial |
| Clonic | Complex partial |
| Tonic | Partial, secondarily generalized |
| Atonic | |
| Myoclonic | |
| Absence (petit mal) | |

### Treatment Protocol *(TPD4 Reference, p865)*
1. Most seizures last **less than 2 minutes**.
2. Activate EMS; assure patient and staff safety. On the floor, protected from injury, clothing loosened *(p867)*.
3. Oxygen; manage the airway; suction available.
4. Monitor vitals and pulse oximetry.
5. **More than 2 minutes:** establish IV and give a drug.

| Drug | Adult | Child |
| :--- | :--- | :--- |
| **Diazepam** | 5 to 10 mg IV/IM | **0.2 to 0.5 mg/kg IV/IM** |
| **Midazolam** | 0.05 to 0.1 mg/kg IV; 0.2 mg/kg IM (maximum 10 mg) | Same line; no separate child figure |
| **Dextrose**, if EMS has not arrived in more than 5 minutes | 50 mL bolus of 50 percent glucose | **2 mL/kg of 25 percent dextrose** |

6. Evaluate airway maintenance and cardiac rhythm.

* **Tongue:** the book advises a **blunt object between the teeth** to avoid crush injury.

[NOTE] Current first aid advice is to put nothing in the mouth during a seizure (extra, not in the source). Give the textbook line if asked for it, and add this."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Rapid Review",
                "content": """* **20 gm by mouth or 50 cc of 50 percent IV** *(TPD4 p863)*.
* **100 mg, every 6 hours, 24 hours:** hydrocortisone *(TPD p801)*.
* **30 days and 20 mg:** steroid supplementation limits *(TPD4 p864)*.
* **2 minutes:** the point at which a seizure needs a drug *(TPD4 p865)*.
* **Catch question:** sweaty or dry skin in insulin shock? Sweaty *(TOP p559)*.
* **Catch question:** which comes on faster? Hypoglycemia *(TOP p559)*."""
            },
            {
                "title": "7. Must-Draw Diagram: Low Sugar versus High Sugar",
                "content": """Draw **two columns**, low sugar and high sugar, with skin, pulse, breath and onset in each, and the treatment under each. Join them at the bottom with the rule **"in doubt give glucose"**. Add a **seizure time line** with the 2 minute and 5 minute marks. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Hypoglycemia versus Hyperglycemia (TPD4 p863; TOP p559)",
                "headers": ["Feature", "Hypoglycemia (insulin shock)", "Hyperglycemia (diabetic coma)"],
                "rows": [
                    ["Onset", "Quick", "Slow"],
                    ["Skin", "Pale, sweaty", "Dry"],
                    ["Pulse", "Strong, bounding", "Weak"],
                    ["Breath", "No acetone smell noted", "Acetone; rapid and deep (Kussmaul)"],
                    ["Hunger or thirst", "Hunger", "Thirst"],
                    ["Treatment", "Glucose, glucagon", "Fluids, then insulin in hospital"],
                    ["Recovery", "5 to 10 minutes", "Slower"]
                ]
            },
            {
                "title": "Primary versus Secondary Adrenal Failure (TPD4 p863)",
                "headers": ["Feature", "Primary", "Secondary"],
                "rows": [
                    ["Name", "Addison's disease", "No separate name"],
                    ["Site", "Adrenal gland itself", "Pituitary, hypothalamus or steroid therapy"]
                ]
            }
        ],
        "must_draw": "Two columns, low sugar and high sugar, with skin, pulse, breath, onset and treatment, joined by the rule to give glucose when in doubt; and a seizure time line with 2 and 5 minute marks.",
        "viva_questions": [
            "Two diabetic emergencies? (Answer: Hypoglycemia or insulin shock; and diabetic coma, ketoacidosis or hyperglycemia [TPD4 p863].)",
            "Oral glucose for a conscious patient? (Answer: 20 gm [TPD4 p863].)",
            "IV glucose for an unconscious patient? (Answer: 50 cc of 50 percent [TPD4 p863]; child 20 to 30 cc [p867].)",
            "Dose of glucagon? (Answer: 1 to 2 mg IM [TPD4 p863]; 1 mg [TOP p559].)",
            "Why does adrenalin help in hypoglycemia? (Answer: It stimulates hepatic gluconeogenesis [TPD4 p863].)",
            "What is Kussmaul's respiration? (Answer: Rapid and deep breathing in hyperglycemia [TOP p559].)",
            "Glucose level in ketoacidotic coma? (Answer: 300 to 600 mg/dl [TOP p559].)",
            "Unsure whether sugar is low or high? (Answer: Treat as hypoglycemia [TOP p559].)",
            "First treatment in hyperglycemia before insulin? (Answer: Improve tissue perfusion, 1 liter of fluid in the first half hour [TPD4 p863].)",
            "Daily physiologic cortisol? (Answer: About 20 mg [TPD4 p863].)",
            "Cause of Addison's disease? (Answer: TB, bacteremia, carcinoma, amyloidosis [TPD4 p863].)",
            "Hydrocortisone in acute adrenal insufficiency? (Answer: 100 mg IV over 30 seconds, every 6 hours for 24 hours [TPD p801].)",
            "Steroids stopped more than 30 days ago: supplement? (Answer: No [TPD4 p864].)",
            "Best day to treat a patient on alternate day steroids? (Answer: The off day [TPD4 p864].)",
            "Define status epilepticus. (Answer: Two or more seizures in succession [TPD4 p865].)",
            "How long do most seizures last? (Answer: Less than 2 minutes [TPD4 p865].)",
            "Pediatric dose of diazepam in a seizure? (Answer: 0.2 to 0.5 mg/kg IV or IM [TPD4 p865].)",
            "Dextrose for a child when EMS is late? (Answer: 2 mL/kg of 25 percent solution [TPD4 p865].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 7
    # ------------------------------------------------------------------
    {
        "id": "hosp_ch66_drug_toxicity_hypochlorite",
        "title": "Toxic Reactions to Local Anesthetic and Epinephrine, and the Hypochlorite Accident",
        "badge": "Short Note Model",
        "category": "Hospital Dentistry and Drugs",
        "reading_time": "8 min read",
        "key_points": [
            "Epinephrine toxicity is transitory, rarely lasting more than a few minutes (TPD4 Reference, p864).",
            "Local anesthetic toxicity: agitation, twitching, tinnitus, then convulsions and depression (TPD4 Reference, p864).",
            "Severe overdose: ABCs, EMS, oxygen 10 to 15 L/minute, IV line, Versed 2 mg then 1 mg/min (TPD4 Reference, p864).",
            "Maximum lidocaine 4.4 mg/kg plain and 7.0 mg/kg with 1:100,000 epinephrine (TPD4 Reference, p865).",
            "Always aspirate to avoid an intravascular injection (TPD4 Reference, p864).",
            "Hypochlorite accident: needle locked in the canal and irrigant forced beyond the apex (TPD4 Reference, p864).",
            "Its signs: sudden extreme pain, swelling within minutes, profuse bleeding through the canal (TPD4 Reference, p864)."
        ],
        "clinical_pearl": "Weigh the child, calculate the cartridges before you load the syringe, and aspirate. In the canal, keep the needle loose.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definition",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Short Notes (5 Marks each):** (a) Local anesthetic toxicity in a child: signs and management; (b) What is hypochlorite accident? (questionnaire item 3, *TPD4 Reference, p867*); (c) Epinephrine overdose; (d) Prevention of adverse drug reactions.
* **Brief Answers (2 Marks each):** (1) Maximum dose of lidocaine; (2) Cause of slow onset toxicity; (3) Why aspirate? (4) Two drug interactions of epinephrine; (5) Three signs of a hypochlorite accident.

### Formal Verbatim Definition *(TPD4 Reference, p864)*
> **Hypochlorite accident:** "It is due to expelling of an irrigant such as NaOCl beyond the apex. This happens only by locking the needle of the irrigating syringe in the canal and forcefully injecting the irrigant." """
            },
            {
                "title": "2. Signs of Toxicity",
                "content": """*(TPD4 Reference, p864)*

| Epinephrine | Local anesthetic |
| :--- | :--- |
| Agitation, weakness, headache | Agitation, light-headedness |
| Pallor, tremor, palpitation | **Muscular twitching** and tremors |
| Sharp rise in blood pressure and heart rate | Increased blood pressure and heart rate |
| | Visual and auditory disturbances (**tinnitus**, difficulty focusing) |
| | Moderate to high overdose: **convulsions**, and depression of blood pressure, heart rate and respiration |"""
            },
            {
                "title": "3. Management",
                "content": """### Epinephrine Toxicity *(TPD4 Reference, p864)*
Transitory; rarely lasts more than a few minutes.

1. Stop dental treatment.
2. Most comfortable position.
3. Monitor vital signs; consider oxygen.
4. Allow time to recover.

### Local Anesthetic Toxicity: Depends on Onset and Severity *(TPD4 Reference, p864-865)*
| Reaction | Meaning | Management |
| :--- | :--- | :--- |
| **Mild, rapid onset** | For example an intravascular injection | Reassure; oxygen; monitor and record vital signs; allow recovery; decide if the patient can leave unescorted |
| **Mild, slow onset** | Most likely **impaired biotransformation** | Evolves slowly, use caution; monitor, record vital signs |
| **Severe, rapid or slow onset** | Severe overdose | ABCs; activate EMS; oxygen by mask **10-15 L/minute**; IV if available (**18 gauge catheter, normal saline**); if needed **Versed 2 mg, then 1 mg/min to effect**, monitoring respiration; vital signs; discharge with an escort or transport to hospital |

The midazolam figures are adult doses (extra)."""
            },
            {
                "title": "4. Maximum Doses and Prevention",
                "content": """### Maximum Recommended Doses *(TPD4 Reference, p865)*
| Drug | Maximum |
| :--- | :--- |
| Lidocaine plain | **4.4 mg/kg** |
| Lidocaine 2 percent with 1:100,000 epinephrine | **7.0 mg/kg** |
| Mepivacaine plain | 4.4 mg/kg |
| Mepivacaine with 1:20,000 Neo-Cobefrin | 6.6 mg/kg |
| Bupivacaine with 1:200,000 epinephrine | 3.2 mg/kg |
| **Epinephrine**, healthy adult | "0.2 mg/kg" (as printed) |
| **Epinephrine**, cardiac patient | "0.04 mg/kg" (as printed) |

[WARNING] The epinephrine unit is a probable misprint: 0.2 mg and 0.04 mg are the usual **total** doses per visit, not per kilogram (extra).

[NOTE] The local anesthesia chapter differs: bupivacaine **1.3 mg/kg** and mepivacaine with vasoconstrictor **4.4 mg/kg** *(TPD4 Reference, p775)*; *TOP Reference* gives lidocaine 4 mg/kg and bupivacaine 1.2 mg/kg *(TOP Reference, p477)*. For a child use the lower figures.

### Avoiding an Adverse Drug Reaction *(TPD4 Reference, p864)*
* **Prevention is the key.** Take a complete medical history; look for diseases that affect the use of a drug.
* Know the patient's medications and possible interactions.
* **Aspirate** on every injection to avoid an intravascular injection.

### Considerations for Epinephrine *(TPD4 Reference, p864)*
* Limit use with a history of **heart disease or stroke**.
* Can cause **uterine contractions** in the pregnant female.
* Interactions: especially **MAO inhibitors and cocaine**.
* The patient has **endogenous epinephrine** as well; stress increases it."""
            },
            {
                "title": "5. Hypochlorite Accident",
                "content": """*(TPD4 Reference, p864)*

### Signs and Symptoms
1. **Sudden extreme pain** within minutes.
2. **Swelling** within minutes.
3. **Profuse, prolonged bleeding** through the root canal: the body's reaction to the irrigant.

### Treatment
1. **Allow the bleeding to continue.** If the body rids itself of the toxic fluid, healing may be faster.
2. Pulpless tooth: consider an **antibiotic for 5 days** and an **analgesic for 3 days**.
3. It may be a hypersensitive reaction: consider an **antihistaminic**.

**Prevention** follows from the cause: never lock the needle in the canal, never inject with force."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Rapid Review",
                "content": """* **4.4 and 7.0 mg/kg:** lidocaine plain and with epinephrine *(TPD4 p865)*.
* **5 days and 3 days:** antibiotic and analgesic after a hypochlorite accident *(TPD4 p864)*.
* **Catch question:** excitement or depression first in local anesthetic toxicity? Excitement *(TPD4 p867)*.
* **Catch question:** stop the bleeding in a hypochlorite accident? No, let it continue *(TPD4 p864)*.
* **Catch question:** slow onset toxicity means? Impaired biotransformation *(TPD4 p864)*."""
            },
            {
                "title": "7. Must-Draw Diagram: Needle in the Canal and Toxicity Ladder",
                "content": """Draw **two teeth**: in one the irrigating needle is loose and fluid returns to the crown; in the other it is locked and NaOCl passes beyond the apex. Beside them draw a **toxicity ladder**: agitation, twitching and tinnitus, convulsions, depression. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Epinephrine Toxicity versus Local Anesthetic Toxicity versus Allergy (TPD4 p859-860, p864)",
                "headers": ["Feature", "Epinephrine toxicity", "Local anesthetic toxicity", "Allergy"],
                "rows": [
                    ["Dose related", "Yes", "Yes", "No, immunological"],
                    ["Key signs", "Palpitation, pallor, headache", "Twitching, tinnitus, convulsions", "Urticaria, swelling, wheeze"],
                    ["Course", "Few minutes", "Mild to severe, rapid or slow", "Minutes to weeks by type"],
                    ["Main treatment", "Rest", "Oxygen, anticonvulsant", "Antihistamine or epinephrine"]
                ]
            }
        ],
        "must_draw": "Two teeth: a loose irrigating needle with fluid returning to the crown, and a locked needle forcing NaOCl beyond the apex; with a toxicity ladder from agitation to depression.",
        "viva_questions": [
            "How long does epinephrine toxicity last? (Answer: Rarely more than a few minutes [TPD4 p864].)",
            "Signs of epinephrine toxicity? (Answer: Agitation, weakness, headache, pallor, tremor, palpitation, sharp rise in blood pressure and heart rate [TPD4 p864].)",
            "Ear sign of local anesthetic toxicity? (Answer: Tinnitus [TPD4 p864].)",
            "Signs of a high overdose of local anesthetic? (Answer: Convulsions and depression of blood pressure, heart rate and respiration [TPD4 p864].)",
            "Likely cause of a mild rapid reaction? (Answer: Intravascular injection [TPD4 p864].)",
            "Cause of a delayed reaction? (Answer: Impaired biotransformation [TPD4 p864].)",
            "Oxygen flow in severe overdose? (Answer: 10 to 15 L/minute by mask [TPD4 p864].)",
            "Anticonvulsant used? (Answer: Versed 2 mg, then 1 mg/min to effect [TPD4 p864].)",
            "Maximum dose of plain lidocaine? (Answer: 4.4 mg/kg [TPD4 p865].)",
            "Maximum dose of lidocaine with epinephrine? (Answer: 7.0 mg/kg [TPD4 p865].)",
            "Two important interactions of epinephrine? (Answer: MAO inhibitors and cocaine [TPD4 p864].)",
            "What causes a hypochlorite accident? (Answer: Needle locked in the canal with forceful injection, so NaOCl passes beyond the apex [TPD4 p864].)",
            "Three signs of a hypochlorite accident? (Answer: Extreme pain, swelling, profuse bleeding through the canal [TPD4 p864].)",
            "Should the bleeding be stopped? (Answer: No, allow it to continue [TPD4 p864].)",
            "Drugs after a hypochlorite accident? (Answer: Antibiotic for 5 days, analgesic for 3 days, and an antihistaminic [TPD4 p864].)"
        ]
    }
]
