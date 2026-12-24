# -*- coding: utf-8 -*-
"""
Pedodontics Pro - Section 6: Preventive Pedodontics
Chapter 26: Pit and Fissure Sealants
Sources: TPD4 Reference Ch 26 (PDF p311-325), read in full, merged with TOP Reference 6.4
(PDF p240-246) and the AAPD/ADA sealant guideline of 2016 (AAPD Guideline). The AAPD points on case
selection are only in the 3rd edition (TPD Reference, PDF p284).

Essay topics:
1. Pits and Fissures: Definitions, Morphology, Fissure Caries and History
2. Types and Properties of Sealants, with Current Products
3. Case Selection, Treatment Alternatives and the Sealant Cycle
4. Acid Etching and Clinical Technique
5. Retention, Usage, Cost, Safety and Evidence
"""

CHAPTERS = [
    # ------------------------------------------------------------------
    # TOPIC 1: DEFINITIONS, MORPHOLOGY, FISSURE CARIES, HISTORY
    # ------------------------------------------------------------------
    {
        "id": "prev_ch26_morphology_fissure_caries_history",
        "title": "Pits and Fissures: Definitions, Morphology, Fissure Caries and History of Sealants",
        "badge": "Long Essay Model",
        "category": "Preventive Dentistry",
        "reading_time": "12 min read",
        "key_points": [
            "Occlusal surfaces are about 10 percent of enamel at risk but carry almost 50 percent of caries (TOP Reference, p240).",
            "Pit: small pinpoint depression at the junction or terminals of developmental grooves (Ash, 1993) (TPD4 Reference p311; TOP p241).",
            "Fissure: deep clefts between adjoining cusps (Orbans) (TPD4 p311; TOP p241).",
            "Nagano 1961: V 34, IK 26, I 19, U 14, inverted Y 7 percent (TPD4 p312). TOP gives Nango 1960 with four types: V, U, I, K (TOP p241).",
            "V and U: self-cleansing, non-invasive technique. I and K: caries susceptible, invasive technique (TOP p241).",
            "Fissure caries starts as two bilateral lesions at the orifice, not at the base (TPD4 p313).",
            "Buonocore 1955 acid etching; Bowen 1965 BIS-GMA; Nuva-Seal 1971, first commercial sealant (TPD4 p312)."
        ],
        "clinical_pearl": "Seal early: a newly erupted tooth has porous enamel along the fissure, a honeycomb into which sealant can lock (TPD4 p312).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Define pits and fissures. Describe their morphology, the histopathology of fissure caries and the history of pit and fissure sealants.
* **Short Notes (5 Marks each):** (a) History of pit and fissure sealants (*TPD4 questionnaire, p324*); (b) Morphology of fissures (*TOP self-assessment, p246*); (c) Histopathology of fissure caries.
* **Brief Answers (2 Marks each):** (1) Define pit; (2) Define fissure; (3) Prophylactic odontotomy; (4) Fissure eradication; (5) Bikerman's equation; (6) Nuva-Seal."""
            },
            {
                "title": "2. Definitions",
                "content": """| Term | Definition (verbatim) | Source |
| :--- | :--- | :--- |
| **Pit** (Ash, 1993) | "It is defined as a small pinpoint depression located at the junction of developmental grooves or at terminals of those grooves." | TPD4 p311; TOP p241 |
| **Central pit** | "The central pit describes a landmark in the central fossae of the molars where developmental grooves join" | TOP p241 |
| **Fissure** (Orbans, 1954) | "Fissure is defined as deep clefts between adjoining cusps." | TPD4 p311 |
| **Fissure** (Orbans, 1990) | "It is defined as deep clefts between adjoining cusps. They provide areas for retention of caries producing agents. These defects occur on occlusal surfaces of the molars and premolars, with tortuous configurations that are difficult to assess from the surfaces. These areas are impossible to keep clean and highly susceptible to advancement of the carious lesion." | TOP p241 |
| **Pit and fissure sealant** (Simonsen RJ, 1978) | "This term is used to describe a material that is introduced into the occlusal pits and fissures of caries-susceptible teeth, thus forming a micromechanically bonded, protective layer cutting access of caries-producing bacteria from their source of nutrients." | TPD4 p311 (Simonsen is its reference 1; named in the text of TPD p280) |
| **Fissure sealant** (Welbury, Raadal, Lygidakis; EAPD, 2004, as cited in TPD4; the 3rd edition gives the EAPD Policy Document, 2003, TPD p280) | "It is a material that is placed in the pits and fissures of teeth in order to prevent or arrest the development of dental caries." | TPD4 p311 |
| **Fissure sealants** | "Fissure sealants are defined whereby pits and fissures that occur principally on the occlusal surfaces of the molar and premolar teeth are occluded by application of fluid materials, which are then polymerized." | TOP p241 |

**Fissure versus groove:** pits and fissures are **enamel faults**, narrow shafts or cracks whose blind ends point more or less towards the dentino-enamel junction. **Grooves** are shallow linear depressions formed by the perfect joining of the different lobes *(TOP p241)*."""
            },
            {
                "title": "3. The Problem: Why Fissures Decay",
                "content": """* Occlusal surfaces: about **10 percent** of the enamel surface at risk, almost **50 percent** of caries *(TOP Reference, p240)*.
* Caries has fallen over the past two decades through **water fluoridation, dentifrices, better oral hygiene, diet changes and awareness**, yet pits and fissures stay susceptible even in fluoridated communities *(TPD4 Reference, p311)*.
* In first and second molars caries starts **soon after eruption**, is rapid and can cost the tooth *(TOP p240)*.
* **Black (1897):** pits and fissures do not cause caries; they give **sanctuary** to the agents that do: a sheltered, warm, moist, richly provided incubator *(TOP p240)*.
* **Fissure contents:** an organic plug of **reduced enamel epithelium, plaque microorganisms and oral debris**; a protected niche for plaque (Rohr et al. 1991, Hicks 1986) *(TPD4 p312)*.
* Enamel at the bottom may be **very thin**, so early dentin involvement is frequent *(TOP p240)*.
* **Lesion shape:** caries follows the enamel rods, giving a **cone with its apex at the outer surface and base towards the DEJ**; cavitation is greater than in proximal smooth surface caries *(TOP p240)*."""
            },
            {
                "title": "4. Morphology of Pits and Fissures",
                "content": """### Types
| Type | TPD4 Reference: Nagano 1961, five types *(p312)* | TOP Reference: "Nango (1960)", four types *(p241)* | Technique *(TOP p241)* |
| :--- | :--- | :--- | :--- |
| **V** | **34 percent**; wide at top, gradually narrowing toward the bottom | Shallow, wide; self-cleansing, somewhat caries resistant | Non-invasive |
| **U** | **14 percent**; almost the same width from top to bottom | Shallow, wide; self-cleansing, somewhat caries resistant | Non-invasive |
| **I** | **19 percent**; extremely narrow slit | Deep, narrow, constricted; resembles a **bottleneck**, with a larger base towards the DEJ; may have branches; caries susceptible | Invasive |
| **IK (TPD4) / K (TOP)** | **26 percent**; extremely narrow slit with a larger space at the bottom | Also very susceptible to caries | Invasive |
| **Inverted Y** | **7 percent**; **most prone to caries** *(p324)* | Not listed | Not stated |

**Answer: Nagano, 1961: V, U, I, IK and others**; the bottleneck shape is the **I type**. The books: five types, 1961 (TPD4) against four types, 1960 (TOP). The bottleneck shape is given to IK by TPD4 and to I by TOP.

### Penetration of a Sealant: Bikerman's Equation *(TPD4 p312; read from page image)*
**1.50 z² = (S · γ · cos θ ÷ 6 η) × t**

| Symbol | Meaning | Effect on depth *(extra: read off the equation)* |
| :--- | :--- | :--- |
| **z** | Depth of the crevice | - |
| **S** | Width of the crevice | Wider: deeper penetration |
| **γ** | Surface tension of the liquid | Higher: deeper |
| **θ** | Advancing contact angle | Smaller: deeper |
| **η** | Viscosity | Lower: deeper |
| **t** | Time | Longer: deeper |

**Clinical meaning:** newly erupted teeth have a porous enamel lining, a three-dimensional **honeycomb** into which sealant can lock, so treat **as early as possible after eruption** *(TPD4 p312)*."""
            },
            {
                "title": "5. Histopathology of Fissure Caries",
                "content": """*(TPD4 Reference, p313; flowchart read from page image)*
1. First evidence is at the **orifice** of the fissure: **two bilateral lesions** in enamel on opposing cuspal inclines.
2. The lesion progresses and the **depth of the fissure wall** becomes involved.
3. The two lesions **coalesce into one at the base** of the fissure.
4. Enamel at the base is affected; the lesion spreads **laterally** along the enamel next to the depth of the fissure towards the **DEJ**.
5. **Cavitation** follows loss of mineral and structural support from affected enamel and dentin: a clinically detectable lesion."""
            },
            {
                "title": "6. History of Sealants",
                "content": """| Year | Person | Contribution | Source |
| :--- | :--- | :--- | :--- |
| **1867** | Arthur | Decay was inevitable; obliterating fissures could prevent it | TPD4 p311 |
| **1897** | Black | Fissures are a sanctuary, not a cause | TOP p240 |
| **1905** | Miller | **Silver nitrate** for fissures | TPD4 p311 |
| **1922** (TPD4) / **1923** (TOP) | Hyatt | **Prophylactic odontotomy** (TPD4 prints "Odontomy"): fill fissures with silver or copper oxyphosphate cement as soon as teeth erupt; when fully erupted, cut a small occlusal cavity and fill with amalgam | TPD4 p311; TOP p240 |
| **1929** | Bodecker | **Fissure eradication:** mechanical conversion of deep, retentive fissures into cleansable areas | TOP p240 |
| **1939** | Gore | Polymers as sealants: **cellulose nitrate** in organic solvents to fill enamel made porous by salivary acids | TPD4 p311 |
| **1955** | Buonocore | Concentrated phosphoric acid greatly increased attachment of acrylic resin; **85 percent for 30 seconds** (TOP) | TPD4 p312; TOP p240 |
| **1965** | Gwinnett and Buonocore | About **50 percent** phosphoric acid gave porosity penetrated by cyanoacrylate: strong bond | TPD4 p312 |
| **1965** | Bowen | **BIS-GMA** at the National Bureau of Standards from bisphenol A and glycidyl methacrylate | TPD4 p312; TOP p241 |
| **Mid 1960s** | - | Cyanoacrylate sealants, experimental, **never marketed** | TOP p241 |
| **1966** | Cueto and Buonocore | Methyl cyanoacrylate with silicate filler: caries reduction **86.3 percent at 1 year, 85.6 percent at 2 years** in permanent molars and premolars | TPD4 p312 |
| **1968** | Rodyhouse | BIS-GMA diluted with methyl methacrylate, peroxide amine system: **30 percent** reduction in 130 children over 3 years; **no acid etching** | TPD4 p312 |
| **1970** | Buonocore | BIS-GMA with ultraviolet-sensitive initiator, **benzoin methyl ether** | TPD4 p312 |
| **1971** | LD Caulk Company | **Nuva-Seal**, first commercial pit and fissure sealant | TPD4 p312 |"""
            },
            {
                "title": "7. High-Yield Viva Pearls & Rapid Review",
                "content": """* **10 percent of surface, 50 percent of caries** *(TOP p240)*.
* Frequency order: **V 34, IK 26, I 19, U 14, inverted Y 7** *(TPD4 p312)*.
* **Catch question:** commonest fissure type and most caries-prone type? V is commonest; inverted Y is most prone *(TPD4 p312, p324)*.
* **Catch question:** does fissure caries begin at the base? No, on both walls at the orifice *(TPD4 p313)*.
* **Catch question:** first person to etch enamel, first to make BIS-GMA? Buonocore 1955; Bowen 1965 *(TPD4 p312)*."""
            },
            {
                "title": "8. Must-Draw Diagram: Five Fissure Types",
                "content": """Draw the **five fissure outlines** (V, U, I, IK, inverted Y) between two cusps with the percentage of each, and below them a **three-stage fissure caries** strip: two wall lesions, union at the base, spread along the DEJ. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Pit and Fissure Caries versus Smooth Surface Caries",
                "headers": ["Feature", "Pit and fissure", "Smooth surface"],
                "rows": [
                    ["Lesion in enamel (TOP p240)", "Cone, apex outside, base to DEJ", "Different form (details not given in this chapter)"],
                    ["Cavitation (TOP p240)", "Greater", "Less, in proximal lesions"],
                    ["Start (TPD4 p313)", "Two lesions on opposing walls", "Not described in this chapter"],
                    ["Effect of preventive programmes (AAPD Guideline p2)", "Decrease has not kept pace", "Greater decrease"]
                ]
            },
            {
                "title": "Self-Cleansing versus Retentive Fissures",
                "headers": ["Feature", "V and U type", "I and K type"],
                "rows": [
                    ["Shape", "Shallow, wide", "Deep, narrow, constricted"],
                    ["Caries", "Somewhat resistant", "Very susceptible"],
                    ["Technique", "Non-invasive", "Invasive"]
                ]
            }
        ],
        "must_draw": "Five fissure types after Nagano with percentages, and a three-stage strip of fissure caries from the orifice to the dentino-enamel junction.",
        "viva_questions": [
            "Define a pit. (Answer: A small pinpoint depression located at the junction of developmental grooves or at terminals of those grooves; Ash, 1993 [TPD4 p311].)",
            "Define a fissure. (Answer: Deep clefts between adjoining cusps; Orbans [TPD4 p311; TOP p241].)",
            "Who defined pit and fissure sealant in 1978? (Answer: Simonsen RJ [TPD4 p311].)",
            "How does a groove differ from a fissure? (Answer: A groove is a shallow linear depression from perfect joining of lobes; a fissure is an enamel fault [TOP p241].)",
            "What share of caries is on occlusal surfaces? (Answer: Almost 50 percent, from about 10 percent of the enamel surface [TOP p240].)",
            "Name Nagano's five types with percentages. (Answer: V 34, U 14, I 19, IK 26, inverted Y 7 [TPD4 p312].)",
            "Which type is most prone to caries? (Answer: Inverted Y [TPD4 p324].)",
            "Which types need an invasive technique? (Answer: I and K [TOP p241].)",
            "What fills a fissure? (Answer: An organic plug of reduced enamel epithelium, plaque microorganisms and debris [TPD4 p312].)",
            "Where does fissure caries begin? (Answer: At the orifice, as two bilateral lesions on opposing cuspal inclines [TPD4 p313].)",
            "What does Bikerman's equation describe? (Answer: Penetration of a liquid into cracks and crevices [TPD4 p312].)",
            "What is prophylactic odontotomy? (Answer: Hyatt's cement filling of fissures at eruption followed by a small amalgam [TPD4 p311; TOP p240].)",
            "What is fissure eradication? (Answer: Bodecker's mechanical conversion of deep fissures into cleansable areas, 1929 [TOP p240].)",
            "Who introduced acid etching and when? (Answer: Buonocore, 1955 [TPD4 p312].)",
            "Acid strength used by Buonocore? (Answer: 85 percent for 30 seconds [TOP p240]; TPD4 p317 says 80 percent.)",
            "Who developed BIS-GMA? (Answer: Bowen, 1965 [TPD4 p312].)",
            "First commercial sealant? (Answer: Nuva-Seal, LD Caulk Company, 1971 [TPD4 p312].)",
            "What did Miller use in fissures? (Answer: Silver nitrate, 1905 [TPD4 p311].)"
        ]
    },
    # ------------------------------------------------------------------
    # TOPIC 2: TYPES AND PROPERTIES
    # ------------------------------------------------------------------
    {
        "id": "prev_ch26_types_properties_products",
        "title": "Types and Properties of Pit and Fissure Sealants, with Current Products",
        "badge": "Long Essay Model",
        "category": "Preventive Dentistry",
        "reading_time": "11 min read",
        "key_points": [
            "Five bases of classification: monomer, generation, filler, color, curing (TPD4 Reference, p313-314).",
            "Generations: UV light; self cure; visible light; fluoride releasing (TPD4 p313-314; TOP Reference p242).",
            "TOP follows Mitchell and Gordon 1990: polymerization, resin system, filled or unfilled, clear or tinted (TOP p241-242).",
            "Unfilled flows better but abrades; filled resists wear but may need occlusal adjustment (TPD4 p314).",
            "Requisites of an efficient sealant: Brauer, 1978 (TPD4 p314; TOP p242).",
            "Ideal property ratings: self cured 53, light cured unfilled 62, light cured filled 75 percent (TPD4 p315).",
            "Embrace WetBond bonds in moisture; Aegis contains ACP and acts when pH drops to 5.9 (TPD4 p322)."
        ],
        "clinical_pearl": "If a tooth cannot be kept perfectly dry, choose a hydrophilic material: a moist-bonding sealant (TPD4 p322) or glass ionomer (AAPD Guideline p7).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Explain the classification, indications and ideal properties of sealants. (*TPD4 questionnaire, p324*)
* **Short Notes (5 Marks each):** (a) New developments in the field of sealants (*TPD4 p324*); (b) Generations of sealants; (c) Requisites of an efficient sealant; (d) Fluoride releasing sealants.
* **Brief Answers (2 Marks each):** (1) BIS-GMA; (2) Filled versus unfilled sealant; (3) ACP sealant; (4) Moist bonding sealant; (5) Resin tags."""
            },
            {
                "title": "2. Classification",
                "content": """### TPD4 Reference *(p313-314)*
| Basis | Types |
| :--- | :--- |
| **1. Monomer** | Methyl methacrylate (MMA); triethylene glycol dimethacrylate (TEGDM); bis phenol dimethacrylate (BPD); **Bis-GMA** (reaction product of bis phenol A and glycidyl methacrylate with a methyl methacrylate monomer); ESPE monomer; propyl methacrylate urethane (PMU) |
| **2. Generation** | First to fourth; see next table |
| **3. Filler** | **Unfilled:** better flow, more retention, but abrades rapidly. **Filled:** resists wear, may need occlusal adjustment |
| **4. Color** | **Clear:** esthetic, hard to detect at recall (Helioseal, changes from green to white). **Tinted/opaque:** can be identified (Delton). **Colored:** color change technology, easy to see at placement and recall (Clinpro, pink on setting) |
| **5. Curing** | Autopolymerizing; light cure |

### Generations
| Generation | Curing | Notes | Example *(TPD4 p313-314)* |
| :--- | :--- | :--- | :--- |
| **First** | Ultraviolet light | 356 µm as printed (**probable misprint for nm**); excessive absorption, incomplete polymerization at depth | Nuva-lite (Caulk/Dentsply) |
| **Second** | Self or chemical cure | Accelerator catalyst system | Concise White (3M) |
| **Third** | Visible blue light | 430-490 µm as printed (**probable misprint for nm**) | Helioseal |
| **Fourth** | Fluoride releasing | - | Seal right (Pulpdent) |

### TOP Reference: Mitchell and Gordon (1990) *(p241-242; read from page image)*
1. **Polymerization methods:** (a) self activation, mixing two components; (b) light activation. The four generations are listed under (b): ultraviolet light, self cure, visible light, fluoride releasing.
2. **Resin systems:** BIS-GMA; urethane acrylate.
3. **Filled and unfilled.**
4. **Clear or tinted.** Clear sealants flow better than tinted or opaque; retention is similar; colored ones are easier for the patient to appreciate and the dentist to monitor.

BIS-GMA is the base resin of most commercial sealants; urethane dimethacrylate and other dimethacrylates are also used *(TOP p241)*.

### AAPD Guideline: Materials (Anusavice and colleagues) *(p2)*
| Material | Definition |
| :--- | :--- |
| **Resin-based** | UDMA or bis-GMA monomers polymerized by chemical activator and initiator or by light; unfilled (colorless or tinted transparent) or filled (opaque, tooth-colored or white) |
| **Glass ionomer (GI)** | Used for fluoride release; acid-base reaction of fluoroaluminosilicate glass powder with aqueous polyacrylic acid |
| **Polyacid-modified resin (compomer)** | Resin-based material with the fluoride-releasing and adhesive properties of GI |
| **Resin-modified GI** | GI with resin components: similar fluoride release, longer working time, less water sensitivity |"""
            },
            {
                "title": "3. Requisites and Ideal Properties",
                "content": """### Requisites of an Efficient Sealant (Brauer, 1978) *(TPD4 Reference p314; TOP Reference p242)*
1. Viscosity allowing penetration into deep and narrow fissures, even in maxillary teeth.
2. Adequate working time.
3. Rapid cure.
4. Good and prolonged adhesion to enamel.
5. **Low sorption and solubility** *(listed in TOP only)*.
6. Resistance to wear.
7. Minimum irritation to tissues.
8. Cariostatic action.

### Table 26.1: Properties of an Ideal Sealant *(TPD4 p315; read from page image)*
| Property | Ideal | Self cured | Light cured, unfilled | Light cured, filled |
| :--- | :--- | :--- | :--- | :--- |
| Penetration | High | Medium | Low-high | Low-medium |
| Working time | Medium | Short-medium | Medium-long | Medium-long |
| Setting time | Short | Medium | On demand | On demand |
| Water sorption | Low | High | High | Medium |
| Thermal expansion | Low | High | High | Medium |
| Wear resistance | High | Low | Low | Medium |
| **Rating** | **100%** | **53%** | **62%** | **75%** |

### How a Sealant Holds
Viscous liquid enters micropores enlarged by acid conditioning, then hardens. The extensions of hardened resin that fill the pores are called **tags** *(TOP p242)*. Effectiveness depends on retention, which depends on **technique, type of material and morphology of the tooth surface** *(TOP p241)*."""
            },
            {
                "title": "4. Current Status: Newer Sealants",
                "content": """| Type *(TPD4 Reference, p321-322)* | Features | Example |
| :--- | :--- | :--- |
| **Fluoride releasing** | Greatest release by **24 hours** after mixing, then a sharp decline (Garcia Godoy, 1997). Modified urethane Bis-GMA: **60 percent** reduction in secondary caries, more caries resistance (Cooley et al. 1990, Hicks et al. 1992) | Seal-Rite (Pulpdent), FluoroShield (Dentsply), Conceal F (SDI) |
| **Clear** | Esthetic; difficult to detect at recall | Helioseal, green to white |
| **Colored** | Clear at first; color change on polymerization also indicates **setting**; easy to see | Clinpro, pink on setting |
| **Fluorescing** | **UV pen light** gives a blue/white glow; verifies margins at placement, retention and margins at recall | Delton Seal-N-Glo (Dentsply) |
| **Moist bonding** | First resin sealant for a **moist field**. Di-, tri- and multifunctional acrylate monomers in an acid-integrating chemistry activated by moisture; miscible with water; forms a **resin acid-integrating network (RAIN)**. Compressive strength **3800 psi**, film thickness **12 microns**. No bonding agent, no marginal chipping, no Bisphenol A, Bis-GMA or Bis-DMA | Embrace WetBond (Pulpdent) |
| **With ACP** | Light-cured; amorphous calcium phosphate is a **smart material**: releases calcium and phosphate only when pH drops to **5.9**, neutralizing acid and buffering pH; resilient, flexible, controlled flow; chemical and thermal barrier | Aegis |
| **Hydrophilic, fluorescent, BPA-free** | Hydrophilic chemistry, advanced adhesive technology, fluorescence, **thixotropic** viscosity, no BPA | UltraSeal XT hydro |

A traditional sealant does not spread on a moist tooth because it is **hydrophobic** *(TPD4 p322)*."""
            },
            {
                "title": "5. High-Yield Viva Pearls & Rapid Review",
                "content": """* Generations: **UV, self, visible, fluoride** *(TPD4 p313-314)*.
* Ratings: **53, 62, 75 percent**; the filled light-cured sealant is nearest the ideal *(TPD4 p315)*.
* Names: Helioseal clear, Delton opaque, Clinpro colored, Seal-N-Glo fluorescing, WetBond moist, Aegis ACP, XT hydro BPA-free *(TPD4 p324)*.
* **Catch question:** which requisite is missing from the TPD4 list? Low sorption and solubility *(TOP p242)*.
* **Catch question:** which sealant needs no bonding agent? Embrace WetBond *(TPD4 p322)*."""
            },
            {
                "title": "6. Must-Draw Diagram: Classification Chart",
                "content": """Draw a **tree** with five branches (monomer, generation, filler, color, curing), then a bar for the ratings 53, 62, 75 and 100 percent. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Filled versus Unfilled Sealant",
                "headers": ["Feature", "Unfilled", "Filled"],
                "rows": [
                    ["Flow and retention", "Better", "Less flow"],
                    ["Wear", "Abrades rapidly", "Resistant"],
                    ["Occlusal adjustment (TPD4 p319)", "Small discrepancy tolerated", "A must"],
                    ["Rating, light cured", "62%", "75%"]
                ]
            },
            {
                "title": "Resin versus Glass Ionomer Sealant (AAPD Guideline p2, p6-7)",
                "headers": ["Feature", "Resin-based", "Glass ionomer"],
                "rows": [
                    ["Setting", "Polymerization, chemical or light", "Acid-base reaction"],
                    ["Moisture", "Hydrophobic; needs a dry site", "More hydrophilic"],
                    ["Retention at 2-3 years", "Better", "About 5 times greater risk of loss"],
                    ["Choose when", "Dry site, long-term retention wanted", "Partly erupted tooth, difficult isolation"]
                ]
            }
        ],
        "must_draw": "Classification tree of sealants on five bases with one example each, and a rating bar for self cured, unfilled and filled light cured sealants.",
        "viva_questions": [
            "Give the generations of sealants. (Answer: UV light, self cure, visible light, fluoride releasing [TPD4 p313-314; TOP p242].)",
            "Drawback of first generation sealants? (Answer: Excessive absorption and incomplete polymerization at depth [TPD4 p313].)",
            "What is Bis-GMA? (Answer: Reaction product of bisphenol A and glycidyl methacrylate [TPD4 p313; TOP p241].)",
            "Advantage of an unfilled sealant? (Answer: Better flow and more retention [TPD4 p314].)",
            "Advantage of a filled sealant? (Answer: Resistance to wear [TPD4 p314].)",
            "Who gave the requisites of a sealant? (Answer: Brauer, 1978 [TPD4 p314; TOP p242].)",
            "Which sealant type has the highest rating? (Answer: Light cured filled, 75 percent [TPD4 p315].)",
            "What are resin tags? (Answer: Extensions of hardened resin that have penetrated and filled the etched pores [TOP p242].)",
            "When is fluoride release greatest? (Answer: By 24 hours after mixing; it then declines sharply [TPD4 p321].)",
            "Name a sealant that changes color on setting. (Answer: Clinpro, to pink [TPD4 p321].)",
            "How is a fluorescing sealant checked? (Answer: UV pen light, blue/white glow [TPD4 p321].)",
            "What is RAIN? (Answer: Resin acid-integrating network of Embrace WetBond [TPD4 p322].)",
            "At what pH does ACP act? (Answer: 5.9 [TPD4 p322].)",
            "Which sealant contains ACP? (Answer: Aegis [TPD4 p322].)",
            "Film thickness of Embrace WetBond? (Answer: 12 microns [TPD4 p322].)",
            "What is a compomer sealant? (Answer: Polyacid-modified resin with fluoride release and adhesion of glass ionomer [AAPD Guideline p2].)"
        ]
    },
    # ------------------------------------------------------------------
    # TOPIC 3: CASE SELECTION
    # ------------------------------------------------------------------
    {
        "id": "prev_ch26_case_selection_sealant_cycle",
        "title": "Sealant Case Selection: Indications, Treatment Alternatives and the Sealant Cycle",
        "badge": "Long Essay Model",
        "category": "Preventive Dentistry",
        "reading_time": "11 min read",
        "key_points": [
            "Ages: primary molars 3-4 years, first permanent molar 6-7, second permanent molar and premolars 11-13 (TOP Reference, p242).",
            "Simonsen 1983: seal moderate-risk Group 2; not Groups 1 and 3 (TOP p242).",
            "Contraindicated with proximal caries, poor isolation, partial eruption, dentinal caries (TPD4 Reference p315; TOP p245).",
            "TOP: tooth erupted less than 4 years ago; seal within 2 years of eruption (TOP p242-243).",
            "TPD, citing AAPD: base the decision on caries risk, not age or time since eruption (TPD p284).",
            "Recall of high-risk children not beyond 12 months (TPD4 p316).",
            "2016 guideline: seal sound and noncavitated molars; strong recommendation (AAPD Guideline p5)."
        ],
        "clinical_pearl": "If isolation is not possible, do not seal in saliva: allow further eruption and seal within 1 to 3 months (TPD4 p315).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** What considerations govern the application of sealants? Give indications, contraindications and treatment alternatives. (*TOP self-assessment, p246*)
* **Short Notes (5 Marks each):** (a) Indications and contraindications of sealants; (b) Fissure sealant cycle; (c) Pit and fissure treatment alternatives; (d) Patient and tooth selection.
* **Brief Answers (2 Marks each):** (1) Age ranges for sealing; (2) Simonsen's three groups; (3) Recall interval; (4) Transitional sealant."""
            },
            {
                "title": "2. Indications",
                "content": """### TPD4 Reference *(p314-315)*
1. Deep, retentive pits and fissures, which may cause **wedging of an explorer**.
2. **Stained** pits and fissures with minimum appearance of decalcification.
3. No radiographic or clinical evidence of proximal caries.
4. Possibility of **adequate isolation**.
5. Questionable enamel caries in pit and fissure.
6. Caries-free pits and fissures.
7. If the patient desires.
8. Caries pattern indicative of **more than one lesion per year**.
9. Morphology of pit at risk of caries.
10. Factors associated with increased caries incidence.
11. Routine dental care with an active preventive dentistry program.
12. Community-based sealant program.

### TOP Reference *(p242)*: "Clinical judgement is the deciding factor in the placement of sealants."
1. Newly erupted primary molars, permanent bicuspids and molars with **complete recession of the pericoronal operculum** and open and/or sticky grooves and fissures.
2. Stained fissures with minimum decalcification or opacification and **no softness at the base**.
3. Tooth erupted **less than 4 years** ago.

### Age Ranges *(TOP p242)*
| Teeth | Age |
| :--- | :--- |
| Primary molars | **3-4 years** |
| First permanent molar | **6-7 years** |
| Second permanent molars and premolars | **11-13 years** |"""
            },
            {
                "title": "3. Contraindications",
                "content": """| TPD4 Reference *(p315)* | TOP Reference *(p245)* |
| :--- | :--- |
| Well-coalesced, self-cleansing pits and fissures | No previous caries experience and well coalesced fissures; wide, self-cleansable fissures. Monitor if not at risk |
| Radiographic or clinical evidence of interproximal caries | Caries on the proximal surface |
| Tooth not fully erupted; isolation not possible | Tooth cannot be isolated or is partially erupted |
| Life expectancy of tooth is limited | Not listed |
| Dentinal caries | Not listed |
| Lack of preventive practices | Not listed |
| Not listed | Fissures **caries free for 4 years or longer** |"""
            },
            {
                "title": "4. Patient and Tooth Selection",
                "content": """### Simonsen's Triage (1983) *(TOP Reference, p242)*
| Group | Patient | Seal? |
| :--- | :--- | :--- |
| **1** | Caries-free, no risk | No |
| **2** | Moderate risk | **Yes** |
| **3** | Rampant caries, high risk | No |

**Clinical judgement is based on:** age; oral hygiene; familial and individual caries history; fluoride environment and history; dietary habits; tooth type and morphology *(TOP p242)*.

### Clinical Guidelines, Fig. 6.5 *(TOP p243; read from page image)*
1. **Patient:** extensive caries in primary teeth: seal **all first permanent molars**. Special needs: medically compromised, mentally or physically handicapped, disadvantaged social background.
2. **Tooth:** occlusal caries on one first permanent molar: seal the remaining sound ones. One or more first molars affected: seal **second permanent molars** as soon as sufficiently erupted. Seal **within 2 years of eruption**.
3. **Do not seal if:** fissure caries-free for 4 years or longer; tooth cannot be isolated; proximal caries.
4. **Doubt about the surface:** take a **bite wing radiograph**, then:

| Finding | Action |
| :--- | :--- |
| No sign of dentin involvement | **Seal**; recall for integrity, retention and caries progression |
| Early dentin involvement suspected | Investigate fissures with **small burs**; minimal composite restoration incorporating a fissure sealant |
| Extensive caries | Standard dental restoration |

### AAPD Points Quoted in the 3rd Edition *(TPD Reference, p284; left out of the 4th)*
* Place by **caries risk**, not age or time since eruption.
* Seal surfaces at high risk or with **incipient** lesions, to inhibit progression.
* Clean carefully without removing appreciable enamel.
* A **low-viscosity hydrophilic bonding layer**, as part of or under the sealant, is recommended for long-term retention.
* Glass ionomer can be a **transitional sealant**.

**Answer: choose by caries risk**, not by years since eruption. The books: TOP limits sealing by time since eruption (2 and 4 years) and leaves out high-risk Group 3; the AAPD points select by risk and include high-risk surfaces."""
            },
            {
                "title": "5. Pit and Fissure Treatment Alternatives",
                "content": """*(TPD4 Reference, p315; read from page image)*

| Diagnosis | Findings | Treatment |
| :--- | :--- | :--- |
| **Caries-free, no explorer wedging** | Well coalesced, self-cleansing shallow fissures; stained | Observation only; re-evaluate at **6-month** recall |
| **Caries-free, no explorer wedging** | Stained, minimally decalcified or opacified; no interproximal caries | **Sealant.** If isolation is not possible, allow eruption and seal within **1 to 3 months** |
| **Caries-free, explorer wedging** | Wedging from anatomy; stained or decalcified; no interproximal caries | **Sealant.** No isolation: seal within 1 to 3 months, or remove overlying tissue and seal |
| **Incipient caries, minimal involvement** | Explorer catch in limited areas; decalcified enamel; no interproximal caries; possible radiographic occlusal caries | **Preventive restoration:** isolated pits and fissures restored; preventive resin restoration; glass ionomer; sealant-amalgam (amalgam in isolated pits without extension for prevention, plus sealant); glass ionomer resin |
| **Obvious clinical caries** | Explorer catch; loss of enamel lining; generalized involvement with undermined enamel; probable radiographic occlusal caries | **Restoration:** posterior composite; amalgam; glass ionomer; glass ionomer resin; glass ionomer/posterior composite |"""
            },
            {
                "title": "6. Fissure Sealant Cycle",
                "content": """### Principle *(TPD4 Reference, p316)*
Sealants for high-risk individuals or groups are part of an overall program: **twice-daily brushing** with toothpaste of at least **1,000 ppm fluoride**, and dietary advice. Maintenance matters; recall for high-risk children should **not exceed 12 months**.

### The Cycle *(TPD4 p323; flowchart read from page image)*
1. **Caries risk assessment.** Not high risk: recall at an interval based on risk.
2. **High risk:** assess the tooth.

| Tooth is | Next step |
| :--- | :--- |
| **Sealed** | Sealant intact: recall by risk. Not intact: check moisture control and reseal |
| **Sound, or demineralization confined to enamel** | Check moisture control. **Adequate:** resin-based sealant, check retention, recall within **12 months**. **Not adequate:** fluoride varnish, resin-based sealant or GIC; check retention of sealants; review within **6 months** |
| **Suspicious** | Consider an additional test (radiograph; printed 'Radiographer'). **Caries into dentin:** restore. **No caries:** go to moisture control. **Not sure:** fluoride varnish, resin-based sealant (check retention) or open the suspicious fissure; review within **6 months**, then reassess |

**Box note** *(TPD p293; the 4th edition prints only the flowchart, titled "A nonoperative approach to the management of suspicions lesions")*: a nonoperative approach to suspicious lesions is advocated. Intact sealants can slow or arrest them. Varnish can prevent caries, but specific evidence for suspicious lesions is lacking. Follow-up is essential for both."""
            },
            {
                "title": "7. High-Yield Viva Pearls & Rapid Review",
                "content": """* Ages **3-4, 6-7, 11-13** *(TOP p242)*.
* Isolation fails: wait **1 to 3 months** *(TPD4 p315)*.
* Recall: **6 months** for observation or doubtful lesions, **12 months** at most after a sound seal *(TPD4 p315-316, p323)*.
* **Catch question:** can you seal over incipient caries? Yes, enamel lesions, to stop progression *(TPD4 p314; AAPD Guideline p5)*. Not dentinal caries *(TPD4 p315)*.
* **Catch question:** should rampant caries patients be sealed? Simonsen 1983 says no *(TOP p242)*; TPD's AAPD points choose surfaces at high risk *(TPD p284)*. **Answer:** seal sound and early lesions in high-risk children once active cavities are treated."""
            },
            {
                "title": "8. Must-Draw Diagram: Selection Flowchart",
                "content": """Draw the **doubtful fissure flowchart**: bite wing radiograph, then no dentin involvement (seal), early dentin (investigate and minimal composite with sealant), extensive caries (restore). View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Sealant versus Preventive Restoration versus Restoration",
                "headers": ["Feature", "Sealant", "Preventive restoration", "Restoration"],
                "rows": [
                    ["Lesion", "None or stained, decalcified enamel", "Incipient, limited areas", "Obvious clinical caries"],
                    ["Explorer", "Wedging from anatomy at most", "Catch from incipient caries", "Catch with obvious caries"],
                    ["Radiograph", "No interproximal caries", "Possible occlusal caries", "Probable occlusal caries"],
                    ["Material", "Resin or glass ionomer sealant", "Resin, glass ionomer or amalgam plus sealant", "Composite, amalgam, glass ionomer"]
                ]
            },
            {
                "title": "Time-Based versus Risk-Based Selection",
                "headers": ["Feature", "TOP Reference (p242-245)", "AAPD points in TPD Reference (p284)"],
                "rows": [
                    ["Basis", "Clinical judgement, time since eruption", "Caries risk"],
                    ["Time limit", "Within 2 years; erupted less than 4 years", "None"],
                    ["High-risk child", "Simonsen Group 3 not sealed", "High-risk surfaces sealed"]
                ]
            }
        ],
        "must_draw": "Flowchart for a doubtful occlusal surface after a bite wing radiograph: seal, minimal composite with sealant, or standard restoration.",
        "viva_questions": [
            "At what age are first permanent molars sealed? (Answer: 6-7 years [TOP p242].)",
            "At what age are primary molars sealed? (Answer: 3-4 years [TOP p242].)",
            "At what age are second molars and premolars sealed? (Answer: 11-13 years [TOP p242].)",
            "State Simonsen's three groups. (Answer: No risk, moderate risk, rampant caries at high risk; only group 2 is sealed [TOP p242].)",
            "Give four indications for sealants. (Answer: Deep retentive fissures, stained fissures, no proximal caries, adequate isolation [TPD4 p314].)",
            "Give four contraindications. (Answer: Self-cleansing fissures, interproximal caries, partial eruption, dentinal caries [TPD4 p315].)",
            "Why not seal a tooth with proximal caries? (Answer: Both books list it as a contraindication; the tooth needs restoration [TPD4 p315; TOP p245].)",
            "What if isolation is not possible? (Answer: Allow further eruption and seal within 1 to 3 months [TPD4 p315].)",
            "Which radiograph helps in a doubtful fissure? (Answer: Bite wing [TOP p243].)",
            "What is done if early dentin caries is suspected? (Answer: Investigate with small burs and place minimal composite with a sealant [TOP p243].)",
            "How long after eruption should a tooth be sealed? (Answer: Within 2 years [TOP p243].)",
            "Which teeth are sealed if primary teeth have extensive caries? (Answer: All first permanent molars [TOP p243].)",
            "Maximum recall interval for a high-risk child? (Answer: 12 months [TPD4 p316].)",
            "What is a transitional sealant? (Answer: Glass ionomer placed until a definitive sealant is possible [TPD p284; explanation is extra].)",
            "What is a sealant-amalgam preventive restoration? (Answer: Amalgam in isolated pits without extension for prevention, plus sealant [TPD4 p315].)",
            "Basis for sealing according to AAPD? (Answer: Caries risk, not age or time since eruption [TPD p284].)"
        ]
    },
    # ------------------------------------------------------------------
    # TOPIC 4: ACID ETCHING AND TECHNIQUE
    # ------------------------------------------------------------------
    {
        "id": "prev_ch26_acid_etching_technique",
        "title": "Acid Etching and Clinical Technique of Sealant Placement",
        "badge": "Long Essay Model",
        "category": "Preventive Dentistry",
        "reading_time": "13 min read",
        "key_points": [
            "Steps: tray, isolate, prepare, etch, rinse and dry, bond, seal, cure, check occlusion, recall (TPD4 Reference, p316-319).",
            "37 percent phosphoric acid (TPD4 p317); TOP gives 30-50 percent for 60 seconds (TOP Reference, p245).",
            "IADR 1991: primary 30 s, permanent 20 s; wash 30 s; dry 15 s (TPD4 p318).",
            "Silverstone's zones: etched 10, qualitative porous 20, quantitative porous 20 µm (TPD4 p318).",
            "Patterns: type 1 hollow prism centers, type 2 damaged peripheries, type 3 general roughening (TPD4 p318).",
            "1 second of saliva forms a layer that resists 30 seconds of irrigation (TPD4 p317).",
            "Contaminated: re-etch 10 seconds (TPD4 p318; TOP p245)."
        ],
        "clinical_pearl": "Frosted white enamel is the go signal. If saliva touches it, re-etch for 10 seconds; rinsing alone will not do (TPD4 p317, p318).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Define pit and fissure sealant and discuss the method of its placement. (*TPD4 questionnaire, p324*)
* **Short Notes (5 Marks each):** (a) Acid etching (*TPD4 p324*); (b) Patterns of etching; (c) Isolation for sealants; (d) Fissurotomy burs.
* **Brief Answers (2 Marks each):** (1) Etching time for primary and permanent teeth; (2) Functions of resin tags; (3) Zones of etched enamel; (4) Frosted appearance; (5) Role of bonding agent."""
            },
            {
                "title": "2. Armamentarium and Isolation",
                "content": """### Step 1: Tray Set-up *(TPD4 Reference, p316-317)*
Mouth mirror, slow speed handpiece, **explorer No. 5**, toothbrush, cotton pliers, material, isolation device, saliva ejector, curing light, syringe tip, articulating tape. Each operator adapts the tray to preference and material.

### Step 2: Isolation *(p317)*
* **Rubber dam** in fully erupted teeth; **cotton rolls and suction** where that is not possible.
* Very technique sensitive: moisture control is essential for bond strength.
* **Silverstone, 1984:** saliva rapidly precipitates **glycoproteins** on the etched surface. Even **1 second** of exposure can form a protein layer resistant to **30 seconds** of vigorous irrigation.
* **Hitt, 1992 and Feigal, 2002:** a halogenated bonding agent after etching raises bond strength in saliva contaminated enamel (**0.0005 to 17.8 MPa**) and uncontaminated enamel (**16.7 to 20.5 MPa**), as it displaces saliva and improves wetting.
* TOP Reference: usually cotton rolls and suction; if these fail a rubber dam **must** be used *(p245)*."""
            },
            {
                "title": "3. Tooth Preparation",
                "content": """### Step 3: Methods *(TPD4 Reference, p317)*
| Method | Finding |
| :--- | :--- |
| **Slurry of pumice and water** | Early concept |
| **Air abrasion, aluminum oxide** (Brockleherst, 1992) | Called the best cleaning method: better wetting, more tags, deeper penetration |
| **Sodium bicarbonate air polishing** (Sol et al. 2000) | Higher retention |
| **Enameloplasty** (Garcia Godoy et al. 1994; Zervou et al. 2000) | More surface area, less microleakage |

**Conclusion:** the prophylaxis medium is unimportant. Unless plaque, debris or stain obscures diagnosis, prophylaxis is **not essential**, though tooth preparation can be useful *(TPD4 p317)*.

**TOP Reference differs *(p245)*:** the tooth **should be cleaned first** with pumice and water, then washed and air-dried. **Neither prophy paste nor fluoride paste** may be used, as they compromise etching.

### Fissurotomy Burs *(TPD4 p317)*
Tip **0.33 mm**; smooth, minimally invasive groove for explorer access. Advantages: exact depth, pain-free, ideal cavity form, exploration and restoration in **3-5 minutes**.

| Bur | Width | Length |
| :--- | :--- | :--- |
| Original | 1.1 mm | 2.5 mm |
| Micro NTF | 0.7 mm | 2.5 mm |
| Micro STF | 0.6 mm | 1.5 mm |"""
            },
            {
                "title": "4. Acid Etching",
                "content": """### Step 4: Method *(TPD4 Reference, p317)*
1. Apply with a **fine brush or minisponge**, as the manufacturer advises.
2. **37 percent phosphoric acid** now; Buonocore initially used 80 percent (TOP p240 gives 85 percent).
3. Rub gently, including **2 to 3 mm of cuspal inclines** and any buccal or lingual pits and grooves.
4. **Add fresh etchant** periodically. Keep it off interproximal areas: gingival irritation and sealing of adjacent interproximal spaces.
5. **Gel** is preferred to liquid: more effective, flow controlled.

### Etching Time
| Source | Primary tooth | Permanent tooth |
| :--- | :--- | :--- |
| **IADR sealant symposium, 1991** *(TPD4 p318, p324)* | Etch **30 s**, wash 30 s, dry 15 s | Etch **20 s**, wash 30 s, dry 15 s |
| Earlier advice *(TPD4 p317)* | Double the permanent time | - |
| Duggal et al. 1997 *(TPD4 p317)* | 15, 30, 45, 60 s: no difference in retention | Same |
| Tandon et al. 1989 *(TPD4 p317; TOP p245)* | **15 s** is enough | - |
| **TOP Reference, technique** *(p245)* | **30-50 percent acid for 60 s** | Same |

### Scientific Basis: Silverstone's Zones *(TPD4 p318)*
| Zone | Depth | Change |
| :--- | :--- | :--- |
| **1. Etched zone** | **10 µm** | Narrow zone removed; plaque, pellicle and fully reacted inert crystals lost: more reactive, larger surface, lower surface tension, better wetting |
| **2. Qualitative porous zone** | **20 µm** | Porosities distinguishable by polarized light microscopy |
| **3. Quantitative porous zone** | **20 µm** | Small porosities |

### Patterns (Silverstone, 1975) *(TPD4 p318)*
| Type | Appearance |
| :--- | :--- |
| **1** | Generalized roughening, distinct **hollowing of prism centers**, peripheries relatively intact |
| **2** | **Prism peripheries damaged**, cores project towards the original surface |
| **3** | Neither pattern; generalized surface roughening |"""
            },
            {
                "title": "5. Rinse, Bond, Seal and Cure",
                "content": """### Step 5: Rinse and Dry *(TPD4 Reference, p318)*
Air water spray **30 s**; dry **15 s** with uncontaminated compressed air. Look for a **frosted white** surface (TOP p245: 'dull frosted'). Saliva contamination: **re-etch 10 s** and repeat.

### Functions of Resin Tags *(p318)*
1. Mechanical means for **retention**.
2. Surround enamel crystals, resisting **demineralization** by plaque acids.
3. Bis-GMA resists acid dissolution and protects the enamel-resin interface.
4. **Barrier** against bacterial colonization of the sealed fissure.

### Step 6: Bonding Agent *(p319)*
* Halogenated agent displaces saliva and raises bond strength.
* **Feigal:** hydrophilic, water-containing bonding materials under a sealant minimize the bond strength normally lost in a moist field.
* Many products now combine etch and bond in a single step (Xeno Bond).

### Step 7: Sealant *(p319)*
* **Mandibular teeth:** apply **distally**, let it flow **mesially**. **Maxillary teeth:** the converse.
* Let it flow to avoid trapped air and voids.
* Carry a **thin layer up the cuspal inclines** to seal secondary and supplemental fissures.

### Step 8: Cure *(p319)*
* Manufacturer's time; start quickly to limit contamination.
* **Chosak and Eidelman:** the longer the sealant sat before curing, the longer the resin tags.
* **Hicks et al. 2000:** argon laser curing may enhance caries resistance."""
            },
            {
                "title": "6. Check and Recall",
                "content": """### Step 9: Explore and Check Occlusion *(TPD4 Reference, p319)*
* Explore for unsealed pits and voids; use **articulating paper**.
* **Unfilled:** small discrepancy abrades away. **Filled:** occlusal adjustment is a **must**.
* TOP checklist: all pits and fissures covered; excess removed; material firmly adherent *(p246)*.

### Step 10: Recall *(TPD4 p319)*
* Check for loss of material, exposed voids and caries, especially in the **first 6 months**.
* The preventive effect in an individual relies on **maintained integrity** of the sealant.
* Add material if any is lost *(TOP p246)*.

### Errors and Their Correction
| Error | Effect | Correction |
| :--- | :--- | :--- |
| Saliva on etched enamel | Lower bond strength *(TPD4 p317)* | Re-etch 10 s |
| Fluoride or prophy paste | Compromised etch *(TOP p245)* | Pumice and water |
| Etchant between teeth | Gingival irritation, sealed contacts *(TPD4 p317)* | Careful placement, gel |
| Air trapped | Voids *(TPD4 p319)* | Let material flow from one end |
| High filled sealant | Discomfort *(TPD4 p319)* | Adjust with articulating paper |"""
            },
            {
                "title": "7. High-Yield Viva Pearls & Rapid Review",
                "content": """* **30-20, wash 30, dry 15, re-etch 10** *(TPD4 p318)*.
* Zones **10-20-20 µm** *(TPD4 p318)*.
* Type 1: centers go. Type 2: edges go. Type 3: neither *(TPD4 p318)*.
* **Catch question:** why is the primary tooth etched longer? The source gives the times but no reason *(TPD4 p318)*. **Extra:** the usual explanation is prismless surface enamel.
* **Catch question:** why no fluoride paste before etching? It compromises the etch *(TOP p245)*."""
            },
            {
                "title": "8. Must-Draw Diagram: Etched Enamel and Resin Tags",
                "content": """Draw a **section of etched enamel** with the 10, 20 and 20 µm zones and resin tags, the **three etch patterns** in surface view, and a **step strip** with times. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Etching in the Two Books",
                "headers": ["Feature", "TPD4 Reference (p317-318)", "TOP Reference (p245)"],
                "rows": [
                    ["Acid", "37 percent", "30-50 percent"],
                    ["Time", "Primary 30 s, permanent 20 s", "60 s; 15 s satisfactory for primary enamel"],
                    ["Wash", "30 s", "30 s"],
                    ["Cleaning first", "Not essential unless surface is obscured", "Pumice and water, always"],
                    ["Re-etch if contaminated", "10 s", "10 s"],
                    ["Isolation", "Rubber dam in fully erupted teeth", "Cotton rolls; rubber dam if not dry"]
                ]
            },
            {
                "title": "Etching Patterns of Silverstone",
                "headers": ["Feature", "Type 1", "Type 2", "Type 3"],
                "rows": [
                    ["Prism centers", "Hollowed", "Intact, projecting", "No clear pattern"],
                    ["Prism peripheries", "Relatively intact", "Damaged", "No clear pattern"],
                    ["Surface", "Rough", "Cores stand out", "General roughening"]
                ]
            }
        ],
        "must_draw": "Etched enamel in section with 10, 20 and 20 micron zones and resin tags, three etch patterns, and a timed strip: etch, wash, dry, bond, seal, cure.",
        "viva_questions": [
            "Which acid and strength is used for etching? (Answer: 37 percent phosphoric acid [TPD4 p317]; 30-50 percent [TOP p245].)",
            "Etching time for primary and permanent teeth? (Answer: 30 and 20 seconds [TPD4 p318].)",
            "Etching time in TOP Reference? (Answer: 60 seconds; 15 seconds is satisfactory for primary enamel [TOP p245].)",
            "How long do you wash and dry? (Answer: Wash 30 seconds, dry 15 seconds [TPD4 p318].)",
            "Appearance of well-etched enamel? (Answer: Frosted white [TPD4 p318].)",
            "What if saliva contaminates it? (Answer: Re-etch for 10 seconds [TPD4 p318; TOP p245].)",
            "Three zones of etched enamel? (Answer: Etched 10, qualitative porous 20, quantitative porous 20 microns [TPD4 p318].)",
            "Describe type 1 etching. (Answer: Hollowing of prism centers with relatively intact peripheries [TPD4 p318].)",
            "Describe type 2 etching. (Answer: Prism peripheries damaged, cores projecting [TPD4 p318].)",
            "Functions of resin tags? (Answer: Retention, resistance to demineralization, protected interface, barrier to bacteria [TPD4 p318].)",
            "Why is fluoride paste avoided before etching? (Answer: It compromises acid etching [TOP p245].)",
            "Why gel etchant? (Answer: More effective and its flow can be controlled [TPD4 p317].)",
            "Where do you start placing sealant in a mandibular molar? (Answer: Distally, letting it flow mesially [TPD4 p319].)",
            "What did Chosak and Eidelman find? (Answer: Longer time before curing gives longer resin tags [TPD4 p319].)",
            "Why use a bonding agent? (Answer: It displaces saliva, improves wetting and raises bond strength [TPD4 p319].)",
            "Tip size of a fissurotomy bur? (Answer: 0.33 mm [TPD4 p317].)",
            "When is occlusal adjustment a must? (Answer: With filled resin sealant [TPD4 p319].)"
        ]
    },
    # ------------------------------------------------------------------
    # TOPIC 5: CRITICAL ISSUES
    # ------------------------------------------------------------------
    {
        "id": "prev_ch26_retention_cost_safety_evidence",
        "title": "Critical Issues in Sealant Use: Retention, Attitudes, Cost, Safety and Evidence",
        "badge": "Short Note Model",
        "category": "Preventive Dentistry",
        "reading_time": "10 min read",
        "key_points": [
            "Simonsen, 15 years after one application: 27.6 percent complete and 35 percent partial retention (TPD4 Reference, p319).",
            "Complete retention: 92 percent at 1 year, 67 at 5, 53 at 10, 28 at 20 (TPD4 p320).",
            "Unsealed surfaces cost 1.64 times as much to restore over 10 years (Simonsen 1987) (TPD4 p320).",
            "Estrogenicity was raised by Olea in 1996; no concrete evidence against Bis-GMA (TPD4 p320).",
            "Dentists' first reason for limited use: no insurance reimbursement; nonusers fear sealing decay (TPD4 p320).",
            "Sealants cut occlusal caries by 76 percent against no sealant at 2-3 years (AAPD Guideline p5).",
            "No sealant material is proven superior (AAPD Guideline p7)."
        ],
        "clinical_pearl": "A lost sealant does not make the tooth worse: caries risk is no greater than in a tooth never sealed (AAPD Guideline p8).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Discuss the critical issues regarding pit and fissure sealant usage.
* **Short Notes (5 Marks each):** (a) Retention of sealants; (b) Cost-effectiveness of sealants; (c) Estrogenicity issue; (d) Current AAPD/ADA recommendations.
* **Brief Answers (2 Marks each):** (1) Simonsen's 15-year study; (2) Why are sealants underused? (3) Bisphenol A; (4) GI versus resin retention."""
            },
            {
                "title": "2. Sealant Retention",
                "content": """**Percentage effectiveness** means the number of sealants needing replacement, judged by (1) the percentage of sealed teeth that become carious and (2) the rate of reapplication *(TPD4 Reference, p319)*.

### Simonsen: 15 Years after a Single Application, Permanent Molars *(TPD4 p319)*
* Complete retention **27.6 percent**; partial **35 percent**.
* Caries free: **68.8 percent** of sealed against **17 percent** of unsealed teeth.
* No tooth with complete or partial retention developed caries.

### Table 26.2: Sealant Retention *(TPD4 p320)*
| Time since application | Complete retention | "Caries free" as printed | Effectiveness |
| :--- | :--- | :--- | :--- |
| 1 year | 92% | 4% | 83% |
| 2 years | 85% | 7% | 81% |
| 3 years | 71% | 14% | 81% |
| 5 years | 67% | 26% | 69% |
| 7 years | 66% | 31% | 55% |
| 10 years | 53% | 22% | 68% |
| 20 years | 28% | 31% | 53% |

**Note:** the third column is headed "Caries free", but values that rise from 4 percent fit teeth that became **carious**. Probable misprint, kept as printed.

### Table 26.3: Success of Sealant Restorations *(TPD4 p320; review by Wintrobe, 1989)*
| Study | Years | Success % |
| :--- | :--- | :--- |
| Simonsen and Stallard | 1.0 | 100 |
| Azhadri et al. | 1.0 | 86 |
| Walker et al. | 1.25 | 82 |
| Houpt et al. | 1.5 | 91 |
| Gray | 2.0 | 67-97 |
| Walls et al. | 2.0 | 97 |
| Simonsen and Jensen | 2.5 | 96 |
| Raadal | 2.5 | 84 |
| Simonsen | 3.0 | 99 |
| Houpt et al. | 3.0 | 77 |
| Houpt et al. | 4.0 | 64 |
| Welbury et al. | 5.0 | 26 |
| Houpt et al. | 6.5 | 65 |
| Simonsen and Landy | 7.0 | 90 |
| Houpt et al. | 9.0 | 54 |
| Mertz-Fairhurst (printed 'Merzt') | 9.0 | 28 |"""
            },
            {
                "title": "3. Underuse: Dentists, Parents, Physicians",
                "content": """### Reasons for Limited Use *(TPD4 Reference, Table 26.4, p320)*
| Rank | Dentist users | Dentist nonusers |
| :--- | :--- | :--- |
| 1 | Lack of insurance reimbursement | Concern of sealing of decay |
| 2 | Concern of sealing over caries | Occlusal filling preferred |
| 3 | Concern of sealant retention | Sealants do not last long |
| 4 | Cost-effectiveness | - |

### Parental Knowledge *(TPD4 Table 26.5, p320)*
| Item | Important | Not important | Not sure |
| :--- | :--- | :--- | :--- |
| Professional cleaning | 76% | 10% | 13% |
| Filling decayed teeth | 88% | 3% | 10% |
| Sealant placement | 45% | 6% | 49% |
| Sealant prevents decay | 53% | 2% | 46% |
| Cost-effectiveness | 31% | 3% | 66% |

### Physicians *(TPD4 p320)*
The physician often sees the child first. **69 percent** not familiar with sealants; **35 percent** know they protect against caries; **3 percent** accept placement over initial caries.

**Action:** educate the public, parents and physicians on cost effectiveness and preventive benefit *(TPD4 p322-323)*."""
            },
            {
                "title": "4. Cost-Effectiveness",
                "content": """* **Simonsen (1987):** over 10 years, restoring unsealed surfaces cost **1.64 times** the cost of applying sealants *(TPD4 Reference, p320)*.
* **Burt:** cost-effectiveness improves with *(TPD4 p320)*:
  1. **Trained auxiliaries**, to the fullest extent allowed by law.
  2. The **most recent sealants**, with the best retention.
  3. Use where **proximal caries is low**.
* Sealing is a cost-effective intervention particularly in **elevated caries risk** *(AAPD Guideline, p6)*."""
            },
            {
                "title": "5. Estrogenicity and Other Adverse Effects",
                "content": """* Raised by **Olea and co-workers, Granada (printed 'Granda'), Spain, 1996**: monomers leached from sealants *(TPD4 Reference, p320)*.
* **No concrete evidence** against Bis-GMA. None of the sealants carrying the **ADA seal** release detectable **BPA** *(TPD4 p320)*.
* Evidence does not show that a small, transient amount of BPA places patients at risk; two randomized trials found **no adverse events** *(AAPD Guideline, p8)*.
* Teeth with fully or partly **lost sealants** have no greater caries risk than teeth never sealed *(AAPD Guideline, p8)*."""
            },
            {
                "title": "6. AAPD/ADA Guideline, 2016 (Supplement to the Textbooks)",
                "content": """### Recommendations *(AAPD Guideline, p5-7)*
| Question | Recommendation | Evidence | Strength |
| :--- | :--- | :--- | :--- |
| **Sealant or no sealant?** | Use sealants in primary and permanent molars, on **sound** and **noncavitated** occlusal surfaces | Moderate | **Strong** |
| **Sealant or fluoride varnish?** | Sealants suggested over varnish | Low | Conditional |
| **Which material?** | No superiority shown; any evaluated material may be used | Very low | Conditional |
| **Adverse events?** | None found related to sealants | - | - |

Table 2 of the guideline names permanent molars only for the first two; its text names primary and permanent molars.

### Results at 2 to 3 Years *(p5-7)*
| Comparison | Caries in permanent molars | Retention loss |
| :--- | :--- | :--- |
| Sealant vs none, sound surfaces | **76 percent less** (OR 0.24, 95% CI 0.19-0.30); 207 fewer lesions per 1,000 at 30 percent baseline | - |
| Sealant vs none, mixed sound and noncavitated | 75 percent less (OR 0.25, 0.19-0.34) | - |
| Sealant vs varnish, sound surfaces | **73 percent less** (OR 0.27, 0.11-0.69); 196 fewer per 1,000 | - |
| Sealant vs varnish, mixed | 34 percent less, not significant (OR 0.66) | - |
| GI vs resin, sound | 37 percent less, not significant (OR 0.71) | GI about **5 times** greater risk (OR 5.06) |
| GI vs resin, noncavitated | 53 percent more, not significant (OR 1.53) | - |
| GI vs resin-modified GI | 41 percent more, not significant (OR 1.41) | GI about **3 times** greater risk (OR 3.21) |
| Resin-modified GI vs compomer | 56 percent less, not significant (OR 0.44) | 17 percent more, not significant (OR 1.17) |
| Compomer vs resin | 1 percent more, not significant (OR 1.01) | 13 percent less, not significant (OR 0.87) |

### Choosing a Material *(p7)*
Difficult isolation, partly erupted tooth: **hydrophilic** material such as GI. Dry site and long retention wanted: **resin-based** sealant. Follow the manufacturer's instructions; monitor materials with higher retention loss more often.

### Background Figures *(p2)*
* **Noncavitated lesion:** "initial caries lesion development, before cavitation occurs. Noncavitated lesions are characterized by a change in color, glossiness, or surface structure as a result of demineralization before there is macroscopic breakdown in surface tooth structure."
* NHANES 2011-2012: caries experience in permanent teeth **21 percent** at 6-11 years, **58 percent** at 12-19. At least one sealant: **41 percent** at 9-11, **43 percent** at 12-19 years.
* **Primary prevention:** sealing sound fissures. **Secondary prevention:** arresting noncavitated lesions."""
            },
            {
                "title": "7. High-Yield Viva Pearls & Rapid Review",
                "content": """* Simonsen at 15 years: **27.6, 35, 68.8 against 17** *(TPD4 p319)*.
* Cost factor **1.64** over 10 years *(TPD4 p320)*.
* **Catch question:** sealant or varnish for a fissure? Sealant *(AAPD Guideline p6)*.
* **Catch question:** does sealing over early enamel caries help? Yes, noncavitated lesions are included in the strong recommendation *(AAPD Guideline p5)*."""
            },
            {
                "title": "8. Must-Draw Diagram: Retention Curve",
                "content": """Draw a **bar chart** of complete retention at 1, 2, 3, 5, 7, 10 and 20 years, with the 15-year sealed against unsealed caries-free figures beside it. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Sealant versus Fluoride Varnish",
                "headers": ["Feature", "Sealant", "Fluoride varnish"],
                "rows": [
                    ["Best surface (AAPD Guideline p2)", "Pits and fissures", "Greater effect on smooth surfaces"],
                    ["Fissure caries at 2-3 years", "73 percent less than varnish", "Reference"],
                    ["Panel's choice for molar fissures", "Suggested", "Alternative"]
                ]
            },
            {
                "title": "Sealed versus Unsealed Molars at 15 Years (TPD4 p319)",
                "headers": ["Feature", "Sealed once", "Unsealed"],
                "rows": [
                    ["Caries free", "68.8 percent", "17 percent"],
                    ["Complete retention", "27.6 percent", "Not applicable"],
                    ["Partial retention", "35 percent", "Not applicable"]
                ]
            }
        ],
        "must_draw": "Bar chart of complete sealant retention from 92 percent at 1 year to 28 percent at 20 years, with sealed versus unsealed caries-free teeth.",
        "viva_questions": [
            "Results of Simonsen's 15-year study? (Answer: 27.6 percent complete and 35 percent partial retention; 68.8 percent caries free against 17 percent unsealed [TPD4 p319].)",
            "Complete retention at 1 year? (Answer: 92 percent [TPD4 p320].)",
            "Complete retention at 10 years? (Answer: 53 percent [TPD4 p320].)",
            "Two criteria of percentage effectiveness? (Answer: Sealed teeth becoming carious and rate of reapplication [TPD4 p319].)",
            "First reason dentist users give for limited use? (Answer: Lack of insurance reimbursement [TPD4 p320].)",
            "First reason of nonusers? (Answer: Concern of sealing of decay [TPD4 p320].)",
            "Cost of unsealed versus sealed surfaces? (Answer: 1.64 times over 10 years [TPD4 p320].)",
            "How can cost-effectiveness be improved? (Answer: Trained auxiliaries, recent sealants, areas of low proximal caries [TPD4 p320].)",
            "Who raised estrogenicity? (Answer: Olea and co-workers, Spain, 1996 [TPD4 p320].)",
            "Which chemical is suspected? (Answer: Bisphenol A [TPD4 p320; AAPD Guideline p8].)",
            "How much do sealants reduce occlusal caries? (Answer: 76 percent at 2 to 3 years [AAPD Guideline p5].)",
            "Sealant or varnish for fissures? (Answer: Sealant, conditional recommendation [AAPD Guideline p6].)",
            "Which sealant material is best? (Answer: No superiority could be determined [AAPD Guideline p7].)",
            "Is a tooth that lost its sealant at greater risk? (Answer: No greater than one never sealed [AAPD Guideline p8].)",
            "How does glass ionomer retention compare with resin? (Answer: About 5 times greater risk of loss [AAPD Guideline p6].)"
        ]
    },
]
