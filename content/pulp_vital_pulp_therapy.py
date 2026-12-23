# -*- coding: utf-8 -*-
"""
Pedodontics Pro - Section 10: Pediatric Endodontics
Chapter 54: Pulp Therapy for Vital Teeth
Sources: TPD4 Reference Ch 54 (4th edition, PDF p683-705), merged with TOP Reference 8.2
(PDF p342-354, p364) and the AAPD Guideline on pulp therapy (pages 1-7, tagged as guideline).
TPD Reference (3rd edition, PDF p639-656) is cited only for what the 4th edition dropped or words differently.

Essay topics:
1. Indirect Pulp Capping (Indirect Pulp Therapy)
2. Direct Pulp Capping and Pulp Capping Agents
3. Pulpotomy: Definition, Indications, Classification and Formocresol Pulpotomy
4. Other Pulpotomy Techniques: Two-visit Devitalization, Mortal, Glutaraldehyde, Ferric Sulfate, Laser, Electrosurgical
5. Current Concepts in Pulpotomy, Cvek's Pulpotomy and Apexogenesis
6. Newer Pulpotomy Agents: Biodentine, Portland Cement, CEM, Platelet-Rich Plasma, Pulpotec, Natural Agents; Research Evidence
"""

CHAPTERS = [
    # ------------------------------------------------------------------
    # TOPIC 1: INDIRECT PULP CAPPING
    # ------------------------------------------------------------------
    {
        "id": "pulp_ch54_indirect_pulp_capping",
        "title": "Indirect Pulp Capping (Indirect Pulp Therapy)",
        "badge": "15-Mark Essay Model",
        "category": "Pulp Therapy",
        "reading_time": "14 min read",
        "key_points": [
            "Indirect pulp capping (Ingle): a small amount of carious dentin is retained in deep areas of the cavity to avoid pulp exposure, then sealed with a suitable medicament and restorative material that encourages pulp recovery (TPD4 Reference, p683).",
            "McDonald: only the gross caries is removed and the cavity is sealed for a time with a biocompatible material (TPD4 Reference, p683).",
            "Rationale: carious dentin has an outer irreversibly denatured, infected, non-remineralizable layer (remove) and an inner reversibly denatured, non-infected, remineralizable layer (preserve) (TPD4 Reference, p683).",
            "Objectives given by Eidelman (1965): arrest the carious process, promote dentin sclerosis, stimulate tertiary dentin, remineralize carious dentin (TPD4 Reference, p683).",
            "Single session is now preferred over the earlier 2-appointment procedure; in the two-appointment method the tooth is re-entered after 6 to 8 weeks (TPD4 Reference, p684-685; TOP Reference, p345).",
            "Sequelae: cellular fibrillar dentin (first 2 months), globular dentin (3 months), tubular dentin; 1/5th of reparative dentin begins in less than 30 days; 0.1 mm formed after 3 months (TPD4 Reference, p686).",
            "Infected dentin is highly demineralized, unremineralizable and stains with 0.5% fuschin or 1.0% acid red in 0.2% propylene glycol; affected dentin is remineralizable and does not stain (TOP Reference, p345).",
            "Stepwise excavation differs from indirect pulp treatment in that re-entry is always attempted, at intervals of 6 to 8 months, after a less invasive first step (TPD4 Reference, p686)."
        ],
        "clinical_pearl": "Indirect pulp capping is about what you deliberately leave behind: remove the infected outer layer and every trace of caries at the dentin-enamel junction, but stop at the firm, leathery affected layer over the pulp, seal it completely and let the pulp lay down reparative dentin underneath.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Define indirect pulp capping. Discuss its rationale, objectives, indications, contraindications and the step-by-step procedure. (Textbook questionnaire item 1, *TPD4 Reference, p703*.)
* **Short Notes (5 Marks each):** (a) Layers of carious dentin and their significance in indirect pulp capping; (b) Infected versus affected dentin; (c) Single-appointment versus two-appointment indirect pulp therapy; (d) Stepwise excavation technique.
* **Brief Answers (2 Marks each):** (1) Who gave the objectives of indirect pulp capping and in which year? (2) After how many weeks is the tooth re-entered? (3) Name the three types of new dentin formed after IPC; (4) Name two caries detector dyes; (5) Who termed IPC "Reconstructed Dentin"?

### Formal Verbatim Definitions
> **Indirect pulp capping (Ingle):** "Indirect pulp capping is defined as a procedure wherein small amount of carious dentin is retained in deep areas of cavity to avoid exposure of pulp, followed by placement of a suitable medicament and restorative material that seals off the carious dentin and encourages pulp recovery." *(TPD4 Reference, p683)*

> **Indirect pulp capping (McDonald):** "A procedure in which only the gross caries is removed from the lesion and the cavity is sealed for a time with a biocompatible material." *(TPD4 Reference, p683)*

> **Indirect pulp capping (TOP):** "The procedure involving a tooth with a deep carious lesion where carious dentin removal is left incomplete, and the decay process is treated with a biocompatible material for some time in order to avoid pulp tissue exposure is termed indirect pulp capping." *(TOP Reference, p342)*

> **Pulp exposure:** "Pulp exposure of the dental pulp exists when the continuity of the dentin surrounding the pulp is broken by physical or bacterial means leading to direct communication between the pulp and external environment." *(TPD4 Reference, p683)*

> **Indirect pulp treatment (AAPD Guideline):** "Indirect pulp treatment (IPT) is a procedure performed in a tooth with a deep caries lesion approximating the pulp, diagnosed with a normal pulp or reversible pulpitis, without evidence of radicular pathology." *(AAPD Guideline, p3)*

> **Deep caries (AAPD Guideline):** "deep caries refers to decay that extends two-thirds to three-quarters of the entire dentin thickness but still retains a definitive barrier of dentin between the caries and the pulp. Extremely deep caries penetrates the entire thickness of dentin and exhibits no discernable radiographic barrier." *(AAPD Guideline, p2)*

### History and Named Statements
* **Pieter Van Forest** was the first to speak about root canal therapy; in **1910 Glove** designed instruments that could prepare a canal to a certain size and taper *(TPD4 Reference, p683)*.
* **Ricketts et al.:** "in deep lesions, partial caries removal is preferable to complete caries removal to reduce the risk of carious exposure." *(TPD4 Reference, p683)*
* In **1961, Damle SG** termed IPC as **"Reconstructed Dentin"** to prevent pulp exposure *(TPD4 Reference, p683)*.

### Objectives of Pulp Therapy in General *(TPD4 Reference, p683)*
Conservation of the tooth in a healthy state of functioning as an integral component of the dentition; preservation of the arch space; enhances esthetics and mastication; helps maintain a healthy oral environment; prevention of deleterious effects on the succedaneous tooth and the periapical tissue."""
            },
            {
                "title": "2. Classification: Layers of Carious Dentin and Infected versus Affected Dentin",
                "content": """### Layers of Carious Dentin *(TPD4 Reference, p684)*
| Layer | Character | Bacterial load | Sensation on removal |
| :--- | :--- | :--- | :--- |
| **Outer layer** | Necrotic, soft, brown dentin | Teeming with bacteria | Not painful to remove |
| **Middle layer** | A firm (leathery), discolored dentin layer | Fewer bacteria | Painful to remove |
| **Inner layer** | A hard, discolored dentin deep layer | Minimal amount of bacterial invasion | Painful to instrumentation |

Fig. 54.1B labels the same three layers **(A) necrotic tissue / infected dentine, (B) leathery infected dentine, (C) affected dentine**; only C is left behind *(TPD4 Reference, p684)*.

### Infected versus Affected Dentin (Table 8.5) *(TOP Reference, p345)*
| Feature | Infected dentin | Affected dentin |
| :--- | :--- | :--- |
| Demineralization | Highly demineralized | Intermediately demineralized |
| Remineralization | Unremineralizable | Remineralizable |
| Position | Superficial layer | Deeper layer |
| Sensation | Lacking sensation | Sensitive |
| Staining | Stained by 0.5% fuschin or 1.0% acid red solution in 0.2% propylene glycol | Does not stain |
| Ultrastructure | Intertubular dentin greatly demineralized, with irregularly scattered crystals; presence of deteriorated collagen fibers that have only indistinct cross bands and no interbands | Inter-tubular dentin partially demineralized, but apatite crystals bound like fringes to the sound collagen fibers with distinct cross bands and interbands |
| Management | Should be excavated | Should be left to remineralize |

### Caries Removal Methods (AAPD Guideline, p3, p5)
* Caries removal may be **selective, stepwise, or nonselective (complete)**. Nonselective removal increases pulp exposures, but the method has not been found to significantly affect vital pulp therapy success.
* **Stepwise removal** is a 2-step process that may be considered for lesions approaching three-quarters of the radiographic dentin thickness: step 1 removes carious dentin along the dentin-enamel junction and only the outermost infected dentin, leaving a carious mass over the pulp, under a temporary restoration; step 2 is nonselective removal of all remaining caries to firm dentin and a final restoration.
* **Selective removal** gives fewer pulp exposures and is completed in 1 visit; in permanent teeth it is more cost effective than stepwise removal."""
            },
            {
                "title": "3. Governing Principles: Rationale and Justifications",
                "content": """### Rationale *(TPD4 Reference, p683)*
* Carious dentin consists of two distinct layers: an **outer layer** that is irreversibly denatured, infected, not remineralizable and should be removed, and an **inner layer** that is reversibly denatured, not infected, remineralizable and should be preserved.
* Removing the outer layers of carious dentin, which contain the majority of the microorganisms, reduces the continued demineralization of the deeper dentin layers from bacterial toxins; sealing the lesion allows the pulp to regenerate reparative dentin.

### Justifications *(TOP Reference, p342)*
* Reduction of hyperemia in pulp.
* Remineralization of carious or precarious dentin.
* Reduction of anaerobic bacteria.
* Formation of reparative dentin.
* Pulp vitality maintained.
* Continued normal root closure in immature permanent teeth.

### Biological Basis of the Liner *(TOP Reference, p342; AAPD Guideline, p2-3)*
* A radiopaque base is placed over the remaining affected dentin to stimulate healing and repair; the tooth is then restored with a material that seals the involved dentin from the oral environment *(TOP Reference, p342)*.
* In slowly progressing deep lesions, low-grade inflammation stimulates odontoblasts to produce reactionary dentin; in extremely deep caries, bacterial invasion causes severe inflammation and odontoblast death, and signalling molecules can promote resident stem cells to form reparative dentin *(AAPD Guideline, p2)*.
* Practically all bacteria are destroyed under ZOE and calcium hydroxide dressing sealed in deep carious lesions *(TOP Reference, p345)*."""
            },
            {
                "title": "4. Objectives, Indications & Contraindications",
                "content": """### Objectives given by Eidelman (1965) *(TPD4 Reference, p683)*
1. Arresting the carious process.
2. Promoting dentin sclerosis.
3. Stimulating formation of tertiary dentin.
4. Remineralization of carious dentin.

### Objectives of IPC (Table 8.4) *(TOP Reference, p343)*
* The restorative material should seal completely the involved dentin from the oral environment.
* The vitality of the tooth should be preserved.
* No prolonged post-treatment signs or symptoms of sensitivity, pain or swelling should be evident.
* The pulp should respond favourably and tertiary or reparative dentin should be formed, as evidenced by radiographic evaluation (**1.5 microns/day after 30 days** of pulp capping).
* There should be no evidence of internal resorption or other pathologic changes.

### Indications of IPC *(TPD4 Reference, p684)*
| History | Clinical examination | Radiographic examination |
| :--- | :--- | :--- |
| Mild pain associated with eating; negative history of spontaneous, extreme pain | Deep carious lesion close to, but not involving, the pulp in vital primary or young permanent teeth; no mobility; pulp inflammation seen as nominal with a definite layer of affected dentin after removal of infected dentin | Normal lamina dura and PDL space; no radiolucency in the bone around the apices of the roots or in the furcation |

* **TOP Reference (Table 8.3, p343):** Ideally used when pulpal inflammation has been judged to be minimal and complete removal of caries would cause a pulp exposure.
* **AAPD Guideline (p3):** IPT is indicated in a primary tooth with deep caries that exhibits no pulpitis or with reversible pulpitis when the deepest carious dentin is not removed to avoid a pulp exposure; the pulp is judged clinically and radiographically to be vital and able to heal.

### Contraindications of IPC *(TPD4 Reference, p684)*
| History | Clinical examination | Radiographic examination |
| :--- | :--- | :--- |
| Sharp, penetrating pulpalgia indicating acute pulpal inflammation; prolonged spontaneous pain particularly at night | Mobility of the tooth; discoloration of the tooth; negative reaction to electric pulp testing | Definite pulp exposure; interrupted or break in lamina dura; radiolucency about the apices of the roots; widened periodontal ligament space |

*Definite pulp exposure is listed under the radiographic findings in the 4th edition; the 3rd edition listed it under the clinical findings (TPD Reference, p640).*

* **TOP Reference (Table 8.3, p343):** Any signs of pulpal or periapical pathology; soft leathery dentin covering a very large area of the cavity, in a non restorable tooth."""
            },
            {
                "title": "5. Armamentarium & Materials",
                "content": """| Item | Use in IPC | Source |
| :--- | :--- | :--- |
| Local anesthetic and rubber dam | Anesthesia and isolation before excavation | *TPD4 Reference, p685; TOP Reference, p342* |
| High-speed handpiece | Establish cavity outline | *TPD4 Reference, p685* |
| Large round bur | Best instrument to remove caries near the pulp | *TOP Reference, p342* |
| Spoon excavator | Use cautiously near the pulp: may remove a large segment of decay and cause an exposure | *TOP Reference, p342* |
| Caries detector dye | Identify infected dentin to be removed (Cari-D Test, Caries Detector, Caries Finder, Sable Seek) | *TPD4 Reference, p685; TOP Reference, p346* |
| Hard-set calcium hydroxide | Placed over remaining dentin when further excavation risks exposure | *TPD4 Reference, p685* |
| Zinc oxide eugenol (ZOE) | Sedative dressing / filling over remaining caries | *TOP Reference, p342, p345* |
| Reinforced ZOE cement or GIC | Fill the remainder of the cavity / base build-up | *TPD4 Reference, p685* |
| Amalgam | Restoration over the sedative dressing | *TOP Reference, p342* |
| Stainless steel band or temporary crown | Retain the dressing when remaining tooth structure is insufficient | *TOP Reference, p342* |

### Liners Accepted by the AAPD Guideline *(AAPD Guideline, p3, p5)*
* Radiopaque liner such as a dentin bonding agent, resin modified glass ionomer, calcium hydroxide, or MTA (or any other biocompatible material); **the liner placed over the dentin does not affect IPT success**.
* Interim therapeutic restorations (ITR) with glass ionomer cements may be used for caries control in teeth with reversible pulpitis; the ITR can be removed once vitality is determined.
* In permanent teeth, calcium silicate liners showed **96% success vs 90% for glass ionomer vs 87% calcium hydroxide at 24 months**.
* Prior treatment with silver diammine fluoride may alleviate the need for additional excavation and/or vital pulp therapies (p3)."""
            },
            {
                "title": "6. Step-by-Step Procedure (Figs 54.1A to D)",
                "content": """The earlier approach was the 2-appointment procedure, but now **single session is preferred** because *(TPD4 Reference, p684)*:
* The re-entry to remove the residual minimal carious dentin may not be necessary if the final restoration maintains a seal and the tooth is asymptomatic.
* After cavity preparation, if all the carious dentin was removed except the portion that would expose the pulp, re-entry might be unnecessary.
* If pulp exposure occurs during re-entry, the main objective of IPC is compromised, so a more invasive vital pulp therapy technique has to be done.

### Single Appointment Procedure *(TPD4 Reference, p685)*
1. Use local anesthesia and isolation with rubber dam.
2. Establish cavity outline with high-speed handpiece.
3. Remove all caries using caries detector dye, i.e. infected dentin has to be removed.
4. Stop the excavation as soon as the firm resistance of sound dentin is felt.
5. If there is a probability of exposure while removing further caries, a conservative approach is chosen by placing a hard set calcium hydroxide and temporizing the tooth.
6. Cavity flushed with saline and dried with cotton pellet.
7. Site is covered with calcium hydroxide (Ca(OH)2).
8. Remainder cavity is filled with reinforced zinc oxide eugenol (ZOE) cement.
9. Final restoration is done, followed by placement of a crown.

### Second Appointment of the Two-appointment Procedure (6 to 8 weeks later) *(TPD4 Reference, p685)*
1. Between the appointments, history must be negative and the temporary restoration should be intact.
2. If a reparative dentin bridge is formed (clinical and radiographical confirmation), a permanent restoration followed by a full coverage restoration is chosen.
3. If some caries remains on re-entry, careful removal of the now somewhat sclerotic caries may reveal a sound base of dentin without pulp exposure.
4. Previous remaining carious dentin will have become dried out, flaky and easily removed.
5. The area around the potential exposure will appear whitish and may be soft; this is predentin. Do not disturb this area.
6. The cavity preparation is washed out and dried gently.
7. Cover the entire floor with Ca(OH)2.
8. Base is built up with reinforced ZOE cement or GIC.
9. Final restoration is then placed.

### Stepwise Excavation Technique *(TPD4 Reference, p686)*
**Basic difference:** in indirect pulp treatment (IPT) re-entry may or may not be attempted, but in stepwise excavation re-entry is attempted at various intervals. The procedure is very similar to IPT except for the **less invasive first step**.

**Guidelines for stepwise excavation:**
1. Deep lesion considered likely to result in pulp exposure if treated by a single and terminal excavation. Evaluated by X-ray, the dentinal lesion involves **three-fourth or more of the dentin thickness**.
2. No history of pretreatment symptoms such as spontaneous pain and provoked pulpal pain; mild to moderate pain on thermal stimulation is accepted.
3. Positive pulp sensibility tested by an electric pulp tester, thermal stimulation or test cavity.
4. Pretreatment radiograph that rules out apical pathosis.
5. Finish the **peripheral excavation** of the cavity, followed by a **central excavation** removing the outermost necrotic and infected demineralized dentin, so that a provisional restoration can be properly placed.
6. Do not excavate as closely as possible during the first step; this reduces the risk of pulp exposure.
7. Select a provisional restorative material on the basis of the length of the treatment interval, ranging between **6 months and 8 months**.
8. The final excavation is often less invasive than expected, as a result of the altered dentinal changes gained during the treatment interval.

### TOP Reference Procedure (Fig. 8.2) *(TOP Reference, p342, p345)*
1. Careful diagnosis of the pulpal status is completed before treatment is initiated.
2. The tooth is anesthetized and isolated with rubber dam.
3. All the caries except that immediately overlying the pulp is removed. **All caries at the dentin-enamel junction must be eliminated**; if the caries communicates with the oral cavity, the carious process will continue, resulting in failure.
4. Use a large round bur; a spoon excavator near the pulp may cause exposure. **Not all undermined enamel is removed**, as it helps retain the temporary restoration.
5. A sedative filling of either ZOE or calcium hydroxide is placed over the remaining carious dentin and areas of deep excavation; the tooth may then be restored with ZOE or amalgam. If remaining tooth structure is insufficient, a stainless steel band or temporary crown is adapted to hold the dressing.
6. If preliminary removal is successful, inflammation resolves and reparative dentin is deposited beneath the caries.
7. The treated tooth is **re-entered in 6 to 8 weeks** and the remaining caries is excavated. On re-entry, successful caries appears **arrested**: colour changes from deep red rose to light gray or light brown; texture changes from spongy and wet to hard; caries appears dehydrated.
8. After removal of remaining caries, pulpal protection with an adequate base is mandatory before the permanent restoration.
9. **Re-entry is still questionable:** carious dentin will remineralize with the initial restoration; if the restoration has a good margin and a layer of secondary dentin is evident at recall, re-entry is not necessary (Fig. 8.3)."""
            },
            {
                "title": "7. Outcome, Sequelae, Failures & Their Prevention",
                "content": """### Sequelae / Outcome of IPC *(TPD4 Reference, p686)*
Three distinct types of new dentin formation take place:
1. **Cellular fibrillar dentin** - first 2 months.
2. **Globular dentin** - 3 months.
3. **Tubular dentin** (uniform mineralized dentin).
* **1/5th of reparative dentin formation begins in less than 30 days.**
* **After 3 months, 0.1 mm is formed.**

### Rate of Reparative Dentin (two books differ - both kept)
| Source | Statement |
| :--- | :--- |
| TPD4 Reference, p686 | 1/5th begins in less than 30 days; 0.1 mm after 3 months |
| TOP Reference, p343 (Table 8.4) | 1.5 microns/day after 30 days of pulp capping |
| TOP Reference, p345 (text) | Averages 1.4 microns per day following cavity preparation in human dentin; rate decreases markedly after 48 days |

### Research Studies Regarding IPC *(TPD4 Reference, p686)*
| Study | Compared | Conclusion |
| :--- | :--- | :--- |
| Mathur et al. (2017 in the text; the reference list gives 2016) | Calcium hydroxide (setting type), GIC (Type VII) and MTA as IPC agents | All are equally suitable as IPC agents, suggesting mineral gain |
| Korwar A et al. (2015) | Two high fluoride releasing materials, silver diamine fluoride (SDF) and Type VII GIC, as IPT materials | Both are equally effective in tertiary dentin formation |
| Coll JA (2008) | IPT versus pulpotomy | IPT has a lower cost, higher long-term success, better exfoliation pattern and better success treating reversible pulpitis than pulpotomy |

### Failures and Prevention
| Error | Consequence | Prevention | Source |
| :--- | :--- | :--- | :--- |
| Caries left at the dentin-enamel junction | Lesion communicates with the oral cavity; caries continues; treatment fails | Eliminate all caries at the DEJ | *TOP Reference, p342* |
| Spoon excavator used near the pulp | Exposure by removal of a large segment of decay | Large round bur near the pulp | *TOP Reference, p342* |
| Disturbing the whitish soft predentin on re-entry | Iatrogenic exposure | Do not disturb this area | *TPD4 Reference, p685* |
| Pulp exposed during re-entry | Need for more invasive vital pulp therapy | Prefer single-session IPC when the seal is good | *TPD4 Reference, p684* |
| Leaking temporary restoration | Bacterial re-entry | History must be negative and temporary intact between visits | *TPD4 Reference, p685* |

### AAPD Outcome Statements *(AAPD Guideline, p3)*
* Current literature provides no conclusive evidence that it is necessary to re-enter the tooth to remove residual caries; as long as the tooth remains sealed, the prognosis is good.
* **IPT has a higher success rate than direct pulp cap and pulpotomy** in long term studies.
* Objectives: no radiographic evidence of pathologic external or progressive internal root resorption or furcation/apical radiolucency; no harm to the succedaneous tooth."""
            },
            {
                "title": "8. Comparison Tables",
                "content": """### Single-appointment versus Two-appointment IPC *(TPD4 Reference, p684-685)*
| Feature | Single appointment | Two appointment |
| :--- | :--- | :--- |
| Current status | Preferred now | Earlier approach |
| Re-entry | Not done if the seal holds and the tooth is asymptomatic | Re-entry after 6 to 8 weeks |
| Residual dentin | Left permanently under Ca(OH)2 and reinforced ZOE | Removed at re-entry when dry, flaky and easily removed |
| Risk | None from re-entry | Exposure during re-entry needs a more invasive vital pulp therapy |

### Indirect Pulp Treatment versus Stepwise Excavation *(TPD4 Reference, p684-686)*
| Feature | Indirect pulp treatment | Stepwise excavation |
| :--- | :--- | :--- |
| Re-entry | May or may not be attempted; 6 to 8 weeks when done | Always attempted, at various intervals |
| First excavation | All infected dentin removed until firm resistance is felt | Less invasive: periphery finished, only the outermost necrotic dentin removed centrally |
| Interval | 6 to 8 weeks | 6 to 8 months |
| Lesion depth | Deep lesion close to the pulp | Three-fourth or more of the dentin thickness on radiograph |

### Indirect versus Direct Pulp Capping *(TPD4 Reference, p683-687; TOP Reference, p343)*
| Feature | Indirect pulp capping | Direct pulp capping |
| :--- | :--- | :--- |
| Pulp exposure | Avoided; carious dentin retained | Present (mechanical, traumatic or carious) |
| Material placed on | Remaining affected dentin | Exposed pulp tissue |
| Key indication | Deep caries close to pulp, inflammation minimal | Small (less than 1 mm / pin point) exposure surrounded by sound dentin |
| Primary teeth | Indicated | Primarily contraindicated (except laser) |
| AAPD success | Higher than DPC and pulpotomy | Lower than IPT |"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Two definitions to quote:** Ingle (small amount of carious dentin retained) and McDonald (only the gross caries removed) *(TPD4 Reference, p683)*.
* **Eidelman 1965** gave the four objectives *(p683)*.
* **Damle SG 1961** termed IPC "Reconstructed Dentin" *(p683)*.
* **Re-entry:** 6 to 8 weeks *(TPD4 p685; TOP p345)*.
* **Sequelae:** cellular fibrillar (2 months), globular (3 months), tubular dentin; 0.1 mm at 3 months *(p686)*.
* **Stepwise excavation:** lesion three-fourth or more of dentin thickness; interval 6 to 8 months; re-entry always attempted *(TPD4 p686)*.
* **Coll (2008):** IPT costs less and lasts better than pulpotomy *(TPD4 p686)*.
* **Stain for infected dentin:** 0.5% fuschin or 1.0% acid red in 0.2% propylene glycol; caries detector concept by **Fusayama** *(TOP p345-346)*.
* **Arrested caries on re-entry:** deep red rose turns light gray or light brown; spongy and wet turns hard *(TOP p345)*.
* **Catch question:** the whitish soft area near the exposure on re-entry is predentin - do not disturb it *(TPD4 p685)*."""
            },
            {
                "title": "10. Must-Draw Diagram: Layers of Carious Dentin and IPC",
                "content": """In a 15-mark answer draw a **section of a primary molar with a deep cavity** showing three labelled layers over the pulp horn: **outer necrotic soft brown infected dentin (removed)**, **middle firm leathery dentin**, **inner hard discolored affected dentin (retained)**, then the **Ca(OH)2 liner**, **reinforced ZOE base** and **restoration**. Add an arrow showing reparative dentin forming on the pulpal side. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Infected versus Affected Dentin (TOP Reference, p345)",
                "headers": ["Feature", "Infected dentin", "Affected dentin"],
                "rows": [
                    ["Demineralization", "Highly demineralized", "Intermediately demineralized"],
                    ["Remineralization", "Unremineralizable", "Remineralizable"],
                    ["Layer", "Superficial", "Deeper"],
                    ["Sensation", "Lacking", "Sensitive"],
                    ["Dye", "Stains (0.5% fuschin / 1.0% acid red)", "Does not stain"],
                    ["Management", "Excavate", "Leave to remineralize"]
                ]
            }
        ],
        "must_draw": "Section of a primary molar with a deep cavity: outer infected necrotic dentin (removed), middle leathery and inner hard affected dentin (retained), Ca(OH)2 liner, reinforced ZOE base, restoration, and reparative dentin forming on the pulpal side.",
        "viva_questions": [
            "Define indirect pulp capping according to Ingle. (Answer: A procedure where a small amount of carious dentin is retained in deep areas of the cavity to avoid exposure of pulp, followed by a suitable medicament and restorative material that seals off the carious dentin and encourages pulp recovery [TPD4 p683].)",
            "How did McDonald define indirect pulp capping? (Answer: A procedure in which only the gross caries is removed from the lesion and the cavity is sealed for a time with a biocompatible material [TPD4 p683].)",
            "Who gave the objectives of indirect pulp capping? (Answer: Eidelman in 1965 [TPD4 p683].)",
            "List Eidelman's objectives. (Answer: Arresting the carious process, promoting dentin sclerosis, stimulating tertiary dentin, remineralization of carious dentin [TPD4 p683].)",
            "Who termed IPC 'Reconstructed Dentin'? (Answer: Damle SG in 1961 [TPD4 p683].)",
            "Describe the three layers of carious dentin. (Answer: Outer necrotic soft brown, teeming with bacteria, not painful; middle firm leathery discolored, fewer bacteria, painful; inner hard discolored, minimal bacteria, painful to instrumentation [TPD4 p684].)",
            "When is the tooth re-entered in two-appointment IPC? (Answer: After 6 to 8 weeks [TPD4 p685; TOP p345].)",
            "Why is single session IPC now preferred? (Answer: Re-entry may be unnecessary if the seal is maintained and the tooth is asymptomatic, and exposure during re-entry would need a more invasive therapy [TPD4 p684].)",
            "Name the three types of new dentin formed after IPC. (Answer: Cellular fibrillar dentin in the first 2 months, globular dentin at 3 months, tubular dentin [TPD4 p686].)",
            "How much reparative dentin is formed after 3 months? (Answer: 0.1 mm [TPD4 p686].)",
            "Which stains identify infected dentin? (Answer: 0.5% fuschin or 1.0% acid red solution in 0.2% propylene glycol [TOP p345].)",
            "Who proposed staining carious lesions? (Answer: Fusayama [TOP p346].)",
            "How does arrested caries look on re-entry? (Answer: Light gray or light brown instead of deep red rose, hard instead of spongy and wet, dehydrated [TOP p345].)",
            "Why is undermined enamel not entirely removed in IPC? (Answer: It helps retain the temporary restoration [TOP p342].)",
            "Give two radiographic contraindications of IPC. (Answer: Definite pulp exposure, break in lamina dura, periapical radiolucency or widened PDL space [TPD4 p684].)",
            "How does stepwise excavation differ from IPT? (Answer: In stepwise excavation re-entry is always attempted at intervals and the first step is less invasive; in IPT re-entry may or may not be attempted [TPD4 p686].)",
            "What is the treatment interval in stepwise excavation? (Answer: 6 to 8 months [TPD4 p686].)",
            "How deep is a lesion suited to stepwise excavation? (Answer: It involves three-fourth or more of the dentin thickness on the radiograph [TPD4 p686].)",
            "What did Coll (2008) conclude about IPT? (Answer: Lower cost, higher long-term success, better exfoliation pattern and better success in reversible pulpitis than pulpotomy [TPD4 p686].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 2: DIRECT PULP CAPPING
    # ------------------------------------------------------------------
    {
        "id": "pulp_ch54_direct_pulp_capping",
        "title": "Direct Pulp Capping and Pulp Capping Agents",
        "badge": "15-Mark Essay Model",
        "category": "Pulp Therapy",
        "reading_time": "15 min read",
        "key_points": [
            "Direct pulp capping (Kopel 1992): placement of a medicament or nonmedicated material on a pulp exposed while excavating the last portions of deep dentinal caries or as a result of trauma (TPD4 Reference, p686).",
            "Rationale: biologic closure of the exposure by a hard tissue barrier (dentin bridge) between pulp tissue and capping material (TPD4 Reference, p686).",
            "Indication: small mechanical exposure surrounded by sound dentin, bright red bleeding easily controlled, true pin point exposure (TPD4); exposure less than 1 mm, light red bleeding, traumatic exposure reporting within 24 hours (TOP Reference, p343).",
            "Direct pulp capping is primarily contraindicated in primary teeth: odontoclasts outnumber odontoblasts and the capping material provokes internal resorption; lasers are the only option that has shown success (TPD4 Reference, p689).",
            "Glass and Zander (1949) histology: 24 hours basophilic layer; 7 days increased cellular activity; 14 days partly calcified fibrous tissue; 28 days zone of new dentin (TPD4 Reference, p687-688).",
            "Calcium hydroxide: pH 11, introduced by Herman (1930), brought to the USA by Teuscher and Zander (1938); calcium for the bridge comes from the blood stream (TPD4 Reference, p688; TOP Reference, p347-348).",
            "MTA gives a thicker dentin bridge, less inflammation, hyperemia and necrosis than Ca(OH)2, with 93 to 98 percent pulp capping success (TPD4 Reference, p688)."
        ],
        "clinical_pearl": "In a primary tooth a carious exposure is a pulpotomy, not a pulp cap: the primary pulp's abundant blood supply, high cellularity and odontoclast-rich nature turn a capping material into a trigger for internal resorption.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Define direct pulp capping. Give its indications, contraindications and procedure, and describe the materials used as pulp capping agents.
* **Short Notes (5 Marks each):** (a) Why is direct pulp capping contraindicated in primary teeth? (Textbook questionnaire item 3, *TPD4 Reference, p703*); (b) Calcium hydroxide as a pulp capping agent; (c) Histological changes after pulp capping.
* **Brief Answers (2 Marks each):** (1) pH of calcium hydroxide; (2) Composition of the two Dycal pastes; (3) Who described histological changes after pulp capping? (4) Who introduced BMP? (5) Success rate of MTA pulp capping.

### Formal Verbatim Definitions
> **Direct pulp capping (Kopel 1992):** "the placement of a medicament or nonmedicated material on a pulp that has been exposed in course of excavating the last portions of deep dentinal caries or as a result of trauma." *(TPD4 Reference, p686)*

> **Direct pulp capping (TOP):** "The procedure in which the small exposure of the pulp, encountered during cavity preparation or following a traumatic injury or due to caries, with a sound surrounding dentin, is dressed with an appropriate biocompatible radiopaque base in contact with the exposed pulp tissue prior to placing a restoration is termed as a direct pulp capping." *(TOP Reference, p345)*

> **Direct pulp cap (AAPD Guideline):** "When a noncarious, small mechanical or traumatic exposure of the pulp is encountered, a biocompatible radiopaque base such as MTA or calcium hydroxide may be placed in contact with the exposed pulp tissue." *(AAPD Guideline, p3)*

### Objective *(TPD4 Reference, p686)*
To create new dentin in the area of the exposure and subsequent healing of the pulp."""
            },
            {
                "title": "2. Classification of Pulp Capping Agents",
                "content": """### Medications and Materials Used for Pulp Capping *(TPD4 Reference, p688-689)*
| Group | Agents | Key fact |
| :--- | :--- | :--- |
| **Calcium hydroxide** | Ca(OH)2 powder with distilled water; Pulpdent (52.5% Ca(OH)2 in an aqueous solution of methyl cellulose); Dycal; Hydrex (Ca(OH)2, barium sulfate, titanium dioxide) | pH 11; forms a dentin bridge (Rasmussen P, Mjor IA, 1971) |
| **Corticosteroids and antibiotics** | Neomycin and hydrocortisone; Ledermix [Ca(OH)2 and prednisolone]; penicillin or vancomycin with Ca(OH)2 | Combination introduced by Brosch JW in 1966 |
| **Inert materials** | Isobutyl cyanoacrylate and tricalcium phosphate ceramic | |
| **Collagen fibers** | | Influence mineralization; less irritant than Ca(OH)2; dentin bridge in 8 weeks |
| **4-META adhesive** | | Soaks into the pulp, polymerizes and forms a hybrid layer with the pulp, giving adequate sealing |
| **Direct bonding** | Total etch adhesive film cured by light, composite resin spread over pulp | Film layered without displacing pulp tissue; penetrates tubules |
| **Isobutyl cyanoacrylate** | | Berkman 1971: excellent hemostatic and reparative bridge stimulator; cytotoxic when freshly polymerized |
| **Denatured albumin** | | Calcium-binding protein; may become a matrix for calcification (biologic obliteration) |
| **Mineral trioxide aggregate** | | Thicker bridge, less inflammation, hyperemia and necrosis than Ca(OH)2; faster bridge |
| **Laser** | | Andreas Meritz 1998: 89 percent success |
| **Bone morphogenic protein** | | Discovered by Urist in 1965 |

### Other Materials Listed by TOP *(TOP Reference, p348)*
Antibiotics, corticosteroids, polycarboxylate cements, dentin, albumin, acid and alkaline phosphatase, chondroitin sulfate, chondroitin sulfate and collagen, calcium-eugenol cement, calcitonin, barium and strontium hydroxide, native enriched collagen solution and hydroxyapatite. Resin bonding agents (hybridization): Superbond C and B and Clearfil Liner Bond induce secondary dentin; 4-methacryloxyethyl trimellitate anhydride (4-META) bond (Amalgam bond, Parkell) is supported on exposed pulp."""
            },
            {
                "title": "3. Governing Principles: Rationale, Mechanism of Calcium Hydroxide and Histology",
                "content": """### Rationale *(TPD4 Reference, p686)*
To achieve a biologic closure of the exposure site by deposition of hard tissue barrier (dentin bridge) between pulp tissue and capping material, thus walling off the exposure site.

### Calcium Hydroxide - How it Works *(TPD4 Reference, p688; TOP Reference, p347-348)*
* A white, crystalline, slightly soluble basic salt that dissociates into calcium and hydroxyl ions, with **high alkalinity (pH 11)**; used in setting and nonsetting forms; antimicrobial and induces hard tissue *(TPD4 p688)*.
* Initially a **necrotic zone** forms adjacent to the material; a dentin bridge forms directly against the necrotic zone; beneath it tissue differentiates into odontoblasts which elaborate matrix. The necrotic zone is resorbed and replaced by a dentin bridge, but **the barrier is not always complete** (Holland R et al. 1979) *(TPD4 p688)*.
* High alkalinity favours activation of **alkaline phosphatase**, an enzyme involved in mineralization (Foreman and Barnes 1990; Heithersay 1978; Siqueira and Lopes 1999) *(TPD4 p688)*.
* **Herman (1930)** introduced Ca(OH)2 for pulp capping; in **1938 Teuscher and Zander** introduced it in the United States and confirmed complete dentinal bridging with healthy radicular pulp *(TOP p347)*.
* Compounds of similar alkalinity (pH 11) cause **liquefaction necrosis**; dentin bridge forms at the junction of necrotic tissue and vital inflamed tissue *(TOP p347)*.
* Commercial modified forms are less alkaline and less caustic; reactions to **Dycal, Prisma VLC Dycal, Life and Nu-cap** are similar; the altered tissue is resorbed first, then the bridge forms in contact with the capping material *(TOP p348)*.
* **Catch fact:** radioactive studies show calcium ions from Ca(OH)2 do **not** enter the new dentin; radioactive calcium injected intravenously was found in the bridge - **calcium for the dentin bridge comes from the blood stream** *(TOP p348)*.

### Histological Changes after Pulp Capping (Fig. 54.3) - Glass and Zander, 1949 *(TPD4 Reference, p687-688)*
| Time | Change |
| :--- | :--- |
| After 24 hours | Necrotic zone adjacent to Ca(OH)2 paste separated from healthy pulp by a deep staining basophilic layer |
| After 7 days | Increase in cellular and fibroblastic activity |
| After 14 days | Partly calcified fibrous tissue lined by odontoblastic cells below the calcium proteinate zone; disappearance of necrotic zone |
| After 28 days | Zone of new dentin |

Fig. 54.3 zones from the exposure inward: osteodentin calcified zone, normal fibroblasts, odontoblasts, normal pulp *(TPD4 Reference, p687)*.

### Limitation of Direct Pulp Capping in Primary Teeth *(TPD4 Reference, p689; TOP Reference, p345-346)*
* The inherent potential of primary tooth cells is to resorb the tooth, so **more odontoclasts are present than odontoblasts**. The capping material stimulates undifferentiated mesenchymal cells that differentiate into odontoclastic cells, whose resorptive potential leads to **internal resorption** *(TPD4)*.
* High cellular content, abundant blood supply and consequently faster inflammatory response and poor localization of infection *(TPD4; TOP)*.
* Reasons for limitation in carious exposure *(TOP p346)*: internal resorption, calcification, chronic pulp inflammation, necrosis, intraradicular involvement.
* Recently, animal studies suggest pulp healing may take place even in the presence of inflammation *(TOP p346)*; **lasers are the only option that have demonstrated success** of direct pulp capping in primary teeth *(TPD4 p689)*."""
            },
            {
                "title": "4. Indications & Contraindications",
                "content": """### Indications
| TPD4 Reference (p686) | TOP Reference (Table 8.3, p343) | AAPD Guideline (p3, p6) |
| :--- | :--- | :--- |
| Small mechanical exposure surrounded by sound dentin in asymptomatic vital primary or young permanent teeth | Small mechanical exposures **less than 1 mm** surrounded by sound dentin | Primary tooth with a normal pulp following a small (**less than 1 mm**) exposure when conditions are optimal |
| Exposure with **bright red** hemorrhage easily controlled by dry cotton pellet with minimal pressure | **Light red** bleeding from the exposure site that can be controlled by cotton pellet | Permanent tooth with a small carious or mechanical exposure and a normal pulp |
| True pin point exposure | Traumatic exposures in a dry, clean field, which report to the dental office **within 24 hours** | |

### Contraindications
| TPD4 Reference (p686-687) | TOP Reference (Table 8.3, p343) |
| :--- | :--- |
| Severe toothache at night | Pain at night |
| Spontaneous pain | Spontaneous pain |
| Tooth mobility | Tooth mobility |
| Radiographic appearance of pulp, periradicular degeneration | Thickening of periodontal membrane; intraradicular radiolucency |
| Excess hemorrhage at the time of exposure | Excess bleeding at the exposure site |
| Serous exudate from the exposure | Purulent or serous exudate |
| External or internal root resorption; swelling or fistula | |

### Objectives of DPC (Table 8.4) *(TOP Reference, p343)*
Vitality maintained; no prolonged post-treatment signs or symptoms of sensitivity, pain or swelling; pulp healing and tertiary dentin formation; no pathologic changes. AAPD adds: no pathologic external or progressive internal root resorption or furcation/apical radiolucency, and no harm to the succedaneous tooth *(AAPD Guideline, p3)*."""
            },
            {
                "title": "5. Armamentarium & Materials: Dycal and the Agents Compared",
                "content": """### Dycal - Composition and Application *(TPD4 Reference, p686)*
| Paste | Colour | Composition |
| :--- | :--- | :--- |
| Base | Brown | Titanium dioxide in glycol salicylate |
| Catalyst | White | Calcium hydroxide and zinc oxide in ethyl toluene sulfonamide |

* The most frequently used material for indirect pulp capping is Dycal (calcium hydroxide), a two-paste system *(as printed, TPD4 p686)*.
* One drop of each paste is dispensed on the mixing pad. The **catalyst (white)** is lifted with a blunt probe, carried to the cavity and spread over the cavity floor only; the **base (brown)** is then carried in, and the two are mixed in the cavity and spread evenly with a **ball burnisher**, giving an even mix and uniform thickness. Dycal can be mixed on the pad, but the in-cavity method is more convenient because **Dycal sets very fast after mixing**.

### Calcium Hydroxide: Advantages and Disadvantages (Table 8.7, Cox and Suzuki 1994) *(TOP Reference, p347)*
| Advantages | Disadvantages |
| :--- | :--- |
| Initially bactericidal then bacteriostatic | Does not exclusively stimulate dentinogenesis |
| Promotes healing and repair | Does exclusively stimulate reparative dentin |
| High pH stimulates fibroblasts | Associated with primary tooth resorption |
| Neutralizes low pH of acids | May dissolve after one year with cavo surface dissolution |
| Stops internal resorption | May degrade during acid etching |
| Inexpensive and easy to use | Degrades upon tooth flexure |
| Particles may obturate open tubules | Marginal failure with amalgam condensation; does not adhere to the dentin or resin restoration |

### Mineral Trioxide Aggregate as Capping Agent *(TPD4 Reference, p688)*
* Induces hard tissue in pulpal tissues and promotes rapid cell growth; thicker dentinal bridge, less inflammation, less hyperemia and less pulpal necrosis than Ca(OH)2; induces the bridge at a faster rate.
* Mechanism not known; **Ford et al.** theorized that tricalcium oxide in MTA reacts with tissue fluids to form calcium hydroxide.
* **Caicedo et al. (2006):** good pulp response in primary teeth after MTA direct pulp capping. **Farsi et al. (2006) and Bogen et al. (2008):** success nearly **93 to 98 percent**.
* AAPD: in permanent teeth, direct pulp capping of carious exposures has better outcomes at 36 months with calcium silicate cements than with Ca(OH)2 *(AAPD Guideline, p5)*.

### Other Agents in Detail
* **Isobutyl cyanoacrylate (TOP p348):** hemostatic and bacteriostatic, causes less inflammation than Ca(OH)2, but **not an adequate alternative** because it does not produce a continuous barrier of reparative dentin.
* **Laser - two books differ:** TPD4: Andreas Meritz in 1998 reported 89 percent success *(p688)*; TOP: Andreas Moritz (1998) evaluated **CO2 laser**, 89% success versus 68% for calcium hydroxide *(p348)*.
* **BMP (TPD4 p688-689):** Urist (1965) observed demineralized bone matrix forms new bone in ectopic sites such as muscle, and demineralized dentin forms bone and dentine; recombinant human osteogenic protein-1 in a collagen carrier matrix appeared suitable as a bioactive capping agent for surgically exposed pulp.

### Direct Pulp Capping in Primary Teeth: a Dissenting Study *(TPD4 Reference, p686)*
* **Sujlana A et al. (2017)** concluded that DPC **should not be disregarded as a treatment option in primary teeth**. Calcium hydroxide still remains the **"gold standard"** for DPC in primary teeth and is even the active product providing success with MTA.
* **Conflict within the same chapter, both kept:** the limitation box on p689 still says that direct pulp capping is primarily contraindicated in primary teeth and that lasers are the only option with demonstrated success. The examination answer is the contraindication; quote Sujlana as the recent opinion.

### Success Rate in Direct Pulp Capping, Primary Teeth (Table 8.6) *(TOP Reference, p346)*
| Year | Author | Age | Material | Observation | Success % |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1963 | Sawusch | -- | Dycal | 10-63 months | 80 |
| 1970 | Weine | 8-19 | Dycal | 18.6 months | 90 |
| 1971 | Jepperson | 2-7 | Ca(OH)2 paste | 1-7 years | 78 |
| 1977 | Schroder et al | -- | Ca(OH)2 paste | 12 months | 83 |
| 1984 | Garcia Godoy | 4-9 | ZOE and FC | 18 months | 96 |
| 1984 | Jerrel et al | 6-10 | Dycal | 7-63 days | 95 |
| 1987 | Turner | 6-10 | Life / Dycal / Ca(OH)2 | 63 days | 22 / 33 / 85 |"""
            },
            {
                "title": "6. Step-by-Step Procedure (Figs 54.2A to C)",
                "content": """### Technique of Direct Pulp Capping *(TPD4 Reference, p687)*
1. Rubber dam provides the only means of working in a sterile environment, so it has to be used.
2. Once an exposure is encountered, further manipulation of pulp is avoided.
3. Cavity should be irrigated with saline, chloramine T or distilled water.
4. Hemorrhage is arrested with light pressure from sterile cotton pellets.
5. Place the pulp capping material on the exposed pulp with application of minimal pressure so as to avoid forcing the material into the pulp chamber.
6. Place temporary restoration.
7. Final restoration is done after determining the success of pulp capping, judged by the dentinal bridge, maintenance of pulp vitality, lack of pain and minimal inflammatory response.

Figs 54.2A to C: remove the caries with a slow-speed bur; place the pulp capping agent over the exposed pulp; direct pulp capping completed *(TPD4 Reference, p687)*.

### Treatment Considerations *(TPD4 Reference, p687)*
* **Debridement:** necrotic and infected dentin chips must be removed, or they are pushed into the exposed pulp during the last stages of caries removal and impede healing and increase inflammation.
* **Hemorrhage and clotting:** a blood clot should not be allowed to form at the exposure site; it may impede pulpal healing or reparative dentin formation.
* **Bacterial contamination:** once caries and debris are removed, irrigate the cavity with saline, or the debris may interfere with healing.
* **Exposure enlargement:** the exposure site must be enlarged because it removes inflamed and infected tissue, facilitates washing away carious and noncarious debris, and allows closer contact of more capping material with the pulp.

### TOP Reference Procedure Points *(TOP Reference, p346-347)*
* Keep pushing of dentin chips into the pulp to a minimum: chips cause inflammation, dentin matrix formation around them and may carry microorganisms; the reaction can be severe enough to cause failure.
* Caries detector dyes (Fusayama) limit removal to non-remineralizable dentin: Cari-D Test (Gresco products), Caries Detector (J Morita USA), Caries Finder (Danville Engineering), Sable Seek (Ultradent products).
* **Location of exposure:** on the **axial wall**, with pulp tissue coronal to the exposure, that tissue may lose its blood supply and necrose; perform a **pulpotomy or pulpectomy rather than a pulp cap**.
* Flush out dentinal debris and control bleeding; **no clot** should form; the capping agent must contact vital pulp tissue; **marginal seal** is of prime importance as it prevents bacterial ingress and reinfection. Factors promoting healing: condition of the pulp at amputation, removal of irritants, proper postoperative care such as proper sealing of the margins."""
            },
            {
                "title": "7. Assessment of Success, Failures & Complications",
                "content": """### Salient Features of Successful Pulp Capping *(TOP Reference, p347)*
* Maintenance of pulp vitality.
* Lack of undue sensitivity or pain.
* Minimum inflammatory response.
* Lack of internal resorption and intraradicular pathosis.

**Catch point:** bridge formation can occur in teeth with irreversible inflammation, and successful capping has been reported without a reparative dentin bridge, so the bridge alone is not a reliable criterion *(TOP Reference, p347)*.

| Error / failure | Mechanism | Prevention | Source |
| :--- | :--- | :--- | :--- |
| Dentin chips forced into pulp | Inflammation, matrix formation, bacteria carried in | Debride before final excavation; minimize chip pushing | *TPD4 p687; TOP p346* |
| Blood clot at exposure | Impedes healing and bridge formation | Control hemorrhage with light pressure; no clot | *TPD4 p687; TOP p347* |
| Axial wall exposure | Coronal pulp loses blood supply and necroses | Pulpotomy or pulpectomy instead | *TOP p346* |
| Capping in a primary tooth | Odontoclastic internal resorption | Pulpotomy instead; laser only exception | *TPD4 p689* |
| Incomplete Ca(OH)2 bridge | Barrier not always complete (Holland 1979) | Good marginal seal | *TPD4 p688* |
| Material forced into pulp | Pulp injury | Minimal pressure during placement | *TPD4 p687* |"""
            },
            {
                "title": "8. Comparison Tables",
                "content": """### Calcium Hydroxide versus MTA as Capping Agent *(TPD4 Reference, p688; TOP Reference, p347)*
| Feature | Calcium hydroxide | MTA |
| :--- | :--- | :--- |
| pH | 11 | Initial 10.2, set 12.5 (p697) |
| Bridge | Forms against necrotic zone; not always complete | Thicker bridge, formed faster |
| Inflammation | Necrotic zone, liquefaction necrosis | Less inflammation, hyperemia, necrosis |
| Success | Table 8.6 range 22 to 96% (primary teeth) | 93 to 98 percent (Farsi 2006, Bogen 2008) |

### TPD4 versus TOP Indications - Exposure Size and Bleeding
| Feature | TPD4 Reference (p686) | TOP Reference (p343) |
| :--- | :--- | :--- |
| Size | True pin point exposure | Less than 1 mm |
| Bleeding colour | Bright red | Light red |
| Trauma | Covered by Kopel's definition | Report within 24 hours, dry clean field |"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Kopel 1992** defined direct pulp capping *(TPD4 p686)*.
* **Glass and Zander 1949:** 24 h basophilic layer, 7 days cellular activity, 14 days calcified fibrous tissue, 28 days new dentin *(p687-688)*.
* **Ca(OH)2:** pH 11; Herman 1930; Teuscher and Zander 1938; bridge calcium comes from the blood *(TOP p347-348)*.
* **Pulpdent:** 52.5% Ca(OH)2 in aqueous methyl cellulose *(TPD4 p688)*.
* **Ledermix:** Ca(OH)2 and prednisolone; corticosteroid-antibiotic combination by Brosch 1966 *(p688)*.
* **Collagen fibers:** bridge in 8 weeks *(p688)*. **Berkman 1971:** isobutyl cyanoacrylate *(p688)*. **Urist 1965:** BMP *(p688)*.
* **MTA pulp capping:** 93 to 98 percent *(p688)*. **Laser:** 89 percent (1998) *(p688)*.
* **Catch question:** Why no DPC in primary teeth? Odontoclasts outnumber odontoblasts, so internal resorption *(p689)*."""
            },
            {
                "title": "10. Must-Draw Diagram: Direct Pulp Capping and Histological Zones",
                "content": """Draw a **molar section with a small pin point exposure** capped by **Ca(OH)2** under a **base and restoration**, and beside it the **healing zones from the material inward: necrotic zone, osteodentin / calcified bridge, odontoblasts, normal fibroblasts, normal pulp**, with a time line of 24 hours, 7, 14 and 28 days (Glass and Zander). View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Histological Changes After Ca(OH)2 Pulp Capping (Glass and Zander 1949, TPD4 p687-688)",
                "headers": ["Time", "Histological change"],
                "rows": [
                    ["24 hours", "Necrotic zone separated from healthy pulp by a deep staining basophilic layer"],
                    ["7 days", "Increase in cellular and fibroblastic activity"],
                    ["14 days", "Partly calcified fibrous tissue lined by odontoblastic cells; necrotic zone disappears"],
                    ["28 days", "Zone of new dentin"]
                ]
            }
        ],
        "must_draw": "Molar section with a pin point exposure capped with Ca(OH)2, base and restoration, plus the healing zones (necrotic zone, calcified osteodentin bridge, odontoblasts, fibroblasts, normal pulp) on a 24 h, 7, 14 and 28 day time line.",
        "viva_questions": [
            "Define direct pulp capping (Kopel 1992). (Answer: Placement of a medicament or nonmedicated material on a pulp exposed in the course of excavating the last portions of deep dentinal caries or as a result of trauma [TPD4 p686].)",
            "What is the objective of direct pulp capping? (Answer: To create new dentin in the area of the exposure and subsequent healing of the pulp [TPD4 p686].)",
            "What exposure size is suitable for DPC? (Answer: True pin point exposure [TPD4 p686]; less than 1 mm [TOP p343; AAPD p3].)",
            "Within how many hours should a traumatic exposure report for DPC? (Answer: Within 24 hours, in a dry clean field [TOP p343].)",
            "Give the composition of Dycal base and catalyst pastes. (Answer: Base brown - titanium dioxide in glycol salicylate; catalyst white - calcium hydroxide and zinc oxide in ethyl toluene sulfonamide [TPD4 p686].)",
            "Why is Dycal mixed inside the cavity? (Answer: It sets very fast after mixing; mixing with a ball burnisher in the cavity gives uniform thickness [TPD4 p686].)",
            "What is the pH of calcium hydroxide? (Answer: 11 [TPD4 p688; TOP p347].)",
            "Where does the calcium of the dentin bridge come from? (Answer: The blood stream, not the calcium hydroxide [TOP p348].)",
            "Who introduced calcium hydroxide for pulp capping? (Answer: Herman in 1930; Teuscher and Zander introduced it in the USA in 1938 [TOP p347].)",
            "What are the histological changes 14 days after pulp capping? (Answer: Partly calcified fibrous tissue lined by odontoblastic cells below the calcium proteinate zone, with disappearance of the necrotic zone [TPD4 p688].)",
            "Why is DPC contraindicated in primary teeth? (Answer: More odontoclasts than odontoblasts, so the capping material induces internal resorption; also high cellularity, abundant blood supply and poor localization of infection [TPD4 p689].)",
            "Which is the only option that has shown DPC success in primary teeth? (Answer: Laser [TPD4 p689].)",
            "What is Pulpdent? (Answer: 52.5% calcium hydroxide in an aqueous solution of methyl cellulose [TPD4 p688].)",
            "What is the disadvantage of isobutyl cyanoacrylate? (Answer: Cytotoxic when freshly polymerized [TPD4 p688]; does not form a continuous reparative dentin barrier [TOP p348].)",
            "What success rate does MTA give in pulp capping? (Answer: Nearly 93 to 98 percent (Farsi 2006, Bogen 2008) [TPD4 p688].)",
            "What did Sujlana et al. (2017) conclude about DPC in primary teeth? (Answer: It should not be disregarded as an option, and calcium hydroxide remains the gold standard [TPD4 p686]; the same chapter still lists DPC as primarily contraindicated [TPD4 p689].)",
            "What should be done for an exposure on the axial wall? (Answer: Pulpotomy or pulpectomy rather than a pulp cap, as the coronal pulp may lose its blood supply [TOP p346].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 3: PULPOTOMY AND FORMOCRESOL
    # ------------------------------------------------------------------
    {
        "id": "pulp_ch54_pulpotomy_formocresol",
        "title": "Pulpotomy: Definition, Indications, Classification and Formocresol Pulpotomy",
        "badge": "15-Mark Essay Model",
        "category": "Pulp Therapy",
        "reading_time": "16 min read",
        "key_points": [
            "Pulpotomy (Finn 1995): complete removal of the coronal portion of the dental pulp, followed by a suitable dressing or medicament that will promote healing and preserve vitality (TPD4 Reference, p689; TOP Reference, p348).",
            "AAPD (1998): amputation of the affected, infected coronal portion of the pulp preserving the vitality and function of the remaining radicular pulp (TPD4 Reference, p689).",
            "Ranly's classification by objective: devitalization (mummification, cauterization), preservation (minimal devitalization, noninductive), regeneration (inductive, reparative), and nonvital (mortal) pulpotomy (TPD4 Reference, p690; TOP Reference, p348-349).",
            "Buckley's formocresol: cresol 35%, glycerol 15%, formaldehyde 19%, water 31%; used at 1/5th strength (TPD4 Reference, p690).",
            "Formocresol was introduced by Buckley in 1904 (TPD4); the formocresol pulpotomy technique was first advocated by Sweet in 1930 as a multiple sitting technique (TPD4 p690; TOP p349).",
            "Application time: current concept 4 minutes (TPD4 p690, p692); 5 minutes in TOP (p351); 1 minute suggested by Garcia Godoy, Novakovic and Carvajal (TOP p352).",
            "Massler and Mansokhani: three zones at 7 to 14 days - broad eosinophilic (acidophilic) fixation, pale staining atrophy, inflammation - moving apically, with only the acidophilic zone left at 1 year (TPD4 p690-691; TOP p352)."
        ],
        "clinical_pearl": "The pulp stump tells you whether a pulpotomy is allowed: bleeding that stops within about five minutes under a moist pellet means the radicular pulp is healthy; dark, sluggish, uncontrollable bleeding means the inflammation has reached the canals and the tooth needs a pulpectomy.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Give the definition, indications, contraindications and classification of pulpotomy. Describe the procedure of formocresol pulpotomy. (Textbook questionnaire items 5 and 6, *TPD4 Reference, p703*.)
* **Short Notes (5 Marks each):** (a) Buckley's formocresol: composition, dilution and mechanism of action; (b) Histological changes after formocresol pulpotomy; (c) Concerns about formocresol toxicity.
* **Brief Answers (2 Marks each):** (1) Composition of Buckley's formula; (2) How is 1/5th dilution prepared? (3) Current application time of formocresol; (4) Who described histological zones? (5) Minimum root length required for pulpotomy.

### Formal Verbatim Definitions
> **Pulpotomy (Finn 1995):** "the complete removal of the coronal portion of the dental pulp, followed by placement of a suitable dressing or medicament that will promote healing and preserve vitality of the tooth." *(TPD4 Reference, p689; TOP Reference, p348)*

> **Pulpotomy (American Academy of Pediatric Dentistry 1998):** "the amputation of affected, infected coronal portion of the dental pulp preserving the vitality and function of the remaining part of radicular pulp." *(TPD4 Reference, p689)*

> **Pulpotomy (AAPD Guideline, current):** "The coronal pulp is amputated, pulpal hemorrhage is controlled using a damp cotton pellet, and the remaining vital radicular pulp tissue surface is treated with a long-term clinically-successful medicament." *(AAPD Guideline, p3-4)*

### Objectives *(TPD4 Reference, p689)*
* Removal of inflamed and infected coronal pulp at the site of exposure, preserving the vitality of the radicular pulp and allowing it to heal.
* To maintain the tooth in the dental arch.

### Rationale (Figs 54.4A to D) *(TPD4 Reference, p689)*
* Radicular pulp is healthy and capable of healing after surgical amputation of the infected coronal pulp.
* Preserves vitality of the radicular pulp.
* Maintains tooth in a physiologic condition.

Figs 54.4A to D: carious tooth; pulpotomized tooth; tooth restored; complete rehabilitation with SSC *(TPD4 Reference, p689)*."""
            },
            {
                "title": "2. Classification of Pulpotomy",
                "content": """### Classification of Pulpotomy (Ranly) *(TPD4 Reference, p690)*
| Type | Other name | Features | Examples |
| :--- | :--- | :--- | :--- |
| **Vital - Devitalization** | Mummification, cauterization | Intended to destroy or mummify the vital tissue | Single sitting: formocresol, electrosurgery, laser. Two stages: Gysi Triopaste, Easlick's formaldehyde, paraform devitalizing paste |
| **Vital - Preservation** | Minimal devitalization, noninductive | Maintains the maximum vital tissue, with no induction of reparative dentin | ZnO eugenol, glutaraldehyde, ferric sulfate |
| **Vital - Regeneration** | Inductive, reparative | Formation of dentin bridge | Ca(OH)2, bone morphogenic protein, mineral trioxide aggregate, enriched collagen, freeze dried bone, osteogenic protein |
| **Nonvital pulpotomy** | Mortal pulpotomy | Done in compromised cases | Beechwood cresol, formocresol |

### Classification (TOP Reference, p348-349)
**I. Vital pulpotomy technique**
1. **Devitalization** - single sitting: (1) formocresol, (2) electrosurgery, (3) laser; two stage: (1) Gysi Triopaste, (2) Easlick's formaldehyde, (3) paraform devitalising paste.
2. **Preservation** - (1) glutaraldehyde, (2) ferric sulphate.
3. **Regeneration** - (1) bone morphogenetic protein.

**II. Non-vital pulpotomy (mortal pulpotomy)** - (1) beechwood cresol, (2) formocresol.

**Difference kept:** TPD4 lists ZOE under preservation and adds Ca(OH)2, MTA, enriched collagen, freeze dried bone and osteogenic protein under regeneration; TOP lists only glutaraldehyde and ferric sulphate (preservation) and BMP (regeneration)."""
            },
            {
                "title": "3. Governing Principles: Formocresol Composition, Preparation and Mechanism",
                "content": """### History *(TPD4 Reference, p690; TOP Reference, p349)*
* Formocresol was **introduced by Buckley in 1904** *(TPD4 p690)*.
* **Sweet (1930):** formulated the multi visit technique *(TPD4 p690)*; TOP: the formocresol pulpotomy technique was **first advocated by Sweet [1930]**, a multiple sitting technique later modified to a single or two stage technique *(TOP p349)*.
* **Doyle (1962):** advocated 2 sitting procedure (complete devitalization).
* **Spedding (1965):** gave 5 minute protocol (partial devitalization).
* **Venham (1967):** proposed 15 seconds procedure.
* **Current concept uses 4 minutes** of application time *(TPD4 p690)*.

### Composition of Formocresol: Buckley's Formula *(TPD4 Reference, p690)*
| Ingredient | Percent |
| :--- | :--- |
| Cresol | 35 |
| Glycerol | 15 |
| Formaldehyde | 19 |
| Water | 31 |

TOP: formocresol is a solution of 19% formaldehyde, 35% cresol in a vehicle of 15% glycerine and water *(TOP p349)*.

### Preparation of 1/5th Strength *(TPD4 Reference, p690)*
1. Dilute 3 parts (90 mL) glycerine with 1 part (30 mL) diluted sterile water.
2. Add 1 part (30 mL) formocresol to 4 parts diluent.
3. 30 mL of formocresol to 120 mL of diluent gives 150 mL of dilute formocresol, i.e. 1/5th strength.

TOP: first thoroughly mix 3 parts of glycerin with 1 part of distilled water, then add 4 parts of this preparation to 1 part Buckley's formocresol, and mix again *(TOP p349)*.

### Mechanism of Action *(TPD4 Reference, p690; TOP Reference, p349)*
It prevents tissue autolysis by bonding to the proteins. The bonding is of peptide groups of side chain amino acids and is a **reversible process** accomplished without changing the basic structure of protein molecules.

### Histological Changes (Fig. 54.5) *(TPD4 Reference, p690-691; TOP Reference, p352)*
* Demonstrated by **Mass and Zilbermann in 1933** *(as printed; the reference list of the chapter gives their paper as 1993, so 1933 is a probable misprint, TPD4 Reference, p704)* and by **Massler and Mansokhani in 1959** *(TPD4 Reference, p690)*; TOP credits **Massler and Mansokhani**, describing a progressive fixation followed by degeneration.
* Immediately the pulp becomes fibrous and acidophilic.
* **Seven to fourteen days - three zones:** (a) a broad eosinophilic (acidophilic) zone of fixation; (b) a broad pale-staining zone of atrophy with poor cellular definition; (c) a broad zone of inflammation extending apically into normal pulp tissue.
* **One year:** progressive apical movement of these zones, with only the acidophilic zone left at the end of 1 year.
* **Fig. 54.5** labels the zones in the root from the stump downward as **fixation, coagulation necrosis, vital tissue** *(TPD4 Reference, p690)*."""
            },
            {
                "title": "4. Indications & Contraindications of Pulpotomy",
                "content": """### Indications
| TPD4 Reference (p689) | TOP Reference (p349) |
| :--- | :--- |
| Mechanical pulp exposure in primary teeth | Vital tooth with healthy periodontium |
| Large carious lesion but free of radicular pulpitis | Pain, if present, is **neither spontaneous nor persistent** |
| History of only spontaneous pain *(as printed)* | Tooth which is restorable |
| Hemorrhage from exposure sites **bright red** and can be controlled | Hemorrhage from the amputation site is **pale red** and easy to control |
| Absence of abscess or fistula; no interradicular bone loss; no interradicular radiolucency | |
| At least **2/3rd of root length** still present to ensure reasonable functional life | Tooth possesses at least **2/3rd of its root length** |
| Young permanent tooth with vital exposed pulp and incompletely formed apices | In mixed dentition a primary tooth is preferable to a space maintainer |

**Conflict kept:** TPD4 prints "History of only spontaneous pain" as an indication, whereas TOP states that pain, if present, is neither spontaneous nor persistent; the exam answer should state that spontaneous persistent pain points to radicular involvement (TOP), and quote both if asked.

### Contraindications
| TPD4 Reference (p689) | TOP Reference (p349) |
| :--- | :--- |
| Persistent toothache; tenderness on percussion | Evidence of internal resorption |
| Root resorption more than 1/3rd of root length | Presence of interradicular bone loss |
| Large carious lesion with nonrestorable crown | Abscesses or fistula in relation to the teeth |
| Highly viscous, sluggish hemorrhage from canal orifice, which is uncontrollable | Radiographic calcific globules in the pulp chamber |
| Medical contraindications like heart disease, immunocompromised patient | Caries penetrating the floor of the pulp chamber |
| Swelling or fistula; external or internal resorption; pathological mobility; calcification of pulp | Tooth close to natural exfoliation |

### Criteria for Case Selection - Formocresol (Heilig J et al. 1984 and Waterhouse et al. 2000) *(TPD4 Reference, p690)*
* Deep carious lesion (radiographically approximating the pulp).
* Teeth restorable after the procedure.
* Absence of symptoms of advanced pulpal inflammation such as spontaneous pain or nocturnal pain.
* Absence of clinical signs or symptoms.
* Absence of clinical or radiographic signs of necrosis: furcation involvement, periapical pathology, internal resorption, calcification in canal.
* **Hemorrhage should stop within five minutes** from the amputated pulp stumps using a sterile pledget of moist cotton.

### Diagnostic Considerations *(TOP Reference, p349)*
Radiographs indicate the extent of caries, status of the lamina dura, abnormal resorption or interradicular rarefaction - indirect clues to inflammation. Pulpotomy succeeds when inflammation is confined to the coronal pulp and the radicular pulp is free of inflammation.

### AAPD Guideline Position *(AAPD Guideline, p3-4)*
* Indicated when caries removal causes pulp exposure in a primary tooth with a normal pulp or reversible pulpitis, or after traumatic exposure, with no radiographic sign of infection or pathologic resorption; radicular tissue must be vital without suppuration, purulence, necrosis or excessive hemorrhage not controlled by a cotton pellet after several minutes.
* **Guideline differs from the textbooks:** calcium silicate cements (MTA, biodentine) show increased success; a calcium silicate pulpotomy may also be recommended in primary teeth with signs of irreversible pulpitis such as spontaneous pain with no clinical or radiographic signs of infection. The exam answer remains the textbooks'."""
            },
            {
                "title": "5. Armamentarium & Materials",
                "content": """| Item | Use | Source |
| :--- | :--- | :--- |
| Local anesthetic, rubber dam | Anesthesia and isolation | *TPD4 p692; TOP p349* |
| High-speed straight fissure bur | Remove caries without entering the pulp chamber | *TPD4 p692* |
| Large diamond stone or slow speed round bur | Remove the dentinal roof with minimal trauma | *TPD4 p692* |
| Slow speed round bur | Remove ledges or overhanging enamel | *TPD4 p692* |
| Sharp spoon excavator (sharp discoid spoon) | Scoop out / amputate coronal pulp | *TPD4 p692; TOP p351* |
| Saline / water syringe | Clean the chamber | *TPD4 p692; TOP p351* |
| Sterile cotton pellets | Hemostasis; formocresol application; blotting | *TPD4 p692* |
| Diluted (1:5) Buckley's formocresol | Fixation of pulp stumps | *TPD4 p690; TOP p351* |
| ZOE (thick paste) | Fill the pulp chamber | *TPD4 p692; TOP p351* |
| Zinc polycarboxylate cement | Placed over the ZOE paste | *TOP p351* |
| Stainless steel crown | Final restoration | *TPD4 p692; TOP p351* |"""
            },
            {
                "title": "6. Step-by-Step Procedure of Formocresol Pulpotomy (Figs 54.6A to G)",
                "content": """### TPD4 Reference Procedure *(TPD4 Reference, p692)*
1. Anesthetize the tooth and isolate with rubber dam.
2. Remove all caries using high-speed straight fissure bur without entering the pulp chamber.
3. Remove the dentinal roof with a large diamond stone or slow speed round bur for minimal trauma.
4. Enlarge the exposed area and deroof the pulp chamber.
5. Remove any ledges or overhanging enamel with slow speed round bur.
6. Sharp spoon excavators are used to scoop out coronal pulp and pulpal remnants.
7. Clean the pulp chamber with saline and remove all debris.
8. Place a cotton pellet over the pulp stumps to achieve hemostasis.
9. Using a cotton pellet apply diluted formocresol to the pulp for **4 min**.
10. Place a small dry pellet over this to avoid contact of tissues with formocresol.
11. Remove cotton pellets and check for fixation: **brownish discoloration** of the pellet as well as the pulp stump is an indicator of fixation.
12. Place ZOE cement in the pulp chamber.
13. Recall after one week and restore with a permanent restoration if the patient is asymptomatic.
14. Place a stainless steel crown.

Figs 54.6A to G: cavity preparation; excavating coronal pulp; after complete removal of coronal pulp; post-formocresol fixation; temporization; preoperative X-ray of mandibular second molar with caries; postoperative X-ray *(TPD4 Reference, p691)*.

### TOP Reference Procedure (Fig. 8.4a, b, c) *(TOP Reference, p349-351)*
1. Anesthetize and isolate with rubber dam; use a surgically clean technique throughout.
2. Remove all remaining caries; plane back overhanging enamel for access to the coronal pulp.
3. Remove the **entire roof** of the pulp chamber with a bur; no overhanging dentin from the roof should remain.
4. Amputate the coronal pulp with a **sharp discoid spoon excavator**; the stump should be cleanly excised with **no tag of tissue** extending to the floor.
5. Irrigate with a light flow of water and evacuate; place moist cotton pellets over the stump **until a clot forms**.
6. If hemorrhage is controlled readily and the stump appears normal, the canal pulp is assumed uninflamed; dry the chamber.
7. Place a pellet moistened with **1:5 Buckley's formocresol**, blotted on sterile gauze, in contact with the stump for **5 minutes**; remove and dry with new pellets.
8. Place a thick ZOE paste over the stump, a **zinc polycarboxylate cement** over the paste, and restore with a stainless steel crown.

**Application time - three values kept:** 4 minutes current concept *(TPD4 p690, p692)*; 5 minutes *(TOP p351; Spedding 1965, TPD4 p690)*; 1 minute may be adequate and perhaps superior (Garcia Godoy, Novakovic, Carvajal) *(TOP p352)*.

### Modified Formocresol Pulpotomy *(TPD4 Reference, p692)*
Used by **Trask (1972)** in young permanent molars that have to be retained only for a short period. Identical to the primary tooth technique, except that the **formocresol pellet is sealed permanently** in the tooth."""
            },
            {
                "title": "7. Concerns, Failures and Evaluation",
                "content": """### Concerns about Formocresol *(TPD4 Reference, p692)*
| Concern | Evidence |
| :--- | :--- |
| **Toxicity** | Cytotoxic, mutagenic and carcinogenic in animal experiments (Lewis 1981); but Ranly calculated that **over 3000 pulpotomies** must be performed in the same individual for formocresol to reach toxic level |
| **Systemic distribution** | Myers 1978: radioisotope labelled formaldehyde found in periodontal ligament, bone, dentine and urine |
| **Antigenicity** | Thoden Valzen 1977: immunogenic potential in rabbits, dogs and guinea pigs |
| **Mutagenicity and cytogenicity** | Nongentini 1980: changes with 15 minute application in monkey kidney cells; formaldehyde denatures nucleic acids by forming methylol derivatives, rendering genetic machinery inoperable, and may affect biosynthesis and cell reproduction via DNA and RNA |
| **Carcinogenicity reviewed** | Milnes 2006: formaldehyde is not a potent human carcinogen under low exposure; inconsequential risk in pediatric pulp therapy |

### Formocresol Toxicity List *(TOP Reference, p352)*
Permanent tooth hypoplasia; systemic distribution; antigenicity; mutagenicity and carcinogenicity; occurrence of dermatitis and pharyngitis.

### Clinical and Radiographic Evaluation *(TOP Reference, p352)*
1. Absence of pain, fistula, abscess and mobility.
2. Absence of periradicular or periapical pathology.
3. Absence of internal or external resorption.

### Research Studies on Formocresol Pulpotomy *(TPD4 Reference, p693)*
* **Nacht (1956):** with formaldehyde paste, teeth were maintained in good clinical condition for approximately 2 years; evidence of resorption and a lack of clinical symptoms over a 5 year period.
* **Emmerson et al. (1959 in the reference list):** histology - immediately below the amputation a homogeneous yellow-stained area, below it a normal-appearing fixed zone of pulp tissue, below that degenerated odontoblasts and linear pulp calcification; no inflammatory cells, no resorption or metaplastic changes.
* **Fuks and Bimstein (1981 in the reference list):** 1:5 dilution of formocresol gave a clinical success of **94.3%**; it is an effective alternate medicament for primary vital pulpotomy.

### Success Rate of Formocresol Pulpotomies *(TPD4 Reference, p693, table read from page image)*
| Author | Observation time | Clinical success % | Radiographic success % |
| :--- | :--- | :--- | :--- |
| Doyl et al. (1962) | 5-18 months | 100 | - |
| Morawa et al. (1974) | 6-60 months | 98 | 98 |
| Mejare (1979) | 60 months | 55 | 55 |
| Fuks et al. (1996) | 33 months | 85 | 78 |
| Ibricevic and Al-Jame (2003) | 48 months | 97 | 91 |
| Subramaniam et al. (2009) | 24 months | 100 | 85 |
| Hugar and Deshpande (2010) | 36 months | 100 | 96 |
| Yildiz and Tosun (2014) | 30 months | 100 | 95 |

### AAPD Follow-up *(AAPD Guideline, p2, p4)*
* Clinical assessment generally every **6 months**; radiographic evaluation of primary tooth pulpotomies **at least annually** because success diminishes over time; bitewings may suffice, a periapical image if the interradicular area is not displayed.
* Internal root resorption may be self-limiting and stable; remove the tooth if perforation causes loss of supportive bone and/or clinical signs of infection.

| Error | Result | Prevention |
| :--- | :--- | :--- |
| Pulp tags left on the chamber floor | Persistent bleeding, inflammation | Clean excision with no tag (TOP p351) |
| Overhanging roof dentin | Missed coronal pulp, poor access | Remove entire roof (TOP p351) |
| Excess formocresol on pellet | Tissue contact and irritation | Blot on sterile gauze; dry pellet over it (TOP p351; TPD4 p692) |
| Proceeding despite uncontrollable bleeding | Radicular pulpitis left untreated | Hemorrhage must stop within 5 minutes; else pulpectomy (TPD4 p690) |"""
            },
            {
                "title": "8. Comparison Tables",
                "content": """### Pulpotomy with Commonly Used Materials (Table 8.9) *(TOP Reference, p355)*
| Feature | Formocresol | Calcium hydroxide | Glutaraldehyde |
| :--- | :--- | :--- | :--- |
| Action | Tissue fixation evident; potent germicide | Calcium bridge formation; germicidal activity | Better and non reversible fixation; excellent antimicrobial |
| Pulp at apex | Vital tissue remains at the apex | Vital pulp remains | Pulp tissue remains vital |
| Clinical success | About 95% after 2 years | 65% | 98-100% |
| Histological success | 70% after 2 years | 35% | Comparatively less dystrophic calcification; less pulpal necrosis |
| Drawback | Toxicity and periapical leakage due to the smaller molecule size | Internal resorption in deciduous teeth; bridging complicates further endodontics | |

### Pulpotomy versus Pulpectomy (selection by bleeding) *(TPD4 Reference, p690, p707)*
| Finding at amputation | Decision |
| :--- | :--- |
| Bright red, controlled within 5 minutes | Pulpotomy |
| Dark red, slowly oozing, uncontrollable from radicular stumps, no periapical change | Single visit pulpectomy |"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Finn 1995** and **AAPD 1998** definitions *(TPD4 p689)*.
* **Buckley 1904:** cresol 35, glycerol 15, formaldehyde 19, water 31 *(p690)*.
* **1/5th dilution:** 3 parts glycerine + 1 part water = diluent; 1 part formocresol + 4 parts diluent; 30 mL + 120 mL = 150 mL *(p690)*.
* **Timeline:** Sweet 1930 multi visit; Doyle 1962 two sitting; Spedding 1965 five minute; Venham 1967 fifteen seconds; current 4 minutes *(p690)*.
* **Fixation sign:** brownish discoloration of pellet and stump *(p692)*.
* **Ranly:** over 3000 pulpotomies needed for toxic level *(p692)*.
* **Trask 1972:** modified formocresol pulpotomy in young permanent molars, pellet sealed permanently *(p692)*.
* **Success of formocresol:** clinical 55% (Mejare 1979, 60 months) to 100% (Doyl 1962; Yildiz and Tosun 2014); Fuks and Bimstein 94.3% with 1:5 dilution *(TPD4 p693)*.
* **Catch question:** hemorrhage must stop within **5 minutes** (Heilig 1984, Waterhouse 2000) *(p690)*."""
            },
            {
                "title": "10. Must-Draw Diagram: Formocresol Pulpotomy and Fixation Zones",
                "content": """Draw a **primary molar** showing: coronal pulp removed, **formocresol-fixed stumps** at the canal orifices, **ZOE** in the chamber and a **stainless steel crown**; beside it a canal with the **three zones at 7 to 14 days** (acidophilic fixation, pale atrophy, inflammation) above normal pulp. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Buckley's Formocresol (TPD4 Reference, p690)",
                "headers": ["Ingredient", "Percent", "Note"],
                "rows": [
                    ["Cresol", "35", "Introduced by Buckley in 1904"],
                    ["Glycerol", "15", "Vehicle"],
                    ["Formaldehyde", "19", "Fixes protein, prevents autolysis"],
                    ["Water", "31", "Used at 1/5th strength today"]
                ]
            }
        ],
        "must_draw": "Primary molar after formocresol pulpotomy (fixed stumps, ZOE in chamber, stainless steel crown) with the three histological zones at 7 to 14 days: acidophilic fixation, pale atrophy, inflammation over normal pulp.",
        "viva_questions": [
            "Define pulpotomy according to Finn. (Answer: Complete removal of the coronal portion of the dental pulp, followed by placement of a suitable dressing or medicament that will promote healing and preserve vitality of the tooth [TPD4 p689; TOP p348].)",
            "How did the AAPD (1998) define pulpotomy? (Answer: Amputation of the affected, infected coronal portion of the pulp preserving the vitality and function of the remaining radicular pulp [TPD4 p689].)",
            "Classify pulpotomy by treatment objective. (Answer: Devitalization (mummification, cauterization), preservation (minimal devitalization, noninductive), regeneration (inductive, reparative), and nonvital or mortal pulpotomy [TPD4 p690].)",
            "Give the composition of Buckley's formocresol. (Answer: Cresol 35%, glycerol 15%, formaldehyde 19%, water 31% [TPD4 p690].)",
            "Who introduced formocresol? (Answer: Buckley in 1904 [TPD4 p690]; the pulpotomy technique was first advocated by Sweet in 1930 [TOP p349].)",
            "How is 1/5th dilution prepared? (Answer: 3 parts glycerine with 1 part water as diluent; 1 part formocresol to 4 parts diluent, e.g. 30 mL to 120 mL giving 150 mL [TPD4 p690].)",
            "What is the mechanism of action of formocresol? (Answer: Prevents tissue autolysis by reversibly bonding to peptide groups of side chain amino acids without changing protein structure [TPD4 p690].)",
            "What is the current formocresol application time? (Answer: 4 minutes [TPD4 p690]; TOP uses 5 minutes [p351].)",
            "Who proposed the 15 seconds procedure? (Answer: Venham in 1967 [TPD4 p690].)",
            "Describe the zones seen 7 to 14 days after formocresol. (Answer: Broad eosinophilic fixation zone, broad pale-staining atrophy zone, broad inflammatory zone extending apically [TPD4 p690-691; TOP p352].)",
            "What indicates adequate formocresol fixation? (Answer: Brownish discoloration of the pellet and the pulp stump [TPD4 p692].)",
            "Within how many minutes should bleeding stop for pulpotomy? (Answer: Five minutes [TPD4 p690].)",
            "What minimum root length is required for pulpotomy? (Answer: At least 2/3rd of the root length [TPD4 p689; TOP p349].)",
            "How many pulpotomies did Ranly calculate for formocresol to reach a toxic level? (Answer: Over 3000 in the same individual [TPD4 p692].)",
            "What is the modified formocresol pulpotomy? (Answer: Trask 1972, for young permanent molars retained for a short time; the formocresol pellet is sealed permanently [TPD4 p692].)",
            "Whose classification of pulpotomy is followed in the textbook? (Answer: Ranly's [TPD4 p690].)",
            "What clinical success did Fuks and Bimstein report with 1:5 formocresol? (Answer: 94.3% [TPD4 p693].)",
            "Which formocresol series shows the lowest long-term success? (Answer: Mejare 1979, 55% clinical and radiographic at 60 months [TPD4 p693].)",
            "What clinical success does TOP give for formocresol pulpotomy? (Answer: About 95% after 2 years, histological success 70% [TOP p355].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 4: OTHER PULPOTOMY TECHNIQUES
    # ------------------------------------------------------------------
    {
        "id": "pulp_ch54_other_pulpotomy_techniques",
        "title": "Other Pulpotomy Techniques: Two-visit Devitalization, Mortal, Glutaraldehyde, Ferric Sulfate, Laser and Electrosurgical",
        "badge": "15-Mark Essay Model",
        "category": "Pulp Therapy",
        "reading_time": "15 min read",
        "key_points": [
            "Two-visit devitalization pulpotomy uses paraformaldehyde to fix the entire coronal and radicular pulp; the paste is sealed for 1 to 2 weeks (TPD4 Reference, p693; TOP Reference, p351).",
            "Mortal (nonvital) pulpotomy: necrotic coronal pulp removed, radicular pulp treated with beechwood cresol sealed for 1 to 2 weeks; today such teeth are considered for pulpectomy instead (TPD4 p696; TOP p352).",
            "Glutaraldehyde: first suggested by S Gravenmade, introduced by Kopel in 1979; bifunctional cross-linking fixative, 90 percent eliminated in 3 days; 2 to 5% concentration (TPD4 p693-694; TOP p353-354).",
            "Ferric sulfate 15.5% forms a metal-protein clot (Ranly); Fuks 1997: 93% versus formocresol 84% (TPD4 p694).",
            "Laser pulpotomy: diode 810 nm at 3 W, continuous wave, 400 micron fiber, non-contact, not more than 2 to 3 minutes (TPD4 Reference, p695); Nd:YAG at 20 Hz (Ebimara 1985); Liu JF 2006: 97% clinical, 94% radiographic success (TPD4 p695); TOP cites Jeng-fen Liu 1999 with 100% success (TOP p353).",
            "Electrosurgical pulpotomy: hyfrecator at 40% power, electrode 1 to 2 mm above stump, 1 second arc and 5 second cool-down; 99 percent success (TPD4 p695)."
        ],
        "clinical_pearl": "Every alternative to formocresol tries to keep the radicular pulp alive with less chemical insult: glutaraldehyde fixes only a thin surface layer that does not migrate apically, ferric sulfate merely plugs the capillaries, and laser or electrosurgery achieve hemostasis with no chemical at all.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Discuss the alternatives to formocresol pulpotomy in primary teeth.
* **Short Notes (5 Marks each):** (a) Glutaraldehyde pulpotomy and its advantages over formocresol (TOP self-assessment item 7, *TOP Reference, p369*); (b) Mortal pulpotomy (TOP item 8); (c) Electrosurgical pulpotomy; (d) Two-visit devitalization pulpotomy.
* **Brief Answers (2 Marks each):** (1) Concentration of ferric sulfate used; (2) Name the three two-visit devitalizing pastes; (3) Who introduced glutaraldehyde? (4) Laser used for pulpotomy; (5) Electrode distance in electrosurgical pulpotomy.

### Formal Verbatim Definitions
> **Two-visit devitalization pulpotomy:** "This is two-stage procedure involving the use of paraformaldehyde to fix the entire coronal and radicular pulp tissue in two visits." *(TPD4 Reference, p692)*

> **Mortal pulpotomy:** "It is also called nonvital pulpotomy. Ideally, nonvital tooth should be treated by pulpectomy, but sometimes it is impracticable due to non-negotiable root canals and limited patient cooperation, mortal pulpotomy is indicated for such patients." *(TPD4 Reference, p696)*

> **Preservation category (TOP):** "Included in this category are chemicals which induce minimal insult to the tissue. While not capable of initiating an inductive process, they helped to conserve vitality of the radicular pulp." *(TOP Reference, p353)*

> **Electrosurgical pulpotomy (TOP):** "It is a non-chemical devitalization, whereas mummification eliminates pulp infection and vitality with chemical crosslinking and denaturation. Electrocautery carbonizes and heat denatures the pulp and bacterial contamination." *(TOP Reference, p352)*"""
            },
            {
                "title": "2. Classification: Where Each Technique Sits",
                "content": """| Technique | Category | Sittings | Source |
| :--- | :--- | :--- | :--- |
| Electrosurgery | Devitalization (non-chemical) | Single | *TPD4 p690; TOP p348, p352* |
| Laser | Devitalization | Single | *TPD4 p690; TOP p348* |
| Gysi Triopaste, Easlick's paraformaldehyde paste, paraform devitalizing paste | Devitalization | Two stage | *TPD4 p690; TOP p348-349* |
| Glutaraldehyde | Preservation | Single | *TPD4 p690; TOP p349* |
| Ferric sulfate | Preservation | Single | *TPD4 p690; TOP p349* |
| Beechwood cresol (mortal) | Nonvital pulpotomy | Two appointment | *TPD4 p690; TOP p349* |"""
            },
            {
                "title": "3. Governing Principles: Mechanism of Each Agent",
                "content": """### Paraformaldehyde *(TPD4 Reference, p692-693; TOP Reference, p351)*
Formaldehyde gas liberated from paraformaldehyde permeates through the coronal and radicular pulp, fixing the tissues. The medicaments contain some formalin or paraformaldehyde and have a **devitalizing, mummifying and bactericidal** action *(TOP p351)*.

### Glutaraldehyde *(TPD4 Reference, p693-694; TOP Reference, p353-354)*
* First suggested by **S Gravenmade** and introduced by **Kopel in 1979** *(TPD4)*; Kopel (1979) *(TOP)*.
* Kopel suggested that inflamed tissue producing toxic by-products should be **fixed rather than treated with strong disinfectants**; formocresol needed excessive medication and longer interaction, whereas glutaraldehyde has fixative properties with less tissue destruction and is bactericidal *(TPD4 p693)*.
* **Mechanism:** rapid surface fixation of the underlying pulpal tissue; a narrow zone of eosinophilic, stained and compressed fixed tissue directly beneath the application blends into vital normal-appearing tissue apically; with time the fixed zone is replaced by macrophagic action with dense collagenous tissue, so the entire root canal tissue is vital *(TPD4 p693-694)*.
* TOP: initial zone of fixation **does not migrate apically**; adjoining tissue has normal cellular detail; clinical success was high when glutaraldehyde was **not overzealously blotted** from the pellet *(TOP p353)*.
* In vitro: effective antimicrobial activity at **3.125% glutaraldehyde and 0.75% formocresol**; glutaraldehyde less cytotoxic *(TOP p353)*.
* Cytotoxicity of formaldehyde occurs over a **narrow** concentration range little affected by exposure time; glutaraldehyde acts over a **wider** range and needs longer exposure for maximal toxicity *(TOP p353)*.
* **Application in 2 to 5% concentration** was advocated as safe *(TOP p354)*.

### Ferric Sulfate *(TPD4 Reference, p694; TOP Reference, p354)*
* Used as a **15.5 percent** solution, commonly a coagulative and hemostatic retraction agent for crown and bridge impressions; slightly acidic.
* Mechanism still debated: **agglutination of blood proteins** from the reaction of blood with ferric and sulfate ions; agglutinated proteins form plugs that occlude the capillary orifices.
* Proposed as a pulpotomy agent because controlling hemorrhage might minimize inflammation and internal resorption; TOP: a nonaldehyde hemostatic that might prevent problems of clot formation.
* **Ranly:** the metal-protein clot at the pulp stump surface acts as a barrier to irritating components of the sub-base; if true, ferric sulfate may function solely in a passive manner *(TOP)*.

### Laser *(TPD4 Reference, p695; TOP Reference, p353)*
* The use of lasers in pulpotomy was based on their ability of **rapid control of bleeding and coagulation** *(TPD4 Reference, p694)*.
* **Ebimara 1985** reported the effects of Nd:YAG laser on wound healing of amputated pulps, using Nd:YAG at **20 Hz** and placing intermediate restorative material (IRM) paste *(TPD4 Reference, p695)*; the 3rd edition adds that the pulp chamber was completely extirpated first *(TPD Reference, p650)*.
* Many authors have compared various lasers in endodontic use: **CO2, Nd:YAG or diode** *(TPD4 Reference, p695)*.
* Non-pharmacologic hemostatic techniques such as electrosurgery and laser were suggested as more biologically acceptable alternatives to formocresol *(TOP)*.

### Electrosurgery *(TOP Reference, p352-353)*
Non-chemical devitalization: electrocautery carbonizes and heat denatures the pulp and bacterial contamination; it does little to improve on formocresol but uses no chemicals."""
            },
            {
                "title": "4. Indications & Contraindications",
                "content": """### Two-visit Devitalization Pulpotomy *(TPD4 Reference, p692)*
| Indications | Contraindications |
| :--- | :--- |
| Sluggish bleeding at the amputation site that is difficult to control | Nonrestorable tooth |
| Pus in the chamber, but none at the amputation site | Tooth with necrotic pulp |
| Thickening of the PDL | |
| History of pain | |

### Mortal Pulpotomy - Selection Criteria *(TOP Reference, p352)*
* History of spontaneous pain.
* Swelling, redness or soreness of mucosa.
* Tooth mobility.
* Tenderness to percussion.
* Radiographic evidence of pathological root resorption or periradicular bone destruction.
* Pulp at the exposed site does not bleed.

Nowadays a tooth with these criteria is considered for **pulpectomy rather than mortal pulpotomy** *(TOP p352)*. TPD4: indicated when pulpectomy is impracticable because of non-negotiable canals and limited cooperation *(TPD4 p696)*.

### Modified Formocresol *(TPD4 Reference, p692)*
Young permanent molars to be retained only for a short period (Trask 1972)."""
            },
            {
                "title": "5. Armamentarium & Materials: Devitalizing Pastes",
                "content": """### Materials Used for Two-visit Pulpotomy *(TPD4 Reference, p693, table read from page image)*
| Gysi Triopaste | Easlick's paraformaldehyde paste | Paraform devitalizing paste |
| :--- | :--- | :--- |
| Tricresol | Paraformaldehyde | Paraformaldehyde |
| Cresol | Procaine base | Lignocaine |
| Glycerin | Powdered asbestos | Propylene glycol |
| Paraformaldehyde | Petroleum jelly | Carbowax |
| ZOE | | Carmine to color |

### Formulas with Quantities *(TOP Reference, p351, read from page image)*
| Paste | Formula |
| :--- | :--- |
| **Gysi Triopaste** | Tricresol 10 ml; cresol 20 ml; glycerin 4 ml; paraformaldehyde 20 ml *(as printed)*; zinc oxide 60 gm |
| **Easlick's paraformaldehyde paste** | Paraformaldehyde 1 gm; procaine base 0.03 gm; powdered asbestos 0.05 gm; petroleum jelly 125 gm; carmine to colour |
| **Paraform devitalizing paste** | Paraformaldehyde 1 gm; lignocaine 0.06 gm; propylene glycol 0.50 ml; carbowax 1500 1.30 gm; carmine to colour |

**Difference kept:** TOP lists "carmine to colour" under Easlick's paste as well as under paraform devitalizing paste; TPD4 lists it only under paraform devitalizing paste.

### Equipment for Electrosurgery *(TPD4 Reference, p695)*
Hyfrecator plus 7-797 set at **40% power** with the **705A dental electrode** to deliver the electrical arc.

### Lyophilized and Other Agents
See Topic 5 (current concepts)."""
            },
            {
                "title": "6. Step-by-Step Procedures",
                "content": """### A. Two-visit Devitalization Pulpotomy *(TPD4 Reference, p693)*
**First visit:** (1) anesthetize the tooth and isolate with rubber dam; (2) preparation of the cavity; (3) deep caries excavated; (4) enlarge the exposure with round bur; (5) incorporate paraformaldehyde paste into the pellet and place over exposure; (6) seal the tooth for **1 to 2 weeks** so that formaldehyde gas liberated from paraformaldehyde enters coronal and radicular pulp, fixing the tissue.
**Second visit:** (1) pulpotomy under local anesthesia; (2) remove the old cotton pellet and deroof the pulp chamber; (3) clean the cavity with saline and dry with cotton pellet; (4) pulp chamber filled with antiseptic paste and tooth restored.

**TOP technique (p351-352):** First appointment Step I - preparation of instruments and materials, rubber dam isolation, cavity preparation, excavation of deep caries. Step II - when exposure is met, ensure the site is free of debris, ideally enlarge it with a round bur; prepare a pellet **large enough to cover the exposure but small enough to clear the cavity margin**, incorporate the paste and seal for 1 to 2 weeks. Second appointment - pulpotomy under LA, roof removed, cleaned with saline, dried, chamber filled with antiseptic paste and restored. **If the pulp is still vital at the second appointment, repeat the dressing for one more week or do a vital pulpotomy under LA.**

### B. Mortal Pulpotomy *(TPD4 Reference, p696; TOP Reference, p352)*
**First appointment:** necrotic coronal pulp removed; pulp chamber irrigated with saline and dried; infected radicular pulp treated with a strong antiseptic such as **beechwood cresol** (pellet dipped, excess removed by dabbing on sterile cotton, placed over the radicular pulp); seal with temporary cement for **1 to 2 weeks**.
**Second appointment:** remove the dressing; if symptoms persist or the sinus has not resolved, decide to repeat treatment or extract (TOP); if asymptomatic, fill the chamber with an antiseptic paste (TOP: pushed firmly into the canals with cotton pellets); restore with **stainless steel crown**.

### C. Electrosurgical Pulpotomy *(TPD4 Reference, p695)*
1. Rubber dam isolation and administration of local anesthesia.
2. Caries removal with large round slow speed bur.
3. Sterile cotton pellets placed in contact with pulp and pressure applied to obtain hemostasis.
4. Hyfrecator plus 7-797 set at 40% power; the 705A dental electrode delivers the arc.
5. Cotton pellet quickly removed; electrode placed **1 to 2 mm above** the pulpal stump.
6. Arc allowed to bridge the gap to the stump for **1 second**, followed by a **cool-down of 5 seconds**.
7. When properly performed, the stumps appear **dry and completely blackened**.
8. Pulp chamber filled with ZOE placed directly against the stumps.
9. Final restoration placed.
TOP: after amputation the stumps are cauterized, chamber filled with ZOE paste, tooth restored with a stainless steel crown *(TOP p353)*.

### D. Laser Pulpotomy (Figs 54.8A to C) *(TPD4 Reference, p695)*
1. Anesthetize the tooth and apply rubber dam.
2. Remove all caries with burs and open the pulp chamber.
3. Remove coronal pulp with spoon excavators.
4. Use a **diode laser, 810 nm wavelength, set at 3 W of power in continuous wave**, delivered through a **400 micron optical fiber in non-contact mode**.
5. Directly apply the beam on the amputated pulp stumps with all necessary laser precautions.
6. Apply till ablation and hemostasis is achieved, but **not exceeding 2 to 3 minutes**.
7. Place the IRM paste and restoration.
8. Seal with SSC.

### E. Ferric Sulfate and Glutaraldehyde
* **Ferric sulfate (Figs 54.7A to C):** the methods are similar to formocresol pulpotomy, with the only difference in the agent used *(TPD4 Reference, p694)*.
* **Glutaraldehyde:** the source pages give no separate stepwise box; the vital pulpotomy sequence is followed and the pellet is not overzealously blotted *(TOP Reference, p353)*."""
            },
            {
                "title": "7. Outcomes, Success Rates and Failures",
                "content": """### Advantages of Glutaraldehyde over Formocresol *(TPD4 Reference, p693-694)*
* Bifunctional reagent forming strong intra and intermolecular protein bonds - superior fixation by cross linkage.
* Excellent antimicrobial.
* Superior fixative properties, self-limiting penetration.
* Causes less necrosis of pulpal tissue and less dystrophic calcification in canals.
* Less toxicity; does not perfuse through the pulp to the apex; less systemic distribution.
* Low tissue binding, readily metabolized, eliminated in urine and expired in gases - **90 percent gone in 3 days**.
* Less mutagenicity and antigenicity.
TOP adds: low antigenicity, low toxicity and **elimination of cresol** *(TOP p353)*.

### Clinical Studies with Glutaraldehyde (Table 8.8) *(TOP Reference, p353)*
| Investigator | Clinical % | Radiographic % | Months |
| :--- | :--- | :--- | :--- |
| Guillana (1989) | 96 | 96 | 12 |
| Prakash et al (1989) | 100 | 100 | 6 |
| Fuks et al (1991) | 96 | 82 | 25 |
| Garcia Godoy (1991) | 100 | 98 | 42 |
| Tsai et al (1993) | 98 | 78.7 | 36 |
| Alacam (1996) | 96 | 92 | 12 |

### Research Studies Using Glutaraldehyde *(TPD4 Reference, p694)*
* **Garcia-Godoy:** 2% buffered glutaraldehyde in children, clinically and radiographically successful **98%** of the time.
* **Fuks et al.:** 2% buffered glutaraldehyde in primary molars, successful **94% after six months**; the rate then decreased to **90% after 12 months**.
* **Davis et al.:** histology of 5% buffered glutaraldehyde against 2% diluted formocresol: less penetration; only mild inflammation, confined to the middle third of the radicular tissue, with limited necrosis; apical tissue still vital in **78%** of cases.

### Success Rate of Glutaraldehyde Pulpotomies *(TPD4 Reference, p694)*
| Author | Observation time | Clinical success % | Radiographic success % |
| :--- | :--- | :--- | :--- |
| Kopel et al. (1980) | 0-12 months | 100 | - |
| Garcia-Godoy (1985) | 48 months | 98 | - |
| Tsai et al. (1993) | 36 months | 98 | 79 |
| Havale et al. (2013) | 12 months | 100 | 83 |

*Garcia-Godoy: 48 months in this table; the title of the paper in the reference list says 42 months, as does TOP Table 8.8 (p353). Both values kept.*

### Ferric Sulfate Success *(TPD4 Reference, p694)*
| Study | Ferric sulfate | Formocresol |
| :--- | :--- | :--- |
| Fuks (1997) | 93% | 84% |
| Smith (2000) | Clinical 99%, radiographic 74% | - |
| Markovic et al. (2005) | 89% | 91% |

### Success Rate of Ferric Sulfate Pulpotomies *(TPD4 Reference, p694)*
| Author | Observation time | Clinical success % | Radiographic success % |
| :--- | :--- | :--- | :--- |
| Fei et al. (1990) | 12 months | 100 | 97 |
| Papagiannoulis et al. (2002) | 36 months | 90 | 74 |
| Yadav et al. (2014) | 9 months | 86 | 80 |
| Yildiz and Tosun (2014) | 30 months | 95 | 85 |

### Recent Comparisons *(TPD4 Reference, p702)*
* **Erdem AP et al. (2011):** MTA and ferric sulfate showed results comparable to formocresol and can be used as alternatives.
* **Alam F et al. (2013):** dilute formocresol and ferric sulfate in 60 primary molars after 3 and 5 months had similar outcomes, but ferric sulfate, being nontoxic, can be used as an alternative.
* **Gupta G et al. (2015):** laser, ferric sulfate and electrosurgical pulpotomy over 12 months; laser is an effective alternative to conventional techniques.

### Laser and Electrosurgery Success - Two Books Differ
| Technique | TPD4 Reference | TOP Reference |
| :--- | :--- | :--- |
| Laser (Nd:YAG) | Liu JF (2006): clinical 97%, radiographic 94% versus formocresol 85% and 78% (p695) | Jeng-fen Liu et al 1999: 100% success, only one tooth with internal resorption at 6 months (p353) |
| Electrosurgery | **Mark** was the first US dentist routinely to perform it in **1993**, 99 percent success in primary molars (p695) | Credited to **Mack and Dean, 1993** (p352) |

### Failure Points
| Error | Result | Prevention |
| :--- | :--- | :--- |
| Devitalizing pellet overlapping cavity margin | Leakage of paste onto gingiva | Pellet small enough to clear the margin (TOP p351) |
| Pulp still vital at second visit | Painful pulpotomy | Repeat dressing one more week or vital pulpotomy under LA (TOP p352) |
| Persistent symptoms after mortal pulpotomy | Spread of infection | Repeat treatment or extract (TOP p352) |
| Glutaraldehyde pellet blotted dry | Lower success | Do not overzealously blot (TOP p353) |"""
            },
            {
                "title": "8. Comparison Tables",
                "content": """### Glutaraldehyde versus Formocresol *(TPD4 Reference, p693-694; TOP Reference, p353, p355)*
| Feature | Formocresol | Glutaraldehyde |
| :--- | :--- | :--- |
| Fixation | Reversible protein binding; zones migrate apically | Bifunctional cross-linkage; fixed zone does not migrate apically |
| Penetration | Perfuses to apex; systemic distribution | Self-limiting; less systemic distribution |
| Elimination | - | 90 percent gone in 3 days |
| Cytotoxic range | Narrow concentration range | Wider range, longer exposure needed |
| Antimicrobial concentration in vitro | 0.75% | 3.125% |
| Clinical success (TOP Table 8.9) | About 95% after 2 years | 98-100% |
| Cresol | Contains cresol | Eliminates cresol |

### Two-visit Devitalization versus Mortal Pulpotomy
| Feature | Two-visit devitalization | Mortal pulpotomy |
| :--- | :--- | :--- |
| Pulp status | Vital but sluggish bleeding / pus in chamber | Nonvital, necrotic |
| Agent | Paraformaldehyde paste | Beechwood cresol |
| Seal | 1 to 2 weeks | 1 to 2 weeks |
| Current view | Two-stage devitalization | Pulpectomy preferred now |"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Gysi Triopaste, Easlick's, paraform devitalizing paste** - the three two-visit pastes *(TPD4 p693)*.
* **Seal time** for paraformaldehyde and beechwood cresol: **1 to 2 weeks** *(TPD4 p693, p696)*.
* **Glutaraldehyde:** Gravenmade suggested, Kopel 1979 introduced; 2 to 5%; 90% gone in 3 days *(TPD4 p693-694; TOP p354)*.
* **Ferric sulfate:** 15.5%; metal-protein clot (Ranly) *(TPD4 p694)*.
* **Laser settings:** diode 810 nm, 3 W, continuous wave, 400 micron fiber, non-contact, 2 to 3 minutes at most *(TPD4 p695)*.
* **Electrosurgery:** 40% power, 705A electrode, 1-2 mm above stump, 1 s arc, 5 s cool-down; stumps dry and black *(TPD4 p695)*.
* **Laser:** Nd:YAG, 20 Hz, Ebimara 1985 *(TPD4 p695)*.
* **Catch question:** Which category is electrosurgery? Devitalization - non-chemical *(TOP p352)*."""
            },
            {
                "title": "10. Must-Draw Diagram: Pulpotomy Agent Decision Map",
                "content": """Draw a **flowchart from the amputated pulp stump** to the three categories: **devitalization** (formocresol, electrosurgery, laser; two stage pastes), **preservation** (glutaraldehyde, ferric sulfate, ZOE), **regeneration** (Ca(OH)2, MTA, BMP), and **mortal pulpotomy** (beechwood cresol) for nonvital teeth, with the key number for each agent. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Glutaraldehyde versus Formocresol Pulpotomy",
                "headers": ["Feature", "Formocresol", "Glutaraldehyde"],
                "rows": [
                    ["Fixation", "Reversible; zones move apically", "Cross-linking; fixed zone stays superficial"],
                    ["Systemic spread", "Found in PDL, bone, dentine, urine (Myers 1978)", "Less; 90 percent eliminated in 3 days"],
                    ["Clinical success (TOP Table 8.9)", "About 95% at 2 years", "98-100%"],
                    ["Concentration", "1/5th Buckley's", "2 to 5%"]
                ]
            }
        ],
        "must_draw": "Flowchart from the amputated pulp stump to devitalization (formocresol, electrosurgery, laser, two-stage pastes), preservation (glutaraldehyde, ferric sulfate, ZOE), regeneration (Ca(OH)2, MTA, BMP) and mortal pulpotomy (beechwood cresol), each with its key number.",
        "viva_questions": [
            "Name the three pastes used for two-visit devitalization pulpotomy. (Answer: Gysi Triopaste, Easlick's paraformaldehyde paste and paraform devitalizing paste [TPD4 p693].)",
            "For how long is the paraformaldehyde paste sealed? (Answer: 1 to 2 weeks [TPD4 p693; TOP p351].)",
            "Give two indications for two-visit devitalization pulpotomy. (Answer: Sluggish bleeding at the amputation site difficult to control; pus in the chamber but none at the amputation site; thickened PDL; history of pain [TPD4 p692].)",
            "What should be done if the pulp is still vital at the second appointment of devitalization? (Answer: Repeat the dressing for one more week or do a vital pulpotomy under LA [TOP p352].)",
            "Which antiseptic is used in mortal pulpotomy? (Answer: Beechwood cresol [TPD4 p696; TOP p352].)",
            "Who introduced glutaraldehyde for pulpotomy? (Answer: First suggested by S Gravenmade and introduced by Kopel in 1979 [TPD4 p693].)",
            "What concentration of glutaraldehyde is advocated? (Answer: 2 to 5% [TOP p354].)",
            "How fast is glutaraldehyde eliminated? (Answer: 90 percent gone in 3 days via urine and expired gases [TPD4 p694].)",
            "What concentration of ferric sulfate is used? (Answer: 15.5 percent [TPD4 p694].)",
            "What is Ranly's explanation of ferric sulfate action? (Answer: A metal-protein clot at the pulp stump surface acts as a barrier to irritating components of the sub-base [TPD4 p694; TOP p354].)",
            "What did Fuks (1997) report for ferric sulfate? (Answer: 93 percent versus 84 percent for formocresol [TPD4 p694].)",
            "Give the electrosurgical pulpotomy settings. (Answer: Hyfrecator plus 7-797 at 40% power, 705A electrode 1 to 2 mm above the stump, 1 second arc and 5 second cool-down [TPD4 p695].)",
            "How do stumps look after correct electrosurgery? (Answer: Dry and completely blackened [TPD4 p695].)",
            "Which laser and frequency did Ebimara use? (Answer: Nd:YAG at 20 Hz, 1985 [TPD4 p695].)",
            "Give the diode laser settings for pulpotomy. (Answer: 810 nm, 3 W, continuous wave, 400 micron fiber in non-contact mode, not exceeding 2 to 3 minutes, then IRM and SSC [TPD4 p695].)",
            "How does the ferric sulfate technique differ from formocresol pulpotomy? (Answer: Only in the agent used; the method is similar [TPD4 p694].)",
            "What did Davis et al. show histologically with 5% glutaraldehyde? (Answer: Less penetration than formocresol, mild inflammation confined to the middle third, and vital apical tissue in 78% of cases [TPD4 p694].)",
            "Why is electrosurgery called non-chemical devitalization? (Answer: Electrocautery carbonizes and heat denatures the pulp without chemical crosslinking [TOP p352].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 5: CURRENT CONCEPTS, CVEK, APEXOGENESIS
    # ------------------------------------------------------------------
    {
        "id": "pulp_ch54_current_concepts_cvek_apexogenesis",
        "title": "Current Concepts in Pulpotomy (MTA, Lyophilized Platelet, Enamel Matrix Derivative), Cvek's Pulpotomy and Apexogenesis",
        "badge": "15-Mark Essay Model",
        "category": "Pulp Therapy",
        "reading_time": "15 min read",
        "key_points": [
            "MTA: Torabinejad 1995; tricalcium aluminate, tricalcium silicate, silicate oxide, tricalcium oxide, bismuth oxide for radio-opacity; initial pH 10.2, set pH 12.5; compressive strength 70 MPa; setting 4 hours (TPD4 Reference, p697).",
            "MTA is applied to the radicular pulp surface with a margin of not less than 1 mm beyond the pulp-dentin interface, covered with wet cotton to set, then IRM and SSC (TPD4 Reference, p697).",
            "MTA pulpotomy trials: Cuisia 2001 (clinical 97% vs 93% FC; radiographic 93% vs 77%); Agamy 2004 (100% MTA vs 90% FC) (TPD4 Reference, p697-698).",
            "Lyophilized freeze dried platelet preparation contains TGF, PDGF, BMPs and IGF; Kalaskar and Damle (2004) reported 100 percent success (TPD4 Reference, p698).",
            "Enamel matrix derivative (Emdogain) is bioinductive; emdogain gel placed on stumps after 35% phosphoric acid etch (TPD4 Reference, p699).",
            "Cvek's pulpotomy (Mejare and Cvek 1978) is a calcium hydroxide partial pulpotomy for young permanent teeth with incomplete root closure (TPD4 Reference, p695).",
            "Apexogenesis: treatment of a vital pulp by capping or pulpotomy to permit continued root growth and closure of the open apex (TPD4 Reference, p701).",
            "AAPD: partial pulpotomy removes pulp to 1 mm to 3 mm; Cvek pulpotomy for traumatic exposures 4 mm or less, possible up to 9 days; calcium silicate at least 1.5 mm thick (AAPD Guideline, p6)."
        ],
        "clinical_pearl": "In a young permanent incisor with an open apex, the living pulp is what finishes the root: keep it alive with a Cvek partial pulpotomy or apexogenesis, and the root keeps lengthening and its walls keep thickening - something no root filling can achieve.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe the newer materials used for pulpotomy (Textbook questionnaire item 7, *TPD4 Reference, p703*) and discuss apexogenesis.
* **Short Notes (5 Marks each):** (a) Mineral trioxide aggregate (questionnaire item 8); (b) Cvek's pulpotomy (questionnaire item 4); (c) Apexogenesis.
* **Brief Answers (2 Marks each):** (1) pH of MTA before and after setting; (2) Growth factors in lyophilized platelet preparation; (3) Who proposed Cvek's pulpotomy? (4) Depth of partial pulpotomy; (5) Define apexogenesis.

### Formal Verbatim Definitions
> **Apexogenesis (TPD4):** "It is defined as the treatment of a vital pulp by capping or pulpotomy in order to permit continued growth of the root and closure of the open apex." *(TPD4 Reference, p701)*

> **Apexogenesis (TOP, Table 8.13):** "It is the physiologic process of root development in vital infected tooth." *(TOP Reference, p364)*

> **Apexogenesis (AAPD Guideline):** "Apexogenesis is a histological term used to describe the continued physiologic development and formation of the root's apex." *(AAPD Guideline, p5)*

> **Cvek's pulpotomy:** "This is also called as calcium hydroxide pulpotomy or young permanent partial pulpotomy." *(TPD4 Reference, p695)*

> **Partial pulpotomy for traumatic exposures (AAPD Guideline):** "The partial pulpotomy is a procedure in which the inflamed pulp tissue beneath a traumatic exposure that is 4 mm or less is removed to a depth of 1 mm to -3 mm or more to reach the deeper healthy tissue." *(AAPD Guideline, p6, as printed)*

> **Complete pulpotomy (AAPD Guideline):** "A complete or traditional pulpotomy involves complete surgical removal of the coronal vital pulp tissue followed by placement of a biologically acceptable material in the pulp chamber and restoration of the tooth." *(AAPD Guideline, p6)*"""
            },
            {
                "title": "2. Classification: Current Pulpotomy Agents and Vital Pulp Therapies for Immature Teeth",
                "content": """### Current Concepts in Pulpotomy *(TPD4 Reference, p696-701)*
1. Portland cement.
2. Mineral trioxide aggregate (MTA).
3. Nanohydroxyapatite and bone morphogenic protein.
4. Calcium-enriched mixture.
5. Allium sativum oil.
6. Lyophilized freeze dried platelet with calcium hydroxide.
7. Enamel matrix derivative.
8. Propolis.
9. Ankaferd blood stopper.
10. Platelet-rich plasma.
11. Pulpotec.
12. Calcium phosphate cement.
13. Biodentine.

MTA, lyophilized platelet and enamel matrix derivative are covered here; the others are in the next topic. The 3rd edition listed only these three *(TPD Reference, p651-653)*.
(Points to remember: current newer materials are MTA, lyophilized platelet and enamel matrix derivatives - *TPD4 p703*.)

### Vital Pulp Therapy for Immature Permanent Teeth *(AAPD Guideline, p1, p5-6)*
| Pulp diagnosis | Therapy |
| :--- | :--- |
| Normal pulp or reversible pulpitis | Protective liner, indirect pulp treatment, direct pulp cap, partial pulpotomy, complete pulpotomy |
| Nonvital | Conventional root canal treatment, apexification, regenerative endodontics |

AAPD: formation of the apex in vital young permanent teeth is achieved by IPT, direct pulp capping, partial pulpotomy for carious and traumatic exposures; revascularization may be considered for nonvital immature teeth *(AAPD Guideline, p5)*."""
            },
            {
                "title": "3. Governing Principles: MTA, Growth Factors, EMD and Rationale of Apexogenesis",
                "content": """### Mineral Trioxide Aggregate *(TPD4 Reference, p697)*
* **Torabinejad** described the physical and chemical properties of MTA in **1995**.
* Ash coloured powder of fine hydrophilic particles of **tricalcium aluminate, tricalcium silicate, silicate oxide, tricalcium oxide**, with **bismuth oxide** added for radio-opacity.
* Hydration gives a colloidal gel of calcium oxide crystals in an amorphous structure that solidifies into a hard structure in **less than three hours** *(p697)*; the text also states **setting time of cement is 4 hours** *(p697)* - both printed values kept.
* **Table 54.1** gives MTA (ProRoot) an initial setting time of **70 minutes** and a final setting time of **175 minutes** *(TPD4 Reference, p701)*; this fits "less than 3 hours" rather than 4 hours.
* Compressive strength equal to zinc oxide eugenol with polymer reinforcement [IRM]; **70 MPa**, comparable with IRM.
* Commercially available as **ProRoot MTA** (Dentsply Tulsa Dental, Tulsa, Okla) *(TPD Reference, p651)*.
* Properties: biocompatible; **sealing ability better than amalgam or ZOE**; **initial pH 10.2, set pH 12.5**; low cytotoxicity - minimal inflammation if extended beyond the apex.
* Induces hard tissue and promotes rapid cell growth.
* **Torabinejad et al.:** antibacterial effect on some facultative bacteria but **no effect on strict anaerobes**; less than Ca(OH)2 pastes; high ability to resist microbial penetration.
* Its use as a pulpotomy agent was doubted because the hard tissue barrier might **deflect the permanent tooth bud** near exfoliation, but recent studies show MTA succeeds as a pulpotomy agent (Figs 54.10A and B).

### Lyophilized Freeze Dried Platelet *(TPD4 Reference, p698)*
* Signalling proteins directly involved in regulation of cell proliferation, migration and extracellular matrix production in the pulp.
* Contains **transforming growth factor (TGF), platelet derived growth factor (PDGF), bone morphogenetic proteins (BMPs), insulin growth factor (IGF)**.
* Used in oral and maxillofacial reconstruction, implant procedures and periodontal regeneration.
* Animal and human studies: these proteins stimulate differentiated pulp cells to become odontoblasts and deposit a layer of cementum *(as printed)*.

### Enamel Matrix Derivative *(TPD4 Reference, p699)*
* Obtained from embryonic enamel; amelogenin stimulates PDL cell proliferation sooner than gingival fibroblasts and bone cells in vitro.
* EMD-induced processes mimic parts of normal odontogenesis; proteins participate in reciprocal ectodermal-mesenchymal signalling; amelogenin is suggested to participate in odontoblast differentiation and predentin formation.
* **Emdogain gel (Straumann, Switzerland)** used successfully for pulpotomies in uninfected teeth in animal studies.
* Acts as a signal for mesenchymal cell differentiation, maturation and biomineralization; forms a stable extracellular matrix; bioinductive and compatible with vital tissue; good healing potential and induces dentin formation.
* **Nakamura et al.:** exposure of a pulp wound to EMD gives a process resembling classic wound healing - rapid fibrodentin matrix formation and reparative dentinogenesis; reparative dentin islands; new dentin starting at a distance from the amputation site; marked angiogenesis in deeper pulp; a web of odontoblast-like cells growing toward the chamber walls forming a dentin bridge; hard tissue resembling **osteodentin early and secondary dentin later**.
* **Jumana et al.:** clinical success of **93%** using emdogain for pulpotomy *(TPD4 Reference, p699)*.

### Rationale
* **Cvek's pulpotomy:** to preserve vitality of radicular pulp and allow for normal root closure *(TPD4 p696)*.
* **Apexogenesis:** maintenance of integrity of the radicular pulp tissue to allow for continued root growth *(TPD4 p701)*.
* AAPD: a vital pulp in immature roots is integral to continue apexogenesis; long-term retention needs a favourable crown/root ratio and dentinal walls thick enough to withstand function *(AAPD Guideline, p1)*."""
            },
            {
                "title": "4. Indications & Contraindications",
                "content": """### Cvek's Pulpotomy *(TPD4 Reference, p695)*
Indicated in young permanent teeth where the pulp is exposed by mechanical or bacterial means and the remaining radicular tissue is judged vital by clinical and radiographic criteria whereas **root closure is not complete**.

### Apexogenesis *(TPD4 Reference, p701)*
| Indications | Contraindications |
| :--- | :--- |
| Traumatized or pulpally involved vital permanent tooth with incompletely formed root apex | Evidence that the radicular pulp has undergone degenerative changes |
| No history of spontaneous pain | Purulent drainage |
| No sensitivity on percussion | History of prolonged pain |
| No hemorrhage *(as printed)* | Necrotic debris in canal |
| Normal radiographic appearance | Periapical radiolucency |

TOP Table 8.13: normal pulp or pulp with minimal inflammation present - completely (direct pulp capping) or in the radicular portion (pulpotomy) *(TOP Reference, p364)*.

### AAPD Guideline Indications *(AAPD Guideline, p6)*
* **Partial pulpotomy, carious:** young permanent tooth with a carious exposure in which bleeding is controlled within several minutes; vital, normal pulp or reversible pulpitis.
* **Partial pulpotomy, traumatic (Cvek):** vital, traumatically exposed young permanent tooth, especially with an incompletely formed apex.
* **Complete pulpotomy:** immature permanent teeth with cariously exposed pulp to allow apexogenesis; also an emergency procedure until definitive root canal treatment; viable for immature teeth with irreversible pulpitis, **91% success at 24 months**."""
            },
            {
                "title": "5. Armamentarium & Materials",
                "content": """| Material | Detail | Source |
| :--- | :--- | :--- |
| ProRoot MTA | Dentsply Tulsa Dental; ash coloured powder | *TPD4 p697; TPD p651* |
| Lyophilized freeze dried platelet preparation | TGF, PDGF, BMPs, IGF; placed over stumps, covered by thick ZOE | *TPD4 p698-699* |
| Emdogain gel | Straumann, Switzerland; from a 0.3-011 syringe *(as printed)* | *TPD4 p699* |
| 35% phosphoric acid gel and primer | Etching before Emdogain | *TPD4 p699* |
| Light cured glass ionomer cement | Restoration over Emdogain; GIC over lyophilized preparation | *TPD4 p699* |
| Calcium hydroxide | Cvek's pulpotomy and apexogenesis | *TPD4 p695, p701* |
| Amalgam | Permanent restoration after Cvek's pulpotomy | *TPD4 p695* |
| Calcium silicate cement (at least 1.5 mm thick) + light-cured RMGI | AAPD partial pulpotomy | *AAPD p6* |
| Nonstaining calcium silicates (without bismuth) | When esthetics are a concern; light and gray MTA may discolour | *AAPD p6* |"""
            },
            {
                "title": "6. Step-by-Step Procedures",
                "content": """### A. Pulpotomy with Lyophilized Freeze Dried Platelet *(TPD4 Reference, p699)*
1. Local anesthesia.
2. Teeth isolated using rubber dam.
3. Cavity outline established.
4. Caries excavated with a spoon excavator.
5. Pulp chamber entered and roof removed.
6. Coronal pulp amputation with spoon excavator.
7. Chamber irrigated with normal saline.
8. Hemorrhage controlled with a sterile pledget of moist cotton under pressure.
9. After control of hemorrhage **within five minutes**, the lyophilized preparation was placed over the pulp stump and gently packed with a sterile pledget of moist cotton.
10. A thick mix of ZOE cement placed over the preparation to seal the chamber.
11. Teeth restored with glass ionomer cement *(this last step is in the 3rd edition only, TPD Reference, p653)*.

### B. Enamel Matrix Derivative Pulpotomy *(TPD4 Reference, p699)*
1. Local anesthesia; rubber dam isolation; cavity outline established.
2. Pulp chamber entered and roof removed; coronal pulp amputated with spoon excavator.
3. Chamber irrigated with normal saline; hemorrhage controlled with moist cotton under pressure.
4. Teeth acid etched (**35% phosphoric acid gel**) and primed.
5. Cotton pellet removed; amputated stumps covered with **emdogain gel** from a 0.3-011 syringe.
6. **Light cured glass ionomer cement** applied as the restorative material.

### C. Cvek's Pulpotomy (Figs 54.9A to E) *(TPD4 Reference, p696)*
1. Anesthetize the tooth and isolate with rubber dam.
2. All carious material removed with excavators or slow speed round bur.
3. Coronal pulp removed, to perform a pulpotomy.
4. After arrest of the hemorrhage, Ca(OH)2 is applied to the exposed pulp, ensuring that **there is no blood clot**.
5. The cavity is sealed with temporary restorative material.
6. The tooth should remain symptom free at recall and the radiograph should show a **secondary dentine bridge**.
7. Permanent restoration with **amalgam**.

**Fig. 54.9 (what is removed):** below the caries lie **Zone 1 - microabscess (necrosis and inflammation)**, **Zone 2 - inflammation** and **Zone 3 - normal pulp**. The preparation is extended through the diseased zones to the normal pulp, Ca(OH)2 is placed on the partially amputated pulp, and the restoration must give a **bacteria-tight seal** *(TPD4 Reference, p696)*.

### D. Apexogenesis (Figs 54.11A to C) *(TPD4 Reference, p702)*
1. Application of rubber dam following local anesthesia.
2. Remove all carious tooth structure and open up the pulp chamber.
3. Remove coronal pulp tissue with excavators, taking care to prevent damage to radicular pulp.
4. Rinse residual debris and control hemorrhage with a moist cotton pellet over the amputated pulp.
5. Ca(OH)2 mixture placed over the pulp stumps, followed by temporary restoration.
6. Follow-up radiographs taken periodically to check root development.
7. **Once root development is complete, conventional root canal treatment is done.**
Figs 54.11A to C: traumatic injury to young permanent teeth; Ca(OH)2 apexogenesis; continued root growth with maintenance of vitality.

### E. MTA Pulpotomy (Figs 54.10A and B) *(TPD4 Reference, p697)*
1. Anesthetize the tooth and apply rubber dam.
2. Remove all caries with burs and open the pulp chamber.
3. Remove coronal pulp with spoon excavators.
4. Using moistened cotton pellets and moderate pressure, achieve pulp hemostasis.
5. Apply MTA paste to cover the exposed radicular pulp surface and a **margin of not less than 1 mm beyond the pulp-dentin interface**.
6. Apply **wet cotton** to help the MTA set.
7. Seal with ZOE (IRM or other fortified ZOE).
8. Restore with SSC using glass ionomer cement.

### F. AAPD Partial Pulpotomy Technique *(AAPD Guideline, p6)*
* Remove inflamed pulp beneath the exposure to a depth of **1 mm to 3 mm** or deeper; control bleeding with irrigation and a pellet moistened with sodium hypochlorite.
* Cover with Ca(OH)2 or MTA; calcium silicate **at least 1.5 mm thick** over the exposure and surrounding dentin, then light-cured resin-modified glass ionomer, then a sealing restoration.
* Cvek pulpotomy may be completed **up to 9 days** after an exposure.
* Irrigants should come from a single-use syringe (sterile water, saline or NaOCl), never from dental unit water lines *(p3)*."""
            },
            {
                "title": "7. Outcomes, Success Rates & Complications",
                "content": """### MTA and Other Current Agents - Trials *(TPD4 Reference, p697-698)*
| Study | Finding |
| :--- | :--- |
| Cuisia et al. (2001), 60 molars | Clinical success 93% formocresol vs 97% MTA; radiographic 77% formocresol vs 93% MTA |
| Agamy et al. (2004), 72 molars of 24 children | Gray MTA, white MTA and formocresol: 100% clinical and radiographic success with MTA, 90% with formocresol |
| Kalaskar R and Damle SG (2004) | Lyophilized freeze dried platelet with Ca(OH)2: 100 percent success |
| Naik and Hegde (2005) | 100 percent clinical and radiographic success with both formocresol and MTA |
| Godhi B et al. (2011) | MTA more successful than formocresol in primary molar pulpotomy |
| Sonmez et al. (four agents, 2 years, examined every 6 months) | 76.9% formocresol, 73.3% ferric sulfate, 46.1% Ca(OH)2, 66.6% MTA |
| Shirvani A et al. (meta-analysis of randomized trials) | MTA is more effective than formocresol |
| Yildiz E et al. (2014), 30 months | Clinical: formocresol 100%, ferric sulfate 95.2%, MTA 96.4%, Ca(OH)2 85%. Radiographic: MTA highest (96.4%), Ca(OH)2 lowest (85%) *(p702)* |
| Jumana et al. | Emdogain: 93% clinical success *(p699)* |

**Evidence differs, all kept:** in the trial of Sonmez et al. formocresol did better than MTA, while Cuisia, Agamy, Godhi and the meta-analysis of Shirvani favour MTA.

### Success Rate of MTA Pulpotomies *(TPD4 Reference, p698)*
| Author | Observation time | Clinical success % | Radiographic success % |
| :--- | :--- | :--- | :--- |
| Agamy et al. (2004) | 12 months | 100 | 100 |
| Holan et al. (2005) | 74 months | 97 | 97 |
| Subramaniam et al. (2009) | 24 months | 100 | 95 |
| Hugar and Deshpande (2010) | 36 months | 100 | 100 |
| Olatosi et al. (2015) | 12 months | 100 | 96 |

### AAPD Success Figures *(AAPD Guideline, p6)*
| Procedure | Figure |
| :--- | :--- |
| Partial pulpotomy, carious - Ca(OH)2 | 85% long-term success |
| Partial pulpotomy, carious - calcium silicate | Approaching 93% |
| Partial pulpotomy vs complete pulpotomy and DPC for traumatic exposure | 89% and 43% respectively *(as printed)* |
| Complete pulpotomy, immature teeth with irreversible pulpitis | 91% at 24 months |
| Complete pulpotomy, symptomatic irreversible pulpitis | Higher success when hemostasis achieved in 6 minutes or less |

### Complications and Cautions
* MTA barrier might deflect the permanent tooth bud near exfoliation (concern raised, later studies favourable) *(TPD4 p697)*.
* Light and gray MTA may cause tooth discoloration; use nonstaining calcium silicates when esthetics matter *(AAPD p6)*.
* Apexogenesis contraindicated once the radicular pulp has degenerated, with pus, prolonged pain, necrotic debris or periapical radiolucency *(TPD4 p701)*.
* Objectives of partial pulpotomy: remaining pulp vital; no sensitivity, pain or swelling; no internal or external resorption, abnormal canal calcification or periapical radiolucency; continued root development *(AAPD p6)*."""
            },
            {
                "title": "8. Comparison Tables",
                "content": """### Apexogenesis versus Apexification (Table 8.13) *(TOP Reference, p364; TPD4 Reference, p701, p715)*
| Feature | Apexogenesis | Apexification |
| :--- | :--- | :--- |
| Definition | Physiologic process of root development in vital infected tooth (TOP) / treatment of a vital pulp by capping or pulpotomy to permit continued root growth (TPD4) | Method of inducing development of the root apex in an immature pulpless tooth by osteocementum or other bone like tissue |
| Pulp | Normal or minimal inflammation, completely (DPC) or radicular portion (pulpotomy) | No normal pulp; irreversible pulpal necrosis |
| Root development | Normal root end development | Normal development rare; more commonly a calcific barrier forms |
| Material | Ca(OH)2 over vital stumps | Ca(OH)2 or MTA in the canal |
| Completion | RCT once root development complete | RCT after apical barrier verified |

### MTA versus Formocresol Pulpotomy *(TPD4 Reference, p697)*
| Feature | MTA | Formocresol |
| :--- | :--- | :--- |
| Category | Regeneration (inductive) | Devitalization |
| Cuisia 2001 clinical / radiographic | 97% / 93% | 93% / 77% |
| Agamy 2004 | 100% | 90% |
| Concern | Barrier may deflect successor (doubted) | Toxicity, systemic distribution |"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **MTA:** Torabinejad 1995; pH 10.2 to 12.5; 70 MPa; 4 hours setting (Table 54.1: 175 minutes final, p701); bismuth oxide for radio-opacity *(TPD4 p697)*.
* **MTA antibacterial:** acts on some facultative bacteria, not on strict anaerobes *(p697)*.
* **Lyophilized platelet:** TGF, PDGF, BMPs, IGF; Kalaskar and Damle 2004 - 100% *(p698)*.
* **Emdogain:** Straumann; 35% phosphoric acid etch before application *(p699)*.
* **Cvek's pulpotomy:** Mejare and Cvek 1978; Ca(OH)2 partial pulpotomy; restored with amalgam *(p695)*.
* **MTA technique:** margin at least 1 mm beyond the pulp-dentin interface, wet cotton, IRM, SSC *(TPD4 p697)*.
* **AAPD Cvek:** exposure 4 mm or less, depth 1 to 3 mm, up to 9 days, calcium silicate 1.5 mm thick *(AAPD p6)*.
* **Catch question:** After apexogenesis, when is RCT done? Once root development is complete *(TPD4 p702)*."""
            },
            {
                "title": "10. Must-Draw Diagram: Cvek's Partial Pulpotomy and Apexogenesis",
                "content": """Draw a **young permanent incisor with an open apex** showing a **complicated crown fracture**, the **2 mm (1 to 3 mm) shallow pulpotomy** under the exposure, **Ca(OH)2 or MTA** dressing, a **dentin bridge** forming, and the **root continuing to lengthen and the apex closing** on follow-up. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Apexogenesis versus Apexification (TOP Table 8.13)",
                "headers": ["Feature", "Apexogenesis", "Apexification"],
                "rows": [
                    ["Pulp", "Vital, minimal inflammation", "Necrotic (pulpless)"],
                    ["Procedure", "Direct pulp capping or pulpotomy", "Canal debrided and filled with Ca(OH)2 or MTA"],
                    ["Result", "Normal root end development", "Calcific barrier more commonly; normal development rare"],
                    ["Tissue formed", "Root dentin with continued growth", "Osteocementum or other bone like tissue"]
                ]
            }
        ],
        "must_draw": "Young permanent incisor with open apex and complicated crown fracture: shallow 1 to 3 mm partial pulpotomy, Ca(OH)2 or MTA dressing, dentin bridge, and the root lengthening with apex closing on follow-up.",
        "viva_questions": [
            "Who described the properties of MTA and when? (Answer: Torabinejad in 1995 [TPD4 p697].)",
            "What are the components of MTA? (Answer: Tricalcium aluminate, tricalcium silicate, silicate oxide, tricalcium oxide, with bismuth oxide for radio-opacity [TPD4 p697].)",
            "What is the pH of MTA? (Answer: Initial 10.2, set 12.5 [TPD4 p697].)",
            "What is the compressive strength of MTA? (Answer: 70 MPa, comparable with IRM [TPD4 p697].)",
            "Against which bacteria is MTA ineffective? (Answer: Strict anaerobic bacteria [TPD4 p697].)",
            "Why was MTA doubted as a pulpotomy agent? (Answer: The hard tissue barrier might deflect the permanent tooth bud near exfoliation [TPD4 p697].)",
            "What did Cuisia et al. (2001) find? (Answer: Clinical 97% MTA vs 93% formocresol; radiographic 93% vs 77% [TPD4 p697].)",
            "Which growth factors does the lyophilized platelet preparation contain? (Answer: TGF, PDGF, BMPs and IGF [TPD4 p698].)",
            "What success did Kalaskar and Damle report? (Answer: 100 percent with lyophilized freeze dried platelet and calcium hydroxide (2004) [TPD4 p698].)",
            "What is the trade name of enamel matrix derivative? (Answer: Emdogain gel, Straumann, Switzerland [TPD4 p699].)",
            "Who proposed Cvek's pulpotomy and when? (Answer: Mejare and Cvek in 1978 [TPD4 p695].)",
            "What are the other names for Cvek's pulpotomy? (Answer: Calcium hydroxide pulpotomy or young permanent partial pulpotomy [TPD4 p695].)",
            "Define apexogenesis. (Answer: Treatment of a vital pulp by capping or pulpotomy in order to permit continued growth of the root and closure of the open apex [TPD4 p701].)",
            "Give three contraindications of apexogenesis. (Answer: Degenerative radicular pulp, purulent drainage, history of prolonged pain, necrotic debris in canal, periapical radiolucency [TPD4 p701].)",
            "To what depth is pulp removed in a partial pulpotomy per the AAPD? (Answer: 1 mm to 3 mm or deeper [AAPD p6].)",
            "How far must MTA extend in a pulpotomy? (Answer: Not less than 1 mm beyond the pulp-dentin interface [TPD4 p697].)",
            "Why is wet cotton placed over MTA? (Answer: To help the MTA set [TPD4 p697].)",
            "What did Sonmez et al. find at 2 years? (Answer: Formocresol 76.9%, ferric sulfate 73.3%, MTA 66.6%, calcium hydroxide 46.1% [TPD4 p698].)",
            "What clinical success was reported with Emdogain pulpotomy? (Answer: 93%, Jumana et al. [TPD4 p699].)",
            "How thick should the calcium silicate layer be in partial pulpotomy? (Answer: At least 1.5 mm, followed by light-cured RMGI [AAPD p6].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 6: NEWER PULPOTOMY AGENTS (new in the 4th edition)
    # ------------------------------------------------------------------
    {
        "id": "pulp_ch54_newer_pulpotomy_agents",
        "title": "Newer Pulpotomy Agents: Biodentine, Portland Cement, Calcium-Enriched Mixture, Platelet-Rich Plasma, Pulpotec and Natural Agents",
        "badge": "15-Mark Essay Model",
        "category": "Pulp Therapy",
        "reading_time": "14 min read",
        "key_points": [
            "Biodentine is a bioactive calcium silicate based cement, a dentin substitute: powder tricalcium silicate 80.1%, calcium carbonate 14.9%, zirconium oxide 5%; liquid calcium chloride, hydrosoluble polymer and water (TPD4 Reference, p700-701).",
            "Setting: Biodentine 6 minutes initial and 10.1 minutes final; MTA (ProRoot) 70 and 175 minutes (TPD4 Reference, p701, Table 54.1).",
            "Portland cement has the same clinical, biological and mechanical characteristics as MTA; the only difference is the bismuth oxide added to MTA for radiopacity (TPD4 Reference, p696-697).",
            "Platelet-rich plasma: introduced by Marx in 1998; acts by more cell division, less excess inflammation and platelet degranulation (TPD4 Reference, p700).",
            "Pulpotec: powder polyoxymethylene and iodoform; liquid dexamethasone acetate, formaldehyde, phenol and guaiacol; acts by cicatrization of the pulpal stump (TPD4 Reference, p700).",
            "Natural agents tried: Allium sativum oil, 10% propolis tincture, Ankaferd blood stopper, turmeric and honey (TPD4 Reference, p698-703).",
            "Trials: Biodentine and MTA both 95.5% at 12 months (Togaru); Biodentine 95.2% clinical and 94.4% radiographic at 18 months (Rajasekharan) (TPD4 Reference, p701)."
        ],
        "clinical_pearl": "The newer agents fall into three ideas: calcium silicates that seal and build a bridge (Biodentine, Portland cement, calcium-enriched mixture), blood products that supply growth factors (platelet-rich plasma, lyophilized platelet), and plant or bee products that calm inflammation. Biodentine is the one ready for routine use, because it sets in minutes where MTA takes hours.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** What are the newer materials used for pulpotomy? Describe Biodentine in detail and compare it with MTA. (Textbook questionnaire item 7, *TPD4 Reference, p703*.)
* **Short Notes (5 Marks each):** (a) Biodentine; (b) Portland cement as a pulpotomy agent; (c) Platelet-rich plasma in pulp therapy; (d) Pulpotec; (e) Natural agents in pulpotomy.
* **Brief Answers (2 Marks each):** (1) Composition of Biodentine powder; (2) Setting time of Biodentine; (3) Who introduced PRP? (4) Name the five plants in Ankaferd blood stopper; (5) What does bismuth oxide do in MTA?

### Verbatim Descriptions from the Textbook
> **Biodentine:** "Biodentin new bioactive calcium silicate-based cement has been recently launched in the dental market as a 'dentin substitute'" *(TPD4 Reference, p700, as printed)*

> **Portland cement:** "MTA and Portland cement had the same clinical, biological, and mechanical characteristics. The only difference was bismuth oxide was added to MTA for improved radiopacity" *(TPD4 Reference, p696-697)*

> **Propolis:** "It is a wax-cum-resin substance that is produced by bees" *(TPD4 Reference, p700)*

> **Ankaferd blood stopper:** "It is a herbal extract obtained from five different plants: Thymus vulgaris, Glycyrrhiza glabra, Vitis vinifera, Alpinia officinarum, and Urtica dioica" *(TPD4 Reference, p700)*

> **Platelet-rich plasma gel:** "Platelet-rich plasma gel (PRP gel) is an autologous modification of fibrin glue obtained from autologous blood used to deliver growth factors in high concentrations" *(TPD4 Reference, p700)*

> **Pulpotec:** "It is a newly available radiopaque, nonresorbable paste that is used for pulpotomy treatment." *(TPD4 Reference, p700)*"""
            },
            {
                "title": "2. Classification of the Newer Agents",
                "content": """The textbook describes the agents one after another; the grouping below is an *extra* made for revision, the agents and facts are from *TPD4 Reference, p696-703*.

| Group | Agents | Main idea |
| :--- | :--- | :--- |
| **Calcium silicate and calcium phosphate cements** | Portland cement, Biodentine, calcium-enriched mixture, calcium phosphate cement (Chitra-CPC), nanohydroxyapatite; MTA is in the previous topic | Biocompatible seal and dentin bridge |
| **Blood-derived and signalling agents** | Platelet-rich plasma, bone morphogenic protein; lyophilized platelet and enamel matrix derivative are in the previous topic | Growth factors drive repair |
| **Hemostatic agent** | Ankaferd blood stopper | Protein network aggregates erythrocytes |
| **Medicated paste** | Pulpotec | Cicatrization of the pulpal stump |
| **Natural products** | Allium sativum oil, propolis, turmeric powder and gel, honey | Anti-inflammatory and antimicrobial |"""
            },
            {
                "title": "3. Governing Principles: Composition and Mode of Action",
                "content": """### Biodentine *(TPD4 Reference, p700-701)*
* A new bioactive calcium silicate-based cement, a "dentin substitute". Bioceramic materials have changed the prognosis of many cases once considered unsalvageable.
* It **penetrates through opened dentinal tubules and crystallizes, interlocking with dentin** and providing mechanical properties.
* It is formulated using MTA-based cement technology and claims improvement in physical qualities and handling; also used for endodontic repair and pulp capping.
* **Bogen G et al.:** the interaction of Biodentine with the dentin and pulp tissue interface stimulates pulp cell recruitment and differentiation, upregulates transformation factors (gene expression) and promotes dentinogenesis.
* Supplied as a **capsule** containing the ideal ratio of powder and liquid.

### Table 54.2: Composition of Biodentine *(TPD4 Reference, p701, read from page image)*
| Powder | Role | Percentage |
| :--- | :--- | :--- |
| Tricalcium silicate (3CaO.SiO2) | Main core material | 80.1 |
| Dicalcium silicate (2CaO.SiO2) | Second core material | - |
| Calcium carbonate (CaCO3) | Filler | 14.9 |
| Zirconium oxide (ZrO2) | Radiopacifier | 5 |
| Iron oxide | Colouring agent | - |

**Liquid:** calcium chloride (accelerator), hydrosoluble polymer (water reducing agent) and water.

*Probable misprints: the book prints calcium carbonate as "CaCO2" and zirconium oxide as "ZnO2"; the formulas above are the chemically correct ones (extra).*

### Portland Cement *(TPD4 Reference, p696-697)*
* Pulpotomies with Portland cement in human primary molars were performed by **Conti**.
* Same clinical, biological and mechanical characteristics as MTA; the only difference is that **bismuth oxide** is added to MTA for improved radiopacity.

### Platelet-Rich Plasma *(TPD4 Reference, p700)*
* Introduced by **Marx in 1998** for reconstruction of mandibular defects; part of tissue engineering and cellular therapy.
* An autologous concentration of human platelets in a small volume of plasma; mimics the coagulation cascade, forming a **fibrin clot** which consolidates and adheres to the application site.
* Biocompatible and biodegradable: prevents tissue necrosis and extensive fibrosis and promotes healing.
* **Three mechanisms:** (1) increase in local cell division; (2) inhibition of excess inflammation by decreasing early macrophage proliferation; (3) degranulation of the granules in platelets *(printed "agranules", probably the alpha granules)*.

### Other Agents *(TPD4 Reference, p698-700)*
| Agent | What it is | How it works |
| :--- | :--- | :--- |
| **Nanohydroxyapatite and bone morphogenic protein** | Two agents described together | Appeared biocompatible and produced no pulpal reaction; studied only in animals, no human trials yet |
| **Calcium-enriched mixture** | Cement compared with MTA by Malekafzali et al. | Similar properties to MTA |
| **Allium sativum oil** | Plant oil | Good healing potential, leaves the remaining pulp functioning and healthy; compatible with vital human pulp |
| **Propolis** | Wax-cum-resin made by bees | Antibacterial, antiviral, antifungal, immunostimulating, hypotensive and cytostatic, mainly due to flavonoids (2-phenyl-1,4-benzopyrone; printed "lavonoids"), aromatic acids and esters; anti-inflammatory by inhibiting prostaglandin synthesis |
| **Ankaferd blood stopper (ABS)** | Extract of five plants | Goker et al.: forms an encapsulated protein network that gives focal points for vital erythrocyte aggregation; covers primary and secondary hemostasis without disturbing individual coagulation factors |
| **Pulpotec** (Produits Dentaires SA, Vevey, Switzerland) | Radiopaque, nonresorbable powder and liquid paste | Cicatrization of the pulpal stump at the chamber-canal interface while maintaining the structure of the underlying pulp |
| **Calcium phosphate cement (CPC)** | Several formulations; **Chitra-CPC** was developed in India and has good rheological properties | Biocompatible, osteoconductive and mouldable, nontoxic and nonimmunogenic |

**Pulpotec composition:** powder - polyoxymethylene and iodoform; liquid - dexamethasone acetate, formaldehyde, phenol and guaiacol."""
            },
            {
                "title": "4. Indications and Uses",
                "content": """The case selection is that of vital pulpotomy (see the formocresol topic); the chapter gives no separate indication list for each newer agent.

### Uses of Biodentine in Unconventional Circumstances *(TPD4 Reference, p701)*
* Pulpotomy after several days of traumatic pulp exposure.
* Single visit apexification.
* Massive resorptive lesion with multiple perforations.
* Combined endodontic-periodontic lesion.
* Incomplete vertical root fracture.

### Not Yet for Routine Use
* **Nanohydroxyapatite and bone morphogenic protein:** animal studies only *(TPD4 Reference, p698)*.
* **Turmeric powder:** further studies are required *(TPD4 Reference, p703)*."""
            },
            {
                "title": "5. Armamentarium & Materials",
                "content": """### Table 54.1: Setting Time and Porosity of MTA and Biodentine *(TPD4 Reference, p701)*
| Material | Initial setting time (minutes) | Final setting time (minutes) | Porosity characteristics (density, as printed in g/cm2) |
| :--- | :--- | :--- | :--- |
| MTA (ProRoot) | 70 | 175 | 1.882 (0.002) |
| Biodentine | 6 | 10.1 | 2.260 (0.002) |

*Density is a mass per volume, so the printed unit g/cm2 is probably a misprint for g/cm3.*

| Item for a Biodentine pulpotomy | Use | Source |
| :--- | :--- | :--- |
| Biodentine capsule (Septodont, Saint Maur des Fosses, France) | Powder struck loose, 5 droplets of liquid added | *TPD4 p701* |
| Triturator | Mixes the capsule for 30 seconds | *TPD4 p701* |
| Amalgam carrier and moistened cotton pellet | Condense the mix on the pulp stumps | *TPD4 p701* |
| Stainless steel crown with glass ionomer cement | Final restoration | *TPD4 p701* |"""
            },
            {
                "title": "6. Step-by-Step Procedure: Biodentine Pulpotomy",
                "content": """*(TPD4 Reference, p701, flowchart read from page image)*
1. Access, coronal pulp amputation and **hemostasis** as for any vital pulpotomy.
2. Strike the Biodentine capsule gently on a solid surface to loosen the powder.
3. Add **5 droplets of liquid** and mix for **30 seconds** in a triturator, following the manufacturer's instructions.
4. Condense the mixture on the pulp stumps using an **amalgam carrier** and a moistened cotton pellet.
5. Fill the cavity with Biodentine and allow a **waiting time of 9 to 12 minutes**.
6. Restore with a **stainless steel crown** cemented with glass ionomer cement.

The chapter gives no separate steps for the other newer agents: the vital pulpotomy sequence is followed and the agent is placed on the stumps after hemostasis."""
            },
            {
                "title": "7. Outcomes: Research Evidence, Success Rates and Limitations",
                "content": """### Biodentine *(TPD4 Reference, p701-703)*
| Study | Finding |
| :--- | :--- |
| Rajasekharan et al. (review) | Highlights its spectrum of applications in pediatric dentistry, endodontics, restorative dentistry and dental traumatology |
| Kusum et al., 25 primary molars, 3 to 10 year old children | Radiographic success 92% Biodentine and 80% MTA after 9 months; clinical success 100% in both |
| Niranjani et al. (2015), 60 primary molars, 6 months | MTA, laser and Biodentine equally efficient; can be alternatives to formocresol |
| Togaru et al., 90 primary molars | 95.5% with both Biodentine and MTA at 12 months |
| Rajasekharan S et al. (randomized trial), 25 primary molars with Biodentine | 95.2% clinical and 94.4% radiographic after 18 months; no significant difference from MTA |
| Akhtar M et al. (2016), 122 patients, 6 months | High success rate; should be routinely used for carious primary molars |

### Other Agents *(TPD4 Reference, p697-703)*
| Agent | Study | Finding |
| :--- | :--- | :--- |
| Portland cement | Sakai et al. | All pulpotomized teeth clinically and radiographically successful at 2 years with both MTA and Portland cement; no significant difference in dentin bridge formation |
| Calcium-enriched mixture | Malekafzali et al. | Can be used; similar to MTA |
| Allium sativum oil | Mohammad et al. | Compared with formocresol in primary teeth; good healing potential, biocompatible |
| Propolis | Carmen et al. | 10% propolis tincture was as effective as formocresol in primary molars |
| Propolis | Lima et al. (histology) | Less severe inflammation, smaller area of necrosis, more frequent mineralized tissue barrier |
| Platelet-rich plasma | Rani et al. | Ideal material: low toxicity, increased tissue regenerating properties, good clinical results |
| Chitra-CPC | Ratnakumari et al. | Mild pulpal inflammation and improved quality of dentin bridge |
| Turmeric powder | Purohit RN et al. (2017), 6 months | Clinical 93.34%, radiographic 100% |
| Honey | Kumari KK et al. (2017), children 3 to 8 years | Clinical 100% with honey and formocresol; radiographic 86.9% honey and 77.2% formocresol after 12 months |

### Four Agents Compared: Hugar SM et al. (2017), 1, 3 and 6 months *(TPD4 Reference, p703)*
| Agent | Clinical success % | Radiographic success % |
| :--- | :--- | :--- |
| Formocresol | 100 | 100 |
| Propolis extract | 100 | 93.3 |
| Turmeric gel | 100 | 86.7 |
| Calcium hydroxide | 80 | 73.3 |

### Limitations
* Many of these trials are short (6 to 12 months) and small.
* Pulpotec still contains formaldehyde, so the concerns about formocresol are not removed *(extra: an inference from its composition)*."""
            },
            {
                "title": "8. Comparison Tables",
                "content": """### Biodentine versus MTA *(TPD4 Reference, p697, p700-701)*
| Feature | Biodentine | MTA |
| :--- | :--- | :--- |
| Main powder | Tricalcium silicate 80.1% | Tricalcium aluminate, tricalcium silicate, silicate oxide, tricalcium oxide |
| Radiopacifier | Zirconium oxide | Bismuth oxide |
| Final setting time | 10.1 minutes | 175 minutes (Table 54.1); 4 hours in the text |
| Density | 2.260 | 1.882 |
| Mixing | Capsule, 5 drops, triturator 30 seconds | Paste, set under wet cotton |
| Pulpotomy, 12 months (Togaru) | 95.5% | 95.5% |
| Radiographic, 9 months (Kusum) | 92% | 80% |

### Portland Cement versus MTA *(TPD4 Reference, p696-697)*
| Feature | Portland cement | MTA |
| :--- | :--- | :--- |
| Bismuth oxide | Absent | Present, for radiopacity |
| Clinical, biological, mechanical characteristics | Same | Same |
| Success at 2 years (Sakai) | All teeth | All teeth |"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Biodentine:** 80.1 / 14.9 / 5; capsule, 5 drops, 30 seconds; sets in 10.1 minutes; wait 9 to 12 minutes *(TPD4 p701)*.
* **Calcium chloride** is the accelerator, the **hydrosoluble polymer** reduces water *(TPD4 p701)*.
* **Bismuth oxide** is the only difference between MTA and Portland cement *(TPD4 p696-697)*.
* **PRP:** Marx 1998, mandibular defects first *(TPD4 p700)*.
* **Propolis:** made by bees; flavonoids; inhibits prostaglandin synthesis *(TPD4 p700)*.
* **Ankaferd:** Thymus vulgaris, Glycyrrhiza glabra, Vitis vinifera, Alpinia officinarum, Urtica dioica *(TPD4 p700)*.
* **Chitra-CPC:** the Indian calcium phosphate cement *(TPD4 p700)*.
* **Catch question:** Which "new" paste still contains formaldehyde? Pulpotec *(TPD4 p700)*."""
            },
            {
                "title": "10. Must-Draw Diagram: Biodentine Pulpotomy and Setting Time against MTA",
                "content": """Draw a **primary molar** with the coronal pulp removed, **Biodentine** on the stumps and filling the chamber, and a **stainless steel crown** cemented with glass ionomer; beside it a **bar chart of final setting times: Biodentine 10.1 minutes, MTA 175 minutes**, and the four mixing steps (strike the capsule, 5 drops, 30 seconds, condense with an amalgam carrier). View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Biodentine versus MTA (TPD4 Reference, p697, p701)",
                "headers": ["Feature", "Biodentine", "MTA"],
                "rows": [
                    ["Initial / final set", "6 / 10.1 minutes", "70 / 175 minutes"],
                    ["Radiopacifier", "Zirconium oxide 5%", "Bismuth oxide"],
                    ["Supplied as", "Capsule, triturated 30 seconds", "Ash-colored powder"],
                    ["Togaru, 12 months", "95.5%", "95.5%"]
                ]
            }
        ],
        "must_draw": "Primary molar after Biodentine pulpotomy (Biodentine on the stumps and in the chamber, stainless steel crown) with a bar chart of final setting times, Biodentine 10.1 minutes against MTA 175 minutes, and the four mixing steps.",
        "viva_questions": [
            "What is Biodentine? (Answer: A bioactive calcium silicate-based cement used as a dentin substitute [TPD4 p700].)",
            "Give the composition of Biodentine powder. (Answer: Tricalcium silicate 80.1%, dicalcium silicate, calcium carbonate 14.9%, zirconium oxide 5% and iron oxide [TPD4 p701].)",
            "What does the liquid of Biodentine contain? (Answer: Calcium chloride as accelerator, a hydrosoluble polymer as water reducing agent, and water [TPD4 p701].)",
            "What are the setting times of Biodentine? (Answer: 6 minutes initial and 10.1 minutes final [TPD4 p701].)",
            "What are the setting times of ProRoot MTA in the same table? (Answer: 70 minutes initial and 175 minutes final [TPD4 p701].)",
            "How is a Biodentine capsule mixed? (Answer: Strike it on a solid surface, add 5 droplets of liquid and triturate for 30 seconds [TPD4 p701].)",
            "How is Biodentine carried to the stumps? (Answer: With an amalgam carrier, condensed with a moistened cotton pellet [TPD4 p701].)",
            "How does Portland cement differ from MTA? (Answer: Only by the bismuth oxide added to MTA for radiopacity [TPD4 p696-697].)",
            "Who performed Portland cement pulpotomies in human primary molars? (Answer: Conti [TPD4 p696].)",
            "Who introduced platelet-rich plasma? (Answer: Marx in 1998, for reconstruction of mandibular defects [TPD4 p700].)",
            "Name the three mechanisms of PRP. (Answer: Increased local cell division, inhibition of excess inflammation by decreasing early macrophage proliferation, and degranulation of platelet granules [TPD4 p700].)",
            "What is Pulpotec made of? (Answer: Powder polyoxymethylene and iodoform; liquid dexamethasone acetate, formaldehyde, phenol and guaiacol [TPD4 p700].)",
            "What is the mode of action of Pulpotec? (Answer: Cicatrization of the pulpal stump at the chamber-canal interface [TPD4 p700].)",
            "What is propolis? (Answer: A wax-cum-resin substance produced by bees; anti-inflammatory by inhibiting prostaglandin synthesis [TPD4 p700].)",
            "How does Ankaferd blood stopper act? (Answer: It forms an encapsulated protein network for erythrocyte aggregation without disturbing individual coagulation factors [TPD4 p700].)",
            "What is Chitra-CPC? (Answer: A calcium phosphate cement with good rheological properties developed in India [TPD4 p700].)",
            "What success did turmeric powder show? (Answer: 93.34% clinical and 100% radiographic at 6 months, Purohit 2017 [TPD4 p703].)",
            "Compare honey with formocresol. (Answer: Clinical success 100% for both; radiographic 86.9% honey and 77.2% formocresol at 12 months, Kumari 2017 [TPD4 p703].)"
        ]
    }
]
