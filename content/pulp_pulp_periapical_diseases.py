# -*- coding: utf-8 -*-
"""
Pedodontics Pro - Section 10: Pediatric Endodontics
Chapter 51: Pulp and Periapical Diseases
Sources: TPD Reference Ch 51 (PDF p616-622) merged with TOP Reference 8.1 (Objectives and
Diagnostic Procedures, PDF p335-339; tables read from page images). The pulp testing part of
TOP 8.1 (p339-341) is in the Chapter 52 module.

Essay topics:
1. Dental Pulp: Features, Physiology, Histology and Planning of Pulp Therapy
2. Diseases of the Pulp
3. Periapical Lesions
4. Diagnosis of Pulp Pathology
"""

CHAPTERS = [
    {
        "id": "pulp_ch51_pulp_features",
        "title": "Dental Pulp: General Features, Physiology, Histology and Goals of Pulp Therapy",
        "badge": "Short Notes Model",
        "category": "Pulp Therapy",
        "reading_time": "10 min read",
        "key_points": [
            "20 primary pulp organs, mean volume of a single pulp 0.01 cc (TPD Reference, p616).",
            "Apical foramen: maxillary anteriors 0.4 mm, mandibular anteriors 0.3 mm (TPD p616).",
            "Primary pulp organ functions about 8.3 years: growth 1 year, maturation 3 years, regression 3 to 6 years (TPD p616).",
            "Permanent pulp takes 12 years to develop; the maxillary arch is slower (TPD p617).",
            "Intrapulpal pressure is normally 10 mm Hg and varies with the arterial pulse (TOP Reference, p336).",
            "Zone of Weil: the cell free, sub-dentinoblastic region (TOP p336).",
            "Free nerve endings only, so any stimulus is felt as pain (TOP p336)."
        ],
        "clinical_pearl": "The pulp swells inside walls that cannot give, with no effective collateral circulation. That is why pulpal injury is so often irreversible and painful (TOP p336; TPD p617).",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Short Notes (5 Marks each):** (a) What is dental pulp and what is so special about it (*TOP self-assessment, p341*)?; (b) What are the important factors to be considered for planning pulp therapy (*TOP, p341*)?; (c) Primary objectives of pulp therapy (*TOP, p341*); (d) Functions of dental pulp (*TOP, p341*).
* **Brief Answers (2 Marks each):** (1) What is the Zone of Weil (*TOP, p341*)?; (2) Apical foramen relocation; (3) Primary pulp organs; (4) Intrapulpal pressure; (5) Accessory canals.

### Definitions

* **Dental pulp (TOP Reference, p336):** "Dental pulp may be defined as a special organ with a unique environment of the unyielding dentin surrounding a resistant, resilient soft tissue of mesenchymal origin reinforced with a ground substance."
* **Pediatric endodontics (TOP Reference, p335):** "a relatively new terminology, which deals with the management of pulpally involved teeth in children."
* **Pulp dentin complex (TOP p336):** the functional entity formed by the odontoblasts and dentin."""
            },
            {
                "title": "2. Historical Note and Special Problems",
                "content": """*(TPD Reference, p616; TOP Reference, p335)*

* **Chinese and Egyptians** were first to describe caries and alveolar abscess. **Greeks and Romans** began pulpal treatment by cauterization with a hot needle, boiling oil and fomentation of opium.
* Primary dentition is a special problem because of differences in **pulp anatomy**, in **pulp response**, and changes caused by the normal **resorptive process** (printed "receptive").
* **TOP:** pulp therapy in children is still controversial, mainly for lack of efficacious medicaments and because of the skill and patience it needs. Premature loss of primary and young permanent teeth continues to be common."""
            },
            {
                "title": "3. General Features of the Pulp",
                "content": """*(TPD Reference, p616-617)*

| Part | What it is |
| :--- | :--- |
| **Pulp organ** | Soft connective tissue in the center of the tooth. **20** primary pulp organs; mean volume of a single pulp **0.01 cc** |
| **Coronal pulp** | In the center of the crown; resembles the outer surface of coronal dentin. **Six surfaces:** buccal, lingual, occlusal, mesial, distal and the floor. Becomes smaller with age through continuous dentin deposition |
| **Radicular pulp** | From the cervical region to the apex. **Single in anterior, multiple in posterior** teeth. Also decreases with age |
| **Apical foramen** | Average **0.4 mm** in maxillary anteriors, **0.3 mm** in mandibular anteriors |
| **Accessory canals** | Lateral, in the **apical third**. Exact mechanism not known; due to premature loss of root sheath cells |

### Apical Foramen Relocation

The location and shape of the foramen depend on functional influence. If a tooth migrates, the foramen exerts pressure and causes **resorption**; at the same time **cementum** is laid down on the opposite side."""
            },
            {
                "title": "4. Life of the Primary and Permanent Pulp",
                "content": """*(TPD Reference, p616-617)*

| Period of the primary pulp organ | When | Duration |
| :--- | :--- | :--- |
| **Growth** | While crown and roots develop | 1 year |
| **Maturation** | After root completion until root resorption begins | 3 years |
| **Regression** | Beginning of resorption until exfoliation | 3 to 6 years |

* **Average functional life of a primary pulp: 8.3 years.**
* **Permanent pulp organs** need **12 years** to develop. The **maxillary** arch takes longer than the mandibular for each process."""
            },
            {
                "title": "5. Pulp Physiology",
                "content": """*(TOP Reference, p336; TPD Reference, p617)*

* **High circulatory force:** fluid interchange between capillaries and tissue maintains hydrostatic pressure in a non-compliant chamber. This **intrapulpal pressure** is normally **10 mm Hg** and varies with each arterial pulse.
* **No consistent effective collateral circulation**, even though teeth have accessory canals. Pulpal injury is therefore frequently irreversible and painful.
* **Pain fibers:** **A delta** (fast pain) and **polymodal** fibers (slow pain). Table 8.1 calls them **A-delta and C** *(TOP p337)*.
* **Why the pulp responds uniquely (TPD p617):** lack of collateral circulation, presence of odontoblasts, and encasement in unyielding dentin."""
            },
            {
                "title": "6. Pulp Histology",
                "content": """### Two Zones (TOP Reference, p336)

* **Central pulp zone:** the main body. A core of loose connective tissue (stroma) with large nerves and vessels that branch to the outer layers. It is outlined by the **cell rich zone**, full of undifferentiated mesenchymal (reserve) cells and fibroblasts. Main extracellular components: ground substance and collagen.
* **Peripheral zone:** the sub-dentinoblastic region or **zone of Weil**, a **cell free zone** that may shrink or temporarily disappear. Plexuses of capillaries and small nerve fibers ramify here, deep to the odontoblastic layer. The fibers lose their **myelin sheath** and end as **free nerve endings**, so the pulp shows **pain as the only sensation** whatever the stimulus.

### Table 8.1 Structural Elements of the Pulp (TOP p337, read from page image)

| Cellular component | Location | Function |
| :--- | :--- | :--- |
| **Fibroblast** | Throughout the cell rich zone | Produces matrix and collagen |
| **Reserve cell** | Capillaries and cell rich zone | Pluripotent |
| **Histiocyte** | Connective tissue | Phagocytosis |
| **Odontoblast** | First cell type as pulp is approached from the dentin | Glycoprotein synthesis (predentin matrix) |

| Extracellular component | Distribution | Function |
| :--- | :--- | :--- |
| **Fibres** | Throughout | Support for structural elements |
| **Ground substance** | Makes up the bulk of the pulp | Gel like medium in which all elements are placed |
| **Nerve fibres (A-delta and C)** | Not stated | Transmit pain impulses only |
| **Arterioles, venules, lymphatics** | Not stated | Not stated |

* **TPD (p617)** adds: myelinated and unmyelinated nerves, lymphatics, odontoblasts, fibroblasts, undifferentiated cells and certain **immune cells**."""
            },
            {
                "title": "7. Planning and Goals of Pulp Therapy",
                "content": """### Factors Influencing Appropriate Pulp Therapy (TOP Reference, p335)

It is desirable to keep the pulp vital, but a tooth can function without a vital pulp. Ask five questions:

1. **Is the child a reasonable patient?** Value of the tooth in the child's development, and ability to cooperate.
2. **Is the child medically fit?** Congenital heart disease, immunosuppression or poor healing (diabetes) make success questionable.
3. **Is the tooth restorable?** Gross destruction of the crown, or caries penetrating the **floor of the pulp chamber**, makes it unrestorable.
4. **Is it necessary to keep the tooth?** Amount of root remaining and extent of bone loss.
5. **Are the parents cooperative**, and do they understand the options? Consent and periodic evaluation.

### Goals of Pulp Therapy (TOP Reference, p336)

**Primary objective:** to maintain the integrity and health of oral tissues.

1. Keep the tooth in the mouth in a **non-pathological** state.
2. Maintain **arch length and tooth space**.
3. Restore the tooth to a **functionally efficient** form.
4. Prevent **aberrant habits and speech abnormality**.
5. Maintain **esthetics** and so prevent psychological trauma."""
            },
            {
                "title": "8. High-Yield Viva Pearls & Rapid Review",
                "content": """* **8.3 years** = life of a primary pulp; **1, 3, 3 to 6** = growth, maturation, regression *(TPD p616)*.
* **0.4 and 0.3 mm** = maxillary and mandibular anterior foramen *(TPD p616)*.
* **Catch question:** cell free or cell rich? **Zone of Weil is cell free**; the cell rich zone lies central to it *(TOP p336)*.
* **Catch question:** why does cold hurt and not feel cold? The pulp has only **free nerve endings** *(TOP p336)*."""
            },
            {
                "title": "9. Must-Draw Diagram: Zones of the Pulp",
                "content": """Draw **dentin, odontoblasts, zone of Weil, cell rich zone and central pulp** in order, and a time line of the **primary pulp organ**. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Primary versus Permanent Pulp Organs (TPD p616-617)",
                "headers": ["Feature", "Primary", "Permanent"],
                "rows": [
                    ["Time", "Functions 8.3 years on average", "Needs 12 years to develop"],
                    ["Periods", "Growth, maturation, regression", "Maxillary arch slower than mandibular"],
                    ["End", "Root resorption and exfoliation", "Not described"]
                ]
            },
            {
                "title": "Central versus Peripheral Pulp Zone (TOP p336)",
                "headers": ["Feature", "Central zone", "Peripheral zone (Weil)"],
                "rows": [
                    ["Cells", "Loose stroma, bordered by the cell rich zone", "Cell free"],
                    ["Nerves", "Large nerve trunks", "Small fibers ending free"],
                    ["Vessels", "Large vessels", "Capillary plexus"]
                ]
            }
        ],
        "must_draw": "Zones of the pulp from dentin inwards: odontoblasts, cell free zone of Weil, cell rich zone, central pulp; time line 1, 3, 3 to 6 years.",
        "viva_questions": [
            "Define dental pulp. (Answer: A special organ with a unique environment of the unyielding dentin surrounding a resistant, resilient soft tissue of mesenchymal origin reinforced with a ground substance [TOP p336].)",
            "Mean volume of a single primary pulp? (Answer: 0.01 cc [TPD p616].)",
            "How many surfaces has the coronal pulp? (Answer: Six [TPD p616].)",
            "Average apical foramen in maxillary and mandibular anteriors? (Answer: 0.4 mm and 0.3 mm [TPD p616].)",
            "What is apical foramen relocation? (Answer: Resorption on one side with cementum deposition on the other as a tooth migrates [TPD p616].)",
            "Cause of accessory canals? (Answer: Premature loss of root sheath cells; exact mechanism unknown [TPD p616].)",
            "Three periods of the primary pulp organ? (Answer: Growth 1 year, maturation 3 years, regression 3 to 6 years [TPD p616].)",
            "Average functional life of a primary pulp? (Answer: 8.3 years [TPD p616].)",
            "How long does a permanent pulp take to develop? (Answer: 12 years [TPD p617].)",
            "Normal intrapulpal pressure? (Answer: 10 mm of Hg [TOP p336].)",
            "What is the zone of Weil? (Answer: The cell free, sub-dentinoblastic region of the pulp [TOP p336].)",
            "Which cells fill the cell rich zone? (Answer: Undifferentiated mesenchymal cells and fibroblasts [TOP p336].)",
            "Why does the pulp feel only pain? (Answer: It has only free nerve endings [TOP p336].)",
            "Which fibers carry fast and slow pain? (Answer: A delta fast; polymodal or C fibers slow [TOP p336-337].)",
            "Function of the odontoblast? (Answer: Glycoprotein synthesis, the predentin matrix [TOP p337].)",
            "When is a tooth unrestorable? (Answer: Gross coronal destruction or caries through the floor of the pulp chamber [TOP p335].)",
            "Name three goals of pulp therapy. (Answer: Non-pathological tooth, arch length, functional form [TOP p336].)"
        ]
    },
    {
        "id": "pulp_ch51_pulp_diseases",
        "title": "Diseases of the Pulp",
        "badge": "Long Essay Model",
        "category": "Pulp Therapy",
        "reading_time": "14 min read",
        "key_points": [
            "Commonest cause of pulp and periapical disease: microorganisms within the tooth (TPD Reference, p617).",
            "Causes: bacterial, mechanical, thermal, electrical, chemical (TPD p617).",
            "TOP classification: hyperemia, pulpitis, pulp degeneration, necrosis (TOP Reference, p337).",
            "Reversible pulpitis: short sharp pain with a stimulus, never spontaneous (TPD p617).",
            "Irreversible pulpitis: lingering and spontaneous pain, worse on lying down (TPD p617; TOP p338).",
            "Pulp polyp: proliferative overgrowth in a chronically inflamed young pulp; lift it to see its pedicle (TPD p618).",
            "Internal resorption: pink tooth; pulp removal arrests it (TPD p618)."
        ],
        "clinical_pearl": "Ask two questions: does the pain linger, and does it come by itself? Two noes mean reversible pulpitis; a yes means irreversible (TOP p337-338).",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Explain the diseases of pulp (*TPD questionnaire, p622*).
* **Short Notes (5 Marks each):** (a) How will you differentiate clinically reversible pulpitis and symptomatic irreversible pulpitis (*TOP self-assessment, p341*)?; (b) Chronic hyperplastic pulpitis; (c) Internal resorption; (d) Pulp degenerations; (e) Dentinal hypersensitivity.
* **Brief Answers (2 Marks each):** (1) Pink tooth; (2) Pulp stones; (3) Painful pulpitis; (4) Asymptomatic irreversible pulpitis; (5) Grossman's saying on reversible pulpitis.

### Definitions

* **Painful pulpitis (TOP Reference, p337):** "Painful pulpitis is a clinically detectable inflammatory response of the pulpal connective tissue to an irritant."
* **Hyperplastic pulpitis (TPD Reference, p618):** "Hyperplastic pulpitis (pulp polyp) is a productive inflammatory response of pulp."
* **Hyperplastic pulpitis (TOP p338):** "a reddish cauliflower-like overgrowth of pulp tissue through and around a carious exposure."
* **Internal resorption (TPD p618):** "The term internal resorption is applied to the destruction of predentin and dentin."
* **Necrosis (TOP p338):** "Necrosis, death of the pulp, may result from untreated irreversible pulpitis or may occur immediately after a traumatic injury that disrupts the blood supply to the pulp."
* **Dentine sensitivity (TPD p617):** "When pain occurs with thermal, chemical, tactile, or osmotic stimuli associated with exposed dentine, the diagnosis is dentine sensitivity."
* **Atrophy (TPD p618):** "Atrophy is a normal physiologic process that occurs with age and is asymptomatic.\""""
            },
            {
                "title": "2. Classification of Pulp Diseases",
                "content": """### TOP Reference (p337, read from page image)

1. **Hyperemia:** reversible; irreversible.
2. **Pulpitis:** acute pulpitis; chronic ulcerative pulpitis; chronic hyperplastic pulpitis.
3. **Pulp degeneration:** calcific; fibrous; atrophic; internal resorption.
4. **Necrosis of pulp.**

### TPD Reference (p617-618, order of its table)

1. Dentinal hypersensitivity.
2. Reversible pulpitis.
3. Irreversible pulpitis.
4. Hyperplastic pulpitis.
5. Necrosis.
6. Internal resorption.
7. Pulp degenerations: atrophy, fibrosis, calcification.

**Conflict:** TOP's list puts **internal resorption** under degeneration, but its text (p338) describes it as a form of **asymptomatic irreversible pulpitis**; TPD lists it separately. TOP starts with **hyperemia**, which TPD does not use."""
            },
            {
                "title": "3. Etiology",
                "content": """*(TPD Reference, p617)*

**Most common cause:** microorganisms within the involved tooth.

| Group | Examples |
| :--- | :--- |
| **Bacterial** | Direct invasion, or indirectly by toxins |
| **Mechanical** | Trauma, attrition, abrasion, erosion, cavity preparation, crown preparation, orthodontic movement, osteotomy, cracked tooth |
| **Thermal** | Friction during cutting, exothermic reaction of materials, heat conduction in deep fillings, laser burn |
| **Electrical** | Galvanism |
| **Chemical** | Etchants, cements, cavity disinfectants and desiccants |

* **Mechanism of pain (TOP p337):** the exudative (acute) force is hyperactive; pain shows that intrapulpal pressure has passed the threshold of the pain fibers.
* **Vented or not (TOP p338):** if the exudate can escape, the tooth may stay quiet; if it stays in the hard confines of the canal, pain will probably occur.

### The Normal Pulp (TOP p336)

Asymptomatic; **mild to moderate transient** response to thermal and electric stimuli that subsides almost immediately; no pain on percussion or palpation; radiograph shows a clearly delineated tapering canal, no calcification and an intact lamina dura."""
            },
            {
                "title": "4. Dentinal Hypersensitivity",
                "content": """*(TPD Reference, p617)*

* An **exaggerated response of the normal** pulpo-dentinal complex: severe and sharp on stimulating exposed dentin. **No lingering** discomfort.
* Nerves in exposed tubules respond to hot, cold, sweet and sour, and to **scratching with a finger nail** or tooth brushing. Patients avoid brushing the area, and plaque makes it worse.

**Treatment**

* An **insulating cement base** under amalgam prevents thermal shock. In time irritation dentin protects the pulp.
* **Marginal microleakage** also causes hypersensitivity: replace the restoration.
* **Desensitizing dentifrices** act by nerve desensitization or by occluding tubules."""
            },
            {
                "title": "5. Reversible and Irreversible Pulpitis",
                "content": """### Reversible Pulpitis

* **Mild inflammation**; capable of healing once the irritant is removed *(TPD p617)*. **TOP (p337): "not a disease but merely a symptom."**
* Pain **only with a stimulus** (cold or sweet, sometimes heat); stops in a few seconds or at once. Cause: movement of dentinal fluid towards the pulp. **Short, sharp, never spontaneous** *(TPD p617)*.
* **No radiographic change** in the periapical region *(TPD p617)*.
* **Treatment:** remove the noxious stimulus. Grossman: "The best treatment for reversible pulpitis is its prevention." *(TPD p617)*

### Irreversible Pulpitis

* The pulp is damaged **beyond repair**; it degenerates progressively to necrosis *(TPD p617)*. It may be acute, subacute or chronic, partial or total, infected or sterile *(TOP p338)*.
* **Lingering pain** to thermal stimuli: very sharp at first, then dull ache or throbbing for **minutes to hours**. **Spontaneous pain** is the other hallmark *(TPD p617)*.
* Pain increases on **bending or lying down** *(both)*.
* Tender to **percussion** if periapical tissues are involved. Radiographs mostly do not make the diagnosis but may show the cause *(TPD p617)*.
* **Treatment:** pulp extirpation and endodontic therapy if salvageable; otherwise extraction *(TPD p617)*.

### Symptomatic and Asymptomatic Forms (TOP p338)

| Symptomatic | Asymptomatic |
| :--- | :--- |
| Spontaneous intermittent or continuous paroxysms | Quiescent, as the exudate was quickly vented |
| Prolonged response to **cold, relieved by heat**; response to **heat, relieved by cold** | Follows a large carious exposure, or an old injury with a painless exposure |
| Moderate to severe, sharp or dull, localized or **referred** (mandibular molar to the ear or temporal area) | Forms: **hyperplastic pulpitis, internal resorption** |"""
            },
            {
                "title": "6. Hyperplastic Pulpitis (Pulp Polyp)",
                "content": """* **Where:** chronically inflamed **young** pulp, widely exposed by caries on the **occlusal** aspect *(TPD p618)*.
* **Why:** low-grade chronic irritation and the high vascularity of a young pulp *(TOP p338)*.
* **Features (TPD p618):** proliferating inflamed connective tissue rising out of the carious crown; mostly **firm and insensitive to touch**, occasionally mild discomfort on chewing. Often **covered with epithelium**.
* **Differential:** resembles a **pyogenic granuloma of the gingiva**. Lift it from the walls with a **spoon excavator** and look for the **pedicle** of its origin.
* **Tests:** responds to pulp testing, often **delayed**. No significant radiographic change unless the periapex is involved.
* **Treatment:** usually **extraction**, as the crown is badly decayed. If restorable: pulpectomy and endodontic therapy, then restoration."""
            },
            {
                "title": "7. Necrosis and Internal Resorption",
                "content": """### Necrosis

* **No true symptoms** when complete, as the sensory nerves are destroyed. Pain only if the periodontal ligament is affected; mild pain in **partial** necrosis *(TPD p618)*.
* First sign may be a routine radiograph or **coronal discoloration**. History: trauma, earlier pain, restorations, caries *(TPD p618)*.
* Radiograph helps only if a periradicular lesion exists; the canal itself does not change *(TPD p618)*.
* Remnants may be **liquefied or coagulated**; the treatment is the same *(TOP p338)*.
* **Treatment:** endodontic therapy if salvageable, else extraction *(TPD p618)*.

### Internal Resorption (Pink Tooth)

* **Asymptomatic**; found on a routine radiograph. May begin **anywhere in the pulp space** and, untreated, can **perforate** above bone or into the periodontal ligament *(TPD p618)*.
* In the crown the pulp may show through the enamel: **"pink tooth"** *(TPD p618)*.
* **Etiology unclear:** probably metaplastic change or activation of **dentinoclasts** in inflamed pulp. **Impact trauma** is often found in the history *(TPD p618)*. TOP: chronic inflammatory cells in granulation tissue *(p338)*.
* **Treatment:** endodontic therapy; removing the pulp arrests it *(TPD p618)*."""
            },
            {
                "title": "8. Pulp Degenerations",
                "content": """*(TPD Reference, p618)*

| Change | What happens | Findings |
| :--- | :--- | :--- |
| **Atrophy** | Physiologic, with age. Fewer cells, more intercellular material | Asymptomatic. Sensitivity tests normal or delayed. No radiographic sign |
| **Fibrosis** | Accompanies atrophy; extent depends on the number of irritant episodes | Not evident clinically |
| **Calcification** | Pulp replaced by calcific material, **diffuse or localized (pulp stones)** | Usually asymptomatic. No or delayed response to electric test. Chamber outline lost, canal narrow or not visible |"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Two methods** to separate reversible from irreversible pulpitis: does pain **linger**, and is it **spontaneous** *(TOP p337-338)*.
* **Catch question:** a painless red mass in a molar: from pulp or gingiva? Trace the **pedicle** *(TPD p618)*.
* **Catch question:** does a dead pulp hurt? Not unless the periodontal ligament is involved *(TPD p618)*.
* **Catch question:** cold relieves the pain. What does it mean? Symptomatic irreversible pulpitis with pain to heat *(TOP p338)*."""
            },
            {
                "title": "10. Must-Draw Diagram: Course of Pulp Disease",
                "content": """Draw a **flowchart**: irritant, reversible pulpitis, irreversible pulpitis (symptomatic and asymptomatic), necrosis, periapical lesion; and beside it the **pulp polyp** and **pink tooth**. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Reversible versus Symptomatic Irreversible Pulpitis (TPD p617; TOP p337-338)",
                "headers": ["Feature", "Reversible", "Irreversible"],
                "rows": [
                    ["Pain after the stimulus", "Stops in seconds or at once", "Lingers for minutes to hours"],
                    ["Spontaneous pain", "Never", "Often present"],
                    ["Quality", "Short, sharp", "Sharp, then dull ache or throbbing"],
                    ["Posture", "No effect stated", "Worse on bending or lying down"],
                    ["Pulp", "Can heal", "Beyond repair"],
                    ["Treatment", "Remove the cause", "Endodontic therapy or extraction"]
                ]
            },
            {
                "title": "Pulp Polyp versus Pyogenic Granuloma of Gingiva (TPD p618)",
                "headers": ["Feature", "Pulp polyp", "Pyogenic granuloma"],
                "rows": [
                    ["Origin", "Pulp chamber", "Gingiva"],
                    ["Pedicle on lifting", "Leads into the pulp", "Leads to the gingiva"],
                    ["Tooth", "Widely open carious crown", "Not required"]
                ]
            }
        ],
        "must_draw": "Flowchart from irritant to necrosis and periapical lesion, with a section of a pulp polyp and a tooth with internal resorption.",
        "viva_questions": [
            "Commonest cause of pulp disease? (Answer: Microorganisms within the tooth [TPD p617].)",
            "Classify pulp diseases by TOP. (Answer: Hyperemia, pulpitis, pulp degeneration, necrosis [TOP p337].)",
            "Three forms of pulpitis in TOP? (Answer: Acute, chronic ulcerative, chronic hyperplastic [TOP p337].)",
            "Define dentine sensitivity. (Answer: Pain with thermal, chemical, tactile or osmotic stimuli associated with exposed dentine [TPD p617].)",
            "Is reversible pulpitis a disease? (Answer: TOP says it is not a disease but merely a symptom [TOP p337].)",
            "Two clinical methods to separate the two pulpitides? (Answer: Lingering pain and spontaneous pain mark the irreversible form [TOP p338].)",
            "What did Grossman say of reversible pulpitis? (Answer: The best treatment is its prevention [TPD p617].)",
            "Effect of posture in irreversible pulpitis? (Answer: Pain increases on bending or lying down [TPD p617].)",
            "Where may pain of a mandibular molar be referred? (Answer: To the ear or up to the temporal area [TOP p338].)",
            "Why may an irreversible pulpitis be painless? (Answer: The exudate has been vented [TOP p338].)",
            "What is a pulp polyp? (Answer: A productive inflammatory response of a chronically inflamed young pulp widely exposed by caries [TPD p618].)",
            "How do you confirm its origin? (Answer: Lift it with a spoon excavator and see the pedicle [TPD p618].)",
            "What is a pink tooth? (Answer: Internal resorption of the crown with pulp showing through the enamel [TPD p618].)",
            "Cells responsible for internal resorption? (Answer: Dentinoclasts in inflamed pulp [TPD p618].)",
            "How is internal resorption arrested? (Answer: By removing the pulp [TPD p618].)",
            "First sign of necrosis? (Answer: Radiographic finding or coronal discoloration [TPD p618].)",
            "What are pulp stones? (Answer: Localized calcification of the pulp [TPD p618].)",
            "Radiographic sign of calcific degeneration? (Answer: Chamber outline lost, canal narrow or not evident [TPD p618].)"
        ]
    },
    {
        "id": "pulp_ch51_periapical_lesions",
        "title": "Periapical Lesions",
        "badge": "Long Essay Model",
        "category": "Pulp Therapy",
        "reading_time": "11 min read",
        "key_points": [
            "Normal periradicular tissue: not tender, intact lamina dura, uniform ligament space (TPD Reference, p619).",
            "Bacteria and by-products act as antigens from a necrotic pulp (TPD p619).",
            "Acute apical periodontitis: tenderness to percussion is the hallmark (TPD p619).",
            "Acute periapical abscess: rapid onset, spontaneous pain, pus, swelling, no vitality (TPD p619).",
            "Chronic periradicular abscess: painless, draining sinus tract (TPD p619).",
            "Recrudescent abscess: acute flare of a chronic lesion with a well defined radiolucency (TPD p619).",
            "Condensing osteitis is the only radiopaque lesion of the group (TPD p620)."
        ],
        "clinical_pearl": "Acute lesions are found by percussion, chronic ones by radiograph (TPD p619-620).",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe the diseases of periapical tissues (*TPD questionnaire, p622*).
* **Short Notes (5 Marks each):** (a) Acute periapical abscess; (b) Chronic periradicular abscess; (c) Periapical granuloma versus cyst; (d) Condensing osteitis.
* **Brief Answers (2 Marks each):** (1) Recrudescent abscess; (2) Hallmark of acute apical periodontitis; (3) Rests in a radicular cyst; (4) Management of a sinus tract.

### Definitions (TPD Reference, p619-620)

* **Acute apical periodontitis:** "It is painful inflammation of the periodontal tissues."
* **Acute periapical abscess:** "It refers to painful localized collection of pus in the periapical connective tissue."
* **Chronic periradicular abscess:** "An inflammatory reaction to pulpal infection and necrosis characterized by gradual onset, little or no discomfort and intermittent discharge of pus through an associated sinus tract."
* **Recrudescent abscess:** "It refers to an acute exacerbation arising from a pre-existing chronic lesion."
* **Periapical granuloma:** "This disease entity is characterized by growth of granulation tissue in relation to the periodontium at the apex in response continued bacterial irritation." (as printed)
* **Periapical cyst:** "The radicular cyst is a chronic inflammatory lesion with a closed pathologic cavity, lined either partially or completely by epithelium.\""""
            },
            {
                "title": "2. Classification",
                "content": """*(TPD Reference, p619-620; grouping into acute and chronic is by the descriptions given)*

| Acute, painful | Chronic, usually painless |
| :--- | :--- |
| Acute apical periodontitis | Chronic periradicular abscess (suppurative periradicular periodontitis) |
| Acute periapical abscess | Focal sclerosing osteomyelitis (condensing osteitis) |
| Recrudescent abscess (acute on chronic) | Periapical granuloma |
| | Periapical (radicular) cyst |"""
            },
            {
                "title": "3. Pathogenesis",
                "content": """*(TPD Reference, p619)*

* **Normal periradicular tissues:** not sensitive to percussion or palpation; intact lamina dura; uniform periodontal ligament space.
* **Bacteria and their by-products**, acting as antigens, may elicit **nonspecific inflammatory** responses and **specific immunological** reactions in the periradicular tissues.
* Lesions from necrotic pulp are among the **most frequent pathologies of alveolar bone**.
* The lesions are **interrelated**: left alone, one may lead to another."""
            },
            {
                "title": "4. Acute Lesions",
                "content": """*(TPD Reference, p619)*

| Feature | Acute apical periodontitis | Acute periapical abscess | Recrudescent abscess |
| :--- | :--- | :--- | :--- |
| **Cause** | Microbes spreading from the canal; trauma; irritation of the area | Pus in the periapical tissue | Flare of a chronic lesion |
| **Symptoms** | Discomfort on biting or chewing | **Rapid onset, spontaneous pain**, pus, often swelling | Tooth feels **elevated** in its socket, severely tender |
| **Percussion** | **Hallmark: sensitive** | **Exquisitely sensitive** | Severely tender |
| **Palpation** | May or may not be sensitive | May be sensitive | May be positive, inflamed mucosa |
| **Hot and cold** | Usually not sensitive | Not stated | Not stated |
| **Vitality** | May or may not respond, by cause | **Negative** | Negative to electric test |
| **Radiograph** | Ligament space normal, widened, or a distinct radiolucency | Normal, slightly widened, or distinct radiolucency | **Well defined radiolucency** |

* **Site of swelling in the abscess:** buccal vestibule, lingual or palatal, or a **facial space infection**, depending on the position of the apices and **muscle attachments**."""
            },
            {
                "title": "5. Chronic Lesions",
                "content": """*(TPD Reference, p619-620)*

| Feature | Chronic periradicular abscess | Condensing osteitis | Granuloma | Cyst |
| :--- | :--- | :--- | :--- | :--- |
| **Cause** | Pulp infection and necrosis | Low-grade chronic inflammation: necrotic pulp, extensive restoration, crack | Continued bacterial irritation | Irritation of **epithelial rests of Malassez** |
| **Symptoms** | None, or very rarely mild pain; **sinus tract** | None, or a wide range of pulpal symptoms | Usually none | Mostly none |
| **Percussion, palpation** | Not sensitive | May or may not be sensitive | Not responsive to percussion | Seldom sensitive |
| **Vitality** | Generally negative | May or may not respond | Generally nonvital | Not stated |
| **Swelling** | Drains intermittently | - | Rarely; no cortical expansion | May swell or **move the root** by pressure |
| **Radiograph** | Periradicular radiolucency | **Increased radiodensity** around one or more roots | Loss of lamina dura, radiolucency | Distinct rarefaction with a **thin radiopaque border** |"""
            },
            {
                "title": "6. Treatment",
                "content": """*(TPD Reference, p619-620)*

| Lesion | Treatment |
| :--- | :--- |
| **Acute apical periodontitis** | Find the cause and relieve symptoms; endodontic therapy if the pulp is involved |
| **Acute periapical abscess** | Endodontic treatment **with drainage**; control systemic manifestations |
| **Chronic periradicular abscess** | Endodontic therapy if restorable, otherwise extraction. The **sinus tract needs no special treatment** |
| **Recrudescent abscess** | As for the acute abscess |
| **Condensing osteitis** | Endodontic therapy if the pulpal diagnosis is irreversible pulpitis; the density then resolves |
| **Periapical granuloma** | Root canal therapy |
| **Periapical cyst** | Conservative first: root canal treatment. **Surgery only if this fails** |

* The book gives no drug names or doses here."""
            },
            {
                "title": "7. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** which periapical lesion is radiopaque? **Condensing osteitis** *(TPD p620)*.
* **Catch question:** which abscess has a large radiolucency from the first day of pain? **Recrudescent**, as it is acute on chronic *(TPD p619)*.
* **Catch question:** does the sinus tract need excision? Generally **no special treatment** *(TPD p619)*.
* **Granuloma or cyst?** The cyst has a **thin radiopaque border** *(TPD p620)*."""
            },
            {
                "title": "8. Must-Draw Diagram: Periapical Lesions Side by Side",
                "content": """Draw **six root apices**: widened ligament, abscess, sinus tract, sclerosed bone, granuloma and cyst with its border. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Acute versus Chronic Periapical Abscess (TPD p619)",
                "headers": ["Feature", "Acute", "Chronic"],
                "rows": [
                    ["Onset", "Rapid", "Gradual"],
                    ["Pain", "Spontaneous, severe on percussion", "Little or none"],
                    ["Pus", "Collects, often with swelling", "Drains intermittently by a sinus tract"],
                    ["Radiograph", "May be normal", "Periradicular radiolucency"]
                ]
            },
            {
                "title": "Periapical Granuloma versus Cyst (TPD p620)",
                "headers": ["Feature", "Granuloma", "Cyst"],
                "rows": [
                    ["Tissue", "Granulation tissue", "Epithelium lined closed cavity"],
                    ["Expansion", "Rarely any swelling", "Swelling or root movement possible"],
                    ["Radiograph", "Loss of lamina dura, radiolucency", "Rarefaction with thin radiopaque border"],
                    ["Treatment", "Root canal therapy", "Root canal therapy first, surgery if it fails"]
                ]
            }
        ],
        "must_draw": "Six apices: acute apical periodontitis, acute abscess, chronic abscess with sinus tract, condensing osteitis, granuloma, cyst with radiopaque border.",
        "viva_questions": [
            "Radiographic look of normal periradicular tissue? (Answer: Intact lamina dura and uniform periodontal ligament space [TPD p619].)",
            "Hallmark test of acute apical periodontitis? (Answer: Sensitivity to percussion [TPD p619].)",
            "Does it respond to hot and cold? (Answer: Usually not [TPD p619].)",
            "Define acute periapical abscess. (Answer: Painful localized collection of pus in the periapical connective tissue [TPD p619].)",
            "What decides the site of its swelling? (Answer: Location of the apices and muscle attachments [TPD p619].)",
            "Its vitality response? (Answer: Negative [TPD p619].)",
            "Another name for chronic periradicular abscess? (Answer: Suppurative periradicular periodontitis [TPD p619].)",
            "Treatment of the sinus tract? (Answer: Generally none; treat the tooth [TPD p619].)",
            "What is a recrudescent abscess? (Answer: Acute exacerbation of a pre-existing chronic lesion [TPD p619].)",
            "How does the tooth feel in it? (Answer: Elevated in its socket [TPD p619].)",
            "Another name for condensing osteitis? (Answer: Focal sclerosing osteomyelitis [TPD p620].)",
            "Its radiographic sign? (Answer: Increased radiodensity around one or more roots [TPD p620].)",
            "What fills a granuloma? (Answer: Granulation tissue [TPD p620].)",
            "Which rests give rise to a radicular cyst? (Answer: Epithelial rests of Malassez [TPD p620].)",
            "Radiographic sign of a cyst? (Answer: Distinct rarefaction with a thin radiopaque border [TPD p620].)",
            "First treatment of a periapical cyst? (Answer: Conservative root canal treatment [TPD p620].)"
        ]
    },
    {
        "id": "pulp_ch51_diagnosis",
        "title": "Diagnosis of Pulp Pathology in Children",
        "badge": "Long Essay Model",
        "category": "Pulp Therapy",
        "reading_time": "12 min read",
        "key_points": [
            "Pain history must not be the only criterion in young children (TPD Reference, p620).",
            "Six simple questions to ask the child about pain (TOP Reference, p339).",
            "Momentary pain: coronal pulp only; persistent pain: into the radicular filaments (TPD p621).",
            "Three C's of examination: color, contour, consistency (TPD p621).",
            "Mobility grades: below 0.2, 0.2 to 1, 1 to 2, above 2 mm with vertical (TPD p621).",
            "Percussion in a child: finger pressure while watching the eyes (TPD p621).",
            "Light red blood that stops easily: coronal pulp only; deep red: into the canals (TPD p621)."
        ],
        "clinical_pearl": "In a child, a large cavity may be painless and a sound tooth may 'hurt' from fear. Let the examination, the radiograph and the bleeding decide (TOP p339; TPD p620-621).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** What are the methods for diagnosis of pulp and periapical pathologies (*TPD questionnaire, p622*)?
* **Short Notes (5 Marks each):** (a) History of pain in a child; (b) Types of pain and their meaning; (c) Grading of tooth mobility; (d) Significance of the exposure site and bleeding.
* **Brief Answers (2 Marks each):** (1) Three C's; (2) Menstrual toothache; (3) Percussion test in a child; (4) Transillumination; (5) Why is a pulp test unreliable in deciduous teeth?"""
            },
            {
                "title": "2. Scheme of Diagnosis",
                "content": """1. **History**, medical and dental, with the pain history.
2. **Extraoral** and **intraoral** examination.
3. **Coronal** evaluation of the tooth.
4. **Mobility, percussion, palpation.**
5. **Radiographs.**
6. **Exposure site** and bleeding, seen during treatment.
7. **Pulp testing** (Chapter 52).

* **A diagnostician needs (TOP p338):** knowledge of percussion, palpation, probing and pulp testing; of pathosis and its radiographic and clinical signs; awareness of treatment modalities; and above all, a **questioning mind**.
* A complete history will not decide the treatment, but may modify it, especially if the patient's health has changed *(TOP p338-339)*."""
            },
            {
                "title": "3. Pain History in a Child",
                "content": """*(TOP Reference, p339)*

* Children are **not good historians**. Symptoms mislead because of apprehension and parent involvement. A large lesion may give **no complaint**, and a child may complain of pain from **fear** without a deep lesion.

### Six Questions to Ask

1. Do you have any discomfort on eating **ice cream** or drinking **hot soup**?
2. What happens when you eat anything **sweet** like a candy bar?
3. Does your tooth bother you at **night** when you go to sleep?
4. **How long** does the pain last?
5. Does your tooth **jump** when you hit it with a tooth brush or spoon?
6. **How often** do you get this pain?

**Purpose:** to see whether the tooth is influenced by thermal or chemical stimuli or percussion. **Spontaneous pain at night indicates trouble.**"""
            },
            {
                "title": "4. Analysis of Pain",
                "content": """*(TPD Reference, p620-621)*

Record the type, duration, frequency, location, spread, and aggravating (printed "aggregating") and relieving factors.

| Heading | Question or meaning |
| :--- | :--- |
| **Mode** | Spontaneous or provoked? |
| **Periodicity** | Temporal pattern, or sporadic? **Early pulpitis:** symptoms in the evening or after a meal |
| **Frequency** | Persistent since it began, or intermittent? |
| **Duration** | How long do symptoms last? |
| **Quality** | **Dull, aching:** bony origin. **Throbbing, pounding, pulsing:** vascular origin. **Sharp, recurrent, stabbing:** nerve root complexes, irreversible pulpitis |
| **Postural change** | Worse on bending over or blowing the nose: **maxillary sinus** |
| **Time of day** | Pain in masticatory muscles on working: occlusal disharmony, TMJ dysfunction or acute pulpalgia |
| **Hormonal** | **Menstrual toothache** from body fluid retention; teeth tender to percussion; ends with the cycle |

### Types of Pain (TPD p621)

| Type | Meaning |
| :--- | :--- |
| **Momentary** | Response to hot or cold that disappears: pathosis limited to the **coronal pulp** |
| **Persistent** | Widespread inflammation, extending into the **radicular filaments** |
| **Spontaneous** | Throbbing, constant, keeps the child awake: **irreversible pulpitis** |
| **Provoked** | By thermal, chemical or mechanical irritant, ends with it: dentine sensitivity from a deep lesion or faulty restoration; pulp is **reversible** |

**Note:** bending over also worsens irreversible pulpitis *(TPD p617; TOP p338)*, so posture alone does not separate tooth from sinus."""
            },
            {
                "title": "5. Clinical Examination",
                "content": """* **Extraoral (TOP p339):** localized swelling, color change, bruises, abrasions, cuts or scars; face, lips and neck. **Enlarged lymph nodes** show the spread of inflammation.
* **Intraoral (TOP p339):** vestibules, buccal and lingual mucosa, palate, for swelling, **sinus tract** or color change; then carious lesions and discolorations.
* **Visual and tactile (TPD p621):** the simplest test, often done casually. Check the **three C's: color, contour, consistency**.
* **Coronal evaluation (TOP p339):** mirror, explorer and possibly a **fiber optic light**, for caries, defective restoration, discoloration, enamel loss. **Transillumination** locates vertical and horizontal fractures.
* **Percussion (TPD p621):** pain means the periodontal ligament is inflamed. In a child, apply **finger pressure** and **watch the eyes**.
* **Palpation (TPD p621):** light fingertip pressure for tissue consistency and pain; shows presence, intensity and location of pain and **bony crepitus**."""
            },
            {
                "title": "6. Mobility",
                "content": """*(TPD Reference, p621)*

* In a primary tooth mobility may be **physiological or pathological**. The book states that mobility is "directly proportional to the integrity of the attachment apparatus" (as printed; the sense is that mobility rises as the attachment is lost).
* **Method:** two **mouth mirror handles**, alternating lateral forces in a faciolingual direction.

| Grade (Wymans Index, 1975, as printed) | Movement |
| :--- | :--- |
| **0** | Horizontal, less than 0.2 mm |
| **1** | Horizontal, 0.2 to 1 mm |
| **2** | Horizontal, 1 to 2 mm |
| **3** | Horizontal, more than 2 mm, **and vertical** |"""
            },
            {
                "title": "7. Radiographs, Exposure Site and Pulp Testing",
                "content": """*(TPD Reference, p621)*

* **Recent preoperative radiographs** are a prerequisite for pulp therapy in primary and young permanent teeth. They show pathology and the **position of the succedaneous tooth**, and so decide whether to treat.

| Exposure site | Meaning |
| :--- | :--- |
| **Light red blood, easily arrested** | Inflammation limited to the **coronal pulp** |
| **Deep red blood** | Inflammation has extended into the **root canals** of primary molars |

* **Pulp testing** suits mature permanent teeth. It is **not reliable in deciduous teeth**: fear of the electric vitalometer gives inaccurate results, and newly erupted teeth have **incomplete innervation**. See Chapter 52."""
            },
            {
                "title": "8. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Pain words:** dull is bone, throbbing is vessel, stabbing is nerve *(TPD p620)*.
* **Catch question:** which test needs you to watch the child's face? **Percussion** by finger pressure *(TPD p621)*.
* **Catch question:** what single sign at operation tells the level of inflammation? **Color and control of bleeding** *(TPD p621)*.
* **Grade 3** is the only grade with **vertical** movement *(TPD p621)*."""
            },
            {
                "title": "9. Must-Draw Diagram: From Pain to Diagnosis",
                "content": """Draw a **flowchart**: pain provoked or spontaneous, lingering or not, leading to reversible or irreversible pulpitis; add the **bleeding** and **mobility** keys. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Provoked versus Spontaneous Pain (TPD p621)",
                "headers": ["Feature", "Provoked", "Spontaneous"],
                "rows": [
                    ["Start", "Thermal, chemical or mechanical irritant", "By itself"],
                    ["End", "When the stimulus is removed", "Constant, throbbing"],
                    ["Night", "Not typical", "May keep the patient awake"],
                    ["Pulp", "Reversible stage", "Irreversible pulpitis"]
                ]
            },
            {
                "title": "Bleeding at the Exposure Site (TPD p621)",
                "headers": ["Feature", "Light red", "Deep red"],
                "rows": [
                    ["Control", "Arrested easily", "Not described as easily arrested"],
                    ["Extent", "Coronal pulp", "Into the root canals"]
                ]
            }
        ],
        "must_draw": "Decision chart from provoked or spontaneous pain to diagnosis, with keys for bleeding color and mobility grades.",
        "viva_questions": [
            "Why is a child's pain history unreliable? (Answer: Apprehension and parent involvement; large lesions may be painless and fear may mimic pain [TOP p339].)",
            "Ask a child two questions about pain. (Answer: Ice cream or hot soup discomfort; does the tooth bother you at night [TOP p339].)",
            "What does spontaneous night pain mean? (Answer: Irreversible pulpitis [TPD p621].)",
            "What does momentary pain mean? (Answer: Pathosis limited to the coronal pulp [TPD p621].)",
            "What does persistent pain mean? (Answer: Inflammation extending into the radicular filaments [TPD p621].)",
            "Origin of throbbing pain? (Answer: Vascular [TPD p620].)",
            "Origin of dull aching pain? (Answer: Bony [TPD p620].)",
            "Pain on blowing the nose suggests? (Answer: Maxillary sinus involvement [TPD p620].)",
            "Cause of menstrual toothache? (Answer: Increased body fluid retention [TPD p621].)",
            "What are the three C's? (Answer: Color, contour, consistency [TPD p621].)",
            "How is mobility tested? (Answer: Alternating lateral force with two mouth mirror handles [TPD p621].)",
            "Grade 2 mobility? (Answer: Horizontal, 1 to 2 mm [TPD p621].)",
            "How is percussion done in a child? (Answer: Finger pressure while watching the eyes [TPD p621].)",
            "What does palpation detect? (Answer: Tissue consistency, pain and bony crepitus [TPD p621].)",
            "Meaning of deep red bleeding at an exposure? (Answer: Inflammation has reached the root canals [TPD p621].)",
            "Why take a preoperative radiograph? (Answer: Shows pathology and the succedaneous tooth, and decides pulp therapy [TPD p621].)",
            "Why are pulp tests unreliable in deciduous teeth? (Answer: Fear, and incomplete innervation of newly erupted teeth [TPD p621].)"
        ]
    },
]
