# -*- coding: utf-8 -*-
"""
Pedodontics Pro - Section 12: Oral Surgical Procedures in Children
Chapter 60: Infection Control
Source: TPD4 Reference Ch 60 (PDF p757-768), revised from the 3rd edition (TPD Reference, p696-708);
the clinical content is the same in both, the 4th adds print errors that are flagged. TOP Reference has no matching chapter;
its one line on clinic infection control (PDF p39) is quoted where it applies.

Essay topics:

1. Infection Control: Definitions, History, Protective Equipment, Hand Hygiene and Surface Barriers
2. Disinfection and Sterilization of Dental Instruments
3. Dental Biowaste, Safe Handling of Sharps, Water Lines and OSHA Regulations
"""

CHAPTERS = [
    # ------------------------------------------------------------------
    # TOPIC 1
    # ------------------------------------------------------------------
    {
        "id": "surg_ch60_ppe_hand_hygiene",
        "title": "Infection Control: Definitions, Personal Protective Equipment, Hand Hygiene and Surface Barriers",
        "badge": "15-Mark Essay Model",
        "category": "Oral Surgery and Trauma",
        "reading_time": "14 min read",
        "key_points": [
            "Universal precautions treat all human blood and certain body fluids (saliva in dentistry) as infectious for HIV, HBV and other blood borne pathogens (TPD4 Reference, p758).",
            "Personal protection is by gloves, masks, gowns and eyewear (TPD4 Reference, p768).",
            "Order of wearing: gown first, then mask and eye protection (TPD4 Reference, p758).",
            "Dental aerosols are usually smaller than 5 microns; blow-by is air leaking around the mask, strike through is liquid passing through it (TPD4 Reference, p758).",
            "Handwash: rub all surfaces for about 30 to 60 seconds; surgical scrub up to the elbow for about 2 to 6 minutes (TPD4 Reference, p760). The table gives 15 seconds for routine and 2 to 4 minutes for surgical (p761).",
            "Barriers are changed between patients and cover syringes and suction to at least 6 inches below the couplings (TPD4 Reference, p762).",
            "WD Miller is the father of oral microbiology; Leeuwenhoek first observed oral flora (TPD4 Reference, p757, p768)."
        ],
        "clinical_pearl": "Treat every child as if the blood and saliva were infectious. The routine is the same for all: gown, mask, eyewear, washed hands, fresh gloves, and new barriers for the next patient.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Define infection control terms. Describe the personal protective equipment and hand hygiene used in pediatric dental practice.
* **Short Notes (5 Marks each):** (a) Write a note on personal protective equipment (questionnaire item 1, *TPD4 Reference, p768*); (b) Describe handwashing for infection control in detail (item 2); (c) Surface barriers; (d) Glove types and indications.
* **Brief Answers (2 Marks each):** (1) Define sterilization; (2) What are universal precautions? (3) What is blow-by? (4) What is strike through? (5) Who is the father of oral microbiology?

### Formal Verbatim Definitions *(TPD4 Reference, p757-758)*
> **Sterilization:** "Defined as the process by which an article, surface or a medium freed of all microorganisms including viruses, bacteria, their spores and fungi both pathogenic and nonpathogenic."

> **Disinfection:** "The elimination of virtually all pathogenic microorganism on inanimate objects with the exception of large number of bacterial endospore reducing the level of microbial contamination to an acceptable safe level."

> **Sanitization:** "Used as a synonym for disinfection, particularly with reference to food processing and catering."

> **Antisepsis:** "It is used as to indicate the prevention of infection, usually by inhibiting the growth of bacteria in wounds or tissues."

> **Antiseptics:** "Chemical disinfectants, which can be safely applied to skin or mucous membrane and are used to prevent infection by inhibiting the growth of bacteria."

> **Bactericidal agents:** "The agents those are able to kill bacteria."

> **Bacteriostatic agents:** "Only prevent the multiplication of bacteria, which may however remain alive."

> **Contamination (as printed):** "It is any activity that reduces the microbial load to prevent inadvertent contamination or infection."

[NOTE] The last wording describes **decontamination**; the heading "Contamination" on p758 is a probable misprint.

> **Universal precautions:** "It refers to the method of infection control in which all human blood and certain human body fluids (saliva in dentistry) are treated as infectious for human immunoglobin virus (HIV), hepatitis B virus (HBV), and other blood borne pathogens."

[NOTE] "Human immunoglobin virus" is a misprint of the 4th edition for human **immunodeficiency** virus. The 3rd edition prints only "HIV, HBV and other blood borne pathogens" *(TPD Reference, p697)*.

> **Standard precautions:** "A set of combined precautions that include the major components of universal precautions (designed to reduce the risk of transmission of blood borne pathogens) and body substance isolation (designed to reduce the risk of transmission of pathogens from moist body substances)."

### History *(TPD4 Reference, p757)*
| Name | Contribution |
| :--- | :--- |
| **Florence Nightingale** | Dictum: "The first requirement of a hospital is that it should do the sick no harm" |
| **Sir John Pringle** | Physician; believed overcrowding and poor ventilation added greatly to hospital infection |
| **Pasteur, Koch and Lister** | Their discoveries began the "Bacteriological Era" |
| **Joseph Lister, 1867, Scotland** | Proposed his Germ Theory; put forward antisepsis to reduce infection in surgical patients |
| **WD Miller, 1890** | Book *Microorganisms of the Human Mouth*; linked bacteria with pulpal and periapical disease; father of oral microbiology |
| **William Hunter, 1910** | British physician; lecture on sepsis and antisepsis at McGill University; condemned United States dentistry for restoring instead of extracting; called restorations "a veritable mausoleum of gold over a mass of sepsis" |
| **Antony Van Leeuwenhoek** | Inventor of the single lens microscope; first to observe oral flora; described animalcules from plaque and from an exposed pulp cavity |

* The study of nosocomial cross-infection began in the **first half of the 18th century**.
* In the 20th century it was realized that infections occur in dental patients too, that **air** can be a source, and that viral as well as bacterial infections may spread by this route."""
            },
            {
                "title": "2. Principles: Why Dental Staff Need Protection",
                "content": """*(TPD4 Reference, p758)*

* The WHO Global safety challenge, **"clean care is safer care"**, focuses on four things: **clean hands, clean equipment, clean clinical procedures and clean environment**.
* Wear a barrier whenever there is a risk of contact with mucous membranes or body fluids.
* Dentists, other dental personnel and dental students are **high risk groups** for occupational infection because of needle stick injuries and contact with blood and other body fluids.
* Orthodontists were reported to have the **highest incidence of hepatitis B** among dental professionals *(TPD4 Reference, p760)*.
* Universal precautions with personal barriers for **all** patients are one of the most efficient ways to minimize cross infection in the dental office.

*TOP Reference* has no chapter on this subject. In its clinic management chapter it says only that infection control "should be given utmost importance" *(TOP Reference, p39)*."""
            },
            {
                "title": "3. Personal Protective Equipment",
                "content": """### Gloves *(TPD4 Reference, p758)*
* The most important item worn is a quality vinyl glove.
* Remove promptly after use and perform hand hygiene before touching clean items, surfaces, your eyes, nose or mouth, and before the next patient.
* Fit: **snug but not restrictive**; cover the cuffs of a long sleeved gown.
* If torn, cut or punctured: change as soon as safely possible, wash hands thoroughly, then replace.
* **Latex or powder reactions:** irritation contact dermatitis; delayed contact dermatitis (rash); immediate allergic urticaria. Powdering of the hand and cotton glove liners give a barrier between skin and latex. Nonlatex gloves (printed "vinyl or other nonsynthetic polymer") are available.

### Glove Types and Indications *(TPD4 Reference, p759-760)*
| Glove | Indication | Comment | Material (attributes) |
| :--- | :--- | :--- | :--- |
| **Patient examination gloves** | Patient care, examinations, other nonsurgical procedures involving contact with mucous membranes, laboratory procedures | Medical device regulated by the FDA; nonsterile and sterile single-use disposable; one patient, then discard | Natural-rubber latex, NRL (1,2); nitrile (2,3); nitrile (printed "nitrite") and chloroprene (neoprene) blends (2,3); nitrile and NRL blends (1,2,3); butadiene methyl methacrylate (2,3); polyvinyl chloride, PVC or vinyl (4); polyurethane (4); styrene-based copolymer (4,5) |
| **Surgeon's gloves** | Surgical procedures | Medical device regulated by the FDA; sterile and single-use; one patient, then discard | NRL (1,2); nitrile (2,3); chloroprene (2,3); NRL and nitrile or chloroprene blends (2,3); synthetic polyisoprene (2); styrene-based copolymer (4,5); polyurethane (4) |
| **Nonmedical gloves** | Housekeeping (cleaning and disinfection); handling contaminated sharps or chemicals; **not for patient care** | Not regulated by the FDA; called utility, industrial or general purpose gloves; puncture or chemical-resistant; latex does not give adequate chemical protection; sanitize after use | NRL and nitrile or chloroprene blends (2,3); chloroprene (2,3); nitrile (2,3); butyl rubber (2,3); fluoroelastomer (3,4,6); polyethylene and ethylene vinyl alcohol copolymer (3,4,6; split over two rows in the 4th edition) |

**Attribute key:** 1 contains allergenic NRL proteins; 2 vulcanized rubber, contains allergenic rubber processing chemicals; 3 likely to have enhanced chemical or puncture resistance; 4 nonvulcanized, no rubber processing chemicals; 5 inappropriate for use with methacrylates; 6 resistant to most methacrylates. Properties vary by material, manufacturer and composition. Only FDA cleared gloves can be used for patient care.

### Masks *(TPD4 Reference, p758)*
* Protect nose and mouth from splashes and sprays: coughing, sneezing, suctioning, irrigation, cleaning equipment.
* **Dome-shaped or surgical**, with or without a fluid resistant layer. Ear loops are easiest to put on and remove.
* Wear within **three to five feet** of a coughing or sneezing patient; this prevents transmission of microorganisms to the dentist.
* **Blow-by:** no airtight fit at the periphery, so air gets inside the mask.
* **Aerosols:** usually smaller than **5 microns**, suspended in air.
* **Strike through:** liquid passes from the outer layer to the inner surface; avoid it with masks impervious to liquid.
* **Three layers:** outer (esthetic), middle (fluid shield), inner (soft, compatible with the skin). Shaped to fit: pleated or duckbill.

### Gowns *(TPD4 Reference, p758-759)*
* **Gown first, mask and eye protection second** (Fig. 60.1).
* Long sleeves protect uncovered skin and clothing from splashes and sprays.
* Change between patients to control cross contamination.
* Undergraduates and postgraduates wear hospital clinical attire according to the anticipated exposure; faculty should also wear it on patients, in laboratories and chair side.

### Protective Eyewear *(TPD4 Reference, p760)*
* Polycarbonate glasses with side-shields, face-shields, or glasses with disposable side-shields.
* A must while trimming models and dentures, cutting wires, doing laboratory work and reprocessing instruments.
* **Causes of eye injury:** projectiles such as bits of calculus during scaling; splatter from high speed handpieces; the intense dental curing light.
* **Two types:** goggles or eye shields (cover only the eyes) and face shields (cover the entire face). They bar physical and chemical injury."""
            },
            {
                "title": "4. Handwashing and Hand Care",
                "content": """### Why It Matters *(TPD4 Reference, p760)*
* Patients notice cleanliness: finger nails, washed hands before gloving, hair and clothes.
* One of the simplest, inexpensive and effective measures; hands are important vectors in cross infection.

### Sequence of the Handwash (Fig. 60.2) *(TPD4 Reference, p760)*
1. Remove jewelry and wrist watch; examine the hands.
2. Wet hands with **warm water**; dispense an adequate amount of soap.
3. Rub both surfaces of the hands, around the thumb and fingers, for about **30 to 60 seconds**.
4. Wash off the soap with warm water; dry with **paper towels**.
5. Examine for nicks, cuts and bruises; treat as needed.
6. Wear single use disposable gloves.

* Cover cuts and bruises with a medicated dressing before wearing protective equipment.
* Solid soap without drainage, and fabric towels, may compromise efficacy.
* Plain soap is adequate for examination and nonsurgical procedures; use an **antimicrobial hand scrub** for surgery.
* **Surgical handwash:** scrub up to the **elbow** for about **2 to 6 minutes** with a single use disposable sponge or soft brush and antimicrobial soap *(p760)*.

### Hand Hygiene Methods and Indications *(TPD4 Reference, p761)*
| Method | Agent | Technique | Duration | Indication |
| :--- | :--- | :--- | :--- | :--- |
| **Routine handwash** | Water and nonmicrobial detergent (plain soap) | Wet and rinse under cool running water; enough agent to cover hands and wrists | 15 seconds | When soiled (printed "variably soiled"; probably visibly); after barehanded touching of objects likely to be contaminated by blood or saliva |
| **Antiseptic handwash** | Water and antimicrobial agent (as printed: "chloriodine, iodine, and chloroxylenol triclosan") | Rub into all areas, especially around nails and between fingers; dry completely with disposable towels before gloving; turn off the tap with a towel if it is not automatic | Not given | Before and after each patient; before leaving patient care, laboratory or instrument area; before and after removing torn or punctured gloves |
| **Antiseptic handrub** | Alcohol-based handrub | Apply to one palm; rub over hands and fingers until dry; follow the manufacturer's volume | Until dry | Not given |
| **Surgical (a)** | Water and antimicrobial detergent (as printed: "chlorodyne, iodine, iodophors, and chloroxylenol") | Remove rings, watches, bracelets; clean under the nails under running water; wet hands and wrists under cool running water | **2 to 4 minutes** | Before sterile surgeon's gloves for surgery |
| **Surgical (b)** | Plain soap, then an alcohol-based surgical scrub with persistent activity | Scrub hands and forearms for the recommended time, rinse with cool water; dry completely with a sterile towel before sterile gloves | Manufacturer's instructions | As above |

[NOTE] Two differences inside the chapter: the text says **warm** water and the table says **cool**; the surgical scrub is **2 to 6 minutes** in the text and **2 to 4 minutes** in the table. "Chloriodine" and "chlorodyne" are probably misprints for chlorhexidine (extra, not in the source). The last row prints "persistent airway" where persistent **activity** is meant."""
            },
            {
                "title": "5. Surface Barriers",
                "content": """*(TPD4 Reference, p762)*

* Sterile for surgical care, nonsterile for routine nonsurgical care.
* **Change between patients.** Disinfect surfaces at the beginning and end of the session and when visibly soiled.
* Cover air/water syringes, high volume evacuator (HVE) and saliva ejector to at least **6 inches below the couplings**.
* Surfaces close to the clinician and within hand's reach are at higher risk.
* **Aluminum foil** can be used as a barrier.

**Surfaces covered with single use barriers:**

1. Dental unit light handles; electrical or mechanical controls
2. Dental chair head and arm rest
3. Handpiece
4. Air/water syringe
5. Saliva ejector
6. Intraoral digital sensors and RVG equipment
7. Apex locators, endosonic ultrasonic units and NiTi torque control handpieces"""
            },
            {
                "title": "6. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Gown first**, then mask and eyewear *(TPD4 p758)*.
* **5 microns:** size below which most dental aerosols fall *(TPD4 p758)*.
* **30 to 60 seconds** handwash; **2 to 6 minutes** surgical scrub *(TPD4 p760)*.
* **6 inches** below the couplings for barriers *(TPD4 p762)*.
* **Catch question:** blow-by or strike through? Blow-by is air around the edge; strike through is liquid through the mask *(TPD4 p758)*.
* **Catch question:** does disinfection kill spores? No, bacterial endospores survive in large number *(TPD4 p757)*.
* **Catch question:** which gloves are never used on patients? Utility gloves *(TPD4 p759)*."""
            },
            {
                "title": "7. Must-Draw Diagram: Protective Equipment and Handwash Sequence",
                "content": """Draw a **clinician in protective equipment** labelled eyewear or face shield, three-layer mask, long sleeved gown, and gloves over the cuffs. Beside it draw the **six handwash steps** as a flowchart with the 30 to 60 second rub. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Sterilization versus Disinfection versus Antisepsis (TPD4 p757-758)",
                "headers": ["Feature", "Sterilization", "Disinfection", "Antisepsis"],
                "rows": [
                    ["Used on", "Article, surface or medium", "Inanimate objects", "Wounds or tissues"],
                    ["Effect", "Frees of all microorganisms", "Eliminates virtually all pathogens", "Inhibits growth of bacteria"],
                    ["Spores", "Destroyed", "Large number survive", "Not claimed"]
                ]
            },
            {
                "title": "Universal versus Standard Precautions (TPD4 p758)",
                "headers": ["Feature", "Universal", "Standard"],
                "rows": [
                    ["Covers", "Blood and certain body fluids (saliva in dentistry)", "Universal precautions plus body substance isolation"],
                    ["Aim", "Blood borne pathogens", "Also pathogens from moist body substances"]
                ]
            }
        ],
        "must_draw": "Clinician in protective equipment (eyewear, three-layer mask, long sleeved gown, gloves over the cuffs) beside a six-step handwash flowchart with the 30 to 60 second rub.",
        "viva_questions": [
            "Define sterilization. (Answer: The process by which an article, surface or a medium is freed of all microorganisms including viruses, bacteria, their spores and fungi, both pathogenic and nonpathogenic [TPD4 p757].)",
            "Define disinfection. (Answer: Elimination of virtually all pathogenic microorganisms on inanimate objects, except a large number of bacterial endospores, to an acceptable safe level [TPD4 p757].)",
            "What are universal precautions? (Answer: All human blood and certain body fluids, including saliva in dentistry, are treated as infectious for HIV, HBV and other blood borne pathogens [TPD4 p758].)",
            "What do standard precautions add? (Answer: Body substance isolation [TPD4 p758].)",
            "Bactericidal versus bacteriostatic? (Answer: One kills bacteria; the other only prevents multiplication [TPD4 p758].)",
            "Who is the father of oral microbiology? (Answer: WD Miller, author of Microorganisms of the Human Mouth, 1890 [TPD4 p757].)",
            "Who first observed oral flora? (Answer: Antony Van Leeuwenhoek [TPD4 p757].)",
            "Name the four parts of personal protection. (Answer: Gloves, masks, gowns and eyewear [TPD4 p768].)",
            "Which protective item is put on first? (Answer: The gown [TPD4 p758].)",
            "What is blow-by? (Answer: Air entering the mask through a periphery that is not airtight [TPD4 p758].)",
            "What is strike through? (Answer: Passage of liquid from the outer layer to the inner surface of the mask [TPD4 p758].)",
            "Three layers of a surgical mask? (Answer: Outer esthetic, middle fluid shield, inner soft layer [TPD4 p758].)",
            "Name three glove reactions. (Answer: Irritation contact dermatitis, delayed contact dermatitis, immediate allergic urticaria [TPD4 p758].)",
            "How long are hands rubbed in a routine wash? (Answer: About 30 to 60 seconds in the text [TPD4 p760]; 15 seconds in the table [p761].)",
            "How long is a surgical scrub? (Answer: About 2 to 6 minutes, up to the elbow [TPD4 p760]; 2 to 4 minutes in the table [p761].)",
            "How far should barriers cover the syringe tubing? (Answer: At least 6 inches below the couplings [TPD4 p762].)",
            "Which dental professionals had the highest hepatitis B incidence? (Answer: Orthodontists [TPD4 p760].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 2
    # ------------------------------------------------------------------
    {
        "id": "surg_ch60_sterilization_disinfection",
        "title": "Disinfection and Sterilization of Dental Instruments",
        "badge": "15-Mark Essay Model",
        "category": "Oral Surgery and Trauma",
        "reading_time": "15 min read",
        "key_points": [
            "Any instrument that enters the oral cavity is critical or semicritical by Spaulding's classification and must be sterilized (TPD4 Reference, p763).",
            "Processing order: receiving, cleaning, decontamination; preparation and packaging; sterilization; storage (TPD4 Reference, p763).",
            "Ultrasonic cleaning of loose instruments: 8 to 10 minutes (TPD4 Reference, p764).",
            "Autoclave: 121 degrees C, 15 psi, 15 to 20 minutes; fast cycle 134 degrees C, 30 psi, 3 to 5 minutes (TPD4 Reference, p764).",
            "Chemiclave: 131 degrees C, 20 psi, 30 minutes. Dry heat: 160 degrees C for 120 minutes, 170 for 60 or 190 for 6 to 12 (TPD4 Reference, p764-765).",
            "Biological indicators (spore tests) are the most accepted monitor because they test killing directly (TPD4 Reference, p765).",
            "Glutaraldehyde is a high level disinfectant; quaternary ammonium compounds are low level (TPD4 Reference, p763)."
        ],
        "clinical_pearl": "A dirty instrument cannot be sterilized. Clean first, pack with an indicator, run the correct cycle, let the pack dry, and trust the spore test more than the gauge.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Classification of Agents",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Explain the procedure of sterilization in detail (questionnaire item 4, *TPD4 Reference, p768*).
* **Short Notes (5 Marks each):** (a) What is disinfection and what are the agents used for it? (item 3); (b) Describe the working of autoclave (item 5); (c) Sterilization monitoring; (d) Sterilization of handpieces.
* **Brief Answers (2 Marks each):** (1) Chemiclave parameters; (2) Flash sterilization; (3) Biological indicator; (4) Two high level disinfectants; (5) Why is ethylene oxide not used in private practice?

### Classification of Chemical Disinfectants *(TPD4 Reference, p762)*
| Group | Agents |
| :--- | :--- |
| **1. Liquid sterilants / high level disinfectants** | Glutaraldehyde; chlorine dioxide; hydrogen peroxide |
| **2. Intermediate and low level surface disinfectants** | Hydrogen peroxide; sodium hypochlorite; chlorine dioxide; iodophors; synthetic phenols; quaternary ammonia compounds |
| **3. Antiseptics** | Active chlorine dioxide germicides; essential oil compounds; iodinated compounds; chlorhexidine compounds; cetylpyridium compounds; sanguinarine based compounds; parachlorometaxylenol compounds; other bacteriostatic or bactericidal compounds |

### Classification of Instruments *(TPD4 Reference, p763)*
Any dental instrument that enters the oral cavity is a **critical or semicritical** surface as per **Spaulding's classification** and must be sterilized."""
            },
            {
                "title": "2. Chemical Disinfection",
                "content": """### Surface Disinfection *(TPD4 Reference, p762)*
* Disinfect what cannot be immersed: bracket table, light handles, hoses, counters, chair controls, X-ray unit head, handles and controls.
* Electrical controls and chair surfaces (headrest, arm rest, seat): spray the disinfectant on a **disposable paper towel**, then wipe thoroughly once to remove bioburden.
* **No reusable sponges or cloth towels:** they harbor bioburden and hinder the disinfectant.
* **Sodium hypochlorite** is the traditional disinfectant. **Formaldehyde** is a bactericide and fungicide for critical and semicritical equipment, floors, walls and other areas.

### Disinfection Methods *(TPD4 Reference, p762-763)*
| Name | Level | Bacteria | Virus | Fungi | Uses |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Alcohol (ethyl and isopropyl 60-85%) | Intermediate | + | +/- | + | Antisepsis of skin; solution of choice **70%** |
| Phenol (4-5%), cresol, chloroxylenol (Dettol) | Intermediate | + | +/- | + | Walls, floors, swab prior to use |
| **Glutaraldehyde (2-5%)** | **High** | + | + | + | Metal, plastics |
| Quaternary ammonia compounds (Cetrimide, Savlon) | **Low** | + | - | +/- | 0.5% for washing skin wound |
| Iodophors (30-1,000 ppm I2, povidone-I2) | Intermediate | + | + | +/- | 2% oral wounds, 5% skin |
| Chlorine 100-1000 ppm | Intermediate | + | + | + | Instruments and linen after surgery |
| Sodium hypochlorite | Intermediate | + | + | + | Regular dental surfaces |
| **Hydrogen peroxide** | **High** | + | + | + | Dental labs |

### Advantages and Disadvantages *(same table, TPD4 Reference, p762-763)*
The advantages columns name their own agent and do not line up with the rows on the left of the printed table, so they are given separately here.

| Agent | Advantages | Disadvantages |
| :--- | :--- | :--- |
| **Iodophors** | Broad spectrum; short biocidal activity; few reactions; residual biocidal action | Unstable at high temperatures; dilution and contact time critical; prepare daily; rust inhibitor needed; inactivated by hard water; may discolor surfaces |
| **Sodium hypochlorite (bleach)** | Rapid action; broad spectrum kill; effective in dilute solution; economical | Very corrosive to metals; damages plastic, rubber, clothes; prepare daily; unpleasant odor; toxic by-products |
| **Chlorine** (probably chlorine dioxide) | **3 minutes** for disinfection, **6 hours** for sterilization; no trihalomethanes | Highly corrosive to metals and certain plastics; mix daily; adequate ventilation |
| **Glutaraldehyde** | Potent germicide, sporicidal; active in bioburden; long shelf and active life, reusable; good for dental laboratories | Rinse with sterile water; severe tissue and respiratory irritant; good ventilation and evacuation; can sensitize users |
| **Synthetic phenols** | Triphenols better than dual phenols; compatible with most materials; residual action; fast acting, long shelf life | May affect some polymers; some have film accumulation; **may not be used in neonatal and pediatric practices** (possible adverse reaction) |
| **Hydrogen peroxide (7%)** | Very potent germicide, sporicidal; active in bioburden; long shelf and active life, reusable; compatible with plastics and impressions; good for dental labs | Can be corrosive on metals; dangerous to skin (burns); not tested widely |"""
            },
            {
                "title": "3. Instrument Processing Before Sterilization",
                "content": """### Processing Area *(TPD4 Reference, p763)*
* Instrument reprocessing is the **most important aspect** of dental infection control.
* One **central processing area** for quality control and safety, divided into: (1) receiving, cleaning and decontamination; (2) preparation and packaging; (3) sterilization; (4) storage.
* Walls or partitions are ideal: they control traffic and contain contaminants. If not possible, adequate spatial separation is satisfactory with trained staff.

### Receiving, Cleaning and Decontamination *(TPD4 Reference, p763-764)*
1. Receive, sort, clean and decontaminate in one section.
2. Cleaning comes before all disinfection and sterilization; it removes debris and organic and inorganic contamination and reduces **bioburden**.
3. Scrub with surfactant, detergent and water, or use an ultrasonic cleaner; then rinse off the residue.
4. **Ultrasonic cleaning (sonication)** is very efficient: loose instruments for **8 to 10 minutes**. Remaining material is removed with a **long handle brush**.
5. Wear puncture resistant, heavy-duty **utility gloves**, mask, eyewear or face shield, and gown or jacket.

### Inspection *(TPD4 Reference, p764)*
* Pat dry with paper towels; look for residual debris; then make sets and bag them.
* Packaged instruments stay usable while the pouch is not broken, damaged or wet.
* If **cold sterilized** in glutaraldehyde or an approved immersion sterilant: rinse with **sterile water** and use immediately.

### Preparation and Packaging *(TPD4 Reference, p764)*
* Inspect, assemble into sets or trays, then wrap, pack or place in containers.
* **Hinged instruments open and unlocked.**
* **Internal chemical indicator in every package**; add an external one when the internal cannot be seen.
* Critical and semicritical instruments to be stored are wrapped or kept in containers that maintain sterility.
* Materials: wrapped perforated cassettes; peel pouches of plastic or paper; woven and nonwoven wraps."""
            },
            {
                "title": "4. Methods of Sterilization",
                "content": """### General Rules *(TPD4 Reference, p764)*
* **Best methods:** steam autoclaving, dry heat and chemiclave *(Points to Remember, p768)*.
* Heat-tolerant instruments: **steam under pressure (autoclave)**, **dry heat**, **unsaturated chemical vapor**.
* Use FDA cleared equipment and the manufacturer's times, temperatures and instructions.
* Let packs **dry inside the chamber** and cool before touching: hot packs act as wicks and draw in moisture, and hence bacteria, from the hands.

### Autoclave *(TPD4 Reference, p764)*
* Steam and pressure: the **most common and reliable** method.
* More corrosive for high **carbon steel** instruments, especially if packs are not dried.

| Parameter | Standard cycle | Fast cycle |
| :--- | :--- | :--- |
| Sterilization time | **15-20 minutes** | 3-5 minutes |
| Temperature | **121 degrees C (250 degrees F)** | 134 degrees C (273 degrees F) |
| Pressure | **15 psi** | 30 psi |

### Chemiclave *(TPD4 Reference, p764-765)*
* Sterilization with chemical vapors. A mixture of liquid chemicals (**less than 15% water**) enters the chamber with heat and pressure.
* **131 degrees C (270 degrees F), 20 psi, 30 minutes.**

### Dry Heat *(TPD4 Reference, p765)*
| Parameter | Slow cycle | Fast cycle | Rapid heat |
| :--- | :--- | :--- | :--- |
| Temperature | 160 degrees C (320 degrees F) | 170 degrees C (340 degrees F) | 190 degrees C (375 degrees F) |
| Time | 120 minutes | 60 minutes | 6-12 minutes (6-10 in Points to Remember, p768) |

### Summary Table of Methods *(TPD4 Reference, p766, as printed)*
| Method | Temperature / pressure | Time | Advantages | Precautions |
| :--- | :--- | :--- | :--- | :--- |
| Steam autoclave | 121 C (250 F), 115 kPa | 13-30 min; 3.5-12 min | Good penetration; nontoxic; time efficient | Nonstainless steel corrodes; may damage rubber and plastics; no closed containers; unwrapped items quickly contaminated |
| Dry heat (oven-type) | 134 C (273 F), 216 kPa | 60-120 min | No corrosion; nontoxic; items dry after cycle; closed container can be used | Long cycle; may damage rubber and plastics; door can be opened during cycle; unwrapped items quickly contaminated |
| Dry heat | 191 C (375 F) | 12 min wrapped; 6 min | No corrosion; nontoxic; time efficient; items dry quickly | May damage rubber and plastics; door can be opened during cycle; unwrapped items quickly contaminated |
| Unsaturated chemical | 134 C (273 F), 216 kPa | 20 min | No corrosion; time efficient | May damage rubber and plastics; no closed containers; special solution; hazardous chemical; unwrapped items quickly contaminated |

[NOTE] In this table 134 C and 216 kPa stand in the **dry heat (oven-type)** row. Dry heat has no steam pressure and the chapter's own figure is 160 C (p765), so the values are probably the second steam autoclave line (3.5-12 min) printed one row too low. In the exam give the figures of p764 and p765. The chemical vapor figures also differ: 131 C, 20 psi, 30 minutes (p764-765) and 134 C, 216 kPa, 20 minutes (p766).

### Flash Sterilization *(TPD4 Reference, p765)*
Sterilization of **unwrapped** instruments. Time depends on the sterilizer and whether the item is porous or nonporous. Allowed only when:

1. Instruments are thoroughly cleaned and dried first.
2. Mechanical monitors are checked and chemical indicators used each cycle.
3. Thermal injury to staff or patients is avoided.
4. Items are carried aseptically to the point of use.

### Low-temperature Sterilization *(TPD4 Reference, p765)*
* **Ethylene oxide (ETO)** gas, in larger health care facilities. Advantage: heat and moisture-sensitive items.
* **10 to 48 hours** and potential hazards make it impractical for private practice.

### Handpieces *(TPD4 Reference, p765-766)*
Both high and slow-speed handpieces **retract patient material** and are difficult to clean with chemicals. Lubricate with spray; stand vertical on a shelf to drain; then place in a special handpiece autoclave.

### Which Method for Which Item *(TPD4 Reference, p768)*
| Method | Items |
| :--- | :--- |
| **Dry heat oven** | Extraction forceps and elevator; hand scalers; filling instruments; tray and tumbler; mouth mirror and probes; impression trays |
| **Autoclave** | Handpieces; ultrasonic; towels; sutures; gloves; cotton and gauze |
| **Chemical solution** | Surgical burs; diamond burs; light cure tips |
| **Formaldehyde** | Plastic cheek retractor; acrylic obturators; splints |"""
            },
            {
                "title": "5. Monitoring and Storage",
                "content": """### Sterilization Monitoring *(TPD4 Reference, p765)*
| Monitor | What it is | Why it matters |
| :--- | :--- | :--- |
| **Mechanical** | Cycle time, temperature and pressure read from gauges for each load | Correct readings do not prove sterilization; incorrect readings are the first sign of a problem |
| **Chemical, external** | Tape or markings outside the pack; change color rapidly at a set parameter | Shows the pack was exposed to the process |
| **Chemical, internal** | Inside each pack | Shows the agent penetrated to the instruments; multiparameter type only for steam sterilizers |
| **Biological (spore test)** | Highly resistant organisms: *Geobacillus* or *Bacillus* species | **Most accepted**; tests killing directly |

Chemical indicators do not prove sterilization, but they detect some equipment malfunctions and help to find procedural errors.

### Storage *(TPD4 Reference, p765)*
* Enclosed storage for sterile and single use items. Storage may be **date or event related**.
* Mark at least the **date**, and the sterilizer used if there is more than one, so items can be retrieved after a failure.
* Inspect packs before use for integrity and dryness. If compromised: reclean, repack, sterilize again.
* Closed or covered cabinets; never under sinks or where they may become wet."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Rapid Review",
                "content": """* **121 C, 15 psi, 15 to 20 minutes** *(TPD4 p764)*.
* **131 C, 20 psi, 30 minutes:** chemiclave *(TPD4 p764-765)*.
* **160 C for 120 minutes:** dry heat *(TPD4 p765)*.
* **8 to 10 minutes** of sonication *(TPD4 p764)*.
* **Catch question:** does a color change on the tape prove sterility? No, only exposure *(TPD4 p765)*.
* **Catch question:** which disinfectant is avoided in pediatric practice? Synthetic phenols *(TPD4 p763)*.
* **Catch question:** why not touch hot packs? They act as wicks *(TPD4 p764)*."""
            },
            {
                "title": "7. Must-Draw Diagram: Instrument Processing Cycle",
                "content": """Draw a **cycle**: receive, clean (ultrasonic 8 to 10 minutes), inspect, pack with an internal indicator, sterilize, dry, store. Add a small table with autoclave, chemiclave and dry heat figures. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Autoclave versus Chemiclave versus Dry Heat (TPD4 p764-765, p766)",
                "headers": ["Feature", "Autoclave", "Chemiclave", "Dry heat"],
                "rows": [
                    ["Agent", "Steam under pressure", "Chemical vapor, under 15% water", "Hot air"],
                    ["Standard cycle", "121 C, 15 psi, 15-20 min", "131 C, 20 psi, 30 min", "160 C, 120 min"],
                    ["Corrosion", "Yes, carbon steel", "No", "No"],
                    ["Closed containers", "Do not use", "Do not use", "Can be used"],
                    ["Main drawback", "Packs must be dried", "Hazardous chemical", "Long cycle"]
                ]
            },
            {
                "title": "Mechanical versus Chemical versus Biological Monitoring (TPD4 p765)",
                "headers": ["Feature", "Mechanical", "Chemical", "Biological"],
                "rows": [
                    ["Tests", "Gauge readings", "Physical conditions", "Killing of resistant spores"],
                    ["Proof of sterility", "No", "No", "Most accepted"]
                ]
            }
        ],
        "must_draw": "Instrument processing cycle: receive, clean (ultrasonic 8 to 10 minutes), inspect, pack with an internal indicator, sterilize, dry, store; with a small table of autoclave, chemiclave and dry heat figures.",
        "viva_questions": [
            "Which classification divides instruments into critical and semicritical? (Answer: Spaulding's classification [TPD4 p763].)",
            "Standard autoclave cycle? (Answer: 121 degrees C, 15 psi, 15 to 20 minutes [TPD4 p764].)",
            "Fast autoclave cycle? (Answer: 134 degrees C, 30 psi, 3 to 5 minutes [TPD4 p764].)",
            "Chemiclave parameters? (Answer: 131 degrees C, 20 psi, 30 minutes, with less than 15 percent water [TPD4 p764-765].)",
            "Dry heat cycles? (Answer: 160 C for 120 minutes, 170 C for 60 minutes, 190 C for 6 to 12 minutes [TPD4 p765].)",
            "Which method is the most common and reliable? (Answer: Autoclaving [TPD4 p764].)",
            "Disadvantage of autoclaving? (Answer: Corrodes instruments with high carbon steel content [TPD4 p764].)",
            "How long is sonication? (Answer: 8 to 10 minutes for loose instruments [TPD4 p764].)",
            "How are hinged instruments packed? (Answer: Open and unlocked [TPD4 p764].)",
            "Which indicator is most accepted? (Answer: Biological, the spore test with Geobacillus or Bacillus species [TPD4 p765].)",
            "What does external indicator tape prove? (Answer: Only that the pack was exposed to the process [TPD4 p765].)",
            "What is flash sterilization? (Answer: Sterilization of unwrapped instruments [TPD4 p765].)",
            "Why is ethylene oxide impractical in private practice? (Answer: 10 to 48 hours and hazards to patients and staff [TPD4 p765].)",
            "How is a handpiece sterilized? (Answer: Lubricate, drain vertically, then use a special handpiece autoclave [TPD4 p765-766].)",
            "Name two high level disinfectants. (Answer: Glutaraldehyde and hydrogen peroxide [TPD4 p763]; chlorine dioxide is also listed [p762].)",
            "Which agent is a low level disinfectant? (Answer: Quaternary ammonia compounds [TPD4 p763].)",
            "Best alcohol concentration for skin? (Answer: 70 percent [TPD4 p762].)",
            "Why are cloth towels not used to disinfect surfaces? (Answer: They harbor bioburden and hinder the disinfectant [TPD4 p762].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 3
    # ------------------------------------------------------------------
    {
        "id": "surg_ch60_biowaste_osha",
        "title": "Dental Biowaste Management, Safe Handling of Sharps, Water Lines and OSHA Regulations",
        "badge": "Short Note Model",
        "category": "Oral Surgery and Trauma",
        "reading_time": "9 min read",
        "key_points": [
            "Regulated waste: biological waste, disposable sharps, hazardous chemicals and metals (TPD4 Reference, p767).",
            "Yellow: incineration and deep burial. Red: autoclave, microwave, chemical. Blue or white: puncture proof, then shredding. Black: secured landfill (TPD4 Reference, p767).",
            "Fill the sharps container only to three fourths; never recap with both hands (TPD4 Reference, p767).",
            "Treatment water should contain less than 500 CFU/mL (CDC 2003) (TPD4 Reference, p766).",
            "Flush water lines for several minutes before the first patient and 20 to 30 seconds between patients (TPD4 Reference, p766).",
            "CDC guidelines of 1993, updated in 2003, are regarded as the Gold Standard (TPD4 Reference, p767).",
            "Hepatitis B immunization is a must for all (TPD4 Reference, p767)."
        ],
        "clinical_pearl": "Sort waste where it is made. If it can cut, it goes into a rigid container; if it is tissue or soaked in blood, it goes into yellow; and nobody should ever have to put a hand into a container to find out.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Classification of Waste",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Short Notes (5 Marks each):** (a) Write a note on management of biomedical waste in dental operatory (questionnaire item 6, *TPD4 Reference, p768*); (b) What are the OSHA regulations? (item 7); (c) Dental unit water line contamination; (d) Safe handling of sharps.
* **Brief Answers (2 Marks each):** (1) Items for the yellow bag; (2) How are needles recapped? (3) CFU limit for dental water; (4) Name four nonregulated wastes; (5) How full should a sharps container be?

### Why It Matters *(TPD4 Reference, p766-767)*
Dental clinics use drugs, antibiotics, cytotoxics, corrosives, chemicals and radioactive substances. These become hospital waste and can harm the general public around the clinic.

### Classification *(TPD4 Reference, p767)*
| Class | Type | Examples |
| :--- | :--- | :--- |
| **Regulated** | Biological waste | Gauze and cotton rolls soaked in saliva or blood; soft tissues including biopsy specimens; hard tissues (bone and teeth) |
| **Regulated** | Disposable sharps | Scalpel blades, needles, orthodontic wires, disposable matrix bands, single-use burs, contaminated broken glass, splinting wire sutures, failed implants |
| **Regulated** | Environmentally hazardous chemicals and metals | Mercury, amalgam, beryllium, radiographic processing chemicals (silver nitrate), formaldehydes, glutaraldehyde, phenols |
| **Nonregulated** | General | Unsaturated cotton rolls, paper towels, gauze, saliva ejector tips, disposable syringe, plastics, disposable protective equipment, surface barriers |"""
            },
            {
                "title": "2. Color Coding and Disposal",
                "content": """### Biomedical Waste Disposal Management *(TPD4 Reference, p767)*
| Color | Container | Items | Treatment |
| :--- | :--- | :--- | :--- |
| **Yellow** | Plastic bag | Biopsy samples, extracted teeth, suction fluid; solid waste contaminated with blood and fluid (gauze, cotton rolls, mouth mask, disposable gowns); impression compound, dental waxes, gutta-percha, paper points, mylar strip | **Incineration and deep burial** |
| **Red** | Disinfected container or plastic bag | Autoclaving or microwaving: buff, towels, aprons, OT gown, metallic hand filling instruments, surgical instruments. Chemical treatment: plastic spatula, handpiece | Autoclaving, microwaving or chemical treatment |
| **Blue or white translucent** | Plastic bag or puncture proof container | Burs, handpiece, LA cartridges, endodontic instruments, implant set, orthodontic rubber bands, gloves, plastic syringes | Autoclaving, microwaving or chemical treatment, **and destruction or shredding** |
| **Black** | Plastic bag | Rubber base impression materials, pumice, acrylic, discarded medicines, alginate, old models and casts, mercury, orthodontic brackets, bands and wires, matrix band, old acrylic dentures and teeth | **Disposal in secured landfill** |

### The Same Coding in Points to Remember *(TPD4 Reference, p768)*
* **Yellow:** infectious waste; must be incinerated and treated by alternative technology.
* **Red:** not to be incinerated; may be microwaved or autoclaved.
* **Black:** treated as household waste; can go with municipal solid waste.
* **Blue:** needles etc., to be broken and packed in a puncture proof bag; use a contractor to manage sharps.

[NOTE] For the black bag the table says secured landfill and Points to Remember says municipal solid waste. Both are given. This is the coding of the textbook edition; Indian rules have been revised since (extra, not in the source).

### Emerging Technologies for Treatment of Waste *(TPD4 Reference, p767)*
Molten salt; electric reactors; plasma system or plasma torch; molten glass; infrared system; detoxification (superheated steam sterilization); wet oxidation; thermal dry heat (synonym TAPS); electrokinetic (printed "electrikinetic") gasification."""
            },
            {
                "title": "3. Safe Handling of Sharps",
                "content": """*(TPD4 Reference, p767)*

1. Dispose of sharps **immediately** in a clearly labeled, puncture resistant container.
2. Do **not bend or manipulate** needles for disposal.
3. Fill the container only **three fourths** full; it needs a tightly fitting, sealing lid.
4. Used sharps are biomedical waste; follow municipal and provincial regulations.
5. **Never recap with both hands.** If recapping is necessary, use the **one hand scoop technique** or a mechanical device that holds the sheath."""
            },
            {
                "title": "4. Dental Unit Water Lines",
                "content": """### The Problem *(TPD4 Reference, p766)*
* The unit is a maze of waterlines, control blocks, valves, barbs and connectors of metal, plastic and rubber. Water from it is **not sterile**.
* Salts from hard water coat the lines, corrode metal and let microbes settle. Bacteria grow on the inner tubing as **biofilm**.
* Handpiece and syringe water may have **more than a million microbes per millimeter** (as printed; probably per milliliter).
* Most are **gram negative**; when they die they release **endotoxins**, which in large amounts can cause health problems.
* **Prophy angles** have a vent that lets contaminants in. Unless motors, nose cones and reusable angles are heat sterilized between uses, they carry infection between patients.

### Control *(TPD4 Reference, p766)*
| Measure | Detail |
| :--- | :--- |
| **Standard** | Less than **500 CFU/mL** (CDC, 2003) |
| **Flushing** | Several minutes before the first patient; **20 to 30 seconds** between patients |
| **Limit of flushing** | Lowers bacteria in the water; little or no effect on biofilm, because laminar flow barely sloughs it |
| **Chemical** | Household bleach at **1:10** is the most widely tested product and is effective |"""
            },
            {
                "title": "5. OSHA Regulations to Prevent Cross Infection",
                "content": """The CDC (Atlanta) guidelines for dentistry, issued in **1993** and updated in **2003**, are regarded as the **"Gold Standard"** *(TPD4 Reference, p767-768)*:

1. **Hepatitis B immunization** is a must for all.
2. **Universal precautions** against blood and other infectious material.
3. Safe handling of needles and other sharps.
4. **Engineering controls** to reduce contaminated spatter, mists and aerosols (misprinted "to reduce protection of" on p768).
5. **Work practice controls** to minimize splashing, spatter or contact of bare hands with contaminated surfaces.
6. Facility and instructions for washing hands after removing gloves, and skin as soon as possible after contact.
7. **Flush eyes or mucosa** after contact.
8. Dispose of needles, vials, carpules and sharps close to the place of use, in hard walled, leak proof containers.
9. Reusable sharps must not be stored so that employees have to reach into containers by hand.
10. **Protective equipment for employees at no cost.**
11. **Biohazard labeled or red bags**, leak proof and puncture resistant.
12. **No eating, drinking, handling contact lenses or applying cosmetics** in operatories and clean up areas.
13. Laundering of protective garments at no cost to employees.
14. A **schedule** for cleaning and decontaminating equipment, work surfaces and floors."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Rapid Review",
                "content": """* **500 CFU/mL** and **20 to 30 seconds** *(TPD4 p766)*.
* **Three fourths** full, one hand scoop *(TPD4 p767)*.
* **1993 and 2003:** CDC guidelines *(TPD4 p767)*.
* **Catch question:** extracted teeth go into which bag? Yellow *(TPD4 p767)*.
* **Catch question:** does flushing remove biofilm? Little or no effect *(TPD4 p766)*.
* **Catch question:** which bag must never be incinerated? Red *(TPD4 p768)*."""
            },
            {
                "title": "7. Must-Draw Diagram: Color Coded Waste Bags",
                "content": """Draw **four containers** in yellow, red, blue or white and black. Write two or three dental items in each and the final treatment under it. Add a **sharps box** with the three fourths fill line. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Regulated versus Nonregulated Dental Waste (TPD4 p767)",
                "headers": ["Feature", "Regulated", "Nonregulated"],
                "rows": [
                    ["Cotton rolls and gauze", "Soaked in blood or saliva", "Unsaturated"],
                    ["Sharps", "All disposable sharps", "None"],
                    ["Other", "Tissues, teeth, mercury, chemicals", "Paper towels, plastics, saliva ejector tips, barriers"]
                ]
            }
        ],
        "must_draw": "Four containers (yellow, red, blue or white, black) with dental items and the final treatment of each, and a sharps box with the three fourths fill line.",
        "viva_questions": [
            "Classify dental waste. (Answer: Regulated - biological, sharps, hazardous chemicals and metals; and nonregulated [TPD4 p767].)",
            "What goes into the yellow bag? (Answer: Biopsy samples, extracted teeth, suction fluid, blood soaked waste, compound, wax, gutta-percha, paper points [TPD4 p767].)",
            "Treatment of yellow bag waste? (Answer: Incineration and deep burial [TPD4 p767].)",
            "Which bag is not incinerated? (Answer: Red [TPD4 p768].)",
            "Where do LA cartridges and burs go? (Answer: Blue or white translucent puncture proof container [TPD4 p767].)",
            "Final disposal of the black bag? (Answer: Secured landfill [TPD4 p767]; municipal solid waste in Points to Remember [p768].)",
            "How full may a sharps container be? (Answer: Three fourths [TPD4 p767].)",
            "How is a needle recapped if necessary? (Answer: One hand scoop technique or a mechanical device [TPD4 p767].)",
            "Limit of bacteria in dental treatment water? (Answer: Less than 500 CFU/mL, CDC 2003 [TPD4 p766].)",
            "How long are water lines flushed between patients? (Answer: 20 to 30 seconds [TPD4 p766].)",
            "Why does flushing not remove biofilm? (Answer: Laminar flow barely causes sloughing [TPD4 p766].)",
            "Which bacteria predominate in water line biofilm? (Answer: Gram negative; they release endotoxins when they die [TPD4 p766].)",
            "Which guidelines are the Gold Standard? (Answer: CDC guidelines of 1993, updated in 2003 [TPD4 p767].)",
            "Which immunization is a must for dental staff? (Answer: Hepatitis B [TPD4 p767].)",
            "Name four acts prohibited in the operatory. (Answer: Eating, drinking, handling contact lenses, applying cosmetics [TPD4 p768].)"
        ]
    }
]
