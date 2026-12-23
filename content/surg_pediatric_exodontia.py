# -*- coding: utf-8 -*-
"""
Pedodontics Pro - Section 12: Oral Surgical Procedures in Children
Chapter 62: Pediatric Exodontia
Sources: TPD4 Reference (4th edition) Ch 62 (PDF p791-800), merged with TOP Reference 10.2
(PDF p478-482). The 3rd edition (TPD Reference, PDF p727-735) has the same clinical content.
The technique flow chart (TPD4 p794) and TOP Fig. 10.6 (p480) were read from page images.

Essay topics:

1. Extraction in Children: Definition, Indications, Contraindications and Preparation
2. Principles and Techniques of Extraction; Permanent Teeth and Roots
3. Extraction of Primary Teeth and Preparing the Child
4. Complications, Control of Hemorrhage and Postoperative Care
"""

CHAPTERS = [
    # ------------------------------------------------------------------
    # TOPIC 1
    # ------------------------------------------------------------------
    {
        "id": "surg_ch62_indications_contraindications",
        "title": "Extraction in Children: Definition, Indications, Contraindications and Preparation",
        "badge": "15-Mark Essay Model",
        "category": "Oral Surgery and Trauma",
        "reading_time": "11 min read",
        "key_points": [
            "Ideal extraction: painless removal of the whole tooth or root with minimum trauma, so that the wound heals uneventfully with no postoperative problem (TPD4 Reference, p791; TOP Reference, p478).",
            "In children the main reasons are unrestorable caries, over-retained primary teeth that deflect successors, sinus openings and poor periapical prognosis (TOP Reference, p478).",
            "Two absolute contraindications: haemangioma and arteriovenous fistula; rubber band extraction can be done instead (TOP Reference, p479).",
            "Acute stomatitis, Vincent's infection and herpetic stomatitis are cleared first; acute dentoalveolar abscess with cellulitis is the exception and needs immediate extraction (TOP Reference, p478).",
            "Wait at least 1 year after irradiation and 6 months after myocardial infarction (TPD4 Reference, p792).",
            "Extract before radiation therapy, not after it (TPD4 Reference, p792; TOP Reference, p478).",
            "General anesthesia: nothing by mouth for at least 6 hours (TPD4 Reference, p792)."
        ],
        "clinical_pearl": "Most contraindications only mean 'not yet' or 'not without the physician'. The two that mean 'do not pull this tooth' are vascular: haemangioma and arteriovenous fistula. Suspect them before every extraction, because the bleeding cannot be controlled at the chairside.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** What are the indications and contraindications for tooth extraction? (questionnaire item 1, *TPD4 Reference, p800*; self-assessment item 3, *TOP Reference, p482*). Add preoperative preparation.
* **Short Notes (5 Marks each):** (a) Contraindications of extraction in children; (b) Pre-extraction radiograph; (c) What are the pediatric considerations in oral surgery? (*TOP p482*).
* **Brief Answers (2 Marks each):** (1) Define ideal extraction; (2) Two absolute contraindications; (3) Rubber band extraction; (4) Waiting time after irradiation; (5) Diet advice for a diabetic child.

### Formal Verbatim Definitions
> **Ideal tooth extraction (TPD4):** "The ideal tooth extraction is the procedure of painless removal of whole tooth, or root with minimum trauma to soft tissue and hard tissue so that the wound heals uneventfully and with no postoperative problem." *(TPD4 Reference, p791)*

> **Ideal extraction (TOP):** "An ideal extraction is the painless removal of the whole tooth or root or the remaining portion of the tooth with minimal trauma to the investing tissues, so that the wound heals uneventfully and no future problems are created." *(TOP Reference, p478)*

* TPD4 warns that dentists often treat extraction as minor and, without proper training, attempt difficult cases. Evaluate the care involved, the anesthesia and a good radiograph first *(TPD4 p791)*."""
            },
            {
                "title": "2. Indications",
                "content": """### Primary Teeth *(TOP Reference, p478)*
1. Hopelessly carious and not restorable.
2. Extensive decay with death of the pulp, reaching down into the **bifurcation**.
3. Interference with normal eruption and alignment of the successors: (a) improper root resorption deflecting the erupting tooth, mainly in **lower anteriors**; (b) irregular resorption of molar roots, one root resorbing more slowly than the others; (c) retained primary tooth when the permanent tooth is present and in a normal position to erupt.
4. A **sinus opening** through the mucoperiosteum overlying the root.
5. Radiographic periapical pathosis with very poor prognosis.
6. Root fractured by trauma, with later infection.
7. Rudimentary supernumerary teeth or **mesiodens** preventing eruption or causing malalignment.

### General List, Primary and Permanent Teeth *(TPD4 Reference, p791-792)*
| Group | Indications |
| :--- | :--- |
| **Disease of the tooth** | Advanced caries and its sequelae; pulpal lesions (pulpitis, pink spot, pulp polyp); teeth affected by crown (as printed), abrasion, attrition or hypoplasia |
| **Disease around the tooth** | Periodontal disease; foci of infection; teeth involved in tumors or cysts |
| **Trauma** | Dislocation from the socket (avulsion); teeth in a fracture line |
| **Position and eruption** | Over-retained teeth; impacted and supernumerary teeth; healthy teeth to correct malocclusion; decayed 1st or 2nd molars to prevent impaction of 3rd molars |
| **Treatment planning** | Esthetic reasons; prosthodontic reasons; teeth in the area of direct therapeutic irradiation |"""
            },
            {
                "title": "3. Contraindications",
                "content": """TPD4: there are **few absolute contraindications**. It is sometimes best to treat the infection first and extract when the acute symptoms subside; analgesics and antibiotics keep the patient comfortable *(TPD4 p792)*.

### Local
| Condition | What to do | Source |
| :--- | :--- | :--- |
| Necrotising ulcerative gingivitis (Vincent's), herpetic gingivostomatitis, stomatitis | Eliminate first: virulent or numerous organisms can cause **bacteremia** | TPD4 p792; TOP p478 |
| **Acute dentoalveolar abscess with cellulitis** | **Exception: immediate extraction**, with antibiotics before and after | TOP p478 |
| Pericoronitis | Delay if difficult surgery with bone removal is expected | TPD4 p792 |
| Previously irradiated area | Allow **at least 1 year** for circulation to recover | TPD4 p792 |
| Malignancy | Trauma speeds growth and spread of the tumor | TOP p478 |

### Systemic
| Condition | What to do | Source |
| :--- | :--- | :--- |
| Acute systemic infections of childhood | Delay: lowered resistance | TOP p479 |
| Blood dyscrasias, untreated coagulopathies | Infection and hemorrhage risk; consult a hematologist | TOP p479; TPD4 p792 |
| Rheumatic heart disease, congenital heart disease, kidney disease | Antibiotic coverage; consult the physician | TOP p479 |
| Diabetes mellitus | Consult first; the child keeps the **same diet in quality and quantity** after extraction | TOP p479 (TPD4: uncontrolled diabetes, p792) |
| Adrenal insufficiency; general debilitation | Relative contraindication | TPD4 p792 |
| Myocardial infarction | Wait **6 months** | TPD4 p792 |

### Absolute Contraindications *(TOP Reference, p479)*
1. **Haemangioma**
2. **Arteriovenous fistula**

**Rubber band extraction** can be done in these cases: a rubber band is tied around the tooth and the tooth slowly extrudes out of the socket.

[NOTE] **Tumors, two statements to keep apart.** TPD4 lists teeth involved in tumors or cysts as an *indication* (p792); TOP lists malignancy as a *contraindication* (p478). Both agree that teeth are extracted *before* the jaw is irradiated."""
            },
            {
                "title": "4. Preoperative Assessment, Radiographs and Anesthesia",
                "content": """### Assessment *(TPD4 Reference, p792)*
1. History of general disease, nervousness or difficult extractions: this governs anesthesia and procedure.
2. Observe cleanliness and oral hygiene; scale **at least one week** before surgery in neglected mouths.
3. A sick or fatigued patient rests first; a highly apprehensive patient receives sedation.
4. For general anesthesia: omit the previous meal; nothing by mouth for **at least 6 hours**.
5. Antiseptic mouth rinse if the gingiva is inflamed or infected.
6. Remove removable prostheses.
7. Prophylactic antibiotics are recommended in all medically compromised patients (as stated by TPD4).

### Pre-extraction Radiograph *(TPD4 Reference, p792)*
**Purpose:** to show the whole root structure and the alveolar bone investing the tooth. **Views:** IOPA, lateral oblique, OPG.

**Main indications:**

* History of difficult or attempted extractions; a tooth resistant to forceps; removal by dissection planned.
* Close relation to the **maxillary sinus, inferior alveolar canal or mental nerves**.
* All 3rd molars, in-standing premolars, misplaced canines.
* Pulpless teeth with resorbed roots; periodontally affected, traumatized or **isolated** teeth.
* Partially erupted, unerupted, retained root, **retained deciduous** or **submerged** tooth.
* Conditions with abnormal teeth or bone:

| Condition | Why it matters |
| :--- | :--- |
| Cleidocranial dysostosis | Pseudo-anodontia |
| Osteitis deformans | Hypercementosed roots |
| Therapeutic irradiation | Poor bone healing (reason added; TPD4 gives only the name) |
| Osteopetrosis | Dense bone (reason added; TPD4 gives only the name) |

### Choice of Anesthesia *(TPD4 Reference, p792)*
* Most extractions can be done under **local anesthesia alone**; sedation can be added for nervousness.
* In young children **general anesthesia** may be indicated to facilitate management.
* Observe in a recovery area until fit to go home unaided or accompanied by an adult; no driving."""
            },
            {
                "title": "5. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Two absolute contraindications:** haemangioma, arteriovenous fistula *(TOP p479)*.
* **1 year** after irradiation; **6 months** after infarction *(TPD4 p792)*.
* **Catch question:** acute infection means wait. When not? Acute dentoalveolar abscess with cellulitis: extract immediately under antibiotics *(TOP p478)*.
* **Catch question:** why must a diabetic child eat the same diet afterwards? Because the diet should stay the same in quality and quantity after the extraction; plan with the physician *(TOP p479)*.
* **Catch question:** which root resorption fault deflects lower incisors? Improper resorption of the primary root *(TOP p478)*."""
            },
            {
                "title": "6. Must-Draw Diagram: Extract, Wait or Do Not Extract",
                "content": """Draw a **three-column decision chart**: extract now, wait or consult, and never with forceps, with the examples and waiting times in each. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Contraindications: TPD4 Reference versus TOP Reference",
                "headers": ["Point", "TPD4 Reference (p792)", "TOP Reference (p478-479)"],
                "rows": [
                    ["Absolute", "Few; none named", "Haemangioma, arteriovenous fistula"],
                    ["Acute infection", "Treat first, extract when acute symptoms subside", "Same, except abscess with cellulitis: extract at once"],
                    ["Tumors", "Involved teeth are an indication", "Malignancy is a contraindication"],
                    ["Irradiation", "Extract before; wait 1 year after", "Extract before"],
                    ["Heart", "Myocardial infarction: 6 months", "Rheumatic and congenital disease: antibiotic cover"]
                ]
            }
        ],
        "must_draw": "Three-column decision chart: extract now, wait or consult (with waiting times), and never with forceps (haemangioma, arteriovenous fistula: rubber band extraction).",
        "viva_questions": [
            "Define ideal extraction. (Answer: Painless removal of the whole tooth or root with minimum trauma to soft and hard tissue so that the wound heals uneventfully with no postoperative problem [TPD4 p791].)",
            "Name the two absolute contraindications. (Answer: Haemangioma and arteriovenous fistula [TOP p479].)",
            "What can be done in those cases? (Answer: Rubber band extraction [TOP p479].)",
            "Which acute infection needs immediate extraction? (Answer: Acute dentoalveolar abscess with cellulitis [TOP p478].)",
            "Why avoid extraction in herpetic stomatitis? (Answer: Risk of bacteremia when organisms are virulent or numerous [TOP p478].)",
            "How long do you wait after irradiation? (Answer: At least 1 year [TPD4 p792].)",
            "How long after myocardial infarction? (Answer: 6 months [TPD4 p792].)",
            "Why is malignancy a contraindication? (Answer: Trauma enhances growth and spread of the tumor [TOP p478].)",
            "Give three signs that a primary tooth is unrestorable or hopeless. (Answer: Decay into the bifurcation, sinus opening, periapical pathosis with poor prognosis [TOP p478].)",
            "Which primary teeth commonly deflect their successors? (Answer: Lower anteriors [TOP p478].)",
            "Name three views used before extraction. (Answer: IOPA, lateral oblique, OPG [TPD4 p792].)",
            "Why take a radiograph in osteitis deformans? (Answer: Roots are hypercementosed [TPD4 p792].)",
            "How long is a child kept fasting before general anesthesia? (Answer: At least 6 hours [TPD4 p792].)",
            "When should scaling be done? (Answer: At least one week before surgery [TPD4 p792].)",
            "What cover does a child with congenital heart disease need? (Answer: Proper antibiotic coverage and physician consultation [TOP p479].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 2
    # ------------------------------------------------------------------
    {
        "id": "surg_ch62_principles_techniques",
        "title": "Principles and Techniques of Extraction: Permanent Teeth and Roots",
        "badge": "15-Mark Essay Model",
        "category": "Oral Surgery and Trauma",
        "reading_time": "12 min read",
        "key_points": [
            "Three mechanical principles: expansion of the socket, lever and fulcrum, insertion of a wedge (TPD4 Reference, p793).",
            "Four techniques: forceps (closed), elevator, transalveolar (open) and odontotomy (TPD4 Reference, p793).",
            "The operator stands on the right hand side, except for the right mandibular quadrant, where the operator stands behind (TPD4 Reference, p794; TOP Reference, p481).",
            "Chair height: maxillary site 8 cm below the operator's shoulder; mandibular 16 cm below the elbow (TPD4 Reference, p794).",
            "Moon's probe detaches the cervical gingiva before the forceps are applied (TPD4 Reference, p794).",
            "Upper central incisors can be rotated; the upper first molar is removed without rotation (TPD4 Reference, p794-796).",
            "Mandibular molar roots: elevator between them with the interradicular septum as the fulcrum (TPD4 Reference, p796)."
        ],
        "clinical_pearl": "Root shape decides movement. One conical root can be rotated; roots that are flat, multiple or divergent are rocked. If a tooth resists sensible force, stop and take a radiograph rather than squeeze harder.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe the techniques of extraction (questionnaire item 2, *TPD4 Reference, p800*). Add principles and positions.
* **Short Notes (5 Marks each):** (a) Explain the principles of extraction (item 3; *TOP p482* item 2); (b) What are the operating positions for extracting different teeth? (item 4); (c) Extraction of roots.
* **Brief Answers (2 Marks each):** (1) Odontotomy; (2) Moon's probe; (3) Elevator as a wedge; (4) Chair height for maxillary teeth; (5) Open beak technique."""
            },
            {
                "title": "2. Mechanical Principles",
                "content": """*(TPD4 Reference, p793)*

| Principle | What it is | Used with |
| :--- | :--- | :--- |
| **Expansion of the socket** | The tooth is the **dilating instrument**; crestal and principal PDL fibers separate and the socket widens | Forceps |
| **Lever and fulcrum** | Forces a tooth or root out along the **path of least resistance** | Elevators |
| **Insertion of a wedge** | Between the root surface and the bony socket wall, so the tooth rises in its socket | Elevators, forceps beaks (beaks added) |"""
            },
            {
                "title": "3. Exodontia Techniques",
                "content": """*(TPD4 Reference, p793-794)*
### I. Forceps Technique (Closed)
Most commonly used; least trauma if used judiciously. **Not for** hypercementosed or deformed roots.

1. Seat the beaks as far **apically** as possible, after reflecting the cervical gingiva, without compressing soft tissue.
2. Place the beaks as **parallel** as possible to the long axis.
3. Avoid **excessive force**: the process or the tooth may fracture.

In multiple extractions reflect the marginal gingiva and smooth sharp prominences, but preserve ridge height and breadth for a future denture.

### II. Elevator Technique
| | As a lever | As a wedge |
| :--- | :--- | :--- |
| Removes | Whole or nearly whole roots | Small root tips |
| How | Alveolar crest is the fulcrum | Displacement |
| Then | Remove compressed bone with a file or rongeur: less pain and infection | If the tip does not dislodge easily, use the open view method |

Avoid traumatizing the gingiva and loosening adjacent teeth. **Elevators shown (Figs 62.3A to D, p794):** straight, Cryer, Miller and periosteal.

### III. Transalveolar Method (Open View Technique)
For roots inaccessible to forceps or elevator, roots that cannot be luxated with simple forces, or roots covered by bone. **Far less traumatic** than prolonged forceps or elevator attempts.

### IV. Odontotomy
Cutting the tooth apart: multirooted deciduous or permanent teeth with **divergent roots** and a decayed crown."""
            },
            {
                "title": "4. Position and Step-by-Step Technique",
                "content": """### Position of the Operator and Chair
| Site | Operator | Chair |
| :--- | :--- | :--- |
| Maxillary teeth | Right hand side of the patient | Site about **8 cm below the shoulder** of the operator |
| Mandibular left and anterior | Right hand side | About **16 cm below the elbow** |
| **Mandibular right quadrant** | **Behind** the patient | Adjusted for a clear view |

*(TPD4 Reference, p794)* TOP uses the same quadrant rule (in front and to the side; right mandible: in back and to the side) but advises a **sitting** position for four-handed dentistry *(TOP Reference, p479, p481)*. Good illumination is essential *(TPD4 p794)*.

### Technique (Flow Chart) *(TPD4 Reference, p794)*
1. Administer local anesthesia.
2. Detach the gingiva at the cervical region with **Moon's probe**.
3. Insert the beaks under the gingiva as far as possible on the outer and inner aspects.
4. Adapt the forceps and grasp the **root** firmly, beaks parallel to the long axis.
5. Other hand, **maxilla:** reflect the cheek or lip and stabilize the head in the head rest.
6. Other hand, **mandible:** support the mandible and retract the cheek or lip.
7. Grasp the handles with enough force to hold the tooth firmly but not to crush it.
8. Rotate or rock carefully according to root shape until the PDL is broken and the socket dilated; take the tooth out."""
            },
            {
                "title": "5. Individual Permanent Teeth",
                "content": """### Maxillary Teeth *(TPD4 Reference, p794-796)*
| Tooth | Root | Forceps and movement |
| :--- | :--- | :--- |
| **Central incisor** | Conical, rarely curved | Straight wide beaked; **rotate** one way then the other, slight traction |
| **Lateral incisor** | Slender, flattened mesially and distally | Fine bladed |
| **Canine** | Long, frequent apical curvature; can be the **most difficult** upper tooth | Beaks as high as possible; rotate back and forth with upward pressure, then traction. **Labial plate** often fractures |
| **1st premolar** | Two fine roots, curved and divergent; fractures readily | Universal or bayonet; buccopalatal rocking; direction of least resistance |
| **2nd premolar** | One root; much easier | Careful rotary motion with buccal rocking and gradual traction |
| **1st molar** | Three divergent; **palatal** strongest and longest; buccal often curve distally | Universal or bayonet; rock buccally, buccopalatal traction, **no rotation** |
| **2nd molar** | Similar | Same; moderate torsion permissible |
| **3rd molar** | Crown more posterior than roots | Same forceps. Buccally inclined: easy. Distally inclined: may fracture |

**Semi-erupted upper 3rd molar:** no forceps unless both buccal and lingual surfaces are visible. Upward pressure may push it into the **maxillary antrum** *(TPD4 p796)*.

### Mandibular Teeth *(TPD4 Reference, p796)*
| Tooth | Root | Forceps and movement |
| :--- | :--- | :--- |
| **Incisors** | Fine, flattened sides; thin alveolar process | Fine bladed (lower universal); rock **labially** |
| **Canine** | Long, bulky, firmly embedded; apex often distal | Heavier bladed; **buccolingual** |
| **Premolars** | Tapering; thick compact bone | Blades giving **two point contact**; first movement firm but gentle; torsion freely, with buccolingual rocking |
| **Molars** | | Full molar forceps; buccolingual pressure, delivered by **secondary rotation**. 2nd and 3rd: mesial elevator first helps |"""
            },
            {
                "title": "6. Extraction of Roots",
                "content": """*(TPD4 Reference, p796)*

| Situation | Method |
| :--- | :--- |
| Root not decayed | Forceps: bayonet or universal in the upper jaw; premolar type in the mandible |
| Forceps cannot be applied | Elevator |
| **Open beak technique** | Alveolar **bone** rather than the root is grasped; remove crushed bone afterwards |
| **Mandibular molar roots** | Straight or **Cryer** elevator between them, **interradicular septum** as fulcrum; if joined, separate with a bur first |
| **Maxillary molar roots** | Distobuccal and palatal together with forceps; mesiobuccal separately with forceps or a small elevator |
| Under the gingival margin or embedded in bone | Open view method |"""
            },
            {
                "title": "7. High-Yield Viva Pearls & Rapid Review",
                "content": """* **8 cm** below the shoulder, **16 cm** below the elbow *(TPD4 p794)*.
* **Behind the patient** only for the right lower quadrant *(TPD4 p794)*.
* **Print points:** TPD4 prints beaks "sealed" (read seated), "hypercementoid", "gradual fraction" (read traction), "carefully socked" (read rocked) and "tulcorum" (read fulcrum). It also prints "three time mechanical principles" and "periodontal ligament (PDL) injection" where only the ligament is meant *(TPD4 p793-796)*.
* **Open or closed?** The TPD4 list labels the elevator technique "Open method" (p793), yet its text sends a tip that will not dislodge to an "open view method" (p794). Quote the list as printed, and keep "open view" for the transalveolar method.
* **Catch question:** what is the fulcrum when a lower molar root is elevated? The interradicular septum *(TPD4 p796)*.
* **Catch question:** is the open method more traumatic? No, it is far less traumatic than prolonged blind attempts *(TPD4 p794)*."""
            },
            {
                "title": "8. Must-Draw Diagram: Three Principles",
                "content": """Draw three sockets side by side: **expansion** with forceps, **lever and fulcrum** on the alveolar crest, and **wedge** between root and socket wall. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Closed versus Open Extraction (TPD4 p793-794)",
                "headers": ["Feature", "Closed (forceps, elevator)", "Open (transalveolar)"],
                "rows": [
                    ["Use", "Most teeth", "Inaccessible, bone covered or non-luxating roots"],
                    ["Flap and bone removal", "Usually none", "Needed"],
                    ["Trauma", "Least if judicious", "Less than prolonged blind attempts"],
                    ["Avoid in", "Hypercementosed or deformed roots", "Teeth that come with simple forces"]
                ]
            }
        ],
        "must_draw": "Three sockets showing the principles: expansion by forceps, lever with the alveolar crest as fulcrum, and wedge between root and socket wall.",
        "viva_questions": [
            "Name the three mechanical principles of extraction. (Answer: Expansion of the socket, lever and fulcrum, insertion of a wedge [TPD4 p793].)",
            "Which instrument dilates the socket? (Answer: The tooth itself, held in the forceps [TPD4 p793].)",
            "Name four exodontia techniques. (Answer: Forceps, elevator, transalveolar, odontotomy [TPD4 p793].)",
            "What is odontotomy? (Answer: Cutting a tooth apart to simplify its removal, as in divergent roots with a decayed crown [TPD4 p794].)",
            "What is Moon's probe used for? (Answer: Detaching the cervical gingiva before extraction [TPD4 p794].)",
            "Where do you stand for a lower right molar? (Answer: Behind the patient [TPD4 p794].)",
            "What is the chair height for upper teeth? (Answer: Site about 8 cm below the operator's shoulder [TPD4 p794].)",
            "And for lower teeth? (Answer: About 16 cm below the elbow [TPD4 p794].)",
            "Which upper tooth can be rotated safely? (Answer: Central incisor, conical root [TPD4 p794].)",
            "Why is the upper canine difficult? (Answer: Long root with frequent apical curvature; the labial plate often fractures [TPD4 p796].)",
            "Why does the upper first premolar fracture? (Answer: Two fine, curved, divergent roots [TPD4 p796].)",
            "What is the longest root of the upper first molar? (Answer: Palatal [TPD4 p796].)",
            "What risk comes with upward pressure on an upper third molar? (Answer: Displacement into the maxillary antrum [TPD4 p796].)",
            "What is the open beak technique? (Answer: Grasping alveolar bone instead of the root, then removing the crushed bone [TPD4 p796].)",
            "How are fused mandibular molar roots removed? (Answer: Separate with a bur, then elevate each using the interradicular septum [TPD4 p796].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 3
    # ------------------------------------------------------------------
    {
        "id": "surg_ch62_primary_teeth",
        "title": "Extraction of Primary Teeth and Preparing the Child and Parent",
        "badge": "15-Mark Essay Model",
        "category": "Oral Surgery and Trauma",
        "reading_time": "12 min read",
        "key_points": [
            "The main consideration is to avoid injury to the developing permanent dentition (TPD4 Reference, p798).",
            "The most critical step is giving local anesthesia; a child who allows it will cooperate for the extraction (TPD4 Reference, p798).",
            "Tell an 8 to 10 year old four to seven days ahead; tell a younger child on the day (Baldwin 1966; TOP Reference, p479).",
            "Primary molars: slight lingual force, then a sustained buccal force (TOP Reference, p481).",
            "Primary maxillary anteriors have round roots: apical, slight lingual, unscrewing motion, labial delivery (TOP Reference, p481).",
            "Do not place beaks high on the roots and do not curette periapical granulomas: the tooth bud lies there (TOP Reference, p481).",
            "A root tip close to the tooth bud is left to resorb or to appear with the erupting tooth (TPD4 Reference, p798)."
        ],
        "clinical_pearl": "The successor's crown sits between the roots of a primary molar. That one fact explains fine beaks placed on the root and not deep, no curette, no blind digging for a root tip, and checking every extracted root for a clean end.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Write a note on extraction of deciduous teeth (questionnaire item 5, *TPD4 Reference, p800*). Add preparation of child and parent, forces and precautions.
* **Short Notes (5 Marks each):** (a) Preoperative preparation of the parent and the child; (b) Forces used in primary teeth; (c) Management of a fractured primary root; (d) Behavior shaping before extraction.
* **Brief Answers (2 Marks each):** (1) Why no curettage? (2) Fractured versus resorbed root end; (3) When to tell the child; (4) Euphemisms for the needle; (5) What if the tooth bud comes out?"""
            },
            {
                "title": "2. Preparing the Parent and the Child",
                "content": """### Preparing the Parent *(TOP Reference, p479)*
1. **Parental consent** is a must before the procedure on a minor.
2. If restorability is doubtful, discuss possible removal **before** treatment begins.
3. Reassure about bleeding and pain: postoperative pain usually does not occur with a primary tooth.
4. Ask the parent **not to discuss** what will be done; a poor choice of words can frighten the child.

### Preparing the Child *(TOP Reference, p479)*
| What to do | Why it matters |
| :--- | :--- |
| 8 to 10 years: tell **four to seven days** in advance | Needs a working through period (Baldwin 1966) |
| Younger child: tell on the **day** of the appointment | Adjusts better without a long wait (reason added) |
| Keep the tray **behind the chair** | Instruments frighten |
| Hide the needle with a finger; never hold it in front of the child | Same |
| Explain a **pinch or ant bite**, and the numbness | The child is prepared for it |
| Push on the shoulder to show **pressure** | Pressure will be felt; pain will not |
| Test anesthesia with an elevator in the crevice and watch the **eyes** | The child's verbal answer may not be reliable |"""
            },
            {
                "title": "3. Behavior Shaping before Anesthesia",
                "content": """TPD4: pulse rate and blood pressure rise during the injection, so most anxiety is generated in this phase *(TPD4 Reference, p798)*.

| Method | How |
| :--- | :--- |
| **First step** | Make the child comfortable; friendly talk; explain the merits of removal at the child's developmental level |
| **Tell-show-feel-do** | Describe from topical anesthetic to reward; let the child feel an empty syringe **without a needle**; do not load or bring the needle in front; cover the child's eye with one hand |
| **Euphemisms** | Needle as a **mosquito bite**; solution as water to flush out bacteria |
| **Audiovisual distraction** | Multisensory distraction |
| **Bite blocks** | For children who tend to close the mouth; prevents injury |
| **Modeling** | A close friend or sibling performs the desired behavior |
| **Physical restraints** | **Last and least preferred**; highly uncooperative or special children |

**Most important in children, by the Points to Remember:** tell-show-feel-do, audiovisual distraction and modeling *(p799)*.

*(TPD4 Reference, p798)*"""
            },
            {
                "title": "4. Technique and Forces",
                "content": """### General Rules
* Examine thoroughly; use **pediatric instruments**, because crown and root form differ from adult teeth *(TPD4 p798)*.
* Blades must be fine enough to pass down the **periodontal membrane** and be applied to the roots *(TPD4 p798)*.
* TPD4 general movement: firm **lingual** movement makes the tooth rise; deliver by moving **buccally** and rotating forwards *(TPD4 p798)*.

### Forces by Tooth *(TOP Reference, p481; Fig. 10.6, p480)*
| Tooth | Root section | Sequence |
| :--- | :--- | :--- |
| **Maxillary anteriors** | **Round** | Apical, slightly lingual (expands the lingual bone), **counterclockwise** unscrewing, single sustained **labial** force |
| **Mandibular anteriors** | **Oval** | Apical, single sustained **labial** force, then counterclockwise motion |
| **Maxillary molars** | **Palatal root curved**; it dictates the direction | Slight lingual force (so as not to fracture the palatal root), single sustained **buccal** force, counterclockwise motion |
| **Mandibular molars** | **Flat mesiodistally, elliptical**; rotary motion contraindicated | Slight lingual, single sustained **buccal** force until loose, then counterclockwise rotation |

**Short form in TOP:** all anteriors, labial pressure with mesial rotation and out to the labial; all molars, lingual then greater buccal pressure and out to the buccal *(TOP p481)*.

[NOTE] **Mandibular molars in TOP:** the same paragraph calls any rotary motion contraindicated and then delivers the loosened tooth with a counterclockwise rotation. Read it as: do not rotate to *loosen*; a turn is used only to deliver a tooth that is already loose (this reading is added)."""
            },
            {
                "title": "5. Protecting the Permanent Tooth",
                "content": """| Danger | Rule | Source |
| :--- | :--- | :--- |
| Beaks high on the primary roots | Avoid: the partially formed permanent tooth may come out with the primary tooth | TOP p481 |
| **Bud removed by accident** | Free bud and surrounding bone in **one piece** from the primary roots, **replace** in the alveolus, **suture** the soft tissue over it | TOP p481 |
| Periapical granuloma | **No curette.** Radiograph at **6 to 8 months** to see whether bone or a cyst has replaced it; a cyst is infrequent | TOP p481 |
| Root fragment, superficial and away from the bud | Remove by re-instrumentation | TPD4 p798 |
| Root fragment **close to the bud** | **Leave it**: it may resorb or appear with the erupting tooth | TPD4 p798 |

**First step with any fragment:** visualize it radiographically before retrieval *(TPD4 p798)*.

### Is the Extracted Root Complete? *(TPD4 Reference, p798)*
| Fractured root | Resorbed root |
| :--- | :--- |
| Flat, shiny surface | Irregular |
| **Sharp** margins | **Irregular** margins |"""
            },
            {
                "title": "6. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Critical step:** the local anesthetic, not the forceps *(TPD4 p798)*.
* **Four to seven days** for ages 8 to 10; same day for younger children *(TOP p479)*.
* **Catch question:** why check the eyes and not the answer? The child's response may not be reliable *(TOP p479)*.
* **Catch question:** you see a premolar bud between the roots of the extracted molar. What now? Replace it with its bone and suture *(TOP p481)*.
* **Catch question:** granuloma at a primary molar. Curette? Never; review radiograph in 6 to 8 months *(TOP p481)*."""
            },
            {
                "title": "7. Must-Draw Diagram: Root Sections, Forces and the Bud",
                "content": """Draw the **four root sections** with their force arrows, and a **primary molar with the premolar bud** between its roots showing the correct beak level. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Extraction of Primary versus Permanent Molars",
                "headers": ["Feature", "Primary molar", "Permanent molar"],
                "rows": [
                    ["Main worry", "Successor tooth bud", "Sinus, nerve, plate fracture"],
                    ["Instrument", "Small pediatric forceps, fine blades (TPD4 p798)", "Full molar forceps (TPD4 p796)"],
                    ["Beak depth", "Not high up on the roots (TOP p481)", "As far apically as possible (TPD4 p793)"],
                    ["Root tip", "Leave if close to the bud (TPD4 p798)", "Elevator or open view (TPD4 p796)"],
                    ["Curettage of a granuloma", "Contraindicated (TOP p481)", "Not restricted by a bud"]
                ]
            }
        ],
        "must_draw": "Four primary root sections (round, oval, curved palatal, flat elliptical) with force arrows, beside a primary molar holding a premolar bud between its roots with the correct beak level.",
        "viva_questions": [
            "What is the main consideration when removing a primary tooth? (Answer: Avoiding injury to the developing permanent dentition [TPD4 p798].)",
            "What is the most critical step? (Answer: Administration of local anesthesia [TPD4 p798].)",
            "When do you tell an 8 to 10 year old about an extraction? (Answer: Four to seven days in advance [TOP p479].)",
            "And a younger child? (Answer: On the day of the appointment [TOP p479].)",
            "How do you explain pressure to a child? (Answer: By pushing on the shoulder [TOP p479].)",
            "How do you confirm anesthesia in a child? (Answer: Elevator in the gingival crevice while watching the eye reaction [TOP p479].)",
            "Which behavior method is the last choice? (Answer: Physical restraint [TPD4 p798].)",
            "What is the root section of upper primary incisors, and the movement? (Answer: Round; unscrewing motion then labial force [TOP p481].)",
            "Root section of lower primary incisors? (Answer: Oval [TOP p481].)",
            "Which root dictates the direction in an upper primary molar? (Answer: The curved palatal root [TOP p481].)",
            "Why is rotation contraindicated in lower primary molars? (Answer: The roots are flat mesiodistally and elliptical [TOP p481].)",
            "Why not place the beaks high on primary roots? (Answer: The partially formed permanent tooth can be removed with the primary tooth [TOP p481].)",
            "What do you do if the bud comes out? (Answer: Free it with its bone in one piece, replace it and suture [TOP p481].)",
            "When is a root fragment left? (Answer: When it is close to the underlying tooth bud [TPD4 p798].)",
            "How does a fractured root end look? (Answer: Flat and shiny with sharp margins [TPD4 p798].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 4
    # ------------------------------------------------------------------
    {
        "id": "surg_ch62_complications_postop",
        "title": "Extraction in Children: Complications, Control of Hemorrhage and Postoperative Care",
        "badge": "10-Mark Essay Model",
        "category": "Oral Surgery and Trauma",
        "reading_time": "10 min read",
        "key_points": [
            "Thirteen operative complications are listed; damage to the permanent successor is the one special to children (TPD4 Reference, p798-799).",
            "Bite on gauze for half an hour (TPD4 Reference, p799; TOP Reference, p481).",
            "Mild bleeding: hot salt water held in the mouth, repeated until 1 pint is used (TOP Reference, p481).",
            "Bleeding not controlled by pressure: suspect alveolar vessels and pack with adrenaline gauze, thrombin gauze or gel foam in thrombin (TOP Reference, p482).",
            "No rinsing for 24 hours and no straw that day (TOP Reference, p482).",
            "Keep the child in the chair for at least 10 minutes before discharge (TPD4 Reference, p799).",
            "Smoking raises alveolar osteitis; stop for five days (TPD4 Reference, p799)."
        ],
        "clinical_pearl": "Tell the parent about the stained pillow before they leave. A little blood mixed with a night of saliva looks like a great deal, and one sentence of warning saves a midnight call.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (10 to 15 Marks):** Complications of extraction in relation to children (questionnaire item 7, *TPD4 Reference, p800*; item 4, *TOP Reference, p482*).
* **Short Notes (5 Marks each):** (a) Enumerate the postextraction instructions given to a patient (item 6, *TPD4 p800*; item 5, *TOP p482*); (b) Control of hemorrhage in children.
* **Brief Answers (2 Marks each):** (1) Gel foam; (2) Hot salt water method; (3) Why no straw? (4) Prevention of dry socket; (5) Blood on the pillow."""
            },
            {
                "title": "2. Operative Complications",
                "content": """*(TPD4 Reference, p798-799)*

| Group | Complications |
| :--- | :--- |
| **Tooth** | Fracture of the tooth; injuries to adjacent teeth; extraction of the wrong tooth; **damage to the permanent successor** |
| **Bone** | Fracture of the alveolar bone; fracture of the tuberosity |
| **Sinus and spaces** | Root displaced in the sinus; maxillary sinus perforation; root displaced in the **submandibular space** |
| **Soft tissue** | Gingival and mucosal lacerations; cheek biting (Points to Remember, p799) |
| **Nerve and vessel** | Injury to the inferior alveolar nerve; hemorrhage and hematoma |
| **Joint** | TMJ trauma |

### Prevention in Children (Collected from the Chapter)
* **Successor:** no deep beaks, no curette, leave a tip near the bud *(TOP p481; TPD4 p798)*.
* **Sinus:** no upward pressure on an upper 3rd molar *(TPD4 p796)*.
* **Mandible and TMJ:** support the mandible with the other hand *(TPD4 p794)*.
* **Lip and cheek:** warn that the area stays numb for a time *(TPD4 p799)*."""
            },
            {
                "title": "3. Control of Hemorrhage in Children",
                "content": """*(TOP Reference, p481-482)*

1. **All cases:** gauze held firmly between the jaws over the site for a **full half hour**. No mouthwash for **6 hours**; vigorous use before the clot forms may stimulate bleeding.
2. **Mild bleeding:** hold **hot salt water** in the mouth until it cools to body temperature; refill and repeat until **1 pint** has been used.
3. **Bleeding not controlled by pressure:** suspect the **alveolar vessels**. Pack the socket with (a) adrenaline on gauze, (b) thrombin on gauze, or (c) **gel foam dipped in thrombin**: needs no removal and prevents secondary hemorrhage.

[NOTE] A small child cannot safely hold hot water. Test the temperature first (safety remark added)."""
            },
            {
                "title": "4. Immediate Care of the Socket",
                "content": """*(TPD4 Reference, p799)*

1. Inspect the socket; remove loose bone fragments; irrigate if necessary.
2. Press the alveolar process together with **thumb and forefinger** to reduce distortion.
3. **Suture** after multiple extractions, and if gingival flaps are loose enough to be approximated.
4. Gauze pack; bite with firm even pressure for **half an hour**: prevents bleeding on the way home and lets a clot form."""
            },
            {
                "title": "5. Postoperative Instructions",
                "content": """### General *(TPD4 Reference, p799)*
| Instruction | Why it matters |
| :--- | :--- |
| No sucking the wound, no tongue in the socket, no rinsing on the first day | Disturbs the clot; may cause **dry socket** |
| Stay quiet for several hours, sitting or with the head elevated | Less bleeding (reason added) |
| Liquids and soft solids; warm or cold, not extremely hot | Protects the clot (reason added) |
| Brush as usual; **warm saline** rinses from the day after | Cleanliness |
| Analgesic **before** the anesthetic wears off | Pain begins when it wears off |
| Cold application; pressure dressing | Limits swelling, which is proportional to surgical trauma |
| No smoking for **five days** | Alveolar osteitis |

### Extra Advice for Children *(TPD4 Reference, p799)*
1. Parent checks the cotton so that the child does not swallow it.
2. Keep the cotton for **30 minutes to 1 hour**; avoid spitting.
3. **Cold food such as ice-cream** aids clot formation.
4. Explain numbness, to avoid **lip or cheek biting**.
5. Seat the child in the chair for **at least 10 minutes** before discharge, to avoid shock symptoms.
6. Close supervision that day; no heavy sports.
7. Distract the child's attention from the wound.

### TOP List *(TOP Reference, p482)*
**For the child:** not dismissed until a clot has formed; blood soaked gauze disposed **out of sight**; small cotton roll held for half an hour after clotting; do not bite the lip; do not disturb the area; no rinsing for **24 hours**; **no straw** that day.

**For the parent:** reinforce the same advice; light meal, no hard food; analgesic if the extraction was traumatic; antibiotic if the area was infected; **blood on the pillow** next day is slight oozing mixed with saliva; call if undue symptoms develop.

[NOTE] **Rinsing, as printed:** TOP says no mouthwash for 6 hours (p481) and no rinsing for 24 hours (p482); TPD4 says no rinsing on the first day (p799). The 24 hour rule satisfies all three."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Half an hour** of gauze; **10 minutes** in the chair; **24 hours** without rinsing; **5 days** without smoking.
* **Gel foam with thrombin:** no removal, no secondary hemorrhage *(TOP p482)*.
* **Catch question:** why no straw? Suction disturbs the clot (TOP gives the rule on p482; TPD4 gives the reason for sucking on p799).
* **Catch question:** when is the analgesic given? Before the anesthetic wears off *(TPD4 p799)*.
* **Catch question:** which complication is special to children? Damage to the permanent successor *(TPD4 p799)*."""
            },
            {
                "title": "7. Must-Draw Diagram: Bleeding Steps and Time Line",
                "content": """Draw the **three-step bleeding ladder** (pressure, hot salt water, socket pack) above a **time line** from 10 minutes to 5 days. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Postoperative Advice: TPD4 Reference versus TOP Reference",
                "headers": ["Point", "TPD4 Reference (p799)", "TOP Reference (p481-482)"],
                "rows": [
                    ["Gauze or cotton", "Half an hour; child 30 minutes to 1 hour", "Full half hour, then cotton roll for half an hour after clotting"],
                    ["Rinsing", "Not on the first day", "No mouthwash 6 hours; no rinsing 24 hours"],
                    ["Food", "Liquids, soft solids, ice-cream", "Light meal, no hard food, no straw"],
                    ["Discharge", "After at least 10 minutes in the chair", "After a clot has formed"],
                    ["Analgesic", "Before the anesthetic wears off", "If the extraction was traumatic"]
                ]
            }
        ],
        "must_draw": "Three-step bleeding ladder (gauze pressure, hot salt water, socket pack) above a time line: 10 minutes, half hour, 6 hours, 24 hours, 5 days.",
        "viva_questions": [
            "Name five operative complications of extraction. (Answer: Tooth fracture, alveolar fracture, root in the sinus, inferior alveolar nerve injury, hemorrhage [TPD4 p798-799].)",
            "Which complication is special to children? (Answer: Damage to the permanent successor [TPD4 p799].)",
            "How long should gauze be held? (Answer: Half an hour [TPD4 p799; TOP p481].)",
            "How is mild bleeding controlled at home? (Answer: Hot salt water held until it cools, repeated up to 1 pint [TOP p481].)",
            "What does bleeding that resists pressure suggest? (Answer: Bleeding from the alveolar vessels [TOP p482].)",
            "Name three socket packs. (Answer: Adrenaline gauze, thrombin gauze, gel foam dipped in thrombin [TOP p482].)",
            "What is the advantage of gel foam? (Answer: No removal needed, and it prevents secondary hemorrhage [TOP p482].)",
            "Why is rinsing avoided on the first day? (Answer: It disturbs the clot and may cause dry socket [TPD4 p799].)",
            "When do warm saline rinses begin? (Answer: The day after surgery [TPD4 p799].)",
            "When should the analgesic be taken? (Answer: Before the anesthetic wears off [TPD4 p799].)",
            "How long does the child stay in the chair? (Answer: At least 10 minutes [TPD4 p799].)",
            "Why is ice-cream advised? (Answer: Cold food aids clot formation [TPD4 p799].)",
            "How long is smoking stopped? (Answer: Five days [TPD4 p799].)",
            "How do you explain blood on the pillow? (Answer: Slight oozing mixed with saliva looks like a large quantity [TOP p482].)",
            "Why compress the alveolar process after extraction? (Answer: To reduce distortion of the supporting tissues [TPD4 p799].)"
        ]
    }
]
