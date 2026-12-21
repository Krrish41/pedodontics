# -*- coding: utf-8 -*-
"""Interactive classification presets, spotters, comparison pairs and exam rubric for Pedodontics Pro."""

CLASSIFICATION_PRESETS = {
    "pulp_ch54_pulpotomy_formocresol": {
        "title": "Pulpotomy Classification Explorer (TPD p645; TOP p348-349)",
        "types": [
            {
                "name": "Devitalization",
                "badge": "Mummification, Cauterization",
                "hemodynamics": "Destroy or Mummify Vital Tissue",
                "summary": "Single sitting: formocresol, electrosurgery, laser. Two stages: Gysi Triopaste, Easlick's formaldehyde, paraform devitalizing paste."
            },
            {
                "name": "Preservation",
                "badge": "Minimal Devitalization, Noninductive",
                "hemodynamics": "Maximum Vital Tissue | No Reparative Dentin",
                "summary": "ZnO eugenol, glutaraldehyde, ferric sulfate (TPD); glutaraldehyde and ferric sulphate (TOP)."
            },
            {
                "name": "Regeneration",
                "badge": "Inductive, Reparative",
                "hemodynamics": "Dentin Bridge Formation",
                "summary": "Ca(OH)2, bone morphogenic protein, mineral trioxide aggregate, enriched collagen, freeze dried bone, osteogenic protein."
            },
            {
                "name": "Nonvital (Mortal) Pulpotomy",
                "badge": "Compromised Cases",
                "hemodynamics": "Necrotic Pulp | Two Appointments",
                "summary": "Beechwood cresol or formocresol; done when pulpectomy is impracticable. Nowadays such teeth are considered for pulpectomy."
            }
        ]
    },
    "pulp_ch54_direct_pulp_capping": {
        "title": "Pulp Capping Agents Explorer (TPD p644-645)",
        "types": [
            {
                "name": "Calcium Hydroxide",
                "badge": "pH 11",
                "hemodynamics": "Necrotic Zone | Dentin Bridge",
                "summary": "Powder with water, Pulpdent (52.5% in methyl cellulose), Dycal, Hydrex. Herman 1930; bridge calcium comes from the blood stream."
            },
            {
                "name": "Corticosteroids and Antibiotics",
                "badge": "Brosch 1966",
                "hemodynamics": "Anti-inflammatory Combination",
                "summary": "Neomycin and hydrocortisone; Ledermix (Ca(OH)2 and prednisolone); penicillin or vancomycin with Ca(OH)2."
            },
            {
                "name": "Mineral Trioxide Aggregate",
                "badge": "93 to 98 percent",
                "hemodynamics": "Thicker Bridge | Less Inflammation",
                "summary": "Thicker dentin bridge formed faster, with less inflammation, hyperemia and necrosis than Ca(OH)2 (Farsi 2006, Bogen 2008)."
            },
            {
                "name": "Other Agents",
                "badge": "Adhesive, Biologic, Laser",
                "hemodynamics": "4-META | Collagen | BMP | Laser",
                "summary": "4-META hybrid layer; collagen bridge in 8 weeks; isobutyl cyanoacrylate (Berkman 1971); denatured albumin; laser 89 percent (1998); BMP (Urist 1965)."
            }
        ]
    },
    "pulp_ch55_obturation_materials": {
        "title": "Primary Root Canal Filling Materials Explorer (TPD p662-664; TOP p361)",
        "types": [
            {
                "name": "Zinc Oxide Eugenol",
                "badge": "Most Commonly Used",
                "hemodynamics": "Slow Resorption | Sets Hard",
                "summary": "Bonastre 1837, Chisholm 1876, Sweet 1930. Limitations: slow resorption, periapical irritation, bone and cementum necrosis, deflects successor."
            },
            {
                "name": "Iodoform Pastes (KRI, Maisto, Walkhoff)",
                "badge": "Bactericidal, Resorbable",
                "hemodynamics": "Does Not Set | Removable",
                "summary": "KRI: iodoform 80.8%, camphor 4.86%, parachlorophenol 2.025%, menthol 1.215%; KRI 84% versus ZOE 65% (Holan 1993)."
            },
            {
                "name": "Calcium Hydroxide with Iodoform (Vitapex, Metapex)",
                "badge": "Nearly Ideal",
                "hemodynamics": "Resorbs Faster Than Root | Radiopaque",
                "summary": "Extruded material resorbed in 1 or 2 weeks without foreign body reaction; 96 to 100 percent success."
            },
            {
                "name": "Gutta Percha",
                "badge": "Contraindicated",
                "hemodynamics": "Non-resorbable",
                "summary": "Not used in primary teeth because it does not resorb (TOP p361)."
            }
        ]
    },
}

SPOTTER_HOTSPOTS = [
    {
        "id": "spot_ch54_leathery_dentin",
        "title": "Firm Leathery Discolored Dentin Over a Pulp Horn",
        "clue": "Deep cavity in a vital asymptomatic molar: soft brown dentin removed, a firm discolored layer remains close to the pulp with no exposure.",
        "diagnosis": "Affected dentin retained in indirect pulp capping.",
        "viva_pearl": "Covered with Ca(OH)2 and reinforced ZOE; re-entry, if done, after 6 to 8 weeks (TPD p641)."
    },
    {
        "id": "spot_ch54_brown_stumps",
        "title": "Brown Discolored Pulp Stumps and Pellet",
        "clue": "After a 4 minute application of a diluted medicament on amputated stumps of a primary molar, the pellet and stumps look brownish.",
        "diagnosis": "Adequate fixation in formocresol pulpotomy.",
        "viva_pearl": "Buckley's formocresol at 1/5 strength; ZOE placed next, stainless steel crown after one week (TPD p647)."
    },
    {
        "id": "spot_ch54_black_stumps",
        "title": "Dry, Completely Blackened Pulp Stumps",
        "clue": "Electrode held 1 to 2 mm above the stumps, 1 second arc then 5 second cool-down.",
        "diagnosis": "Correctly performed electrosurgical pulpotomy.",
        "viva_pearl": "Hyfrecator plus 7-797 at 40% power with 705A electrode; ZOE directly against stumps (TPD p650)."
    },
    {
        "id": "spot_ch54_dentin_bridge",
        "title": "Radiopaque Bridge Below a Fracture in an Open-Apex Incisor",
        "clue": "Young permanent incisor treated after a complicated crown fracture shows a hard tissue bridge and continued root growth at recall.",
        "diagnosis": "Successful Cvek partial pulpotomy (apexogenesis).",
        "viva_pearl": "Mejare and Cvek 1978; permanent restoration with amalgam after the bridge is seen (TPD p651)."
    },
    {
        "id": "spot_ch55_dark_oozing",
        "title": "Dark Red, Slowly Oozing Bleeding From Radicular Stumps",
        "clue": "During a planned pulpotomy of a primary molar the canal orifices keep oozing dark blood that a moist pellet cannot stop; no periapical change on radiograph.",
        "diagnosis": "Radicular pulpitis - convert to single visit pulpectomy.",
        "viva_pearl": "Extension of the pulpotomy, decided on the spot (TPD p658)."
    },
    {
        "id": "spot_ch55_blunderbuss",
        "title": "Wide Open Apex With Thin Divergent Walls",
        "clue": "Nonvital immature permanent incisor; radiograph shows a canal widening toward a wide open apex.",
        "diagnosis": "Blunderbuss canal - indication for apexification.",
        "viva_pearl": "Ca(OH)2 2 mm short of apex, re-entry after 6 to 24 months; or MTA plug 3 to 4 mm (TPD p664-666)."
    },
]

COMPARISON_PAIRS = [
    {
        "id": "comp_ipc_dpc",
        "title": "Indirect versus Direct Pulp Capping (TPD p639-645; TOP p343)",
        "table": [
            ["Exposure", "IPC: none, carious dentin retained", "DPC: pin point / less than 1 mm exposure"],
            ["Material on", "IPC: affected dentin", "DPC: exposed pulp"],
            ["Primary teeth", "IPC: indicated", "DPC: contraindicated except laser"]
        ]
    },
    {
        "id": "comp_fc_glutaraldehyde",
        "title": "Formocresol versus Glutaraldehyde (TPD p650; TOP p353-355)",
        "table": [
            ["Fixation", "Formocresol: reversible, zones migrate apically", "Glutaraldehyde: cross-linking, fixed zone superficial"],
            ["Elimination", "Formocresol: systemic distribution", "Glutaraldehyde: 90 percent gone in 3 days"],
            ["Clinical success (Table 8.9)", "Formocresol: about 95% at 2 years", "Glutaraldehyde: 98-100%"]
        ]
    },
    {
        "id": "comp_apexogenesis_apexification",
        "title": "Apexogenesis versus Apexification (TOP Table 8.13; TPD p654, p664)",
        "table": [
            ["Pulp", "Apexogenesis: vital, minimal inflammation", "Apexification: necrotic (pulpless)"],
            ["Procedure", "Apexogenesis: capping or pulpotomy with Ca(OH)2", "Apexification: canal filled with Ca(OH)2 or MTA plug"],
            ["Outcome", "Apexogenesis: normal root end development", "Apexification: calcific barrier more commonly"]
        ]
    },
    {
        "id": "comp_single_multiple_pulpectomy",
        "title": "Single versus Multiple Visit Pulpectomy (TPD p658-661)",
        "table": [
            ["Indication", "Single: uncontrollable dark red bleeding, no periapical change", "Multiple: abscess, sinus, necrosis with periapical involvement"],
            ["Visits", "Single: one", "Multiple: three, 5 to 7 days apart"]
        ]
    },
]

EXAM_RUBRIC_CRITERIA = [
    {
        "section": "1. Verbatim Definitions",
        "weight": "2 Marks",
        "criteria": "Exact definitions with author and source (Ingle, McDonald, Kopel 1992, Finn 1995, AAPD 1998, Mathewson 1995, Cohen) and page citation; both books quoted when they differ."
    },
    {
        "section": "2. Classification",
        "weight": "2 Marks",
        "criteria": "Pulpotomy by treatment objective (devitalization, preservation, regeneration, mortal) with examples; capping agents and obturating materials grouped."
    },
    {
        "section": "3. Indications and Contraindications",
        "weight": "3 Marks",
        "criteria": "History, clinical and radiographic criteria in a table; hemorrhage colour and control time; root length 2/3."
    },
    {
        "section": "4. Step-by-Step Procedure",
        "weight": "5 Marks",
        "criteria": "Numbered steps with exact materials, concentrations and times (1/5 formocresol, 4-5 min, 1-2 weeks seal, 5-7 days apart, 2 mm short)."
    },
    {
        "section": "5. Diagrams, Comparisons and Numbers",
        "weight": "3 Marks",
        "criteria": "Labelled diagram, a differentiate-between table and exact numbers and names."
    },
]
