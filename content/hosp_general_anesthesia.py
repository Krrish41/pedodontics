# -*- coding: utf-8 -*-
"""
Pedodontics Pro - Section 13: Hospital Dentistry
Chapter 68: General Anesthesia in Pediatric Dentistry
Source: TPD Reference Ch 68 (PDF p811-819). TOP Reference covers general anesthesia inside its
sedation chapter 4.4 (PDF p167-174); that text is in the Chapter 22 module of this portal
(behav_ch22_general_anesthesia), so only the points where the two books differ are repeated here.

Essay topics:

1. General Anesthesia: Definition, History, Objectives, Indications and Preanesthetic Medication
2. Procedure of General Anesthesia: Care Pathway, Consent, Monitoring and Discharge
3. Stages and Complications of General Anesthesia
4. Drugs Used for General Anesthesia
"""

CHAPTERS = [
    # ------------------------------------------------------------------
    # TOPIC 1
    # ------------------------------------------------------------------
    {
        "id": "hosp_ch68_definition_indications_premedication",
        "title": "General Anesthesia in Children: Definition, History, Objectives, Indications and Preanesthetic Medication",
        "badge": "15-Mark Essay Model",
        "category": "Hospital Dentistry and Drugs",
        "reading_time": "11 min read",
        "key_points": [
            "General anesthesia is a controlled state of unconsciousness with loss of protective reflexes, including the ability to maintain an airway independently (TPD Reference, p811).",
            "Four cardinal features: loss of all sensations, sleep and amnesia, immobility and muscle relaxation, abolition of reflexes (TPD Reference, p811).",
            "Wells picked up nitrous oxide in 1844; Morton used ether in 1846; thiopentone came in 1935 (TPD Reference, p811).",
            "Contraindicated in a healthy, cooperative patient with minimal dental needs (TPD Reference, p812).",
            "Preanesthetic medication makes anesthesia more pleasant and safe (TPD Reference, p811).",
            "Atropine 0.6 mg reduces secretions; ranitidine 150 mg raises the safety of the stomach contents (TPD Reference, p812).",
            "TOP uses weight based atropine for children, 0.02 mg/kg (TOP Reference, p170)."
        ],
        "clinical_pearl": "General anesthesia treats the behavior for one morning only. It is justified by the amount of treatment and the child's inability to accept it awake, never by convenience (last clause is extra).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Define general anesthesia and give its indications, contraindications and goals (questionnaire item 2, *TPD Reference, p819*).
* **Short Notes (5 Marks each):** (a) What is preanesthetic medication? (item 1); (b) Properties of an ideal anesthetic; (c) History of general anesthesia.
* **Brief Answers (2 Marks each):** (1) Four cardinal features; (2) Two contraindications; (3) Atropine in premedication; (4) Who first used ether? (5) Use of H2 blockers before anesthesia.

### Formal Verbatim Definitions *(TPD Reference, p811)*
> **General anesthesia:** "General anesthesia is defined as a controlled state of unconsciousness accompanied by a loss of protective reflexes, including the ability to maintain an airway independently and respond purposefully to physical stimulation or verbal command."

> **Preanesthetic medication:** "It refers to the use of drugs before anesthesia to make it more pleasant and safe."

### Four Overlapping Categories of Pain Control *(TPD Reference, p811)*
Behavioral techniques; local anesthesia (LA); conscious sedation; general anesthesia (GA).

### Setting
GA is sometimes necessary to provide quality dental care for the child. Depending on the patient it can be done in a hospital or an ambulatory setting, including the dental office *(TPD p811)*. The procedure section of the same chapter says it must be in a **hospital setting with critical care facilities** *(TPD p814)*."""
            },
            {
                "title": "2. History",
                "content": """*(TPD Reference, p811)*

| Time | Event |
| :--- | :--- |
| **Before the 19th century** | Alcohol, opium, cannabis, even concussion and asphyxia were used to obtund surgical pain; operations were horrible ordeals |
| **1844** | **Horace Wells**, a dentist, picked up the idea of nitrous oxide from a demonstration of laughing gas; he often failed to relieve dental pain completely |
| **1846** | **Morton**, the first dentist to experiment with **ether** anesthesia |
| **1935** | **Thiopentone**, the first IV anesthetic, introduced |"""
            },
            {
                "title": "3. Cardinal Features, Ideal Properties and Objectives",
                "content": """### Cardinal Features *(TPD Reference, p811)*
1. Loss of all sensations, especially **pain**.
2. **Sleep** (unconsciousness) and **amnesia**.
3. **Immobility** and muscle relaxation.
4. Abolition of somatic and autonomic **reflexes**.

### Properties of an Ideal Anesthetic *(TPD Reference, p811-812)*
| For | Properties |
| :--- | :--- |
| **Patient** | Pleasant; nonirritating; no nausea or vomiting; fast induction and recovery with no after effects |
| **Surgeon** | Adequate analgesia, immobility and muscle relaxation; noninflammable and nonexplosive, so that electric cautery may be used |
| **Anesthetist** | Easy, controllable and versatile administration; wide margin of safety, no effect on heart, liver and other organs; potent, so that low concentrations are needed and oxygenation does not suffer; rapid adjustments in depth; cheap, stable and easily stored |

### Objectives *(TPD Reference, p811)*
1. Provide safe, efficient and effective dental care.
2. Eliminate anxiety.
3. Reduce untoward movement and reaction to dental treatment.
4. Aid in treatment of the mentally, physically or medically compromised patient.
5. Eliminate the patient's pain response."""
            },
            {
                "title": "4. Indications and Contraindications",
                "content": """Consider the need to diagnose and treat, and the safety of the patient, practitioner and staff. Weigh alternative behavioral guidance modalities, the dental needs, and the emotional and medical status *(TPD Reference, p812)*.

### Indications *(TPD Reference, p812)*
1. Patients who cannot cooperate due to lack of psychological or emotional maturity, or mental, physical or medical disability.
2. Local anesthesia is **ineffective** because of acute infection, anatomic variations or allergy.
3. The extremely uncooperative, fearful, anxious or uncommunicative child or adolescent.
4. Significant surgical procedures.
5. GA may protect the developing **psyche** or reduce medical risk.
6. Immediate, comprehensive oral or dental care is required.

### Contraindications *(TPD Reference, p812)*
1. A **healthy, cooperative** patient with minimal dental needs.
2. Predisposing medical conditions which make GA inadvisable.

*TOP Reference (p167)* adds extensive orofacial trauma and patients living far away who cannot return. Its list, with the 1995 table of reasons, is in the Chapter 22 topic "General Anesthesia and Premedication"."""
            },
            {
                "title": "5. Preanesthetic Medication",
                "content": """### Aims and Objectives *(TPD Reference, p811)*
1. Relieve anxiety and apprehension; facilitate smooth induction.
2. **Amnesia** for pre- and postoperative events.
3. Supplement the analgesic action of anesthetics.
4. Decrease **secretions** and vagal stimulation caused by anesthetics.
5. **Antiemetic** effect extending into the postoperative period.
6. Decrease **acidity and volume of gastric juice**, so it is less damaging if aspirated.

### Table 68.1: Drugs *(TPD Reference, p812; read from the page image)*
| Drug | Dosage | Route | Uses | Disadvantages |
| :--- | :--- | :--- | :--- | :--- |
| **Opioids** | Morphine 10 mg; pethidine 50-100 mg | Intramuscular | Allay anxiety; pre- and postoperative analgesia; smoothen induction; reduce the dose of anesthetic; supplement poor analgesics; reduce postoperative restlessness | Depressed respiration; fall in blood pressure during anesthesia; lack of amnesia; flushing; delayed gastric emptying; biliary spasm |
| **Sedative antianxiety drugs** | Diazepam 5-10 mg (oral); lorazepam 2 mg (intramuscular) | Oral, intramuscular | Tranquility and smooth induction | Loss of recall of preoperative events; accentuation of postoperative vomiting |
| **Anticholinergics** | Atropine 0.6 mg | Intramuscular, intravenous | Reduce salivary and bronchial secretions | Dryness of mouth may be distressing |
| **Neuroleptics** | Chlorpromazine 25 mg; haloperidol 2-4 mg | Intramuscular | Allay anxiety, smoothen induction, antiemetic | Potentiate respiratory depression and hypotension |
| **H2 blockers** | Ranitidine 150 mg | Oral | Prolonged operations, cesarean section, obese patients at risk of regurgitation; reduces the acidity and may reduce the volume of gastric juice | Not given |
| **Antiemetics** | Metoclopramide 10-20 mg | Intramuscular | Reduces postoperative vomiting | Extrapyramidal effects, motor restlessness |

[WARNING] These are **adult** single doses (extra); the table does not say so. For children *TOP Reference (p170)* gives **atropine 0.02 mg/kg** and glycopyrrolate 0.01 mg/kg.

[NOTE] The table says ranitidine "reduces the pH" of gastric juice. It reduces the **acidity**, so the pH rises (correction added)."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Rapid Review",
                "content": """* **1844 Wells, 1846 Morton, 1935 thiopentone** *(TPD p811)*.
* **Catch question:** were they physicians? Both Wells and Morton were dentists *(TPD p811)*.
* **Catch question:** which single phrase separates GA from sedation? Loss of the ability to maintain an airway independently *(TPD p811)*.
* **Catch question:** why ranitidine before surgery? Aspirated juice does less damage *(TPD p811-812)*.
* **Catch question:** is a fearful child with one small cavity a case for GA? Minimal needs in a cooperative child are a contraindication; try behavior guidance first *(TPD p812)*."""
            },
            {
                "title": "7. Must-Draw Diagram: Four Pillars and Six Premedicants",
                "content": """Draw **four pillars** under a roof "General anesthesia": no pain, sleep and amnesia, no movement, no reflexes. Below it draw a **table of six premedicant groups** with one drug and one purpose each. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Indications in the Two Books (TPD p812; TOP p167)",
                "headers": ["Feature", "TPD Reference", "TOP Reference"],
                "rows": [
                    ["Cannot cooperate, disabled", "Yes", "Yes"],
                    ["LA not effective or allergy", "Yes, also anatomic variations", "Yes"],
                    ["Trauma", "Significant surgical procedures", "Extensive orofacial trauma"],
                    ["Protects the psyche", "Yes", "Not listed"],
                    ["Distance from the clinic", "Not listed", "Yes, rural areas"]
                ]
            },
            {
                "title": "Opioids versus Anticholinergics versus H2 Blockers in Premedication (TPD p812)",
                "headers": ["Feature", "Opioids", "Anticholinergics", "H2 blockers"],
                "rows": [
                    ["Example", "Morphine 10 mg", "Atropine 0.6 mg", "Ranitidine 150 mg"],
                    ["Purpose", "Analgesia, calm", "Dry airway", "Less acid juice"],
                    ["Problem", "Depressed respiration", "Dry mouth", "None listed"]
                ]
            }
        ],
        "must_draw": "Four pillars of general anesthesia (no pain, sleep and amnesia, no movement, no reflexes) with a table of the six premedicant groups, one drug and one purpose each.",
        "viva_questions": [
            "Define general anesthesia. (Answer: A controlled state of unconsciousness accompanied by a loss of protective reflexes, including the ability to maintain an airway independently and respond purposefully to physical stimulation or verbal command [TPD p811].)",
            "Four cardinal features? (Answer: Loss of sensation, sleep and amnesia, immobility and relaxation, abolition of reflexes [TPD p811].)",
            "Who first thought of nitrous oxide for dental pain? (Answer: Horace Wells, 1844 [TPD p811].)",
            "First dentist to use ether? (Answer: Morton, 1846 [TPD p811].)",
            "First IV anesthetic? (Answer: Thiopentone, 1935 [TPD p811].)",
            "Define preanesthetic medication. (Answer: Use of drugs before anesthesia to make it more pleasant and safe [TPD p811].)",
            "Why should an anesthetic be noninflammable? (Answer: So that electric cautery may be used [TPD p812].)",
            "Why should it be potent? (Answer: Low concentrations are enough, so oxygenation does not suffer [TPD p812].)",
            "Three reasons local anesthesia may be ineffective? (Answer: Acute infection, anatomic variations, allergy [TPD p812].)",
            "Two contraindications of GA? (Answer: Healthy cooperative patient with minimal needs; medical conditions that make it inadvisable [TPD p812].)",
            "Purpose of atropine? (Answer: To reduce salivary and bronchial secretions [TPD p812].)",
            "Child dose of atropine? (Answer: 0.02 mg/kg [TOP p170].)",
            "Disadvantage of opioid premedication? (Answer: Depressed respiration, fall in blood pressure, delayed gastric emptying [TPD p812].)",
            "Side effect of metoclopramide? (Answer: Extrapyramidal effects and motor restlessness [TPD p812].)",
            "Which drug lowers gastric acidity? (Answer: Ranitidine 150 mg [TPD p812].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 2
    # ------------------------------------------------------------------
    {
        "id": "hosp_ch68_procedure_monitoring_discharge",
        "title": "Procedure of General Anesthesia: Care Pathway, Consent, Personnel, Monitoring and Discharge",
        "badge": "15-Mark Essay Model",
        "category": "Hospital Dentistry and Drugs",
        "reading_time": "12 min read",
        "key_points": [
            "Order: explain risk, plan treatment, consent, assess, set up, anesthetize, work, monitor, discharge (TPD Reference, p819).",
            "All treatment is completed under a single general anesthetic (TPD Reference, p813).",
            "Specific written consent at planning, updated on the day of operation; blanket consent is inadequate (TPD Reference, p813).",
            "A minimum of three individuals must be present (TPD Reference, p814).",
            "Monitor oxygenation, ventilation, circulation and temperature (TPD Reference, p814).",
            "End-tidal CO2 is monitored continuously in the intubated patient (TPD Reference, p815).",
            "For 24 hours the child does nothing potentially dangerous (TPD Reference, p815)."
        ],
        "clinical_pearl": "Plan as if there will never be a second anesthetic: every extraction, restoration and pulp therapy the child needs goes on one list, and the parent signs for that list.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Explain in detail the procedure for general anesthesia (questionnaire item 3, *TPD Reference, p819*).
* **Short Notes (5 Marks each):** (a) Consent for general anesthesia; (b) Monitoring during general anesthesia; (c) Discharge advice to parents; (d) Care pathway for a child who needs extractions under GA.
* **Brief Answers (2 Marks each):** (1) Minimum number of persons; (2) What is EUA? (3) Four parameters monitored; (4) When may fluids be given? (5) What is 4-handed dentistry used for here?

The procedure follows the **American Dental Association, October 2012** guidelines *(TPD Reference, p812)*."""
            },
            {
                "title": "2. A Suggested Care Pathway",
                "content": """*(Flowchart on TPD Reference, p813; read from the page image)*

| Step | Who and where | What is done |
| :--- | :--- | :--- |
| **1. Referring dentist** | Primary care setting | Child needs extractions not manageable in general dental practice; referral guidelines and proforma |
| **2. Assessment appointment** | Dentist with experience in pediatric dentistry; setting depends on local facilities | Dental and medical history; examination and radiology; definitive treatment planning; agreement on the most appropriate pain and anxiety management |
| **2a. GA not the best option** | Dental assessor | Suitable for local anesthesia with or without inhalational sedation, but the general practitioner cannot provide it: assessor arranges the extractions |
| **2b. GA required** | Assessing dentist | Preliminary anesthetic assessment; opinion of an anesthetist if required; patient preparation; sedative premedication considered; verbal and written information; informed consent for outpatient GA |
| **2c. GA best, but not as an outpatient** | Hospital | Significant medical condition or complex dental problem: link to hospital day care, inpatient and pediatric services, with a consultant in pediatric dentistry |
| **3. Hospital appointment** (routine nonemergency) | Hospital setting with critical care facilities | Assessment by the anesthetist; confirmation of consent; extractions performed |"""
            },
            {
                "title": "3. Before the Operation",
                "content": """### Explanation of Risk *(TPD Reference, p812-813)*
* Tell the parents that the anesthetic is given **not by a dentist but by an anesthetic consultant** with specialist training in pediatric anesthesia.
* Explain the potentially serious nature to the parents and, where appropriate, the patient.
* There is a small but real risk of a catastrophe. The dental and anesthetic teams agree how and when risk is explained and documented.

### Treatment Planning *(TPD Reference, p813)*
* **All the treatment under a single GA:** extraction, restoration and pulp therapies in one go.
* Extracting only the most grossly carious or symptomatic teeth, and leaving restorable teeth for later visits under LA, is to be **deprecated**.

### Consent *(TPD Reference, p813-814)*
* **Specific written consent** at treatment planning, **updated on the day** of operation; this gives a period of reflection.
* Make sure the parent understands whether **primary teeth, permanent teeth or both** are included.
* A **blanket consent** such as "restorations and extractions as necessary" is inadequate.
* **Exception:** an examination under anesthesia (**EUA**) is needed before planning can be completed. Explain that the number of fillings and extractions can then be decided only when the child is anesthetized, by the operating clinician.

### Preoperative Assessment *(TPD Reference, p814)*
* Ideally on a **separate day** from the GA: time to explain, to assess the parents' understanding, and for them to think and ask questions.
* **Baseline vital signs**, unless behavior prohibits.
* Focused physical evaluation.
* Dietary restrictions according to the technique (*TOP Reference, p169-170:* solids 6-8 hours, clear liquids 2-3 hours).
* Verbal and written preoperative instructions.
* An **intravenous line**, secured throughout the procedure."""
            },
            {
                "title": "4. Setting, Team and Anesthetic Procedure",
                "content": """*(TPD Reference, p814)*

* **Setting:** a hospital setting with adequate critical care facilities, monitoring devices and postoperative care. Figures 68.1 and 68.2 show a modular operation theater and an anesthesia work station.
* **Teamwork:** airway management, pain control, medical conditions, blood loss and duration are a **shared responsibility**. Communication with the anesthetist is the key.

### Personnel: a Minimum of Three
1. A dentist qualified to administer deep sedation or general anesthesia.
2. and 3. Two additional individuals with current **BLS certification** for the healthcare provider.

* If the same person gives the anesthetic and does the dental procedure, one additional trained member must be designated for **patient monitoring**.

[NOTE] Page 812 tells parents that a consultant anesthetist, not a dentist, gives the anesthetic; page 814 (ADA text) allows a qualified dentist. The first follows British guidance and the second American (reading added).

### Anesthetic Procedure and Clinical Effectiveness
* Follow the prescribed standards for dental general anesthesia; check the equipment and monitors beforehand.
* Restrict work to the planned treatment, finish in the stipulated time, use **4-handed dentistry**."""
            },
            {
                "title": "5. Monitoring",
                "content": """The qualified dentist giving the anesthetic stays in the operatory until the **recovery** criteria are met, and in the facility until the patient is **discharged** *(TPD Reference, p814)*.

| Parameter | How it is monitored *(TPD Reference, p814-815)* |
| :--- | :--- |
| **Oxygenation** | Color of mucosa, skin or blood continually; oxygen saturation continuously by **pulse oximetry** |
| **Ventilation, intubated** | **End-tidal CO2** continuously |
| **Ventilation, nonintubated** | Breath sounds by auscultation, or end-tidal CO2, continually |
| **Respiration rate** | Continually |
| **Circulation** | Heart rate and rhythm by **ECG** throughout; pulse rate by pulse oximetry; **blood pressure** continually |
| **Temperature** | A device readily available; continuous monitoring when agents that trigger **malignant hyperthermia** are given |"""
            },
            {
                "title": "6. Discharge and Advice to Parents",
                "content": """### Discharge *(TPD Reference, p815)*
* Shared responsibility of the dentist, the anesthetist and the recovery nursing staff.
* After **five hours**: small sips of plain water, then sweet drinks. **No aerated drinks for 24 hours.** (*TOP Reference, p173:* clear fluids at least 3 hours after the procedure.)
* Analgesics and antibiotics of choice; IV fluid maintenance.
* Monitor pulse, blood pressure, respiration and saturation.
* Verbal and written postoperative instructions.

### Table 68.2: Discharge Advice for Parents *(TPD Reference, p815)*
**Ready to go home** when the child can walk steadily around the ward, is reasonably comfortable, is not feeling sick, and is drinking water or juice and holding it down.

| Heading | Advice |
| :--- | :--- |
| **Eating and drinking** | Soft, smooth diet; nothing too warm or too cold, to avoid discomfort and bleeding |
| **Oral hygiene** | Good hygiene promotes healing |
| **Pain** | Some discomfort is inevitable after extractions; give the medication as the nurses advise |
| **Swelling** | Common; disappears in a few days. Wrap something cool (for example frozen peas) in a towel and rest it on the area for a few minutes |
| **Bleeding** | A small amount is normal. Bite on a moistened clean gauze or handkerchief for at least **10 minutes**; if not controlled after about **30 minutes**, seek professional help |
| **Stitches** | Dissolving stitches go in a week; others need an appointment for removal |
| **General, for 24 hours** | Judgement and reaction time are affected even if the child feels normal: no adventure playground, bicycle, climbing trees, swimming, or going out alone |"""
            },
            {
                "title": "7. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Three persons, four parameters** *(TPD p814)*.
* **5 hours** for water, **24 hours** without aerated drinks *(TPD p815)*.
* **10 and 30 minutes:** pressure, then call for help *(TPD p815)*.
* **Catch question:** when is blanket consent acceptable? Only for an agreed examination under anesthesia *(TPD p813)*.
* **Catch question:** which machine shows that the tube is in the lungs and air is moving? End-tidal CO2 *(TPD p815; reason added)*.
* **Catch question:** why watch temperature? Malignant hyperthermia *(TPD p815)*."""
            },
            {
                "title": "8. Must-Draw Diagram: Care Pathway",
                "content": """Draw the **care pathway** from referring dentist to assessment to hospital, with the three outcomes of assessment (local anesthesia and sedation, outpatient GA, hospital inpatient). Beside it draw a child on the table with **four monitors**: oximeter, end-tidal CO2, ECG and blood pressure, thermometer. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Specific Consent versus Blanket Consent (TPD p813)",
                "headers": ["Feature", "Specific written consent", "Blanket consent"],
                "rows": [
                    ["Wording", "Names the treatment and the teeth", "Restorations and extractions as necessary"],
                    ["Acceptable", "Always", "Only when an EUA is agreed"],
                    ["Time", "At planning, updated on the day", "Not adequate at any time otherwise"]
                ]
            },
            {
                "title": "Fluids after General Anesthesia in the Two Books (TPD p815; TOP p173)",
                "headers": ["Feature", "TPD Reference", "TOP Reference"],
                "rows": [
                    ["First fluid", "Sips of plain water", "Clear fluids"],
                    ["Time", "Usually after 5 hours", "At least 3 hours"],
                    ["Next", "Sweet drinks; no aerated drinks for 24 hours", "Milk and soft diet"]
                ]
            }
        ],
        "must_draw": "Care pathway from referring dentist to assessment to hospital with its three outcomes, and a child on the table with oximeter, end-tidal CO2, ECG with blood pressure, and thermometer.",
        "viva_questions": [
            "Which guidelines does the procedure follow? (Answer: American Dental Association, October 2012 [TPD p812].)",
            "How many general anesthetics should complete the treatment? (Answer: One [TPD p813].)",
            "When is consent obtained? (Answer: At treatment planning, and updated on the day of operation [TPD p813].)",
            "Why is a blanket consent inadequate? (Answer: The parent must know what is planned and which teeth, unless an EUA has been agreed [TPD p813].)",
            "What is EUA? (Answer: Examination under anesthesia [TPD p813].)",
            "Why is assessment done on a separate day? (Answer: Time to explain, assess understanding and answer questions [TPD p814].)",
            "Minimum personnel? (Answer: Three: one qualified to give the anesthetic and two BLS certified [TPD p814].)",
            "Four parameters monitored? (Answer: Oxygenation, ventilation, circulation, temperature [TPD p814].)",
            "How is oxygenation monitored? (Answer: Color of mucosa, skin or blood, and pulse oximetry [TPD p814].)",
            "How is ventilation monitored in an intubated patient? (Answer: End-tidal CO2 continuously [TPD p815].)",
            "Why must temperature be monitored? (Answer: Risk of malignant hyperthermia with triggering agents [TPD p815].)",
            "When are fluids started? (Answer: Usually after five hours [TPD p815]; at least 3 hours in TOP [p173].)",
            "Which drinks are avoided for 24 hours? (Answer: Aerated drinks [TPD p815].)",
            "When can the child go home? (Answer: Walks steadily, is comfortable, not sick, and keeps drinks down [TPD p815].)",
            "Advice for bleeding at home? (Answer: Bite on moist gauze for 10 minutes; seek help if not controlled after about 30 minutes [TPD p815].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 3
    # ------------------------------------------------------------------
    {
        "id": "hosp_ch68_stages_complications",
        "title": "Stages of Anesthesia (Guedel) and Complications of General Anesthesia",
        "badge": "Short Note Model",
        "category": "Hospital Dentistry and Drugs",
        "reading_time": "7 min read",
        "key_points": [
            "Guedel (1920) described four stages with ether (TPD Reference, p815).",
            "Stage 1 analgesia; stage 2 delirium; stage 3 surgical anesthesia with four planes; stage 4 medullary paralysis (TPD Reference, p815-816).",
            "No stimulus or operation in the stage of delirium (TPD Reference, p816).",
            "Planes: roving eyeballs; loss of corneal and laryngeal reflexes; pupils dilate; intercostal paralysis (TPD Reference, p816).",
            "Depression of the CNS is irregularly descending: higher functions are lost first (TPD Reference, p815).",
            "During anesthesia: respiratory depression, arrhythmia, aspiration, laryngospasm. After: vomiting, sedation, pneumonia, organ toxicity (TPD Reference, p818)."
        ],
        "clinical_pearl": "Watch the eyes: they rove, then fix, then the pupil widens. A wide pupil with belly breathing means the patient is too deep.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Principle",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Short Notes (5 Marks each):** (a) What are the stages of anesthesia? (questionnaire item 4, *TPD Reference, p819*); (b) Describe the complications of general anesthesia (item 6); (c) Planes of surgical anesthesia.
* **Brief Answers (2 Marks each):** (1) Guedel; (2) Stage of delirium; (3) Sign that plane 1 has ended; (4) Medullary paralysis; (5) Acid pneumonitis.

### Principle *(TPD Reference, p815)*
* General anesthetics cause an **irregularly descending depression of the CNS**: higher functions are lost first, then progressively lower areas of the brain.
* **Guedel (1920)** described four stages with **ether**; the precise sequence differs with each anesthetic."""
            },
            {
                "title": "2. The Four Stages",
                "content": """*(TPD Reference, p815-816)*

| Stage | From and to | Features | Use |
| :--- | :--- | :--- | :--- |
| **1. Analgesia** | Start of inhalation to loss of consciousness | Pain progressively abolished; conscious, can hear and see, dream like state; reflexes and respiration normal | Some minor and even major operations are possible, but it is difficult to maintain; short procedures only |
| **2. Delirium** | Loss of consciousness to beginning of regular respiration | Excitement: may shout, struggle, hold the breath; muscle tone increases, jaws tightly closed, breathing jerky; vomiting, involuntary micturition or defecation; heart rate and blood pressure may rise; pupil dilates (sympathetic stimulation) | **No stimulus, no operation.** Cut short by rapid induction and premedication; inconspicuous in modern anesthesia |
| **3. Surgical anesthesia** | Onset of regular respiration to cessation of spontaneous breathing | Four planes, below | Operations |
| **4. Medullary paralysis** | Cessation of breathing to failure of circulation and death | Pupil widely dilated, muscles totally flabby, pulse imperceptible, blood pressure very low | Never entered |

### Planes of Stage 3 *(TPD Reference, p816)*
| Plane | Sign |
| :--- | :--- |
| **1** | Roving eyeballs; ends when the eyes become **fixed** |
| **2** | Loss of **corneal and laryngeal** reflexes |
| **3** | Pupils start **dilating**; light reflex lost |
| **4** | **Intercostal paralysis**, shallow abdominal respiration, dilated pupil |"""
            },
            {
                "title": "3. Complications of General Anesthesia",
                "content": """*(TPD Reference, p818)*

| During anesthesia | After anesthesia |
| :--- | :--- |
| Respiratory depression and hypercarbia | Nausea and vomiting |
| Salivation, respiratory secretions | Persisting sedation: impaired psychomotor function |
| Cardiac arrhythmias, asystole | Pneumonia, atelectasis |
| Fall in blood pressure | Organ toxicities: liver, kidney damage |
| Aspiration of gastric contents: acid pneumonitis | Emergence delirium |
| Laryngospasm and asphyxia | Cognitive defects: prolonged excess cognitive decline, especially in the elderly after long anesthesia |
| Delirium, convulsions | |
| Fire and explosion: rare now, because gases are noninflammable | |

### How Each Is Reduced *(linked from other parts of the chapter)*
* **Secretions and aspiration:** atropine, ranitidine and fasting *(TPD p811-812, p814)*.
* **Hypercarbia:** end-tidal CO2 monitoring *(TPD p815)*.
* **Vomiting:** metoclopramide *(TPD p812)*.
* **Persisting sedation:** the 24 hour safety advice *(TPD p815)*."""
            },
            {
                "title": "4. High-Yield Viva Pearls & Rapid Review",
                "content": """* **1920, Guedel, ether, four stages, four planes** *(TPD p815-816)*.
* **Catch question:** what divides stage 2 from stage 3? Regular respiration *(TPD p815-816)*.
* **Catch question:** what divides stage 3 from stage 4? Breathing stops *(TPD p816)*.
* **Catch question:** the pupil is dilated in which two stages? Delirium, by sympathetic stimulation, and deep anesthesia, by depression *(TPD p816)*.
* **Catch question:** which stage did nitrous oxide sedation use? Stage 1, analgesia *(TPD p815-816)*."""
            },
            {
                "title": "5. Must-Draw Diagram: Guedel's Stages Chart",
                "content": """Draw a **chart with four columns** (stages 1 to 4) and split stage 3 into four planes. Rows: breathing (wave drawn regular, jerky, regular, shallow, absent), eyeballs, pupil size as circles, reflexes lost. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Stage of Analgesia versus Stage of Delirium (TPD p815-816)",
                "headers": ["Feature", "Stage 1: analgesia", "Stage 2: delirium"],
                "rows": [
                    ["Consciousness", "Present", "Lost"],
                    ["Respiration", "Normal", "Jerky, breath holding"],
                    ["Behavior", "Dream like", "Shouts, struggles"],
                    ["Procedures", "Short ones", "None"]
                ]
            },
            {
                "title": "Complications During versus After Anesthesia (TPD p818)",
                "headers": ["Feature", "During", "After"],
                "rows": [
                    ["Lungs", "Depression, laryngospasm, aspiration", "Pneumonia, atelectasis"],
                    ["Brain", "Delirium, convulsions", "Emergence delirium, cognitive defects"],
                    ["Others", "Arrhythmias, hypotension, fire", "Vomiting, liver and kidney damage"]
                ]
            }
        ],
        "must_draw": "Guedel's chart: four stages with stage 3 split into four planes; rows for breathing, eyeballs, pupil size and reflexes lost.",
        "viva_questions": [
            "Who described the stages of anesthesia? (Answer: Guedel, 1920, with ether [TPD p815].)",
            "Name the four stages. (Answer: Analgesia, delirium, surgical anesthesia, medullary paralysis [TPD p815-816].)",
            "Which functions are lost first? (Answer: The higher functions [TPD p815].)",
            "When does stage 1 end? (Answer: At loss of consciousness [TPD p815].)",
            "What is stage 2? (Answer: From loss of consciousness to regular respiration, with excitement [TPD p815].)",
            "Why is nothing done in stage 2? (Answer: Struggling, vomiting, breath holding and sympathetic stimulation [TPD p815-816].)",
            "How is stage 2 shortened? (Answer: Rapid induction and appropriate premedication [TPD p816].)",
            "Sign of plane 1? (Answer: Roving eyeballs, until they become fixed [TPD p816].)",
            "Sign of plane 2? (Answer: Loss of corneal and laryngeal reflexes [TPD p816].)",
            "Sign of plane 3? (Answer: Pupils start dilating and light reflex is lost [TPD p816].)",
            "Sign of plane 4? (Answer: Intercostal paralysis with shallow abdominal respiration [TPD p816].)",
            "Signs of medullary paralysis? (Answer: No breathing, wide pupil, flabby muscles, imperceptible pulse [TPD p816].)",
            "What is acid pneumonitis? (Answer: Lung damage from aspiration of gastric contents [TPD p818].)",
            "Two complications after anesthesia? (Answer: Nausea and vomiting; persisting sedation [TPD p818].)",
            "Why are fires rare now? (Answer: Noninflammable gases are used [TPD p818].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 4
    # ------------------------------------------------------------------
    {
        "id": "hosp_ch68_anesthetic_drugs",
        "title": "Drugs Used for General Anesthesia: Inhalational and Intravenous Agents",
        "badge": "15-Mark Essay Model",
        "category": "Hospital Dentistry and Drugs",
        "reading_time": "15 min read",
        "key_points": [
            "Nitrous oxide: MAC 105 percent, so it cannot anesthetize alone at 1 atmosphere (TPD Reference, p816).",
            "Usual mixture: 70 percent N2O, 25 to 30 percent O2 and 0.2 to 2 percent of a potent agent (TPD Reference, p817).",
            "Halothane: induction 2 to 4 percent, maintenance 0.5 to 1 percent (TPD Reference, p817).",
            "Thiopentone: 3 to 5 mg/kg IV as a 2.5 percent solution; unconscious in 15 to 20 seconds, awake in 6 to 10 minutes (TPD Reference, p817).",
            "Propofol: 2 mg/kg bolus, 9 mg/kg/hr maintenance; it has superseded thiopentone (TPD Reference, p818).",
            "Ketamine: dissociative anesthesia, 1 to 3 mg/kg IV or 5 mg/kg IM (TPD Reference, p818).",
            "Inducing agents act in one arm-brain circulation time, about 11 seconds (TPD Reference, p817)."
        ],
        "clinical_pearl": "Intravenous agents put the child to sleep, the vapor keeps the child asleep, the opioid takes the pain away, and nitrous oxide lets you use less of all of them.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Classification",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Write a note on drugs used for general anesthesia (questionnaire item 5, *TPD Reference, p819*).
* **Short Notes (5 Marks each):** (a) Propofol; (b) Ketamine and dissociative anesthesia; (c) Thiopentone sodium; (d) Clinical signs during nitrous oxide sedation; (e) Halothane.
* **Brief Answers (2 Marks each):** (1) MAC of nitrous oxide; (2) Inducing agents; (3) Dose of propofol; (4) Why is recovery from thiopentone quick? (5) Desflurane vaporizer.

### Classification *(TPD Reference, p816)*
| Inhalation | Intravenous |
| :--- | :--- |
| **Gas:** nitrous oxide | **Inducing agents:** thiopentone sodium, methohexitone sodium, propofol, etomidate |
| **Volatile liquids:** ether, halothane, isoflurane, desflurane, sevoflurane | **Slower acting drugs:** diazepam, lorazepam, midazolam |
| | **Dissociative anesthesia:** ketamine |
| | **Opioid analgesia:** fentanyl |

### Verbatim Definition of Inducing Agents *(TPD Reference, p817)*
> **Inducing agents:** "These are drugs which on IV injection produce loss of consciousness in one arm-brain circulation time (~11 sec); are generally used for induction because of rapidity of onset of action."

Anesthesia is then usually maintained by an inhalational agent. They reduce the amount of maintenance anesthetic. With analgesics and muscle relaxants they can be the sole anesthetic *(TPD Reference, p817)*."""
            },
            {
                "title": "2. Nitrous Oxide",
                "content": """### Properties *(TPD Reference, p816-817)*
* Colorless, odorless, **heavier than air**, noninflammable gas supplied under pressure in steel cylinders. Nonirritating.
* **Low potency:** MAC is **105 percent**, so even pure N2O cannot produce adequate anesthesia at 1 atmosphere; unconsciousness cannot be produced in all without hypoxia.
* On 70 percent N2O + 30 percent O2 with muscle relaxants patients often **recall** events; some lose awareness completely.
* Onset quick and smooth, recovery rapid: **low blood solubility**. Thiopentone is often used for induction.
* Used as a **carrier and adjuvant:** 70 percent N2O + 25-30 percent O2 + 0.2-2 percent of another potent anesthetic. The other agent can be reduced to **one third**.

### Clinical Findings During Nitrous Oxide Sedation *(Langa 1976, TPD Reference, p816; read from the page image)*
| Finding | Meaning | What to do |
| :--- | :--- | :--- |
| Reduced activity of the eyes (closed, or comfortably fixed toward the ceiling) | Good sedation | No change |
| Increased activity of the eyes | Usually too light | Question directly; verbal support; increase the N2O-O2 ratio |
| **Fixed, hard stare**, possibly dilated pupils | **Too deep**, approaching excitation | Reduce N2O to O2 ratio; verbal and physical contact |
| Arms and legs crossed | Not relaxed yet | More N2O and suggestions |
| Talks too much | Leak or too light | Improve fit of the nosepiece, prevent dilution with air, increase N2O, or both |
| Answers slowly and deliberately | Good sedation | No change |
| Does not answer | Asleep, or too deep | If in doubt, prod physically and check verbally |
| Perspiration on the face | Onset of peripheral vasodilation | No change; reassure that it will pass |
| Tingling of **extremities** | Early phase of stage 1 | If no other change in 1-2 minutes, increase the ratio to reach plane 2 |
| Tingling of **lips, tongue, oral tissues** | More profound; probably analgesia | **Inject local anesthetic now**; then reduce or stop N2O unless needed for apprehension |

The full technique of nitrous oxide sedation is in the Chapter 22 topic of this portal."""
            },
            {
                "title": "3. Volatile Liquids",
                "content": """### Diethyl Ether *(TPD Reference, p817)*
* Potent; good analgesia; marked muscle relaxation by reducing **acetylcholine output** from motor nerve endings.
* Highly soluble in blood: **induction prolonged and unpleasant**, with struggling, breath holding, salivation and respiratory secretions. **Atropine must be given.**
* Recovery slow; nausea, vomiting and retching marked.
* Inflammable; not used now in developed countries. Still used in peripheral areas: cheap, **open drop method** without equipment, relatively safe even in inexperienced hands.

### Halothane (Fluothane) *(TPD Reference, p817)*
* Volatile liquid, sweet odor, nonirritant, noninflammable. Intermediate blood solubility; induction reasonably quick and pleasant.
* Potent: precise control through a **special vaporizer**. **Induction 2-4 percent; maintenance 0.5-1 percent.**
* Direct **myocardial depression** by reducing intracellular calcium. Relatively greater respiratory depression; ventilatory support with added oxygen is frequently required.
* Inhibits **intestinal and uterine contractions:** helps external or internal version in late pregnancy, but in labor it prolongs delivery and increases blood loss.

### Desflurane *(TPD Reference, p817)*
* Newer, all fluorinated congener of isoflurane; popular for **outpatient surgery**.
* Highly volatile; a **thermostatically heated special vaporizer** delivers a precise concentration in N2O + O2.
* Lower oil:gas partition coefficient and **very low solubility** in blood and tissues: very fast induction and recovery. Cognitive and motor impairment short lived; discharge a few hours after surgery.
* Like isoflurane: respiratory depression, muscle relaxation, vasodilatation and fall in BP, maintained cardiac contractility and coronary circulation; no seizures or arrhythmia provoked; no liver or kidney toxicity.
* Good alternative to isoflurane, especially for prolonged operations.

[NOTE] Isoflurane, sevoflurane and etomidate are only listed in this chapter; no details are printed."""
            },
            {
                "title": "4. Intravenous Inducing Agents",
                "content": """### Thiopentone Sodium *(TPD Reference, p817)*
* Ultrashort acting **thiobarbiturate**; highly soluble in water; very **alkaline** solution, prepared freshly.
* **3-5 mg/kg IV as a 2.5 percent solution:** unconscious in **15-20 seconds**.
* High lipid solubility: enters the brain almost instantaneously. Muscle and fat then take up the drug, blood level falls and it diffuses back out of the brain (**redistribution**). Conscious in **6-10 minutes** (distribution t½ 3 minutes).
* Final disposal by hepatic metabolism (elimination t½ **7-12 hours**), which does not matter for a single dose.
* Residual CNS depression may persist for **more than 12 hours**: do not leave hospital without an attendant before this.

### Methohexitone Sodium *(TPD Reference, p817-818)*
* Like thiopentone but **three times more potent**, quicker and briefer (5-8 minutes); more rapidly metabolized (t½ 4 hours).
* Excitement during induction and recovery is more common.

### Propofol *(TPD Reference, p818)*
* Has **superseded thiopentone** for induction as well as maintenance.
* Oily liquid, **1 percent emulsion**. Unconscious in **15-45 seconds** for **5-10 minutes** (distribution t½ 4 minutes; elimination t½ 1-2 hours).
* With fentanyl, used for **total IV anesthesia**.
* No airway irritancy; suited to outpatient surgery; low incidence of nausea and vomiting; very good acceptability.
* **Disadvantages:** induction apnea lasting 1 minute; bradycardia; dose-dependent respiratory depression.
* **Dose: 2 mg/kg bolus IV** for induction; **9 mg/kg/hr** for maintenance."""
            },
            {
                "title": "5. Other Intravenous Drugs",
                "content": """### Benzodiazepines *(TPD Reference, p818)*
* Induce, maintain and supplement anesthesia; also for conscious sedation. Poor analgesics: add an opioid or N2O if painful.

| Drug | Dose and action |
| :--- | :--- |
| **Diazepam** | 0.2-0.3 mg/kg IV: sedation, amnesia, then unconsciousness in 5-10 minutes; responsive in about 1 hour by redistribution (distribution t½ 15 minutes); amnesia 2-3 hours, sedation 6 hours or more |
| **Lorazepam** | 2-4 mg (0.04 mg/kg); three times more potent, slower acting, less irritating than diazepam |
| **Midazolam** | 1-2.5 mg IV, then one fourth supplemental doses; water soluble, nonirritating to veins, faster and shorter; preferred over diazepam |

### Ketamine *(TPD Reference, p818)*
* Related to the hallucinogen **phencyclidine**.
* **Dissociative anesthesia:** "characterized by profound analgesia, immobility, amnesia with light sleep and feeling of dissociation from one's own body and the surroundings."
* Respiration **not depressed**; airway reflexes maintained; muscle tone increases; limb movements occur; eyes may remain open.
* **1-3 (average 1.5) mg/kg IV or 5 mg/kg IM:** effect within a minute; recovery starts after 10-15 minutes; amnesia 1-2 hours.
* Metabolized in the liver; elimination t½ 3-4 hours.

### Fentanyl *(TPD Reference, p818)*
* Short acting (**30-50 minutes**) potent opioid related to pethidine; IV at the beginning of painful procedures.
* Used in **balanced anesthesia:** lower anesthetic concentrations with better hemodynamic stability.
* After **2-4 microgram/kg IV** (printed "pg/kg") the patient is drowsy but conscious and cooperates on command.
* Marked but predictable respiratory depression; heart rate falls; nausea, vomiting and itching in recovery.
* Also an adjunct to spinal and nerve block anesthesia, and for postoperative pain.

### Dexmedetomidine *(TPD Reference, p818)*
* Centrally active **selective alpha 2 agonist**; sedates critically ill or ventilated patients in intensive care.
* Clonidine, another alpha 2 agonist, given before surgery reduces the anesthetic requirement.
* Side effects: hypotension, bradycardia, dry mouth."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Rapid Review",
                "content": """* **105 percent:** MAC of nitrous oxide *(TPD p816)*.
* **2.5 percent** thiopentone, **1 percent** propofol *(TPD p817-818)*.
* **2 mg/kg and 9 mg/kg/hr:** propofol *(TPD p818)*.
* **11 seconds:** arm-brain circulation time *(TPD p817)*.
* **Catch question:** thiopentone lasts minutes though its half-life is hours. Why? Redistribution *(TPD p817)*.
* **Catch question:** which agent keeps the airway reflexes and breathing? Ketamine *(TPD p818)*.
* **Catch question:** numb lips during nitrous oxide sedation mean? Analgesia; give the local anesthetic *(TPD p816)*."""
            },
            {
                "title": "7. Must-Draw Diagram: Agents and Redistribution",
                "content": """Draw the **classification tree** (inhalation: gas, volatile liquids; intravenous: inducing, slower, dissociative, opioid). Beside it draw a **graph of thiopentone** level against time in blood and brain (falling) and muscle and fat (rising), with awakening at 6 to 10 minutes. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Thiopentone versus Propofol versus Ketamine (TPD p817-818)",
                "headers": ["Feature", "Thiopentone", "Propofol", "Ketamine"],
                "rows": [
                    ["Type", "Thiobarbiturate", "Oily liquid, emulsion", "Phencyclidine related"],
                    ["Strength", "2.5 percent", "1 percent", "Not given"],
                    ["Dose IV", "3-5 mg/kg", "2 mg/kg, then 9 mg/kg/hr", "1-3 mg/kg; 5 mg/kg IM"],
                    ["Onset", "15-20 seconds", "15-45 seconds", "Within a minute"],
                    ["Duration", "6-10 minutes", "5-10 minutes", "10-15 minutes; amnesia 1-2 hours"],
                    ["Breathing", "Residual CNS depression", "Apnea for 1 minute", "Not depressed"],
                    ["Analgesia", "None stated", "Add fentanyl", "Profound"]
                ]
            },
            {
                "title": "Ether versus Halothane versus Desflurane (TPD p817)",
                "headers": ["Feature", "Ether", "Halothane", "Desflurane"],
                "rows": [
                    ["Blood solubility", "High", "Intermediate", "Very low"],
                    ["Induction", "Prolonged, unpleasant", "Reasonably quick, pleasant", "Very fast"],
                    ["Inflammable", "Yes", "No", "Not stated"],
                    ["Heart", "Not stated", "Direct depression", "Contractility maintained"],
                    ["Equipment", "Open drop, none needed", "Special vaporizer", "Heated special vaporizer"]
                ]
            }
        ],
        "must_draw": "Classification tree of anesthetic drugs, and a graph of thiopentone level against time: blood and brain falling, muscle and fat rising, awakening at 6 to 10 minutes.",
        "viva_questions": [
            "MAC of nitrous oxide? (Answer: 105 percent [TPD p816].)",
            "What does that mean? (Answer: Even pure nitrous oxide cannot give adequate anesthesia at 1 atmosphere [TPD p816].)",
            "Usual anesthetic gas mixture? (Answer: 70 percent N2O, 25 to 30 percent O2, 0.2 to 2 percent of a potent agent [TPD p817].)",
            "Sign of over sedation with nitrous oxide? (Answer: Fixed, hard stare, possibly with dilated pupils [TPD p816].)",
            "When do you inject local anesthetic during nitrous oxide sedation? (Answer: When the lips, tongue or oral tissues tingle [TPD p816].)",
            "Why is atropine a must before ether? (Answer: Marked salivation and respiratory secretions [TPD p817].)",
            "Halothane concentrations? (Answer: Induction 2 to 4 percent, maintenance 0.5 to 1 percent [TPD p817].)",
            "Effect of halothane on the uterus? (Answer: Inhibits contractions; prolongs labor and increases blood loss [TPD p817].)",
            "Why is desflurane good for day surgery? (Answer: Very low solubility, so induction and recovery are very fast [TPD p817].)",
            "What is an inducing agent? (Answer: An IV drug that produces loss of consciousness in one arm-brain circulation time, about 11 seconds [TPD p817].)",
            "Dose of thiopentone? (Answer: 3 to 5 mg/kg IV as a 2.5 percent solution [TPD p817].)",
            "Why does the patient wake after thiopentone? (Answer: Redistribution from brain to muscle and fat [TPD p817].)",
            "Dose of propofol? (Answer: 2 mg/kg bolus; 9 mg/kg/hr for maintenance [TPD p818].)",
            "Two disadvantages of propofol? (Answer: Induction apnea of 1 minute and bradycardia [TPD p818].)",
            "What is dissociative anesthesia? (Answer: Profound analgesia, immobility and amnesia with light sleep and a feeling of dissociation, produced by ketamine [TPD p818].)",
            "Dose of ketamine? (Answer: 1 to 3 mg/kg IV or 5 mg/kg IM [TPD p818].)",
            "Action time of fentanyl? (Answer: 30 to 50 minutes [TPD p818].)",
            "What is dexmedetomidine? (Answer: A centrally active selective alpha 2 agonist used for ICU sedation [TPD p818].)"
        ]
    }
]
