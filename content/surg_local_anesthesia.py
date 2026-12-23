# -*- coding: utf-8 -*-
"""
Pedodontics Pro - Section 12: Oral Surgical Procedures in Children
Chapter 61: Local Anesthesia
Sources: TPD Reference Ch 61 (PDF p709-726), merged with TOP Reference 10.1 (PDF p468-477).
Technique flowcharts (TPD p718-723) and all dose tables were read from page images.

Essay topics:

1. Definition, Classification, Structure, Composition and Mechanism of Action
2. Local Anesthetic Agents and Maximum Doses in Children
3. Injection Techniques: Infiltration and Maxillary Nerve Blocks
4. Mandibular Nerve Blocks in Children
5. Topical Anesthesia and Recent Trends in Pain Control
6. Complications of Local Anesthesia in Children
"""

CHAPTERS = [
    # ------------------------------------------------------------------
    # TOPIC 1
    # ------------------------------------------------------------------
    {
        "id": "surg_ch61_basics_mechanism",
        "title": "Local Anesthesia: Definition, Classification, Composition and Mechanism of Action",
        "badge": "15-Mark Essay Model",
        "category": "Oral Surgery and Trauma",
        "reading_time": "13 min read",
        "key_points": [
            "Local anesthesia is loss of sensation in a circumscribed area without loss of consciousness (TPD Reference, p709; TOP Reference, p468).",
            "Structure: lipophilic aromatic part, intermediate chain (ester or amide) and hydrophilic amine (TPD Reference, p709).",
            "Three chemical groups: esters, amides and quinoline (centbucridine) (TPD Reference, p710; TOP Reference, p468-469).",
            "Solution: agent, vasoconstrictor, sodium metabisulfite, preservative, thymol, modified Ringer's solution (TPD Reference, p710).",
            "Sodium metabisulfite is added at 0.05 to 0.1 percent to protect the vasoconstrictor from oxidation (TPD Reference, p710).",
            "The specific receptor theory (Strichartz, 1987) is the most accepted: the drug binds a receptor on the sodium channel (TPD Reference, p711; TOP Reference, p470).",
            "Esters are hydrolyzed in plasma by pseudocholinesterase; amides are metabolized mainly in the liver (TOP Reference, p470-471)."
        ],
        "clinical_pearl": "Pain control decides whether a child comes back. TOP quotes Matsuura (1989): 67 percent of medical emergencies in dental treatment occur during extraction or pulp extirpation, the two procedures where profound anesthesia is hardest to get.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Define and classify local anesthetics (questionnaire item 1, *TPD Reference, p726*). Add composition and mechanism of action.
* **Short Notes (5 Marks each):** (a) What are the ideal requirements of LA solution? (item 2); (b) What is the mechanism of action of local anesthesia? (item 3); (c) What is the role of vasoconstrictor when given with a local anesthetic agent? (*TOP p477*); (d) What are the constituents and their concentrations in a local anesthetic solution? (*TOP p477*).
* **Brief Answers (2 Marks each):** (1) Role of sodium metabisulfite; (2) Fungicide used; (3) Which theory explains benzocaine? (4) Enzyme that breaks down esters; (5) Name a quinoline anesthetic.

### Formal Verbatim Definitions
> **Local anesthesia (TPD):** "It is defined as a loss of sensation in a circumscribed area of the body caused by a depression of excitation in nerve endings or an inhibition of the conduction process in peripheral nerves." *(TPD Reference, p709)*

TOP gives the same definition and credits it to **Malamed (1980)** *(TOP Reference, p468)*.

> **Local anesthetics (TPD):** "Local anesthetics are drugs which upon topical application or local injection cause reversible loss of sensory perception especially of pain, in a restricted area of the body." *(TPD Reference, p709)*

* On a **mixed nerve** motor impulses are interrupted too, giving muscular paralysis and loss of autonomic control *(TPD p709)*.
* Difference from general anesthesia: loss of sensation **without loss of consciousness** *(TOP p468)*.

> **Biotransformation (TOP):** "Biotransformation essentially means the alteration of a drug within a living organism." *(TOP Reference, p470)*"""
            },
            {
                "title": "2. Classification of Local Anesthetics",
                "content": """### I. By Chemical Structure *(TPD Reference, p710)*
| Group | Agents |
| :--- | :--- |
| **Esters of benzoic acid** | Cocaine, butacaine, ethyl aminobenzoate (benzocaine), piperocaine, isobucaine, meprylcaine |
| **Esters of PABA** | Chloroprocaine, procaine, propoxycaine, butethamine, tetracaine |
| **Esters of meta-aminobenzoic acid** | Metabutethamine, primacaine |
| **Amides** | Lidocaine, bupivacaine, mepivacaine, dibucaine, etidocaine, articaine, prilocaine, ropivacaine, parethoxycaine, pyrrocaine |
| **Quinoline** | Centbucridine |

### TOP Reference *(TOP Reference, p468-469)*
* **Benzoic acid esters:** butacaine, cocaine, benzocaine, hexylcaine, piperocaine, **tetracaine**.
* **PABA esters:** chloroprocaine, procaine, propoxycaine.
* **Amides:** articaine, bupivacaine, dibucaine, etidocaine, lidocaine, mepivacaine, prilocaine. The newest and most popular group.
* **Quinolone (as printed):** centbucridine.

[NOTE] **Tetracaine** is a PABA ester in TPD and a benzoic acid ester in TOP. Keep both.

### II. By Potency and Duration (Injectable) *(TPD Reference, p710)*
| Class | Agents |
| :--- | :--- |
| Low potency, short duration | Procaine, chloroprocaine |
| Intermediate potency and duration | Lidocaine, prilocaine |
| High potency, long duration | Tetracaine, bupivacaine, ropivacaine, dibucaine |

### III. Surface Anesthetics *(TPD Reference, p710)*
| Class | Agents |
| :--- | :--- |
| Soluble | Cocaine, lidocaine, tetracaine |
| Insoluble | Benzocaine, butyl amino benzoate (butamben), oxethazine |"""
            },
            {
                "title": "3. Structure and Ideal Requirements",
                "content": """### Structure (Fig. 61.1) *(TPD Reference, p709-710; TOP Reference, p468-469)*
| Part | What it is | Why it matters |
| :--- | :--- | :--- |
| **Aromatic ring** | Lipophilic | Carries the drug into the lipid of the nerve membrane |
| **Intermediate chain** | Hydrocarbon with an ester (COO) or amide (NHCO) link | Decides the group and how the drug is broken down |
| **Amine** | Hydrophilic, secondary or tertiary | Forms water soluble salts with acids, so it can be injected |

### Ideal Requirements *(TPD Reference, p709)*
1. Potency sufficient to give complete anesthesia.
2. Relatively free from allergic reactions.
3. Stable in solution; readily undergoes biotransformation.
4. Sterile, or sterilizable by heat without deterioration.
5. Low local toxicity: not irritating to tissue; no permanent change in nerve structure.
6. Low systemic toxicity.
7. Versatile: effective when injected or applied to mucous membrane.
8. Rapid onset and sufficient duration."""
            },
            {
                "title": "4. Composition of the Solution",
                "content": """*(TPD Reference, p710; TOP Reference, p469-470)*

| Constituent | Example | Purpose |
| :--- | :--- | :--- |
| **Local anesthetic agent** | Lignocaine | Blocks conduction |
| **Vasoconstrictor** | Adrenaline (TPD Points to Remember) | See below |
| **Reducing agent** | Sodium metabisulfite, **0.05 to 0.1 percent** (TPD) | Competes for oxygen; is oxidized before the vasoconstrictor, especially in sunlight |
| **Preservative** | Caprylhydrocuprienotoxin (in Xylotox, TOP); methylparaben | Stability. Methylparaben can cause allergy in sensitized subjects (TOP) |
| **Fungicide** | Thymol | Prevents fungal growth |
| **Vehicle** | Modified Ringer's solution | Isotonic; less discomfort |

### Why Add a Vasoconstrictor? *(TPD Reference, p710; TOP Reference, p469)*
All local anesthetics **except cocaine** dilate vessels. The vasoconstrictor:

1. Decreases blood flow to the site.
2. Slows absorption into the cardiovascular system, so blood levels are lower.
3. Lowers the risk of toxicity.
4. Keeps more drug around the nerve for longer: **longer duration**.
5. Decreases bleeding at the site.

### Vasoconstrictors in Use *(TOP Reference, p469-470)*
| Group | Drugs |
| :--- | :--- |
| Pyrocatechin derivatives | Epinephrine, norepinephrine |
| Benzol derivative | Levonordefrin |
| Phenol derivative | Phenylephrine |

* TOP names **phenylephrine** as the most commonly used: **1:2500**, limited to **4 mg** at a time; **one-fourth** of that in cardiac patients. TPD names **adrenaline** *(TPD p725)*.
* Contraindicated in **thyrotoxicosis** *(TOP p470)*."""
            },
            {
                "title": "5. Mechanism of Action and Theories",
                "content": """### How the Block Is Produced *(TPD Reference, p709)*
1. Altering the basic **resting potential** of the nerve membrane.
2. Altering the **threshold potential** (firing level).
3. Decreasing the rate of **depolarization**.
4. Prolonging the rate of **repolarization**.

### Theories *(TPD Reference, p710-711; TOP Reference, p470)*
| Theory | Idea | Status |
| :--- | :--- | :--- |
| **Acetylcholine** (Dettbarn, 1967) | Acetylcholine takes part in nerve conduction as well as at synapses | Discarded: no evidence that it conducts along the nerve (TOP) |
| **Calcium displacement** (Goldman, 1966) | Displacement of calcium from a site that controls sodium permeability | Discarded: changing calcium does not alter potency |
| **Surface charge or repulsion** (Wei, 1969) | Cationic RNH+ molecules make the membrane surface more positive and raise the threshold | Weak: resting potential is unaltered; drugs act within channels; cannot explain uncharged benzocaine |
| **Membrane expansion** (Lee, 1976) | Lipid soluble molecules expand critical regions and prevent sodium entry | Explains **benzocaine**; no direct evidence that expansion alone blocks conduction |
| **Specific receptor** (Strichartz, 1987) | Drug binds receptors on the sodium channel, outer or inner surface; sodium permeability falls or stops | **Most accepted** (TOP); at least four sites in the channel (TPD) |

### Biotransformation *(TOP Reference, p470-471)*
| | Esters | Amides |
| :--- | :--- | :--- |
| Site | Plasma | **Liver** |
| Agent | **Pseudocholinesterase** | Depends on liver function and perfusion |
| Toxicity | Fastest hydrolyzed is least toxic | Lidocaine, mepivacaine, articaine, etidocaine, bupivacaine similar; **prilocaine faster** |
| Allergy | Due to **para-aminobenzoic acid**, the main metabolite | Virtually nonexistent (TPD p713) |"""
            },
            {
                "title": "6. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Cocaine** is the only vasoconstrictor local anesthetic *(TPD p717; TOP p469)*.
* **0.05 to 0.1 percent** sodium metabisulfite *(TPD p710)*.
* **Thymol** is the fungicide *(TPD p710)*.
* **Catch question:** which theory explains benzocaine? Membrane expansion, because benzocaine has no charged form *(TPD p711)*.
* **Catch question:** where are amides broken down? In the liver; esters in plasma *(TOP p471)*.
* **Catch question:** allergy to an ester is really allergy to what? PABA *(TOP p471)*."""
            },
            {
                "title": "7. Must-Draw Diagram: Molecule and Sodium Channel",
                "content": """Draw the **three-part molecule** (aromatic ring, ester or amide chain, amine) and a **nerve membrane with a sodium channel** blocked by drug at its receptor. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Ester versus Amide Local Anesthetics",
                "headers": ["Feature", "Ester", "Amide"],
                "rows": [
                    ["Link", "COO", "NHCO"],
                    ["Examples", "Procaine, benzocaine, cocaine", "Lidocaine, prilocaine, mepivacaine"],
                    ["Metabolism (TOP p470-471)", "Plasma pseudocholinesterase", "Liver"],
                    ["Allergy", "To PABA", "Virtually nonexistent (TPD p713)"]
                ]
            }
        ],
        "must_draw": "Three-part local anesthetic molecule (aromatic ring, ester or amide chain, amine) beside a nerve membrane with a sodium channel blocked at its receptor.",
        "viva_questions": [
            "Define local anesthesia. (Answer: Loss of sensation in a circumscribed area of the body caused by depression of excitation in nerve endings or inhibition of the conduction process in peripheral nerves [TPD p709].)",
            "Whose definition is it? (Answer: Malamed, 1980 [TOP p468].)",
            "How does it differ from general anesthesia? (Answer: No loss of consciousness [TOP p468].)",
            "Three parts of the molecule? (Answer: Lipophilic aromatic part, intermediate chain, hydrophilic amine [TPD p709].)",
            "Name a quinoline local anesthetic. (Answer: Centbucridine [TPD p710].)",
            "Name four constituents besides the drug. (Answer: Vasoconstrictor, sodium metabisulfite, preservative, thymol, in modified Ringer's solution [TPD p710].)",
            "Why is sodium metabisulfite added? (Answer: It is oxidized before the vasoconstrictor and protects it [TPD p710; TOP p470].)",
            "Give three functions of the vasoconstrictor. (Answer: Longer duration, less toxicity, less bleeding [TPD p710].)",
            "In which disease are vasoconstrictors contraindicated? (Answer: Thyrotoxicosis [TOP p470].)",
            "Which theory is most accepted? (Answer: Specific receptor theory, Strichartz 1987 [TOP p470].)",
            "Who gave the membrane expansion theory? (Answer: Lee, 1976 [TPD p711].)",
            "Why was the calcium theory rejected? (Answer: Varying calcium did not alter potency [TPD p711; TOP p470].)",
            "Which enzyme hydrolyzes esters? (Answer: Pseudocholinesterase in plasma [TOP p470].)",
            "Which amide is metabolized fastest? (Answer: Prilocaine [TOP p471].)",
            "How is tetracaine classified? (Answer: PABA ester in TPD [p710]; benzoic acid ester in TOP [p468].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 2
    # ------------------------------------------------------------------
    {
        "id": "surg_ch61_agents_doses",
        "title": "Local Anesthetic Agents and Maximum Doses in Children",
        "badge": "15-Mark Essay Model",
        "category": "Oral Surgery and Trauma",
        "reading_time": "14 min read",
        "key_points": [
            "Lidocaine maximum: 4.4 mg/kg plain (300 mg) and 7 mg/kg with vasoconstrictor (500 mg) in TPD (p713); 4 mg/kg for both in TOP (p477).",
            "Articaine: 5 mg/kg in a child, 7 mg/kg in an adult, 500 mg limit (TPD Reference, p716).",
            "Prilocaine: 6 mg/kg in both books; its metabolite orthotoluidine causes methemoglobinemia (TPD Reference, p715; TOP Reference, p476-477).",
            "Bupivacaine: 1.3 mg/kg (TPD p714) or 1.2 mg/kg (TOP p477); not recommended in younger patients because of self-mutilation (TPD Reference, p714).",
            "Mepivacaine 3 percent plain: the most used local anesthetic in pediatric patients; 4.4 mg/kg, 300 mg (TPD Reference, p714).",
            "Etidocaine is not given to children (TPD Reference, p715).",
            "Methylene blue 1 to 2 mg/kg IV over 5 minutes reverses methemoglobinemia within 15 minutes (TPD Reference, p715)."
        ],
        "clinical_pearl": "In a child the dose is set by weight, not by the number of teeth. Weigh the child, work out the milligrams before loading the syringe, and use the lower of two published limits.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe the local anesthetic agents used in children with their maximum doses.
* **Short Notes (5 Marks each):** (a) Write a short note on lignocaine (questionnaire item 4, *TPD Reference, p726*); (b) Articaine; (c) Prilocaine and methemoglobinemia; (d) Mepivacaine in children.
* **Brief Answers (2 Marks each):** (1) Maximum dose of lidocaine with adrenaline; (2) Treatment of methemoglobinemia; (3) Why is bupivacaine avoided in children? (4) Drug allergy that contraindicates articaine; (5) Agent with a thiophene ring."""
            },
            {
                "title": "2. Maximum Doses: Both Books",
                "content": """### Injectable Agents
| Agent | TPD Reference | Absolute limit (TPD) | TOP Reference, Table 10.2, p477 |
| :--- | :--- | :--- | :--- |
| **Lidocaine 2%, plain** | **4.4 mg/kg** (p713) | 300 mg | 4 mg/kg |
| **Lidocaine 2% with vasoconstrictor** | **7 mg/kg** (p713) | 500 mg | **4 mg/kg** (with epinephrine printed "1:100,00") |
| **Mepivacaine 3%** | 4.4 mg/kg (p714) | 300 mg | "4-8 mg/kg" (as printed) |
| **Mepivacaine 2% with vasoconstrictor** | 4.4 mg/kg (p714) | 300 mg | 4 mg/kg |
| **Prilocaine 4%** | 6 mg/kg (p715) | 400 mg | 6 mg/kg, plain or with epinephrine |
| **Articaine 4%** | **Child 5 mg/kg**, adult 7 mg/kg (p716) | 500 mg | Not given |
| **Bupivacaine 0.5%** | 1.3 mg/kg (p714) | 90 mg | 1.2 mg/kg |
| **Etidocaine** | Adult 4 mg/kg plain, 4.4 mg/kg with vasoconstrictor (p715); **not for children** | 300 mg; 400 mg | 5 mg/kg (1.5%) |
| **Procaine + propoxycaine** | 6.6 mg/kg (p712) | 400 mg | Not given |
| **Chloroprocaine 2%** | 11 mg/kg (p712) | Not given | Not given |
| **Procaine** | 15-20 mg/kg (p712) | Not given | Not given |

[NOTE] The books differ most for lidocaine with adrenaline: 7 mg/kg against 4 mg/kg. In the exam quote both with their source. TOP prints "4-8 mg/kg" for mepivacaine 3%; the page image is clear, but the range is unusually wide and may be a misprint.

### Worked Example (extra, invented weight)
A **20 kg** child; 2% lidocaine contains **20 mg per mL**.

* TOP limit: 4 x 20 = 80 mg = **4 mL**.
* TPD limit with vasoconstrictor: 7 x 20 = 140 mg = **7 mL**.
* Safer choice: stay within the lower figure."""
            },
            {
                "title": "3. Lidocaine (Lignocaine)",
                "content": """*(TPD Reference, p713)*

* Metabolized in the liver to monoethyl glycine and **xylidide**; xylidide is a local anesthetic and potentially toxic.
* **Allergy to lidocaine and other amides is virtually nonexistent.**
* Onset rapid, **2 to 3 minutes**. Effective concentration 2%.

| Formulation | Pulpal | Soft tissue | Use |
| :--- | :--- | :--- | :--- |
| 2% plain | **5-10 minutes** | Not given | Few indications because of vasodilation |
| 2% with 1:50,000 epinephrine | 60 minutes | 3-5 hours | Only for **hemostasis** |
| **2% with 1:100,000 epinephrine** | 60 minutes | 3-5 hours | **Preferred**; half the epinephrine; especially for elderly, ASA III and IV with cardiovascular disease |

* **Antiarrhythmic:** controls myocardial contractility; 300 mg deltoid IM, or 50-100 mg IV.
* **Topical forms:** base **5%**, poorly water soluble; hydrochloride **2%**, water soluble, penetrates better but is absorbed more, so greater risk of toxicity.
* **Products:** aerosol 10 mg per metered spray; ointment 50 mg/mL; patch 46.1 mg; solutions 25 and 50 mg/mL; viscous 20 mg/mL; solution 40 mg/mL."""
            },
            {
                "title": "4. Other Amides",
                "content": """### Mepivacaine *(TPD Reference, p714)*
* Onset fast, **1.5 to 2 minutes**; pulpal anesthesia 20 to 40 minutes without vasoconstrictor.
* 3% plain is the only dental cartridge **without methylparaben**.
* For patients who cannot have a vasoconstrictor and for minor procedures; **most used local anesthetic in the pediatric patient**; suits geriatric patients.

### Prilocaine *(TPD Reference, p715)*
* A secondary amine; metabolized to **orthotoluidine** and n-propylalanine. Onset 2 to 4 minutes, 4%.
* Orthotoluidine forms **methemoglobin**, which lowers oxygen carrying capacity and can cause cyanosis. Levels below **20 percent** give no signs. Keeping the total dose under **600 mg** avoids symptomatic cyanosis (but the table's limit is 400 mg).
* **Reversal:** methylene blue **1 to 2 mg/kg IV over 5 minutes**, works within **15 minutes**.
* 40 percent less toxic acutely than lidocaine. Plain prilocaine lasts as long as lidocaine or mepivacaine with a vasoconstrictor.
* Strongly recommended, plain or with 1:200,000 epinephrine, in epinephrine sensitive patients needing prolonged anesthesia.
* **Relative contraindications:** methemoglobinemia (idiopathic or congenital), sickle cell anemia, cardiac or respiratory failure, patients on acetaminophen or phenacetin.
* A component of **EMLA**.

### Articaine *(TPD Reference, p716)*
* Once called carticaine. The first and only amide with a **thiophene ring**. Potency **1.5 times** lidocaine. 4%.
* Diffuses through soft and hard tissue more reliably.
* Methemoglobinemia is a potential side effect. **Contraindicated in allergy to sulfur-containing drugs.**

| Epinephrine | Infiltration onset | Mandibular block onset | Pulpal duration |
| :--- | :--- | :--- | :--- |
| 1:100,000 | 1-2 minutes | 2-2.5 minutes | 75 minutes |
| 1:200,000 | 1-2 minutes | 2-3 minutes | 45 minutes |

### Bupivacaine *(TPD Reference, p714)*
* Four times as potent as lidocaine, mepivacaine and prilocaine; less than four times as toxic. Onset **6 to 10 minutes**; pulpal 3 hours; soft tissue after a block **12 hours**.
* **Indications:** pulpal anesthesia over 90 minutes (full mouth reconstruction, implants, extensive periodontal work); postoperative pain, reducing opioid need.
* **Not recommended in younger patients** or where soft tissue self-mutilation is likely. Relieves labor pain at 0.125%.

### Etidocaine and Ropivacaine *(TPD Reference, p715-716)*
* **Etidocaine:** indications as bupivacaine; twice as toxic as lidocaine; blocks motor more than sensory; onset 1.5 to 3 minutes; 0.5 to 1% (TOP lists 1.5%); **not administered to children**.
* **Ropivacaine:** slightly less potent, needs a higher concentration; long acting; less cardiotoxic than bupivacaine."""
            },
            {
                "title": "5. Esters and Topical Agents",
                "content": """*(TPD Reference, p712, p716-717)*

| Agent | Remember |
| :--- | :--- |
| **Procaine** | Most potent vasodilator, so a clean field is difficult; allergy due to PABA; reduces the effect of sulfonamides; rapid hydrolysis, low toxicity; used to break arteriospasm after accidental intra-arterial injection (thiopental). Onset 6-10 minutes |
| **Propoxycaine** | 0.4%; combined with procaine for rapid, profound, longer effect; not used alone (toxic). Onset 2-3 minutes |
| **Procaine + propoxycaine** | When amides are absolutely contraindicated; pulpal 30-60 minutes, soft tissue 2-3 hours |
| **Chloroprocaine** | More potent, less toxic than procaine; very short, useful in **children who may bite the lip, tongue or cheek**; used in obstetrics |
| **Butethamine** | Twice as potent as procaine without greatly increased toxicity; limited use without a vasoconstrictor |
| **Tetracaine** | Injectable 0.15%, topical 2% (maximum 20 mg topical); spinal anesthesia; topical onset 5 minutes, lasts 45 minutes; more toxic and potent than procaine and cocaine; extreme caution |
| **Benzocaine** | Topical only, 10, 15 and 20%; insoluble in water, poorly absorbed; localized allergy after repeated use; methemoglobinemia only in very large doses |
| **Dyclonine** | A **ketone**; no cross sensitization, so used in patients allergic to other groups; 0.5%, 10 minutes onset, 1 hour; 200 mg; irritates if injected |
| **Cocaine** | Only **vasoconstrictor** local anesthetic; absorbed fast, eliminated slowly; not above 4% on oral mucosa; never with epinephrine (ventricular dysrhythmias); abuse potential; topical only; 2 hours |
| **Butacaine sulfate** | 4%, 5 mL; cocaine substitute for eye, ear, nose and throat; twice the effect and 3 times the toxicity of cocaine; not for injection |

[NOTE] In the printed table some values for ropivacaine, benzocaine and cocaine stand one column out of place. They are given here under the heading they clearly belong to.

### Onset, Duration and pKa *(TOP Reference, Table 10.1, p469, after Higgins 1999)*
| Agent | Onset (min) | Duration (h) | pKa |
| :--- | :--- | :--- | :--- |
| Lidocaine 2% | 2-4 | 1-2 | Not given |
| Lidocaine with epinephrine (1:100,000 or 1:150,000) | 2-4 | 3-4 | 8.2 |
| Mepivacaine 3% | 2-4 | 2-3 | 7.9 |
| Mepivacaine 2% with 1:20,000 levonordefrin | 2-4 | 3-4 | 7.9 |
| Prilocaine 4% | 2-4 | 1.5-2 | 8.0 |
| Prilocaine 4% with epinephrine (1:200,000) | 2-4 | 2-4 | 7.9 |
| Etidocaine 1.5% with epinephrine (1:200,000) | 2-4 | 4-9 | 8.1 |
| Bupivacaine with epinephrine (1:200,000) | 5-8 | 4-9 | 8.2 |

[NOTE] TOP prints the dilutions as "1:100,00", "1:150,00" and "1:200,00"; a zero is missing. It also prints bupivacaine as 4%; its own Table 10.2 and TPD give 0.5%."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Lidocaine:** 4.4 and 7 mg/kg (TPD); 4 mg/kg (TOP).
* **Articaine in a child:** 5 mg/kg *(TPD p716)*.
* **Methylene blue:** 1 to 2 mg/kg IV *(TPD p715)*.
* **Catch question:** which agent has no methylparaben? 3% mepivacaine *(TPD p714)*.
* **Catch question:** which agent is unsafe in sulfur allergy? Articaine *(TPD p716)*.
* **Catch question:** patient allergic to both esters and amides? Dyclonine, topically *(TPD p717)*.
* **Catch question:** why not bupivacaine in a small child? 12 hours of numb lip *(TPD p714)*."""
            },
            {
                "title": "7. Must-Draw Diagram: Dose Chart by Weight",
                "content": """Draw a **bar chart** of maximum dose in mg/kg: bupivacaine 1.3, lidocaine plain 4.4, mepivacaine 4.4, articaine (child) 5, prilocaine 6, lidocaine with vasoconstrictor 7. Mark the TOP limit of 4 on the lidocaine bars. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Lidocaine versus Articaine versus Bupivacaine (TPD p713-716)",
                "headers": ["Feature", "Lidocaine 2%", "Articaine 4%", "Bupivacaine 0.5%"],
                "rows": [
                    ["Potency", "Standard", "1.5 times", "4 times"],
                    ["Onset", "2-3 minutes", "1-2 minutes, infiltration", "6-10 minutes"],
                    ["Pulpal duration with vasoconstrictor", "60 minutes", "75 minutes (1:100,000)", "3 hours"],
                    ["Dose in a child", "4.4 or 7 mg/kg; TOP 4", "5 mg/kg", "Not recommended"],
                    ["Watch for", "Xylidide toxicity", "Sulfur allergy", "Lip biting"]
                ]
            }
        ],
        "must_draw": "Bar chart of maximum dose in mg/kg for bupivacaine, lidocaine plain, mepivacaine, articaine (child), prilocaine and lidocaine with vasoconstrictor, with the TOP limit of 4 mg/kg marked on lidocaine.",
        "viva_questions": [
            "Maximum dose of lidocaine with vasoconstrictor? (Answer: 7 mg/kg, not over 500 mg [TPD p713]; 4 mg/kg [TOP p477].)",
            "Maximum dose of plain lidocaine? (Answer: 4.4 mg/kg, not over 300 mg [TPD p713]; 4 mg/kg [TOP p477].)",
            "Articaine dose in a child? (Answer: 5 mg/kg [TPD p716].)",
            "Prilocaine dose? (Answer: 6 mg/kg in both books [TPD p715; TOP p477].)",
            "Bupivacaine dose? (Answer: 1.3 mg/kg, 90 mg [TPD p714]; 1.2 mg/kg [TOP p477].)",
            "Most used local anesthetic in pediatric patients? (Answer: 3 percent mepivacaine without vasoconstrictor [TPD p714].)",
            "Which metabolite causes methemoglobinemia? (Answer: Orthotoluidine from prilocaine [TPD p715].)",
            "Treatment of methemoglobinemia? (Answer: Methylene blue 1 to 2 mg/kg IV over 5 minutes [TPD p715].)",
            "Why is bupivacaine avoided in young children? (Answer: Long soft tissue numbness, risk of self-mutilation [TPD p714].)",
            "Which amide has a thiophene ring? (Answer: Articaine [TPD p716].)",
            "Which allergy contraindicates articaine? (Answer: Sulfur-containing drugs [TPD p716].)",
            "Only indication for 1:50,000 epinephrine? (Answer: Hemostasis [TPD p713].)",
            "Why was propoxycaine added to procaine? (Answer: Procaine has a slow onset [TPD p712].)",
            "Which local anesthetic is a ketone? (Answer: Dyclonine [TPD p717].)",
            "Why is cocaine never given with epinephrine? (Answer: Risk of ventricular dysrhythmias [TPD p717].)",
            "How long does 2 percent plain lidocaine numb the pulp? (Answer: 5 to 10 minutes [TPD p713].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 3
    # ------------------------------------------------------------------
    {
        "id": "surg_ch61_infiltration_maxillary",
        "title": "Injection Techniques in Children: Infiltration and Maxillary Nerve Blocks",
        "badge": "15-Mark Essay Model",
        "category": "Oral Surgery and Trauma",
        "reading_time": "13 min read",
        "key_points": [
            "Local infiltration floods small terminal endings; a field block is near large terminal branches; a nerve block is close to a main trunk (TOP Reference, p471).",
            "Infiltration needle: 1 inch, 25 gauge, 0.6 to 1 mL; block needle: 1 5/8 inch, 25 gauge, 1.8 to 2 mL (TOP Reference, p471).",
            "Infiltration often works for primary molars because the cortical plate is less dense in children (TOP Reference, p471).",
            "Supraperiosteal injection: height of the mucobuccal fold above the apex (TPD Reference, p723).",
            "Posterior superior alveolar block spares the mesiobuccal root of the first molar (TPD Reference, p719).",
            "Nasopalatine block is very painful: give 0.25 mL labially first (TPD Reference, p720).",
            "Greater palatine foramen: between the second and third molars, about 1 cm from the palatal gingival margin (TPD Reference, p720)."
        ],
        "clinical_pearl": "Thin, porous bone is the child's gift to the dentist: a slow buccal infiltration does most of the work in the upper jaw, and palatal needles can often follow an intrapapillary injection into tissue that is already numb.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Explain anterior, middle and posterior superior alveolar nerve blocks (questionnaire item 5, *TPD Reference, p726*).
* **Short Notes (5 Marks each):** (a) Write a note on infiltration anesthesia (item 6); (b) Nasopalatine nerve block; (c) Greater palatine nerve block; (d) Intraligamentary injection.
* **Brief Answers (2 Marks each):** (1) Needle gauge and length for block and infiltration (*TOP p477*); (2) Tooth root spared by the posterior superior alveolar block; (3) Volume for a nasopalatine block; (4) Define field block; (5) Intraseptal injection.

### Definitions *(TOP Reference, p471)*
> **Local infiltration:** "In local infiltration small terminal nerve endings in the area of the surgery are flooded with local anesthetic solution, rendering them insensitive to pain or preventing them from becoming stimulated and creating an impulse."

> **Field block:** "The field block method of securing regional anesthesia consists of depositing a suitable local anesthetic solution in proximity to the large terminal nerve branches so that the area to be anesthetized is circumscribed to prevent the central passage of afferent impulses."

> **Nerve block:** "The term nerve block applies to that method of securing regional analgesia by depositing a suitable local anesthetic solution within close proximity to a main nerve trunk, thus preventing afferent impulses from travelling centrally beyond that point."

A maxillary injection above the apex of a tooth is therefore properly called a **field block** *(TOP p471)*."""
            },
            {
                "title": "2. Classification of Techniques",
                "content": """### Maxillary Techniques *(TPD Reference, p718)*
| Intraoral | Extraoral |
| :--- | :--- |
| Anterior, middle superior alveolar and infraorbital nerve block | Anterior and middle superior alveolar nerve block (infraorbital) |
| Posterior superior alveolar nerve block (zygomatic) | Maxillary nerve block |
| Nasopalatine nerve block | |
| Anterior palatine nerve block | |
| Maxillary nerve block | |

### When to Use Which *(TOP Reference, p472)*
| Technique | Recommended for |
| :--- | :--- |
| 1. Supraperiosteal (infiltration) | Limited treatment; most frequently used for pulpal anesthesia of maxillary teeth |
| 2. Periodontal ligament injection | Adjunct, or limited treatment |
| 3. Intraseptal | Periodontal surgery |
| 4. Intraosseous | Single tooth when others fail |
| 5. Posterior superior alveolar block | Several molars in one quadrant |
| 6. Middle superior alveolar block | Premolars in one quadrant |
| 7. Anterior superior alveolar block | Anterior teeth in one quadrant |
| 8. Maxillary nerve block | Extensive buccal, palatal and pulpal work in one quadrant |
| 9. Greater palatine block | Palatal tissue distal to the canine in one quadrant |
| 10. Nasopalatine block | Palatal tissue from canine to canine, both sides |"""
            },
            {
                "title": "3. Infiltration and Supplementary Injections",
                "content": """### Supraperiosteal Infiltration *(TPD Reference, p723)*
* **Nerves:** large terminal branches of the dental plexus.
* **Areas:** pulp and root of the tooth, buccal periosteum, connective tissue, mucous membrane.
* **Indications:** pulpal anesthesia of one or two maxillary teeth; soft tissue surgery in a circumscribed area.
* **Insertion:** height of the **mucobuccal fold above the apex**. **Target:** apical region.

### In Children *(TOP Reference, p471)*
* **1 inch, 25 gauge** needle; **0.6 to 1 mL** buccally; palatally just enough to blanch.
* Usually successful for **mandibular primary canines and incisors**, often for **primary molars**, because the cortical plate is less dense than in adults.

### Supplementary Injections *(TOP Reference, p471-472)*
| Injection | Method | Use |
| :--- | :--- | :--- |
| **Intraligamentary** | Peri-Press or Ligmaject syringe, **30 gauge** needle into the mesial sulcus until resistance; pull the trigger slowly; about **0.2 mL** under high pressure | Single tooth; **30-45 minutes** including the pulp; bleeding disorders; young handicapped patients who may bite the lip |
| **Intraseptal** | Buccal submucosal injection; wait about 2 minutes; inject through the papilla into interdental bone mesially and distally, about **0.1 mL** | Mandibular primary molars, to avoid an inferior dental block |
| **Intrapapillary** | Through the papilla | Numbs palatal or lingual tissue without a direct painful injection |
| **Intrapulpal** | Bend the needle; engage enough pulp tissue | Pulp therapy when other techniques fail |"""
            },
            {
                "title": "4. Superior Alveolar and Infraorbital Blocks",
                "content": """### Anterior, Middle Superior Alveolar and Infraorbital Block *(TPD Reference, p718-719)*
* **Nerves:** infraorbital; anterior and middle superior alveolar; inferior palpebral, lateral nasal, superior labial.
* **Areas:** incisors, canine, bicuspids and **mesiobuccal root of the first molar**, with bone and soft tissue; upper lip and part of the nose on that side.
* **Indication:** five anterior maxillary teeth on one side.

**Technique (bicuspid approach):**

1. Maxillary occlusal plane at **45 degrees** to the floor.
2. Picture a line through the supraorbital and infraorbital notches: it passes through the pupil, infraorbital foramen, bicuspids and mental foramen.
3. Find the infraorbital notch; move the finger down about **0.5 cm** to a shallow depression, the **infraorbital foramen**.
4. Place the thumb over the foramen; retract the lip.
5. Insert the needle parallel with the line of the supraorbital notch, pupil, infraorbital notch and second bicuspid.
6. Pass over the canine fossa; the thumb guides the needle to touch bone at the entrance of the foramen.

### Posterior Superior Alveolar Block *(TPD Reference, p719)*
* **Areas:** maxillary molars **except the mesiobuccal root of the first molar**; buccal alveolar process, periosteum, mucosa.
* **Indication:** operative work on molars. Combine with a **palatal injection** for extraction.

**Technique:**

1. Maxillary occlusal plane at **45 degrees** to the floor.
2. Slide the finger back along the mucobuccal fold from the bicuspids to the **zygomatic process**; the tip rests in a concavity behind it.
3. Rotate the finger so its pad still touches the back of the zygomatic process.
4. Lower the hand: finger at right angles to the occlusal surfaces and **45 degrees to the sagittal plane**.
5. Insert the needle parallel to the finger, bisecting the fingernail.
6. Advance about **1/2 to 3/4 inch upward, inward and backward**. Aspirate and inject."""
            },
            {
                "title": "5. Palatal and Maxillary Nerve Blocks",
                "content": """### Nasopalatine Block *(TPD Reference, p719-720)*
* **Nerve:** nasopalatine, leaving the anterior palatine foramen. **Area:** anterior hard palate back to the bicuspid.
* **Indications:** palatal anesthesia; supplement to the anterior and middle superior alveolar blocks; to augment the six incisors (as printed); to complete anesthesia of the nasal septum.

**Technique:** very painful, so give a **preparatory injection**.

1. Insert into the labial interseptal tissue between the central incisors at right angles to the labial plate until resistance; deposit **0.25 mL**.
2. Insert into the **incisive papilla**, in line with the labial alveolar plate.
3. Advance slowly about **0.5 cm** into the canal; inject **0.25 to 0.5 mL** very slowly.

### Greater Palatine Block *(TPD Reference, p720)*
* **Nerve:** anterior palatine, leaving the greater palatine foramen. **Area:** posterior hard palate up to the first bicuspid on that side.
* **Indications:** with a posterior or middle superior alveolar block; surgery of the posterior hard palate.

**Technique:**

1. The foramen lies **between the second and third molars, about 1 cm from the palatal gingival margin** toward the midline.
2. Approach from the **opposite side**, needle as near to a right angle with the palatal curve as possible.
3. Advance to bone; inject very slowly. The nerve can be blocked anywhere along its course.
4. The bicuspid area has **dual supply** (anterior palatine and nasopalatine), so deposit solution opposite the bicuspids too.

### Maxillary Nerve Block *(TPD Reference, p720-721)*
* **Nerves:** the entire maxillary nerve beyond the injection.
* **Areas:** maxillary teeth on that side; alveolar bone; hard palate and part of the soft palate; upper lip, cheek, side of nose, lower eyelid.
* **Indications:** extensive surgery; when terminal blocks are not feasible; diagnosis or treatment of tics and neuralgias of the maxillary division.

**Greater palatine canal approach** *(p720)*:

1. Palpate the depression of the greater palatine foramen.
2. Anesthetize the overlying tissue by infiltration.
3. Insert the needle, probing slightly to find the foramen.
4. Pass very slowly into the canal to a marked depth of **not more than 1.5 inches**; inject **2 mL** very slowly."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Rapid Review",
                "content": """* **1 inch 25 gauge** infiltration; **1 5/8 inch 25 gauge** block *(TOP p471)*.
* **0.2 mL** intraligamentary; **0.1 mL** intraseptal *(TOP p471)*.
* **0.5 cm** below the infraorbital notch *(TPD p718)*.
* **1.5 inches, 2 mL:** greater palatine canal *(TPD p720)*.
* **Catch question:** which root is spared by the posterior superior alveolar block? Mesiobuccal root of the first molar *(TPD p719)*.
* **Catch question:** why does infiltration work better in children? Less dense cortical plate *(TOP p471)*.
* **Catch question:** which palatal region has a double nerve supply? The bicuspid area *(TPD p720)*."""
            },
            {
                "title": "7. Must-Draw Diagram: Palatal and Buccal Injection Map",
                "content": """Draw the **maxillary arch from below** with the incisive papilla, the greater palatine foramen 1 cm from the gingival margin, and the areas supplied by each nerve in different colors. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Infiltration versus Field Block versus Nerve Block (TOP p471)",
                "headers": ["Feature", "Infiltration", "Field block", "Nerve block"],
                "rows": [
                    ["Site", "Small terminal endings", "Large terminal branches", "Main trunk"],
                    ["Incision", "Through the injected area", "Away from the injected area (inferred)", "Distant"],
                    ["Needle", "1 inch, 25 gauge", "Not given", "1 5/8 inch, 25 gauge"],
                    ["Volume", "0.6-1 mL", "Not given", "1.8-2 mL"]
                ]
            },
            {
                "title": "Nasopalatine versus Greater Palatine Block (TPD p719-720)",
                "headers": ["Feature", "Nasopalatine", "Greater palatine"],
                "rows": [
                    ["Landmark", "Incisive papilla", "1 cm from the gingival margin, second to third molar"],
                    ["Area", "Anterior palate to the bicuspid", "Posterior palate to the first bicuspid, one side"],
                    ["Preparatory injection", "Yes, 0.25 mL labially", "Not described"]
                ]
            }
        ],
        "must_draw": "Maxillary arch from below with the incisive papilla, the greater palatine foramen 1 cm from the gingival margin and colored areas for the nasopalatine, greater palatine and superior alveolar nerves.",
        "viva_questions": [
            "Needle for infiltration in a child? (Answer: 1 inch, 25 gauge [TOP p471].)",
            "Needle for a nerve block? (Answer: 1 5/8 inch, 25 gauge [TOP p471].)",
            "Volume for infiltration? (Answer: 0.6 to 1 mL buccally; enough to blanch palatally [TOP p471].)",
            "Difference between a field block and a nerve block? (Answer: Large terminal branches versus a main nerve trunk [TOP p471].)",
            "Site of a supraperiosteal injection? (Answer: Height of the mucobuccal fold above the apex [TPD p723].)",
            "Teeth covered by the infraorbital block? (Answer: Incisors, canine, bicuspids and mesiobuccal root of the first molar [TPD p719].)",
            "How is the infraorbital foramen found? (Answer: About 0.5 cm below the infraorbital notch, in a shallow depression [TPD p718].)",
            "Direction of the needle in a posterior superior alveolar block? (Answer: Upward, inward and backward, 1/2 to 3/4 inch [TPD p719].)",
            "What does the posterior superior alveolar block miss? (Answer: Mesiobuccal root of the first molar and the palatal tissue [TPD p719].)",
            "How is the nasopalatine block made less painful? (Answer: 0.25 mL labially between the central incisors first [TPD p720].)",
            "Volume and depth of a nasopalatine block? (Answer: 0.25 to 0.5 mL, about 0.5 cm into the canal [TPD p720].)",
            "Where is the greater palatine foramen? (Answer: Between second and third molars, about 1 cm from the palatal gingival margin [TPD p720].)",
            "Depth limit in the greater palatine canal approach? (Answer: 1.5 inches, with 2 mL [TPD p720].)",
            "When is an intraligamentary injection useful? (Answer: Single tooth, bleeding disorders, handicapped children who may bite the lip [TOP p471].)",
            "How long does it last? (Answer: 30 to 45 minutes [TOP p471].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 4
    # ------------------------------------------------------------------
    {
        "id": "surg_ch61_mandibular_blocks",
        "title": "Mandibular Nerve Blocks in Children: Inferior Alveolar, Long Buccal and Mental",
        "badge": "15-Mark Essay Model",
        "category": "Oral Surgery and Trauma",
        "reading_time": "10 min read",
        "key_points": [
            "Below 5 years the mandibular foramen is about 0.5 cm below the occlusal plane; at about 6 years it is level; after 6 years it is above (TOP Reference, p474).",
            "In children the injection is therefore made lower and more posteriorly than in adults (TPD Reference, p722).",
            "Needle: 1 5/8 inch, 25 gauge, parallel to the occlusal plane from the opposite side (TOP Reference, p474).",
            "Touch bone, withdraw about 1 mm, deposit 1 to 1.8 mL slowly (TOP Reference, p474).",
            "The inferior alveolar block numbs mandibular teeth to the midline; molar surgery also needs lingual and long buccal anesthesia (TPD Reference, p721-722).",
            "Vazirani-Akinosi is the closed mouth technique: 25 mm depth from the tuberosity (TPD Reference, p723).",
            "Mental block: enter between the canine and first premolar, 5 to 6 mm deep (TPD Reference, p723)."
        ],
        "clinical_pearl": "The needle follows the foramen, and the foramen climbs with age: aim below the chewing surface in a toddler, at it in a six year old, above it in a twelve year old.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Classification",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe in details the indications, area of activity, technique of injection of inferior alveolar nerve block in children (questionnaire item 7, *TPD Reference, p726*).
* **Short Notes (5 Marks each):** (a) What are the considerations for an inferior alveolar nerve block in a child? (*TOP p477*); (b) Vazirani-Akinosi technique; (c) Mental nerve block; (d) Long buccal nerve block.
* **Brief Answers (2 Marks each):** (1) Level of the mandibular foramen at 3, 6 and 12 years; (2) Four landmarks of the inferior alveolar block; (3) Depth of the long buccal injection; (4) Name the open mouth technique for a mandibular nerve block; (5) Area numbed by the mental block.

### Mandibular Techniques *(TPD Reference, p721)*
| Intraoral | Extraoral |
| :--- | :--- |
| **Inferior alveolar nerve block:** open mouth (indirect approach, direct approach); closed mouth (Vazirani-Akinosi) | Inferior alveolar nerve block |
| **Buccinator nerve block** | Mental and incisive nerve block |
| **Mental nerve block**; **incisive nerve block** | Mandibular nerve block |
| **Local infiltration** | |
| **Mandibular nerve block:** Gow-Gates technique | |

[NOTE] TPD names the Gow-Gates technique and the incisive block but does not describe their steps."""
            },
            {
                "title": "2. Applied Anatomy: The Foramen Moves with Age",
                "content": """### Level of the Mandibular Foramen
| Age | Level | Needle | Source |
| :--- | :--- | :--- | :--- |
| Below 5 years (figure: 3 years) | About **0.5 cm below** the occlusal plane, because the ramus is underdeveloped | Below | TOP p472, p474 |
| About 6 years | **At** the occlusal plane | At | TOP p472, p474 |
| Over 6 years (figure: 12 years) | **Above** | Above | TOP p472, p474 |

> **TPD:** "In children mandibular foramen is situated at a level lower than the occlusal plane of primary teeth. So injection is made at a lower level and posteriorly." *(TPD Reference, p722)*

### Landmarks *(TPD Reference, p722)*
| Landmark | Why it matters |
| :--- | :--- |
| **Mucobuccal fold** | Finger starts here and slides back |
| **External oblique ridge** | First ridge met by the finger |
| **Coronoid notch** on the anterior border of the ramus | Sets the **height** of the injection; in line with the mandibular sulcus |
| **Internal oblique ridge** | Finger moves onto it to define the triangle |
| **Pterygomandibular ligament (raphe)** | Deepest part marks the line of injection |
| **Mandibular sulcus and lingula** | Target: the nerve enters here |
| **Distal border of the ramus** | Finger outside the mouth judges its width |"""
            },
            {
                "title": "3. Inferior Alveolar Nerve Block",
                "content": """### Nerves, Areas, Indications *(TPD Reference, p721-722)*
* **Nerves:** inferior alveolar, mental, incisive; occasionally lingual and buccinator.
* **Areas:** mandibular teeth to the midline; body of the mandible; inferior ramus; mucosa and buccal periosteum anterior to the first molar; anterior two-thirds of the tongue; floor of the mouth; lingual soft tissue and periosteum.
* **Indications:** operative dentistry on all mandibular teeth; with the **lingual** nerve, surgery anterior to the first molar; with **lingual and long buccal**, surgery posterior to the second bicuspid; diagnosis and therapy.

### Open Mouth Technique *(TPD Reference, p722)*
1. Position the head so that the body of the mandible is **parallel to the floor** with the mouth open.
2. Palpate the mucobuccal fold; move back to the **external oblique ridge**.
3. Move up and down to find the **coronoid notch**, which is in line with the mandibular sulcus.
4. An imaginary line from the fingertip in the notch to the deepest part of the **pterygomandibular raphe** gives the height. It is parallel to the occlusal plane, **6 to 10 mm above** it (adult; lower in a child).
5. Move the finger lingually across the retromolar triangle onto the **internal oblique ridge**.
6. Still in the notch, move it buccally, taking the buccal pad with it.
7. The apex of the wedge lies in the **pterygomandibular triangle**: this is the insertion point; the pterygotemporal depression becomes clear.
8. Place the index finger outside, behind the ramus, to judge its width.
9. Insert the syringe parallel to the occlusal plane from the **opposite side**, between the two premolars.

### In a Child *(TOP Reference, p474)*
1. **1 5/8 inch, 25 gauge** needle, parallel to the occlusal plane, from the opposite side, at a level **bisecting the thumbnail**.
2. Enter the pterygomandibular depression; advance until it gently contacts bone on the inner ramus.
3. **Withdraw about 1 mm**; deposit **1 to 1.8 mL slowly**.
4. Set the height by age, as in the table above.

### Closed Mouth, Vazirani-Akinosi *(TPD Reference, p723)*
1. **Insertion:** soft tissue over the medial border of the ramus, next to the maxillary tuberosity, at the height of the mucogingival junction of the maxillary third molar.
2. **Bevel away** from the ramus.
3. Finger on the coronoid notch; reflect the tissue on the medial ramus.
4. Patient gently occludes, cheek and masticatory muscles relaxed.
5. Syringe parallel to the maxillary occlusal plane.
6. Direct the needle posteriorly and laterally to **25 mm**, measured from the tuberosity. Aspirate, inject."""
            },
            {
                "title": "4. Buccinator (Long Buccal) and Mental Blocks",
                "content": """### Buccinator Nerve Block *(TPD Reference, p723)*
* **Area:** soft tissue and periosteum buccal to the mandibular molars.
1. Insert in the mucosa **distal and buccal to the most distal molar**.
2. Pull the buccal tissue taut.
3. Bevel toward bone; syringe parallel to the occlusal plane; depth **1 to 2 mm**.
4. Aspirate and inject.

TOP describes the same site: distal and buccal to the last tooth *(TOP Reference, p473)*.

### Mental Nerve Block *(TPD Reference, p723)*
* **Area:** lower lip, chin, buccal soft tissue anterior to the mental foramen.
1. Thumb in the mucobuccal fold against the body of the mandible in the first molar area.
2. Move forward until the bone feels irregular and somewhat concave.
3. Pull the lower lip and buccal tissue laterally.
4. Penetrate at the **canine or first premolar**, toward the mental foramen.
5. Depth **5 to 6 mm**.

### Infiltration in the Lower Jaw *(TOP Reference, p471)*
Usually successful for primary canines and incisors and often for primary molars. For primary molars an **intraseptal** injection can also avoid a block."""
            },
            {
                "title": "5. Errors and Their Prevention",
                "content": """| Error | Result | Prevention |
| :--- | :--- | :--- |
| Adult height used in a toddler | Solution above the foramen; block may fail (inferred from the foramen level) | Aim below the occlusal plane under 5 years *(TOP p474)* |
| Too deep, into the parotid | Temporary **facial paralysis** *(TOP p476)* | Touch bone before injecting *(TOP p474)* |
| No aspiration | Intravascular injection, toxicity *(TOP p476-477)* | Aspirate; inject slowly |
| No warning to child and parent | Lip biting *(TOP p476)* | Warn at once and again before leaving |
| Sudden movement | Broken needle *(TOP p476)* | Hold the head and hands gently (extra) |"""
            },
            {
                "title": "6. High-Yield Viva Pearls & Rapid Review",
                "content": """* **3 years below, 6 years at, 12 years above** the occlusal plane *(TOP p472)*.
* **0.5 cm** below before 5 years *(TOP p474)*.
* **1 mm** withdrawal; **1 to 1.8 mL** *(TOP p474)*.
* **25 mm** Vazirani-Akinosi; **1 to 2 mm** long buccal; **5 to 6 mm** mental *(TPD p723)*.
* **Catch question:** which nerve must be added to extract a lower molar? Long buccal, with lingual *(TPD p722)*.
* **Catch question:** which technique suits a child who cannot open? Vazirani-Akinosi, closed mouth *(TPD p723)*."""
            },
            {
                "title": "7. Must-Draw Diagram: Mandibular Foramen at 3, 6 and 12 Years",
                "content": """Draw **three rami** side by side with the occlusal plane as a dotted line. Put the foramen below, at and above it, with the needle at the matching level. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Inferior Alveolar Block: Child versus Adult",
                "headers": ["Feature", "Child under 5 years", "Adult"],
                "rows": [
                    ["Foramen", "About 0.5 cm below the occlusal plane (TOP p474)", "Above the occlusal plane"],
                    ["Height of needle", "Lower and more posterior (TPD p722)", "6-10 mm above (TPD p722)"],
                    ["Alternative", "Infiltration often works for primary molars (TOP p471)", "Dense cortex, block preferred"]
                ]
            },
            {
                "title": "Conventional versus Vazirani-Akinosi (TPD p722-723)",
                "headers": ["Feature", "Conventional", "Vazirani-Akinosi"],
                "rows": [
                    ["Mouth", "Open", "Closed"],
                    ["Guide", "Coronoid notch and raphe", "Maxillary mucogingival junction, tuberosity"],
                    ["Bone contact", "Yes (TOP p474)", "No; fixed depth of 25 mm"]
                ]
            }
        ],
        "must_draw": "Three rami at 3, 6 and 12 years with the occlusal plane dotted and the mandibular foramen below, at and above it, each with the needle at the matching level.",
        "viva_questions": [
            "Where is the mandibular foramen below 5 years? (Answer: About 0.5 cm below the occlusal plane [TOP p474].)",
            "At what age is it level with the occlusal plane? (Answer: About 6 years [TOP p474].)",
            "Why is it low in a young child? (Answer: Underdeveloped ramus [TOP p474].)",
            "Name five landmarks of the inferior alveolar block. (Answer: Mucobuccal fold, external oblique ridge, coronoid notch, internal oblique ridge, pterygomandibular ligament [TPD p722].)",
            "What sets the height of the injection? (Answer: The coronoid notch [TPD p722].)",
            "How much solution is deposited in a child? (Answer: 1 to 1.8 mL slowly [TOP p474].)",
            "What is done after touching bone? (Answer: Withdraw about 1 mm [TOP p474].)",
            "Which teeth are numbed? (Answer: Mandibular teeth to the midline [TPD p721].)",
            "Which extra nerves are needed for molar surgery? (Answer: Lingual and long buccal [TPD p722].)",
            "What is the closed mouth technique called? (Answer: Vazirani-Akinosi [TPD p723].)",
            "Depth in Vazirani-Akinosi? (Answer: 25 mm from the tuberosity [TPD p723].)",
            "Where is the long buccal injection given? (Answer: Distal and buccal to the last molar, 1 to 2 mm deep [TPD p723; TOP p473].)",
            "Depth of the mental block? (Answer: 5 to 6 mm [TPD p723].)",
            "Area numbed by the mental block? (Answer: Lower lip, chin and buccal soft tissue anterior to the foramen [TPD p723].)",
            "Which side does the syringe come from? (Answer: The opposite side, between the premolars [TPD p722].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 5
    # ------------------------------------------------------------------
    {
        "id": "surg_ch61_topical_recent_trends",
        "title": "Topical Anesthesia and Recent Trends in Pain Control",
        "badge": "Short Note Model",
        "category": "Oral Surgery and Trauma",
        "reading_time": "10 min read",
        "key_points": [
            "Lignocaine 10 percent spray acts in about 1 minute and lasts about 10; 5 percent ointment needs 3 to 4 minutes (TOP Reference, p475).",
            "The Wand (1997) delivers 0.5 mL/min slow and 1.8 mL/min fast (TPD Reference, p724).",
            "EMLA is a 1:1 mixture of lidocaine and prilocaine, 25 mg/g each; applied 1 hour before under an occlusive dressing (TPD Reference, p724-725).",
            "EMLA is contraindicated under 6 months and in amide sensitivity (TPD Reference, p725).",
            "Electronic dental anesthesia uses the TENS principle and can reverse numbness in 10 to 15 minutes at low frequency (TPD Reference, p725; TOP Reference, p475).",
            "Jet injection forces a fine jet through mucosa without a needle, useful before palatal injections (TOP Reference, p474).",
            "Comfort control syringe starts very slowly and speeds up after 10 seconds (TPD Reference, p724)."
        ],
        "clinical_pearl": "Children fear the sight and the speed of the injection. Dry the mucosa, give the topical its full minute, and inject slowly: a machine such as the Wand is simply a reliable way of being slow.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definition",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** What are the recent modifications in the field of local anesthesia? (questionnaire item 8, *TPD Reference, p726*).
* **Short Notes (5 Marks each):** (a) What is Wand? (item 9); (b) EMLA; (c) Electronic dental anesthesia; (d) Topical anesthetics in children.
* **Brief Answers (2 Marks each):** (1) Two flow rates of the Wand; (2) Composition of EMLA; (3) Two contraindications to electronic dental anesthesia; (4) Jet injection; (5) Iontophoresis.

### Topical Anesthesia *(TOP Reference, p475)*
> "Anesthesia can be obtained by the application of a suitable agent to an area of either the skin or mucous membrane which it penetrates to anesthetize superficial nerve endings."

It is most commonly used to numb mucosa **before an injection**."""
            },
            {
                "title": "2. Topical Agents",
                "content": """*(TOP Reference, p475)*

| Form | Content | Onset and duration | Notes |
| :--- | :--- | :--- | :--- |
| **Spray** | **10%** lignocaine hydrochloride, water miscible base | About **1 minute**; lasts about **10 minutes** | Dry the area; spray onto a small cotton roll; hold in the sulcus about a minute. Fruit flavors help children |
| **Ointment, jelly** | **5%** lignocaine hydrochloride | **3-4 minutes** | |
| **Emulsion** | 2% lignocaine hydrochloride | Not given | |
| **Ethyl chloride** | Volatile spray | Very quick, by **refrigeration** | Aim at a limited area until **snow** appears; limited value; before incising a fluctuant abscess |
| **Benzocaine** | Ethyl ester of para-aminobenzoic acid; white crystalline powder | Absorbed very slowly | In use since **1903**; one of the safest topicals |

### EMLA: Eutectic Mixture of Local Anesthetics *(TPD Reference, p724-725; TOP Reference, p475-476)*
* **Oil in water emulsion**; the oil phase is lidocaine and prilocaine **1:1 by weight**. 5% cream: **25 mg/g of each**.
* Suggested by **Clark et al (1986)** to numb skin before a needle; designed to pass through **intact skin** (TOP).
* Apply **1 hour before**, under an **occlusive dressing**. Numbness begins after 1 hour and lasts **1 to 2 hours** after removal.
* **Contraindications:** infants under **6 months** (a prilocaine metabolite can cause methemoglobinemia); sensitivity to amides.
* **Adverse effects:** transient, mild blanching and erythema."""
            },
            {
                "title": "3. New Delivery Systems",
                "content": """### Safety Syringes *(TPD Reference, p724)*
A sheath locks over the needle on withdrawal, preventing needle stick injury.

* **Advantages:** disposable, single use, sterile until opened, lightweight.
* **Disadvantages:** costly; difficult (printed "different") for first timers.

### Computer Controlled Delivery: the Wand *(TPD Reference, p724; TOP Reference, p474)*
* Introduced in **1997**. Size of a paperback book; holds a conventional cartridge joined by **microtubing** to a light, disposable, pen-like handle with a **Luer-Lok needle**; worked by a **foot control** (TOP).
* The pen grasp lets the operator **rotate** the handpiece during insertion.
* **Rates: slow 0.5 mL/min, fast 1.8 mL/min.**
* **Advantages:** precise flow and pressure, better tactile sense, nonthreatening, automatic aspiration.
* **Disadvantages:** extra equipment, cost.
* Patients report an almost imperceptible needle, then mild pressure. Advance very slowly so that anesthetic goes ahead of the needle (TOP).

### Comfort Control Syringe *(TPD Reference, p724)*
Introduced after the Wand. Electronic, preprogrammed, **two stage**: begins extremely slowly, then after **10 seconds** rises to the preset rate.

### Jet Injection *(TOP Reference, p474)*
Air pressure released by a knob drives a fine jet of solution through the mucosa, without a needle, to give surface anesthesia. Particularly effective **before palatal injections**.

### Iontophoresis *(TOP Reference, p474)*
Tharian and Tandon (1993) found it a suitable, painless way to achieve surface anesthesia; enhancers improved penetration.

### Intraoral Lignocaine Patch *(TOP Reference, p474)*
Hersh et al (1996): dry the mucosa; place a **10% or 20%** patch for **15 minutes** in the premolar region, **2 mm apical to the mucogingival junction**.

### New Agents *(TPD Reference, p724)*
Centbucridine, ropivacaine, tetrodotoxin."""
            },
            {
                "title": "4. Electronic Dental Anesthesia (EDA)",
                "content": """* Works by **Transcutaneous Electrical Nerve Stimulation (TENS)** *(TOP Reference, p475)*.
* **Uses** *(TPD Reference, p725)*: pain control while giving local anesthesia; excellent soft tissue anesthesia; needle phobics; acute and chronic pain.
* **Reverses anesthesia:** low frequency for **10 to 15 minutes** removes much of the residual solution *(TPD p725)*.
* **Advantages:** no needle, no drug, no residual numbness.
* **Disadvantages:** cost, extensive training, intraoral electrodes; increased saliva; metal instruments cannot be used freely *(TOP p475)*.

| Contraindications, TPD p725 | Contraindications, TOP p475 (Croll, 1994) |
| :--- | :--- |
| ASA IV patients | Heart disease |
| Cardiac pacemaker | Pacemaker |
| Neurological disorders | Seizures, neurological disorders, brain tumors |
| Pregnancy | Cochlear implants |
| Very young pediatric patients | |"""
            },
            {
                "title": "5. High-Yield Viva Pearls & Rapid Review",
                "content": """* **0.5 and 1.8 mL/min:** the Wand *(TPD p724)*.
* **1 hour, occlusive dressing:** EMLA *(TPD p725)*.
* **Under 6 months:** no EMLA *(TPD p725)*.
* **10 seconds:** comfort control syringe speeds up *(TPD p724)*.
* **Catch question:** which method can also reverse numbness? Electronic dental anesthesia *(TPD p725)*.
* **Catch question:** how does ethyl chloride work? Cooling, not nerve block *(TOP p475)*."""
            },
            {
                "title": "6. Must-Draw Diagram: The Wand and the EMLA Time Line",
                "content": """Draw the **Wand**: computer unit with cartridge, microtubing, pen-like handpiece and foot control, with both flow rates. Below it draw an **EMLA time line**: apply, 1 hour, remove, 1 to 2 hours of numbness. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Wand versus Comfort Control Syringe (TPD p724)",
                "headers": ["Feature", "Wand", "Comfort control syringe"],
                "rows": [
                    ["Introduced", "1997", "After the Wand"],
                    ["Flow", "Two rates: 0.5 and 1.8 mL/min", "Two stages; faster after 10 seconds"],
                    ["Control", "Foot control (TOP p474)", "Preprogrammed"]
                ]
            },
            {
                "title": "Topical Spray versus Ointment versus EMLA",
                "headers": ["Feature", "Spray", "Ointment", "EMLA"],
                "rows": [
                    ["Drug", "10% lignocaine", "5% lignocaine", "2.5% lidocaine and 2.5% prilocaine"],
                    ["Onset", "1 minute", "3-4 minutes", "1 hour"],
                    ["Site", "Mucosa", "Mucosa", "Intact skin"]
                ]
            }
        ],
        "must_draw": "The Wand (computer unit with cartridge, microtubing, pen-like handpiece, foot control, two flow rates) above an EMLA time line: apply, 1 hour, remove, 1 to 2 hours of numbness.",
        "viva_questions": [
            "What is the Wand? (Answer: Computer controlled local anesthetic delivery system, 1997 [TPD p724].)",
            "Its two flow rates? (Answer: 0.5 and 1.8 mL per minute [TPD p724].)",
            "Two advantages of the Wand? (Answer: Precise control of flow and pressure; automatic aspiration [TPD p724].)",
            "What is EMLA? (Answer: Eutectic mixture of lidocaine and prilocaine, 1:1 by weight [TPD p724].)",
            "How long before the procedure is EMLA applied? (Answer: 1 hour, under an occlusive dressing [TPD p725].)",
            "Why is EMLA avoided under 6 months? (Answer: Prilocaine metabolite may cause methemoglobinemia [TPD p725].)",
            "How quickly does lignocaine spray act? (Answer: About 1 minute, lasting about 10 [TOP p475].)",
            "How long does 5 percent ointment take? (Answer: 3 to 4 minutes [TOP p475].)",
            "How does ethyl chloride numb? (Answer: By refrigeration [TOP p475].)",
            "Principle of electronic dental anesthesia? (Answer: Transcutaneous electrical nerve stimulation [TOP p475].)",
            "Name three contraindications to it. (Answer: Pacemaker, neurological disorder, pregnancy [TPD p725].)",
            "How can numbness be reversed electronically? (Answer: Low frequency EDA for 10 to 15 minutes [TPD p725].)",
            "What is jet injection best for? (Answer: Surface anesthesia before palatal injections [TOP p474].)",
            "How long is the intraoral patch left? (Answer: 15 minutes [TOP p474].)",
            "How does a safety syringe work? (Answer: A sheath locks over the needle on withdrawal [TPD p724].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 6
    # ------------------------------------------------------------------
    {
        "id": "surg_ch61_complications",
        "title": "Complications of Local Anesthesia in Children",
        "badge": "15-Mark Essay Model",
        "category": "Oral Surgery and Trauma",
        "reading_time": "9 min read",
        "key_points": [
            "Complications are local or systemic, primary or secondary, mild or severe, transient or permanent, from solution or from needle (TPD Reference, p725).",
            "Problems special to children: fear of numbness, lip biting, pulling and rubbing (TOP Reference, p476).",
            "Warn against lip biting right after the injection and again before leaving, in front of the parent (TOP Reference, p476).",
            "Syncope is rare in children: crying and moving limbs prevent pooling of blood (TOP Reference, p476).",
            "Toxic blood levels have four causes: excess dose, intravascular injection, slow detoxification, slow elimination (TOP Reference, p477).",
            "Signs climb with plasma level: numb tongue, visual and auditory disturbance, twitching, unconsciousness, convulsions, coma, cardiovascular depression (TOP Reference, p477).",
            "Facial paralysis follows injection into the parotid; protect the eye until it wears off (TOP Reference, p476)."
        ],
        "clinical_pearl": "Most trouble after a child's injection comes from teeth, not from the drug: the numb lip is chewed on the way home. Tell the child what the feeling is, and tell the parent what you told the child.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Classification",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Classify the complications of local anesthesia. Describe those of special concern in children and their management.
* **Short Notes (5 Marks each):** (a) Local anesthetic toxicity; (b) Lip biting; (c) Facial paralysis after an inferior alveolar block; (d) Allergy to local anesthetics.
* **Brief Answers (2 Marks each):** (1) Four causes of toxicity; (2) Why is syncope rare in children? (3) Cause of trismus; (4) Primary versus secondary complication; (5) Which preservative causes allergy?

### Classification *(TPD Reference, p725)*
| Basis | First | Second |
| :--- | :--- | :--- |
| **Site** | **Local:** in the region of injection | **Systemic:** affecting general bodily health |
| **Time** | **Primary:** caused and manifested at the time of anesthesia | **Secondary:** manifested later, though caused at injection |
| **Severity** | **Mild:** slight changes that reverse without specific treatment | **Severe:** pronounced deviation, needs a definite plan of treatment |
| **Outcome** | **Transient:** may be severe but leaves no residual effect | **Permanent:** may be mild but leaves a residual effect |

### By Cause *(TPD Reference, p725-726)*
| Due to the solution | Due to insertion of the needle |
| :--- | :--- |
| Toxicity | Syncope |
| Idiosyncrasy | Muscle trismus |
| Systemic drug reactions | Pain or hyperalgesia |
| Allergy and anaphylactoid reactions | Edema |
| Infection from contaminated solution | Infection |
| Local irritation or tissue reaction | Broken needle; hematoma and sloughing; facial nerve paralysis; burning on injection |

[NOTE] The table on p725 lists **syncope** under the solution; Points to Remember (p726) puts it under the **needle**. The needle column follows Points to Remember."""
            },
            {
                "title": "2. Problems Special to Children",
                "content": """*(TOP Reference, p476)*

| Problem | What happens | Prevention |
| :--- | :--- | :--- |
| **Fear of the numb feeling** | Unwarned child becomes upset | Explain the feeling beforehand |
| **Lip biting** | Numb lip is chewed | Warn right after injection; repeat before the child leaves the chair, with the parent present; the parent must know what the child is told |
| **Pulling and rubbing** | Child pulls the lip or rubs hard; bruised, inflamed tissue | Watch and discourage |

Short-acting agents (chloroprocaine) help a child likely to bite; bupivacaine is avoided *(TPD p712, p714)*."""
            },
            {
                "title": "3. Complications of Injection",
                "content": """*(TOP Reference, p476)*

| Complication | Cause | Note |
| :--- | :--- | :--- |
| **Vasovagal syncope** | Pooling of blood | Children rarely faint: constant limb movement and loud crying prevent pooling |
| **Broken needle** | Sudden movement | |
| **Failure of anesthesia** | Poor technique, anatomic variation | |
| **Facial paralysis** | Solution enters the **parotid** in an inferior alveolar block | Temporary; **protect the eye** until it wears off (printed "unaffected eye"; the affected eye is the one that cannot close) |
| **Trismus** | Needle penetrates muscle | |"""
            },
            {
                "title": "4. Toxicity and Drug Reactions",
                "content": """### Four Causes of a High Blood Level *(TOP Reference, p477)*
1. Excessive dose.
2. Inadvertent **intravascular injection**.
3. Slow detoxification or biotransformation.
4. Slow elimination or redistribution.

### Signs by Plasma Level *(TOP Reference, figure p477; approximate positions)*
| Plasma level (mcg/mL) | Signs, in rising order |
| :--- | :--- |
| About 4 | Light headedness, numbness of the tongue |
| 4 to 8 | Visual and auditory disturbance |
| 8 to 12 | Muscular twitching |
| About 12 | Unconsciousness |
| 12 to 16 | Convulsions |
| 16 to 20 | Coma |
| 20 to 24 | Cardiovascular depression |

### Effect on the Heart *(TOP Reference, p476)*
* **Low level:** sympathetic disinhibition; heart rate and output rise.
* **Toxic level:** output falls; circulatory collapse.
* **Prilocaine:** cyanosis from **methemoglobinemia**; also seen with benzocaine and its derivatives.

### Vasoconstrictors *(TOP Reference, p477)*
They cause local ischemia. Side effects are much greater if injected **intravascularly**, more so with ischemic heart disease and hypertension.

### Hypersensitivity *(TOP Reference, p477)*
Few cases reported. Suspect it with **urticaria, facial edema or breathlessness**. Also attributed to **methylparaben**, which has been replaced in recent times."""
            },
            {
                "title": "5. Management and Prevention",
                "content": """* Most toxic reactions are **mild, immediate and transient** and need no treatment *(TOP Reference, p477)*.
* **Prevention:** monitor closely; **aspirate**; inject slowly; stay within toxic limits; withdraw the needle at the first sign of an adverse response *(TOP p476-477)*.
* **Methemoglobinemia:** methylene blue 1 to 2 mg/kg IV over 5 minutes *(TPD Reference, p715)*.
* TOP refers to general textbooks for the full management, which is similar to that of adults. Emergency care in the clinic belongs to Chapter 66."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Rapid Review",
                "content": """* **First sign of toxicity:** light headedness and a numb tongue *(TOP p477)*.
* **Four causes** of toxicity *(TOP p477)*.
* **Catch question:** why do children rarely faint? They move and cry *(TOP p476)*.
* **Catch question:** severe but transient? It leaves no residual effect *(TPD p725)*.
* **Catch question:** which gland is entered in facial paralysis? Parotid *(TOP p476)*."""
            },
            {
                "title": "7. Must-Draw Diagram: Toxicity Ladder",
                "content": """Draw a **rising ladder** with plasma level from 0 to 24 mcg/mL on the side and the signs on the steps. Beside it list the four causes. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Toxicity versus Allergy (TOP p476-477)",
                "headers": ["Feature", "Toxicity", "Allergy"],
                "rows": [
                    ["Depends on", "Dose and blood level", "Hypersensitivity"],
                    ["Signs", "Numb tongue, twitching, convulsions, coma", "Urticaria, facial edema, breathlessness"],
                    ["Culprit", "Any agent in excess", "Esters through PABA; methylparaben"]
                ]
            }
        ],
        "must_draw": "Rising toxicity ladder with plasma level 0 to 24 mcg/mL and signs from numb tongue to cardiovascular depression, beside the four causes of a high blood level.",
        "viva_questions": [
            "Classify complications of local anesthesia. (Answer: Local or systemic, primary or secondary, mild or severe, transient or permanent, due to solution or needle [TPD p725].)",
            "What is a secondary complication? (Answer: Manifested later although caused at the time of injection [TPD p725].)",
            "Commonest preventable problem in children after a block? (Answer: Lip biting; warn child and parent [TOP p476].)",
            "When is the lip biting warning given? (Answer: Immediately after injection and again before leaving the chair [TOP p476].)",
            "Why is syncope rare in children? (Answer: Limb movement and crying prevent pooling of blood [TOP p476].)",
            "Cause of facial paralysis after an inferior alveolar block? (Answer: Injection into the parotid gland [TOP p476].)",
            "How is it managed? (Answer: It wears off; protect the eye meanwhile [TOP p476].)",
            "Cause of trismus? (Answer: Needle penetrating a muscle [TOP p476].)",
            "Four causes of toxicity? (Answer: Excess dose, intravascular injection, slow detoxification, slow elimination [TOP p477].)",
            "Earliest signs of toxicity? (Answer: Light headedness and numbness of the tongue [TOP p477].)",
            "Last sign on the toxicity scale? (Answer: Cardiovascular depression, above about 20 mcg/mL [TOP p477].)",
            "Signs of allergy? (Answer: Urticaria, facial edema, breathlessness [TOP p477].)",
            "Which preservative is linked with allergy? (Answer: Methylparaben [TOP p470, p477].)",
            "How is toxicity prevented? (Answer: Aspirate, inject slowly, stay within limits, watch the child [TOP p476-477].)",
            "Which agent causes cyanosis? (Answer: Prilocaine, by methemoglobinemia [TOP p476].)"
        ]
    }
]
