# -*- coding: utf-8 -*-
"""
Pedodontics Pro - Section 8: Cariology
Chapter 43: Chemomechanical Caries Removal
Source: TPD Reference Ch 43 (PDF p525-533). TOP Reference has no matching
chapter in Section 5.

Essay topics:
1. Chemomechanical Caries Removal: Principle, Evolution and Caridex
2. Carisolv
3. Papain Gel (Papacarie)
"""

CHAPTERS = [
    # ------------------------------------------------------------------
    # TOPIC 1: PRINCIPLE AND CARIDEX
    # ------------------------------------------------------------------
    {
        "id": "caries_ch43_principle_caridex",
        "title": "Chemomechanical Caries Removal: Principle and Caridex",
        "badge": "Long Essay Model",
        "category": "Dental Caries",
        "reading_time": "9 min read",
        "key_points": [
            "An active ingredient softens predegraded collagen of the lesion, sparing healthy tissue (TPD Reference, p525).",
            "Habib et al. 1975: 5 percent sodium hypochlorite, toxic to healthy tissue (TPD p525).",
            "GK-101: N-monochloroglycine; first chemomechanical agent, but very slow (TPD p525, p533).",
            "Caridex = GK-101E: N-monochloroglycine and aminobutyric acid (TPD p525).",
            "FDA approval 1984; US market 1985 (TPD p525).",
            "Mechanism: chlorination of degraded collagen; hydroxyproline to pyrrole-2-carboxylic acid (TPD p525-526).",
            "Failed through expense, extra time and a bulky delivery system (TPD p526)."
        ],
        "clinical_pearl": "The method removes only demineralized dentin with denatured collagen, so most cases need no bur and no local anesthesia: useful in an anxious child (TPD p525).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** What are the indications and advantages of chemomechanical caries removal? (*TPD questionnaire, p533*)
* **Short Notes (5 Marks each):** (a) Caridex (*TPD p533*); (b) Evolution of chemomechanical agents; (c) Disadvantages of conventional caries removal.
* **Brief Answers (2 Marks each):** (1) GK-101; (2) GK-101E; (3) Mechanism of Caridex; (4) Why did Caridex fail? (5) Habib's method."""
            },
            {
                "title": "2. Why an Alternative to the Bur",
                "content": """### Disadvantages of Drilling *(TPD Reference, p525)*
1. Patients find drilling **unpleasant**.
2. **Local anesthesia** is frequently required.
3. Deleterious **thermal** effects.
4. **Pressure** effects on the pulp.
5. Removal of softened but **uninfected dentin**: excessive loss of sound tissue.

### Principle *(p525)*
* An active ingredient softens the **predegraded collagen** of the lesion without pain or undesirable effects on adjacent healthy tissue.
* **Banerjee et al.:** effective, since it joins **atraumatic** character with **bactericidal/bacteriostatic** action.

### Advantages *(p525)*
1. Proven effectiveness.
2. Safety.
3. Eliminates local anesthesia and bur.
4. Lowers anxiety.
5. Conserves sound tissue.
6. Affects only demineralized dentin containing **denatured collagen**.
7. **Gel consistency** simplifies control and reduces spillage."""
            },
            {
                "title": "3. Evolution of the Agents",
                "content": """| Agent *(TPD Reference, p525-526, p531)* | Composition | Comment |
| :--- | :--- | :--- |
| **5 percent sodium hypochlorite** (Habib et al., 1975) | NaOCl alone | Toxic and aggressive to adjacent healthy tissue |
| **GK-101** | 5 percent NaOCl with sodium hydroxide, sodium chloride and **glycine**, forming **N-monochloroglycine** | More effective, but **very slow**. Adhesive materials were uncommon, so Black's cavities still needed drilling for retention |
| **GK-101E, Caridex** | N-monochloroglycine and **aminobutyric acid** | FDA 1984 |
| **Carisolv** (1998) | 0.5 percent NaOCl with **three amino acids**, gel | Successor to Caridex |
| **Papacarie** (2003) | **Papain**, chloramines, toluidine blue | Developed in Brazil for public health |

GK-101 is named the **first chemomechanical agent** *(p533)*."""
            },
            {
                "title": "4. Caridex",
                "content": """* **Maker:** National Patent Medical Products Inc; developed by **CM Habib** *(TPD Reference, p525)*.
* First report by **Krogman and Goldman, 1975** (as printed; the bibliography lists Goldman and Kronman, 1976). **FDA approval 1984; US market 1985** *(p525, p533)*.
* **Use:** intermittent application of **preheated N-monochloro-DL-2-aminobutyric acid** to the lesion *(p525)*.

### Mechanism *(p525-526)*
1. **Chlorination** of the remaining partially degraded dentinal collagen.
2. Conversion of **hydroxyproline to pyrrole-2-carboxylic acid**.
3. **Disruption** of altered collagen fibers in the caries, easing removal.

### Delivery System *(p526)*
Reservoir, heater, pump, and handpiece with an applicator tip.

### Why It Was Not Widely Adopted *(p526)*
* Expense; additional clinical time; **bulky** delivery system.
* Conventional preparation was **significantly faster**.

**Its value:** it showed the potential of the method and laid the foundation for further research *(p526)*."""
            },
            {
                "title": "5. High-Yield Viva Pearls & Rapid Review",
                "content": """* Dates: **1975 Habib, 1984 FDA, 1985 market, 1998 Carisolv, 2003 papain** *(TPD p525-531)*.
* E in GK-101E goes with **aminobutyric acid** *(TPD p525)*.
* **Catch question:** first chemomechanical agent? GK-101, not Caridex *(TPD p533)*.
* **Catch question:** does the agent dissolve sound dentin? No, only denatured collagen *(TPD p525)*."""
            },
            {
                "title": "6. Must-Draw Diagram: Evolution Timeline",
                "content": """Draw a **timeline** from hypochlorite to papain with the active ingredient of each, and the Caridex reaction below. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Bur versus Chemomechanical Removal",
                "headers": ["Feature", "Bur", "Chemomechanical"],
                "rows": [
                    ["Comfort", "Unpleasant", "Lower anxiety"],
                    ["Local anesthesia", "Frequently required", "Usually eliminated"],
                    ["Heat and pressure", "Present", "Avoided"],
                    ["Sound dentin", "May be lost", "Conserved"]
                ]
            },
            {
                "title": "GK-101 versus GK-101E",
                "headers": ["Feature", "GK-101", "GK-101E (Caridex)"],
                "rows": [
                    ["Active compound", "N-monochloroglycine", "N-monochloro-DL-2-aminobutyric acid"],
                    ["Speed", "Very slow", "Slower than conventional preparation"],
                    ["Status", "First agent", "FDA approved 1984"]
                ]
            }
        ],
        "must_draw": "Timeline of chemomechanical agents (NaOCl, GK-101, Caridex, Carisolv, Papacarie) with the hydroxyproline to pyrrole-2-carboxylic acid reaction.",
        "viva_questions": [
            "What does a chemomechanical agent act on? (Answer: Predegraded, denatured collagen of the carious lesion [TPD p525].)",
            "Who introduced hypochlorite for caries removal? (Answer: Habib et al., 1975 [TPD p525].)",
            "Why was 5 percent hypochlorite alone unsuitable? (Answer: Toxic and aggressive to healthy tissue [TPD p525].)",
            "What is GK-101? (Answer: N-monochloroglycine, the first chemomechanical agent [TPD p525, p533].)",
            "What is GK-101E? (Answer: Caridex, containing aminobutyric acid [TPD p525].)",
            "When did Caridex get FDA approval? (Answer: 1984 [TPD p525].)",
            "What is hydroxyproline converted to? (Answer: Pyrrole-2-carboxylic acid [TPD p526].)",
            "Parts of the Caridex system? (Answer: Reservoir, heater, pump and handpiece with applicator tip [TPD p526].)",
            "Why did Caridex fail? (Answer: Expense, extra time and bulky delivery system [TPD p526].)",
            "Name three disadvantages of drilling. (Answer: Unpleasant, needs local anesthesia, thermal and pressure effects [TPD p525].)",
            "What did Banerjee et al. say? (Answer: It combines atraumatic character with bactericidal or bacteriostatic action [TPD p525].)",
            "Advantage of a gel? (Answer: Easier control and less risk of spillage [TPD p525].)"
        ]
    },
    # ------------------------------------------------------------------
    # TOPIC 2: CARISOLV
    # ------------------------------------------------------------------
    {
        "id": "caries_ch43_carisolv",
        "title": "Carisolv: Composition, Action, Instruments and Procedure",
        "badge": "Long Essay Model",
        "category": "Dental Caries",
        "reading_time": "13 min read",
        "key_points": [
            "Developed in Sweden, January 1998, by Hedwards and Strid (MediTeam) with Ericson and Bornstein (TPD Reference, p526).",
            "Syringe one: 0.5 percent NaOCl. Syringe two: glutamic acid, leucine, lysine (TPD p526).",
            "Gel is carboxymethylcellulose; coloring indicator red (TPD p526).",
            "Amino acids bind chlorine to form chloramines at high pH (11) (TPD p528, p531).",
            "Wait at least 30 seconds; repeat until the gel no longer turns cloudy and the surface is hard (TPD p530).",
            "Volume 0.2-1.0 mL and 5-15 minutes, against 100-500 mL and 30-45 minutes for Caridex (TPD p531).",
            "In children use speed, not pressure (TPD p531)."
        ],
        "clinical_pearl": "Let the gel tell you: cloudy means caries is still dissolving, clear gel with a hard surface means stop (TPD p530).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe the composition, instrumentation, mode of action and clinical procedure of Carisolv. (*TPD questionnaire, p533*)
* **Short Notes (5 Marks each):** (a) Mode of action of Carisolv; (b) Caridex versus Carisolv; (c) Carisolv hand instruments; (d) Indications of Carisolv.
* **Brief Answers (2 Marks each):** (1) Constituents; (2) Role of the three amino acids; (3) Power Drive; (4) Use in children; (5) End point of excavation."""
            },
            {
                "title": "2. Development and Constituents",
                "content": """### Development *(TPD Reference, p526)*
* 1980s research at Malmo, Huddinge and Chalmers Technical University, Goteborg.
* **Chriser Hedwards and Lars Strid** (MediTeam) with **Dan Ericson and Rolf Bornstein**, Sweden, **January 1998**.
* Key difference: three amino acids, **lysine, leucine and glutamic acid**, instead of aminobutyric acid; they counteract the aggressive behavior of hypochlorite on healthy tissue.
* **Limits to spread:** extensive training and registration of professionals; customized instruments raised the cost.

### Constituents (isotonic) *(p526)*
| Part | Content |
| :--- | :--- |
| **Syringe one** | Sodium hypochlorite **0.5 percent** |
| **Syringe two** | **Glutamic acid, leucine, lysine** |
| **Gel substance** | Carboxymethylcellulose |
| **Adjunct** | Sodium chloride, sodium hydroxide |
| **Vehicle** | Saline solution |
| **Coloring indicator** | Red (table on p531: **erythrocin, pink**) |

Available as **single mix or multi mix** syringes."""
            },
            {
                "title": "3. Indications and Advantages",
                "content": """### Indications *(TPD Reference, p526)*
1. Where preservation of tooth structure is important.
2. Root or cervical caries.
3. Coronal caries with cavitation.
4. Caries at margins of crowns and bridge abutments.
5. Completion of tunnel preparations.
6. Where local anesthesia is contraindicated.
7. Dentally anxious patients, notably needle phobics.
8. Primary carious lesions in deciduous teeth.
9. Atraumatic restorative technique.
10. Patients with special needs.

### Advantages over Caridex *(p527)*
* **Three amino acids** instead of one: better interaction with degraded collagen.
* **Higher viscosity:** higher concentrations in a smaller volume, and precise placement.
* **No heating or pump.**
* Better stability and shelf-life."""
            },
            {
                "title": "4. Mode of Action",
                "content": """### Flow Chart 43.1 *(TPD Reference, p528; read from page image)*
1. On mixing, amino acids **bind chlorine and form chloramines at high pH**.
2. Several reactions act together to disrupt the fiber structure of collagen.
3. The three amino acids are **differently charged**: electrostatic attraction to different areas of the proteins in carious dentin.
4. Peptide chains have hydrophilic (printed 'hydrophic') and hydrophobic patches; each chloro-amino acid attracts one of them, bringing reactive power to the **full length of the collagen fiber** while minimizing side-reactions of hypochlorite.
5. Chloramines **reduce the reactivity of chlorine** without altering its function, and probably disrupt the electrostatic bonds of the fibrous structure.
6. Result: **breakdown of degraded collagen** in the demineralized part of the lesion.
7. Only carious dentin softens: degraded collagen has an **open structure**, more susceptible to chloramines.
8. Porous demineralized dentin lets the gel penetrate; the broken framework is **scraped off**, and sound dentin becomes clinically separable from carious dentin."""
            },
            {
                "title": "5. Instruments",
                "content": """Atraumatic; preserve tissue; speed up treatment *(TPD Reference, p527-529)*.

**By tip:** *permanent* tips, paired in double-ended instruments; *interchangeable* tips, one handle with a range of tips.

| Instrument *(p528-529)* | Tips | Use |
| :--- | :--- | :--- |
| **1** | Extra bend; star 3, flat 0 | Crown margins, areas difficult to access |
| **2** | Multistar, star 3 | **Basic**: apply gel, start removal. Multistar promotes penetration; near healthy dentin use the four-pronged star, scraping in all directions |
| **3** | Star 2, star 1 | Small cavities: root caries, deciduous teeth |
| **4** | Flat 3, flat 2 | Close to the pulp; removing softened dentin |
| **5** | Flat 1, flat 0 | Caries at the **dentino-enamel junction** |

### Power Drive *(p529)*
Combined electronic instrument for power-operated, minimally invasive removal with Carisolv and for **endodontic treatment**. Selective and precise; fast and simple; high tissue control at **low sound**; patients can operate the control unit themselves; useful in **dental phobia**."""
            },
            {
                "title": "6. Clinical Procedure",
                "content": """*(TPD Reference, p530; read from page image)*
1. **Mix** the two components thoroughly; put the required amount in a container.
2. Pick up gel with a Carisolv instrument and apply to carious dentin.
3. **Soak** the caries generously.
4. **Wait at least 30 seconds.**
5. Select a Power Drive tip or hand instrument to match size, position and access.
6. **Scrape** superficial softened dentin; the multistar tip helps early penetration. Use scraping or rotating movements.
7. Remove softened dentin. **Avoid flushing or drying** the cavity.
8. Keep the lesion soaked and continue; 30 seconds' waiting is needed.
9. Repeat until the gel **no longer turns cloudy** and the surface **feels hard**.
10. Check the **dentinoenamel junction** carefully. If a drill is used on the periphery, it can be done with gel still in the cavity.
11. When caries-free, remove gel, wipe with a moistened cotton pellet or rinse with **lukewarm water**; inspect and check with a **sharp probe**.
12. If not free, apply new gel and continue.
13. Adjust the periphery with hand instruments or drill if necessary.
14. **Restore** with a suitable material.

### In Children *(p531)*
Do not rush; give the gel **30 seconds**; keep the child informed; if there is pain, check that the cavity is **completely covered with gel** and consider local anesthesia; use **speed, not pressure**; massage the gel into the lesion."""
            },
            {
                "title": "7. Caridex versus Carisolv",
                "content": """| Characteristic *(TPD Reference, p531; read from page image)* | Caridex | Carisolv |
| :--- | :--- | :--- |
| **Solution 1** | 1% NaOCl | 0.5% NaOCl |
| **Solution 2** | 0.1 M aminobutyric acid, glycine, NaCl, 0.1 M NaOH | 0.1 M glutamic acid, leucine, lysine, NaCl, NaOH |
| **Dye** | - | Erythrocin (pink) |
| **pH** | 11 | 11 |
| **Physical property** | Liquid | Gel |
| **Volume needed** | 100-500 mL | 0.2-1.0 mL |
| **Time required** | 30-45 minutes | 5-15 minutes |
| **Equipment** | Applicator unit | Basic hand instruments |
| **Active time after mixing** | 1 hour | 20 minutes |"""
            },
            {
                "title": "8. High-Yield Viva Pearls & Rapid Review",
                "content": """* Amino acids: **G-L-L** (glutamic acid, leucine, lysine) *(TPD p526)*.
* Wait **30 seconds**; stop when gel is **clear** and dentin **hard** *(TPD p530)*.
* **Catch question:** which lasts longer after mixing? Caridex, 1 hour; Carisolv 20 minutes *(TPD p531)*.
* **Catch question:** rinse the cavity between applications? No, avoid flushing or drying *(TPD p530)*."""
            },
            {
                "title": "9. Must-Draw Diagram: Carisolv Action and Steps",
                "content": """Draw the **two syringes**, the mixed gel on carious dentin, the star instrument scraping, and the clean cavity, with the 30-second wait and the end point. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Caridex versus Carisolv",
                "headers": ["Feature", "Caridex", "Carisolv"],
                "rows": [
                    ["Amino acid", "Aminobutyric acid", "Glutamic acid, leucine, lysine"],
                    ["Hypochlorite", "1%", "0.5%"],
                    ["Form", "Liquid, heated and pumped", "Gel, no heat or pump"],
                    ["Volume", "100-500 mL", "0.2-1.0 mL"],
                    ["Time", "30-45 minutes", "5-15 minutes"],
                    ["Active after mixing", "1 hour", "20 minutes"]
                ]
            },
            {
                "title": "Hand Instruments versus Power Drive",
                "headers": ["Feature", "Hand instruments", "Power Drive"],
                "rows": [
                    ["Operation", "Manual scraping", "Electronic, power-operated"],
                    ["Tips", "Star, multistar, flat", "Matched tips"],
                    ["Extra use", "None listed", "Endodontic treatment"],
                    ["Patient control", "No", "Patient can operate the control unit"]
                ]
            }
        ],
        "must_draw": "Two syringes mixing into a pink gel, gel on carious dentin for 30 seconds, star tip scraping, and a clean hard cavity.",
        "viva_questions": [
            "Who developed Carisolv? (Answer: Hedwards and Strid of MediTeam with Ericson and Bornstein, Sweden, 1998 [TPD p526].)",
            "Name the three amino acids. (Answer: Glutamic acid, leucine and lysine [TPD p526].)",
            "Strength of hypochlorite in Carisolv? (Answer: 0.5 percent [TPD p526].)",
            "Gel substance? (Answer: Carboxymethylcellulose [TPD p526].)",
            "What forms when the gel is mixed? (Answer: Chloramines, at high pH [TPD p528].)",
            "Why three amino acids? (Answer: Different charges attract different areas of collagen along its full length [TPD p528].)",
            "Why is sound dentin safe? (Answer: Its unaffected collagen resists; degraded collagen has an open structure [TPD p528].)",
            "Waiting time after application? (Answer: At least 30 seconds [TPD p530].)",
            "End point of excavation? (Answer: Gel no longer turns cloudy and the surface feels hard [TPD p530].)",
            "Which instrument is for the dentino-enamel junction? (Answer: Number 5, flat 1 and flat 0 [TPD p529].)",
            "Which instrument is used near the pulp? (Answer: Number 4, flat 3 and flat 2 [TPD p529].)",
            "Volume needed? (Answer: 0.2-1.0 mL [TPD p531].)",
            "pH of Carisolv? (Answer: 11 [TPD p531].)",
            "What if the child feels pain? (Answer: Check that gel covers the cavity and consider local anesthesia [TPD p531].)",
            "Why was Carisolv not widely used? (Answer: Training, registration and customized instruments raised the cost [TPD p526].)",
            "Give four indications. (Answer: Root caries, deciduous teeth, needle phobia, contraindicated local anesthesia [TPD p526].)"
        ]
    },
    # ------------------------------------------------------------------
    # TOPIC 3: PAPAIN GEL
    # ------------------------------------------------------------------
    {
        "id": "caries_ch43_papain_gel",
        "title": "Papain Gel (Papacarie)",
        "badge": "Short Note Model",
        "category": "Dental Caries",
        "reading_time": "6 min read",
        "key_points": [
            "Developed in Brazil in 2003 for public health use; trade name Papacarie (TPD Reference, p531).",
            "Contains papain, chloramines, toluidine blue, salts and a thickening vehicle (TPD p531).",
            "Papain comes from the latex of leaves and fruits of the green adult papaya, Carica papaya (TPD p531).",
            "Bactericidal, bacteriostatic and anti-inflammatory (TPD p531).",
            "Greatest activity against Streptococcus and Lactobacillus (Pereira et al.) (TPD p531).",
            "Work time 30 to 40 seconds; scrape, do not cut (TPD p532).",
            "End point: vitreous appearance of the cavity (TPD p532)."
        ],
        "clinical_pearl": "Use the back of the excavator in a pendulum movement: softened tissue is scraped, never cut (TPD p532).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Discuss papain based chemomechanical caries removal and compare it with Carisolv.
* **Short Notes (5 Marks each):** (a) Papacarie; (b) Clinical procedure with papain gel; (c) Properties of papain.
* **Brief Answers (2 Marks each):** (1) Composition of Papacarie; (2) Source of papain; (3) End point of caries removal; (4) Antimicrobial action."""
            },
            {
                "title": "2. Composition and Properties",
                "content": """* **2003, Brazil:** to universalize the chemomechanical method and promote its use in **public health** *(TPD Reference, p531)*.
* **Contents:** papain, chloramines, toluidine blue, salts, thickening vehicle; together **bactericidal, bacteriostatic and anti-inflammatory** *(p531)*.

### Papain *(p531)*
| Property | Detail |
| :--- | :--- |
| **Source** | Latex of leaves and fruits of the green adult papaya; **Carica papaya** grows in Brazil, India, South Africa and Hawaii |
| **Uses** | Food, beverage and drug industries |
| **Healing** (Mandelbaum) | All phases of the cicatricial process: chemical debridement; granulation and epithelialization; tensile strength of scars |
| **Antimicrobial** (Dawkins) | Inhibits gram-positive and gram-negative organisms |
| **On infected dentin** (Pereira et al., BHI broth) | Largest activity against **Streptococcus and Lactobacillus** |"""
            },
            {
                "title": "3. Clinical Procedure",
                "content": """*(TPD Reference, p532; read from page image)*
1. **Radiograph** of the target tooth.
2. **Prophylaxis** with rubber cup and pumice slurry.
3. Rinse with air/water spray or a wet cotton pellet.
4. **Isolate** the tooth.
5. Apply Papacarie and let it work for **30 to 40 seconds**.
6. **Action:** papain breaks the partially degraded collagen molecules and helps eliminate the **fibrin mantle** formed by the carious process. Oxygen is freed, **bubbles** appear and the gel turns **blear** (cloudy).
7. Remove softened dentin with the **opposite side of the excavator** in a **pendulum movement**: scrape, do not cut.
8. Reapply the gel if necessary.
9. A **vitreous aspect** (printed 'vitrous') shows the cavity is free from caries.
10. Rinse with **0.12%, 1% or 2% chlorhexidine** or water spray.
11. Dry with moisture-free and oil-free air.
12. **Restore** with a suitable material."""
            },
            {
                "title": "4. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Papaya, Brazil, 2003, toluidine blue** *(TPD p531)*.
* **30-40 seconds**, pendulum scraping, glassy cavity *(TPD p532)*.
* **Catch question:** which chemomechanical agent is an enzyme? Papain; Caridex and Carisolv are chlorinated amino acids *(TPD p525-531)*.
* **Catch question:** what do bubbles mean? Oxygen is freed as collagen breaks down *(TPD p532)*."""
            },
            {
                "title": "5. Must-Draw Diagram: Papain Gel Steps",
                "content": """Draw **six steps**: clean, isolate, gel for 30-40 seconds with bubbles, back of the excavator scraping, glassy cavity, rinse and restore. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Carisolv versus Papain Gel",
                "headers": ["Feature", "Carisolv", "Papain gel"],
                "rows": [
                    ["Origin", "Sweden, 1998", "Brazil, 2003"],
                    ["Active agent", "Chlorinated amino acids", "Papain with chloramines"],
                    ["Color", "Red or pink", "Toluidine blue"],
                    ["Waiting time", "At least 30 seconds", "30 to 40 seconds"],
                    ["Instrument", "Special star and flat tips", "Opposite side of an excavator"],
                    ["End point", "Gel stays clear, hard surface", "Vitreous cavity"]
                ]
            },
            {
                "title": "Three Generations of Agents",
                "headers": ["Feature", "Caridex", "Carisolv", "Papacarie"],
                "rows": [
                    ["Year given", "1984 FDA", "1998", "2003"],
                    ["Form", "Heated liquid", "Gel", "Gel"],
                    ["Main drawback", "Bulky and slow", "Training and cost", "Not stated in the source"]
                ]
            }
        ],
        "must_draw": "Six-step strip of papain gel use from prophylaxis to restoration, showing bubbles and the back of the excavator.",
        "viva_questions": [
            "Where and when was Papacarie developed? (Answer: Brazil, 2003 [TPD p531].)",
            "Name its constituents. (Answer: Papain, chloramines, toluidine blue, salts and thickening vehicle [TPD p531].)",
            "Source of papain? (Answer: Latex of leaves and fruits of green adult papaya, Carica papaya [TPD p531].)",
            "Three properties of Papacarie? (Answer: Bactericidal, bacteriostatic and anti-inflammatory [TPD p531].)",
            "Against which organisms is it most active? (Answer: Streptococcus and Lactobacillus [TPD p531].)",
            "Who studied healing with papain? (Answer: Mandelbaum [TPD p531].)",
            "How long is the gel left? (Answer: 30 to 40 seconds [TPD p532].)",
            "What does papain break? (Answer: Partially degraded collagen molecules, and it helps remove the fibrin mantle [TPD p532].)",
            "Why do bubbles appear? (Answer: Oxygen is freed [TPD p532].)",
            "How is softened dentin removed? (Answer: With the opposite side of the excavator in a pendulum movement [TPD p532].)",
            "Sign of a caries-free cavity? (Answer: Vitreous aspect [TPD p532].)",
            "Rinse used after removal? (Answer: 0.12, 1 or 2 percent chlorhexidine, or water spray [TPD p532].)",
            "First step before applying the gel? (Answer: Radiograph of the target tooth [TPD p532].)"
        ]
    },
]
