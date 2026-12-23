# -*- coding: utf-8 -*-
"""
Pedodontics Pro - Section 12: Oral Surgical Procedures in Children
Chapter 65: Maxillofacial Trauma in Children
Sources: TPD4 Reference (4th edition) Ch 65 (PDF p844-856), merged with TOP Reference 10.4
(PDF p497-532, maxillofacial parts: p497-518, p522). The 3rd edition (TPD Reference,
PDF p780-793) has the same clinical content; the dislocation flowchart (TPD4 p855) was read
from the page image.

Essay topics:
1. Maxillofacial Trauma in Children: Incidence, Pediatric Anatomy, Evaluation and Emergency Care
2. Soft Tissue Injuries and Burns of the Face in Children
3. Mandibular Fractures in Children, Dentoalveolar Fractures and Mandibular Dislocation
4. Midface, Zygomatic, Orbital, Nasal and Upper Facial Fractures in Children
"""

CHAPTERS = [
    # ------------------------------------------------------------------
    # TOPIC 1: INCIDENCE, ANATOMY, EVALUATION, EMERGENCY
    # ------------------------------------------------------------------
    {
        "id": "surg_ch65_maxillofacial_evaluation",
        "title": "Maxillofacial Trauma in Children: Incidence, Pediatric Anatomy, Evaluation and Emergency Care",
        "badge": "15-Mark Essay Model",
        "category": "Oral Surgery and Trauma",
        "reading_time": "16 min read",
        "key_points": [
            "Facial fractures in children are infrequent: 1.3 to 4.9 percent under 11 years and 4.1 to 9.2 percent under 16 years (TPD4 Reference, p844); pediatric injuries are 4-6 percent of all facial fractures, 0.6 to 1.2 percent below age 5 (TOP Reference, p497).",
            "Rowe: fractures of the middle third in children comprise only 0.5 percent of the total (TPD4 Reference, p844; TOP Reference, p497).",
            "Nasal bone and mandible account for the great majority; mandibular fractures are the commonest after nasal fractures, and the condyle is the most frequently fractured site, bilateral in about 20 percent (TPD4 Reference, p845).",
            "Low incidence is explained by elastic bones, poor sinus pneumatization, protective prominent calvaria, thick soft tissue and supervised environment (TPD4 Reference, p844-845; TOP Reference, p497).",
            "Children: larger surface area to mass ratio (hypothermia), air swallowing (gastric dilatation), obligate nose breathers in infancy, pliable chest wall, blood pressure maintained despite hypovolemia (TOP Reference, p510).",
            "Shock: tachycardia, cool extremities, systolic BP below 70 mm Hg; give a 20 mL/kg bolus of warm crystalloid (TPD4 Reference, p847).",
            "OPG is the choice for mandibular fractures; CT for TMJ, midface and nasoethmoid fractures; Waters view for midface (TPD4 Reference, p846; TOP Reference, p513)."
        ],
        "clinical_pearl": "A child's face breaks differently because it is still a growing, springy, tooth-filled structure under a large skull: expect head injury first, greenstick and condylar fractures rather than Le Fort lines, and remember that every treatment decision is also a decision about future growth.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Epidemiology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Give the incidence and site prevalence of maxillofacial trauma in children. (Textbook questionnaire item 1, *TPD4 Reference, p856*.)
* **Long Essay (15 Marks):** Provide a brief narration on the history, clinical evaluation and emergent care in a pediatric trauma patient with maxillofacial injuries. (*TOP Reference, p532*.)
* **Short Notes (5 Marks each):** (a) Radiographic examination in trauma patients (item 2); (b) Why are children less prone to midfacial fractures? (*TOP p532*); (c) Glasgow coma scale in children; (d) Differences between pediatric and adult trauma patients.
* **Brief Answers (2 Marks each):** (1) Percentage of midface fractures in children (Rowe); (2) Most commonly fractured facial bone in children; (3) Fluid bolus for shock in a child; (4) Who designed the Gunning splint? (5) Size of the endotracheal tube in a child.

### Definition
> **Fracture (TOP):** "A fracture can be defined as a sudden violent breach of continuity of bone, which may be complete or incomplete in character." *(TOP Reference, p498)*

### Why Facial Injuries in Children are Considered Separately *(TPD4 Reference, p844)*
* Children's capacity to heal in the shortest time with minimum complications and their ability to adapt differ from adults; facial injuries are much less common, particularly in the **first five years**; only from **puberty** do frequency and pattern parallel adults.
* Treatment principles are the same as adults, but techniques are modified by **anatomical, physiological and psychological** factors; trust with the child is transferred to the parents.
* Young bone has unique properties; with the space-occupying developing dentition it gives fracture patterns not seen in adults and needs different fixation for a shorter time.
* A post-traumatic facial deformity results from displacement of bones by the fracture and from faulty or arrested development due to injury.

### Incidence *(TPD4 Reference, p844-845)*
* Fracture of facial bones in children: **1.3 to 4.9 percent** in those younger than 11 years and **4.1 to 9.2 percent** in those younger than 16 years.
* Middle third rarely involved; **Rowe (1969)**: only **0.5 percent** of the total fractures.
* Protected environment, resilient bone, **thick overlying soft tissue**; tooth to bone ratio comparatively high and the bone has more elastic resistance.
* More common in males; **below 5 years the incidence is almost equal**, the male-female ratio rising with age.
* **Nasal bones and mandible** account for the great majority.
* Mandibular fractures are rare under 5 years; **MacLennan:** under 6 years **1 percent**, 6 to 11 years **5 percent**, under 16 years **7.7 percent**.
* Sex: **2:1** male predominance for all mandibular fractures; **8:1** for condylar fractures.

### Incidence *(TOP Reference, p497-499)*
* Low incidence: relative lack of exposure to alcohol-associated motor vehicle accidents, **elasticity of facial bones**, and **protection by the prominent calvaria**.
* Pediatric injuries (12 years or younger) are **4-6 percent** of all facial fractures; below age 5, **0.6 to 1.2 percent**.
* The **retrusive midface** is the most protected area.
* Almost twice as many children (5 to 14 years) are killed or injured **inside** as outside automobiles; lap belts do not protect because the anterosuperior iliac spine is undeveloped, so the belt rides up onto the abdomen and chest.
* Facial skeleton injuries: average incidence **1.5 to 8 percent** in 1-14 years; boys to girls **2:1**; **mandible fracture is the most frequent** facial skeletal injury in hospitalized children.
* Skeletal body ratio in the first year is **8:1**, so skull and frontal bone are more prone; the midface is protected; with age the maxilla grows out of cranial protection (cephalo-caudal gradient) and with outdoor games after 6 years injuries peak.
* In summary, facial injuries in children are more common in boys aged **6-12 years**, mandible most frequently.
* **Head injury** is the most common cause of morbidity and mortality in pediatric trauma; about **40 percent** of automobile accidents involve a head injury in children aged 12 to 14; such children go immediately to a regional trauma centre with neurosurgery.

### Prevalence and Incidence (Table 10.4) *(TOP Reference, p501)*
| Author | Prevalence | Age | Sex |
| :--- | :--- | :--- | :--- |
| McCoy et al [1966] | 6% | - | - |
| Rowe [1969] | Less than 5% | - | - |
| Khosla and Boren [1971] | 4% | - | - |
| Morgan [1975] | - | 6 months - 6 years | M 76.2%, F 23.8% |
| Fortunato et al [1982] | - | 2-15 years | M 70.1%, F 29.9% |
| Carroll et al [1987] | - | Up to 15 years | M:F 1.75:1 |
| Tandon et al [1989] | 9.14% | 1-14 years | M 66.39%, F 33.61% |
| McGraw [1990] | - | 0-16 years [12-16 max] | M 59%, F 41% |
| Posnick et al [1993] | - | 1-12 years [6-12 max] | M 63%, F 37% |
| Tandon et al [1999] | 8% | 1-14 years [max 11-14] | M 70%, F 30% |

### Anatomic Distribution of Facial Fractures (Table 10.5) *(TOP Reference, p501)*
| Author | C | B | A | R | S&P | Orbital | DA | Midface | Zygoma | Nose | Cranium |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Morgan et al [1975] | 44.4% | 18.9% | 16.7% | 10% | 10% | - | - | - | - | - | - |
| Lehman et al [1976] | 35% | 27% | 4.5% | 5% | 1.7% | - | - | - | - | - | - |
| Fortunato et al [1982] | 28% | - | 4% | - | 3% | 20% | - | - | 10% | - | - |
| Carroll et al [1987] | 14.9% | 5.6% | 3.0% | .75 | 1.8% | - | 65% | .75 | 7.8% | - | - |
| Posnick et al [1993] | 55% | 9% | 8% | - | 27% | 30% | 23% | 17% | 14% | 15% | 12% |
| Tandon et al [1999] | 30% | 10% | - | - | 15% | 10% | - | - | 25% | - | - |

C condyle, B body, A alveolar, R ramus, S&P symphysis and parasymphysis (mandibular columns); DA dentoalveolar.

### Site and Pattern *(TPD4 Reference, p845)*
* Depend on etiology, force and the child's stage of development.
* **Infants (below 2 years):** injuries of the **frontal region**; older children: **chin / lip region**.
* **Below 3 years:** isolated, nondisplaced fractures from low-impact / low-velocity forces.
* **Condyle** is the most frequently fractured site, **bilateral in about 20 percent**; more common than in adults because the **highly vascularized condyle and thin neck** resist impact poorly.
* Order after condyle: **symphysis, then angle and body**; body fractures less common than in adults, symphysis / parasymphysis more.
* Midface fractures are rare; **zygomatic complex** fractures are the most frequent after maxillary alveolar and nasal injuries; **Le Fort fractures almost never before age 2**; highest midface incidence at **13 to 15 years**.
* **Orbital injuries** about **20 percent** of pediatric facial fractures; **roof** fractures in young children (undeveloped frontal sinus); **floor** fractures in older children (maxillary sinus expanded beyond the globe's equator).

### Associated Injuries *(TPD4 Reference, p846)*
* A higher percentage of associated injuries in children; facial lacerations commonest in both, but children have a relatively high percentage of **cranial injuries**.
* **Morgan et al. (1972):** 94 cases - **23 percent** soft tissue and dental injuries, **55 percent** associated cranial injuries.

### Etiology *(TOP Reference, p503)*
Kaban et al (Boston Children's Hospital, 1966-1984, **262 cases**): commonest cause was **fall** from a bicycle, steps or climbing apparatus, then blunt objects (baseball bat, hockey puck) and vehicular accidents. In India, poor roads, lack of seat belts and weak enforcement of traffic rules alter the pattern; interpersonal violence and sports injuries are possibly lower than in the USA."""
            },
            {
                "title": "2. Applied Anatomy: The Pediatric Craniofacial Skeleton",
                "content": """### Pediatric Craniofacial Anatomy *(TOP Reference, p518)*
| Feature | What it is | Why it matters |
| :--- | :--- | :--- |
| Large cranium, prominent forehead | Follows rapid brain growth; orbits and globes developed early | High **skull-to-face ratio**: frontal bone, brain, upper orbits, eyes exposed; lower face protected |
| Undeveloped maxillary and ethmoid sinuses, limited dentition | Limited vertical height and horizontal projection in infancy | Midface rarely fractures |
| Condylar process in infancy | Well vascularized; **neck thick and short** - strong region | Later in childhood and adolescence it becomes thin and weak |
| High cancellous-to-cortical bone ratio | Greater elasticity of the jaws | More **greenstick and non-displaced** fractures |
| Highly osteogenic periosteum | Early bony union and active remodeling | Shorter fixation; excess stripping may hamper growth |
| Tooth-to-bone ratio | Low in the first years; **high in the mixed dentition** | Fractures run through developing tooth crypts |
| Paranasal sinus development in adolescence | Creates areas of weakness | Shift toward zygomatic complex and Le Fort fractures |

### Pediatric Dental and Skeletal Anatomy *(TPD4 Reference, p847)*
* Pediatric teeth have **poor retentive qualities**: short, narrow roots and crowns with reduced retentive contours - poor candidates for **circumdental wire fixation**.
* The **condyle is the growth centre** of the mandible: trauma or iatrogenic injury may cause **growth retardation, malocclusion and facial asymmetry**.
* Children have higher **surface-to-body volume ratio, metabolic rate, oxygen demand and cardiac output**, but lower **total blood and stroke volumes**: greater risk of **hypothermia, hypotension and hypoxia** after blood loss; mild airway swelling can quickly compromise the airway.

### Pediatric versus Adult Trauma Patient (ATLS) *(TOP Reference, p510)*
1. Larger body surface area to mass ratio - more prone to **hypothermia**.
2. Children **swallow air** when injured or frightened - **gastric dilatation**, with anesthetic and aspiration implications.
3. Small abdominal girth and peritoneal volume - significant intra-abdominal bleeding usually changes girth.
4. **Infants are obligate nose breathers**; nasal passages narrow and easily obstructed.
5. **Chest wall very pliable** - major thoracic injury with few external signs.
6. May maintain normal or borderline **blood pressure despite significant hypovolemia** (vascular constriction)."""
            },
            {
                "title": "3. Clinical Presentation and Examination",
                "content": """### Clinical Examination *(TPD4 Reference, p846)*
* History indicates the mechanism and direction of force; symptoms include swelling, pain, numbness in a cranial nerve distribution.
* Nasal or oral bleeding, tooth displacement, difficulty in eating, malocclusion, decreased jaw excursion and ecchymosis point to a **skeletal injury**.
* **CSF leak** may indicate cranial base involvement; **subcutaneous emphysema** periorbitally when air enters from fractures of the nose, orbit or sinuses.
* Orderly inspection, palpation and functional examination: palpate from the **forehead**, orbital rims bilaterally and nose for tenderness, irregularity or step, then zygomatic arches, cheeks and mandible.
* **Intraoral** examination for loose teeth, lacerations or hematomas; **lateral pressure** on the arches detects instability or pain in midline fractures.

### Clinical Evaluation of Fractures *(TOP Reference, p512)*
| Sign | Suggests |
| :--- | :--- |
| Ecchymosis, edema, contusion or abrasion over a bony prominence | Underlying bone injury |
| Subconjunctival hemorrhage with periorbital ecchymosis and edema | Fracture of zygoma, nasal or frontal bone |
| Ecchymosis and edema of the lower face; **sublingual hematoma** (diagnostic in most cases) | Mandible fracture |
| Open bite or cross bite | Fracture; occlusion also guides reduction |
| Deviation of the mandible on opening and closing | Condylar injury |
| Trismus or inability to close the mouth | Depressed zygomatic arch fracture |
| Asymmetry on bimanual palpation of supraorbital, lateral and inferior orbital margins | Orbital rim fracture |
| Mobility of the middle third on grasping maxillary anterior teeth | Le Fort I, II or III |
| Epistaxis | Nasal or septal, midfacial or zygomatic complex fractures; look for and drain septal hematoma |
| Tenderness, irregularity, mobility, crepitus of nasal bones | Nasal fracture |
| Mobility of fragments, sublingual hematoma, positive compression test | Mandibular fracture |

### Neurological Signs to Address Immediately *(TOP Reference, p510)*
H/O loss of consciousness, altered mental status, dilated and unreactive pupil, blurring of vision, severe headache, dizziness, drowsiness, seizures, vomiting, loss of smell, taste, hearing or sight, discharge from the nose and ears. Airway may be hampered by pooled blood or **posterior displacement of the tongue with a bilateral parasymphysis fracture** in an unconscious patient.

### Glasgow Coma Scale in Children *(TPD4 Reference, p846)*
| Score | Infant | 1-4 years | Age 4 - adult |
| :--- | :--- | :--- | :--- |
| **Eyes 4** | Open | Open | Open |
| Eyes 3 | To voice | To voice | To voice |
| Eyes 2 | To pain | To pain | To pain |
| Eyes 1 | No response | No response | No response |
| **Verbal 5** | Coos, babbles | Oriented, speaks, interacts, social | Oriented and alert |
| Verbal 4 | Irritable cry, consolable | Confused speech, disoriented, consolable | Disoriented |
| Verbal 3 | Cries persistently to pain | Inappropriate words, inconsolable | Nonsensical speech |
| Verbal 2 | Moans to pain | Incomprehensible, agitated | Moans unintelligible |
| Verbal 1 | No response | No response | No response |
| **Motor 6** | Normal, spontaneous movement | Normal, spontaneous movement | Follows commands |
| Motor 5 | Withdraws to touch | Localizes pain | Localizes pain |
| Motor 4 | Withdraws to pain | Withdraws to pain | Withdraws to pain |
| Motor 3 | Decorticate flexion | Decorticate flexion | Decorticate flexion |
| Motor 2 | Decerebrate extension | Decerebrate extension | Decerebrate extension |
| Motor 1 | No response | No response | No response |

TOP: "Glasgow coma scale cannot be applied to the pediatric population, but is a good guideline for a rapid neurological examination." *(TOP Reference, p510)*

### History and Medical History *(TOP Reference, p511)*
History from the parent or witness; medico-legal importance - accidents, criminal assaults and serious altercations require notification to law enforcement. Brief medical history first (allergy, epilepsy, cardiac or bleeding disorders); detailed history after emergent care."""
            },
            {
                "title": "4. Diagnostic Workup: Radiology",
                "content": """### Radiologic Examination *(TPD4 Reference, p846)*
* Standard evaluation: plain films - **PNS view, submentovertex, Towne and lateral skull** views with **OPG**. Failure to confirm a suspected fracture should not always delay treatment; **clinical judgment overrules**.
* CT has improved diagnosis of midfacial and upper facial fractures.

| View | Shows |
| :--- | :--- |
| Lateral oblique | Condyle to mental foramen |
| Posteroanterior (PA) | Ramus, angle and body |
| Reverse Towne (PA) | Medial / lateral displacement of condylar fractures |
| **OPG** | **Choice for mandible fractures** |
| **CT scanning** | Especially **TMJ**, midface and nasoethmoid fractures |
| Occlusal views | Symphyseal displacement |

OPG combined with Towne's view generally gives excellent imaging of mandibular fractures *(TPD4 Reference, p848)*.

### Radiographic Views *(TOP Reference, p513-514)*
1. **Waters view (occipitomental, OMV) 30/45 degrees:** midface - zygoma, maxilla, orbital floors, nasal pyramid.
2. **Caldwell view:** frontal sinuses, frontal bone, anterior ethmoidal cells, zygomatico-frontal suture.
3. **Towne's view:** (lateral oblique) mandible body and angle (as printed).
4. **Panoramic view:** condyles, alveolar segments.
5. Orbital and nasal films for those areas.
* **CT:** **3 mm sections** in axial and coronal planes; **spiral CT** for 3-D reconstruction in pan-facial trauma; standard of care in the USA.
* **MRI:** soft tissue; no important role in maxillofacial trauma.
* **Doppler ultrasound:** potential vascular trauma to the neck.
* Concomitant **cervical spine injuries** in maxillofacial trauma range from **0.3 to 19 percent**; Lalani et al (Manipal) found cervical spine trauma even with isolated facial soft tissue injuries *(TOP Reference, p510)*."""
            },
            {
                "title": "5. Emergency Management",
                "content": """### Emergency Care *(TPD4 Reference, p846-847)*
1. **Adequate airway, prevention of aspiration, control of hemorrhage** and baseline vital signs; in multiple injuries **stabilize the cervical spine** during airway assessment.
2. Clean the mouth and pharynx of blood, food and broken teeth; ventilate and intubate; laryngeal edema or retroposition of the tongue base may need **emergency tracheostomy** (small airway).
3. Control bleeding and establish **venous access**; direct pressure on accessible bleeding points.
4. **Shock** in traumatized children is almost always from hemorrhage: **tachycardia, cool extremities and systolic BP less than 70 mm Hg**; give a fluid bolus of **20 mL/kg of warm crystalloid**.

### Emergency Care *(TOP Reference, p509-510, p516)*
* Priority to life-threatening and emergent procedures; **ATLS** principles of the American College of Surgeons; patients with multisystem trauma are assessed first by a trauma surgeon with pediatric experience, who suggests consultations and with the pediatric anesthesiologist authorizes surgery.
* American College of Surgeons guidelines on **potential cervical spine injury** in all head and neck trauma.
* **Airway:** endotracheal intubation (oral or nasal) with cervical spine control; tube size roughly the diameter of the child's **external nares or fifth finger**; **tracheostomy only as a last resort** - indications: long-term management with CNS impairment, direct tracheal injury, pulmonary toilet, larynx not manageable endotracheally.
* **Vascular access:** saphenous vein in urgent circumstances; **intraosseous infusion** into the **proximal tibia under 5 years** and **distal tibia over 5 years** in circulatory collapse.
* **Emergent phase:** IV access and fluid resuscitation; blood for CBC, electrolytes, group and cross match; secure airway and ventilation; quick examination for extremity, chest, abdominal, head or spine trauma; radiographs to confirm; aim - stabilize and identify injuries.
* **Order of evaluation:** head, cervical spine and systemic injuries first; if stable, soft tissue injuries and facial fractures along with dental injuries.
* **Anesthesia for evaluation:** local anesthesia allows thorough evaluation without further trauma; sedation helps but not with suspected head injury (chloral hydrate or meperidine HCl, chlorpromazine and promethazine HCl); extensive injuries may need general anesthesia *(TOP Reference, p511)*.

### History of Oral and Maxillofacial Surgery *(TPD4 Reference, p845)*
| Era | Landmark |
| :--- | :--- |
| Ancient Egypt | **Edwin Smith treatise**, written about **3000 BC** in hieroglyphics; bought by Edwin Smith about **1862** |
| Ancient Greece | **Hippocrates, 460 BC:** first description of closed reduction with maxillary-mandibular fixation - displaced incomplete mandibular fractures reduced by pressing the lingual surface with fingers against outside counter pressure; teeth adjacent to the fracture fastened with **gold wire** |
| Modern Europe | **1180 AD:** first European medical school, **Salerno**, Italy |
| America | **Thomas Gunning**, Civil War dentist; designed the **Gunning splint** for William Seward (Secretary of State to Abraham Lincoln) with bilateral body fractures after falling from a carriage - a single piece of **vulcanite** with a space for eating, screwed to the palate and mandible |"""
            },
            {
                "title": "6. High-Yield Viva Pearls & Rapid Review",
                "content": """* **0.5 percent** midface (Rowe); **1.3-4.9 / 4.1-9.2 percent** under 11 / under 16 *(TPD4 p844)*.
* **Condyle** commonest mandibular site, **20 percent bilateral**; **8:1** male ratio for condylar fractures *(TPD4 p845)*.
* **Le Fort almost never before 2 years**; midface peak **13-15 years** *(TPD4 p845)*.
* **20 mL/kg warm crystalloid** for shock; systolic below **70 mm Hg** *(TPD4 p847)*.
* **Tube size** = external nares or little finger; **intraosseous** proximal tibia under 5, distal tibia over 5 *(TOP p510)*.
* **OPG** for mandible; **CT** for TMJ, midface, NOE *(TPD4 p846)*.
* **Catch question:** why can't lap belts protect a child? Undeveloped anterosuperior iliac spine lets the belt ride up *(TOP p497)*.
* **Catch question:** sublingual hematoma is diagnostic of? Mandible fracture *(TOP p512)*."""
            },
            {
                "title": "7. Must-Draw Diagram: Pediatric versus Adult Skull Proportions",
                "content": """Draw a **child's skull beside an adult skull** showing the **large cranium and small face** (high skull-to-face ratio), unpneumatized sinuses, **tooth crypts filling the mandible**, a thick short **condylar neck in infancy**, and labels for the commonest sites: condyle (20 percent bilateral), symphysis, angle. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Pediatric versus Adult Facial Fractures",
                "headers": ["Feature", "Children", "Adults"],
                "rows": [
                    ["Bone", "Elastic, high cancellous ratio, osteogenic periosteum", "Brittle, cortical"],
                    ["Pattern", "Greenstick, nondisplaced, condylar", "Displaced, Le Fort, zygomatic"],
                    ["Midface", "Rare (0.5 percent)", "Common"],
                    ["Fixation period", "4-6 weeks (TOP); shorter", "6-8 weeks"],
                    ["Concern", "Growth and tooth germs", "Occlusion and function"]
                ]
            }
        ],
        "must_draw": "Child skull beside an adult skull: large cranium and small face, unpneumatized sinuses, tooth crypts in the mandible, short thick condylar neck, and labelled common fracture sites (condyle, symphysis, angle).",
        "viva_questions": [
            "Incidence of facial fractures in children under 11 and under 16 years? (Answer: 1.3-4.9 and 4.1-9.2 percent [TPD4 p844].)",
            "What did Rowe conclude about midface fractures in children? (Answer: Only 0.5 percent of total fractures [TPD4 p844].)",
            "Why are facial fractures uncommon in children? (Answer: Elastic bones, prominent calvaria, thick soft tissue, poor sinus pneumatization, protected environment [TPD4 p844-845; TOP p497].)",
            "Most common site of mandibular fracture in children? (Answer: Condyle, bilateral in about 20 percent [TPD4 p845].)",
            "Male to female ratio for condylar fractures? (Answer: 8:1 [TPD4 p845].)",
            "Before what age are Le Fort fractures almost never seen? (Answer: 2 years [TPD4 p845].)",
            "Why are orbital roof fractures commoner in young children? (Answer: The frontal sinus is still underdeveloped [TPD4 p845].)",
            "What did Morgan et al (1972) report? (Answer: 94 cases - 23 percent soft tissue and dental, 55 percent cranial injuries [TPD4 p846].)",
            "Signs of shock in a child and treatment? (Answer: Tachycardia, cool extremities, systolic BP below 70 mm Hg; 20 mL/kg warm crystalloid [TPD4 p847].)",
            "Why are children prone to hypothermia after trauma? (Answer: Larger body surface area to mass ratio [TOP p510].)",
            "How is endotracheal tube size estimated in a child? (Answer: Diameter of the external nares or fifth finger [TOP p510].)",
            "Where is intraosseous infusion given? (Answer: Proximal tibia under 5 years, distal tibia over 5 years [TOP p510].)",
            "Radiograph of choice for mandible fractures? (Answer: OPG [TPD4 p846].)",
            "What does the reverse Towne view show? (Answer: Medial or lateral displacement of condylar fractures [TPD4 p846].)",
            "What CT section thickness is used for facial trauma? (Answer: 3 mm axial and coronal [TOP p514].)",
            "Who designed the Gunning splint and for whom? (Answer: Thomas Gunning, for William Seward [TPD4 p845].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 2: SOFT TISSUE INJURIES AND BURNS
    # ------------------------------------------------------------------
    {
        "id": "surg_ch65_soft_tissue_injuries",
        "title": "Soft Tissue Injuries and Burns of the Face in Children",
        "badge": "Short Note Model",
        "category": "Oral Surgery and Trauma",
        "reading_time": "11 min read",
        "key_points": [
            "Soft tissue injuries are the most common facial injuries; the chin is most frequently involved, followed by the lip, and laceration is the commonest type (TOP Reference, p498-499).",
            "Soft tissue wounds in children heal rapidly and need early primary suturing, closed within 12 hours of injury if required (TPD4 Reference, p847).",
            "Basic principles: debridement, hemostasis, management of contamination (tetanus prophylaxis mandatory), primary closure, drains, post-operative wound care (TOP Reference, p516-517).",
            "Delayed primary closure for contaminated wounds or significant edema; secondary closure for infected wounds or more than five days after injury (TOP Reference, p517).",
            "Bite wounds: avulsion tears, punctures, scratches; meticulous debridement without tight closure, broad spectrum antibiotics for 7 days (TOP Reference, p512).",
            "Drains removed within 48 hours or when 24-hour drainage is less than 25 mL; sutures removed after 5 days (TOP Reference, p517).",
            "American Burn Association grading: minor, moderate, major by degree and percentage of body surface area (TOP Reference, p517)."
        ],
        "clinical_pearl": "In a child's face, cleanliness and careful layer-by-layer closure matter more than speed: every speck of grit left in an abrasion becomes a permanent tattoo, and every key point (vermilion border, eyelid margin) placed first decides whether the scar will be noticed for life.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Classification",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Short Notes (5 Marks each):** (a) Management of facial soft tissue injuries in children; (b) Classification of soft tissue injuries; (c) Burns in children; (d) Bite wounds.
* **Brief Answers (2 Marks each):** (1) Define abrasion; (2) What is accidental tattoo? (3) When are facial sutures removed? (4) When is secondary closure needed? (5) Minor burn in a child under 6 per ABA.

### Formal Verbatim Definitions *(TOP Reference, p498)*
> **Contusion:** "Injury produced by blunt trauma that results in edema and hematoma formation in the subcutaneous tissues."

> **Abrasions:** "Injury that results from friction along a surface, removing or 'peeling off' of the superficial layers of the skin, that results in a raw, exposed or bleeding surface."

> **Lacerations:** "Injury that causes a discontinuity in the skin or mucosal surface. Lacerations may be simple, stellate, jagged, beveled or flap like."

> **Avulsion:** "Loss of tissue due to trauma."

### Prevalence *(TOP Reference, p498-499)*
* Soft tissue injuries are the **most common**, with or without hard tissue injury; the **chin** is most frequently involved, and a chin scar may indicate past injury.
* As the severity of facial fractures increases, so does the likelihood of a concomitant soft tissue injury.
* **Hunter (1992):** minor facial soft tissue injuries (lacerations, contusions, abrasions, minor burns) are frequent, extensive ones rare.
* **Manipal study (1999):** chin most frequent, then lip; **laceration** the commonest type.

### Classification of Soft Tissue Facial Injuries *(TOP Reference, p505-506)*
**A. Type of injury:** 1. contusion with or without hematoma; 2. abrasion; 3. **accidental tattoo** (numerous small foreign particles embedded in the dermis); 4. retained foreign bodies; 5. puncture; 6. laceration - (a) simple, (b) beveled, (c) tearing, (d) burst or stellate; 7. avulsion flap (undermined laceration); 8. avulsion injury (loss of tissue).
**B. Location:** forehead; brow; eyelids; nose; ears; cheek; chin; lips; intraoral.

All injuries to the face may be divided into two basic groups: **injuries to soft tissues** and **injuries to bone** *(TOP Reference, p505)*."""
            },
            {
                "title": "2. Clinical Evaluation of Soft Tissue Injuries",
                "content": """### Evaluation *(TOP Reference, p511-512)*
* Careful atraumatic exploration is even more important in children since these injuries affect growth and development.
* **Anesthesia:** after excluding life-threatening injuries, **local anesthesia** allows thorough evaluation; reduce injection pain; then explore and treat.
* **Burst type lacerations** from falls are the commonest in **1-4 year olds**; superficial-looking wounds may extend to bone; deeper layers closed with **absorbable sutures** followed by superficial **Prolene** sutures.
* **Abrasions with dirt** may heal with **permanent tattooing**; remove all foreign bodies before closure.
* Complex injuries involving the **facial nerve and parotid duct** need evaluation and treatment in the operating room.
* **Avulsive injuries:** minimal loss - undermine margins for primary closure; severe - skin grafts, local and / or regional flaps.
* **Bite wounds** (dogs, cats): avulsion tears, punctures, scratches; highly susceptible to infection - meticulous debridement and repair **without a tight closure**; **prophylactic broad spectrum antibiotics** pre-op and for **7 days**; follow up **every other day**.

### TPD4 Reference *(TPD4 Reference, p847)*
* Range from contusions and abrasions to massive avulsive injuries; heal rapidly, so **early primary sutures**.
* Seek **tetanus** vaccination history; give tetanus immune globulin or toxoid; with an **animal bite**, assess need for **rabies prophylaxis**.
* Clean and irrigate to remove dirt and foreign bodies; close **within 12 hours** of injury if required.
* **Hematoma** in its gelatinous phase - incise and evacuate; after liquefaction - aspirate.
* Missing teeth or fragments with lip lacerations - **soft tissue radiographs** of the wound.
* **Tongue lacerations** sutured in several layers to lessen hematoma; eyebrows, eyelid margins and **vermilion border** need careful alignment.
* **Blunt trauma** may cause extensive, prolonged tissue damage with deep scarring and poor esthetics."""
            },
            {
                "title": "3. Treatment Principles of Soft Tissue Injuries",
                "content": """### Basic Principles *(TOP Reference, p516-517)*
| Step | What is done | Why it matters |
| :--- | :--- | :--- |
| **1. Debridement** | Remove dead tissue and foreign bodies; scrub brush with saline or dilute betadine; avoid strong antiseptics or follow with copious saline (iodine and hydrogen peroxide kill native cells); back of a scalpel blade or curette for debris | Lowers the load on healing; rich facial blood supply ensures survival |
| **2. Hemostasis** | Ligation or electrocautery cautiously; local measures - pressure packs, gelfoam, bone wax; mild oozing after debridement stops spontaneously | First step of the healing cascade; watch for secondary or tertiary hemorrhage |
| **3. Contamination** | Wounds classed clean, clean-contaminated, contaminated, dirty; clean contaminated wounds thoroughly; **tetanus prophylaxis mandatory in all wounds**; antibiotics prudent in contaminated wounds | Prevents infection |
| **4. Primary closure** | Restore pre-morbid anatomy; reposition layers to eliminate dead space; first reposition periosteum over exposed bone at fracture sites; place temporary key sutures at the **corner of mouth, vermilion border** or distinctive points first; close **oral mucosa first** if the wound enters the mouth; resorbable sutures deep, non-resorbable for skin; slightly **evert** skin margins; tension-free; interrupted or subcuticular | Good esthetic result |
| **Delayed primary closure** | For contamination or significant edema: debride, open antiseptic dressing until infection controlled or swelling abates, then close in layers | Avoids closing infection in |
| **Secondary closure** | For infected wounds: regular debridement and antibiotics until cultures negative; if **more than five days** have elapsed the edges epithelialize - excise margins, undermine, close in layers without tension; keep moist, debride daily | Infected or late wounds |
| **5. Drains** | Only for significant oozing below a skin flap (e.g. large scalp lacerations); remove **within 48 hours** or when 24-hour drainage is **less than 25 mL** | Hematoma delays healing and invites infection |
| **6. Post-operative care** | Keep moist with a thin film of antibiotic ointment or vaseline; **steristrips for the first 48 hours**; **sutures removed after 5 days** | Fine scar |

### Burns *(TOP Reference, p517-518)*
* **Finkelstein et al (1992):** children **less than 5 years** are particularly prone; causes thermal (flame and scald), chemical, electrical and radiation; boys more prone; **Heath et al (1976):** **10 percent** of battered children involve burns.
* **American Burn Association grading:**
  * **Minor:** first and second degree burns covering **less than 10 percent** of body surface area in children less than 6.
  * **Moderate:** second degree burns covering **more than 10 to 20 percent** of BSA, or third degree burns covering **less than 10 percent**.
  * **Major:** second degree burns over **20 percent** of BSA, third degree burns of **at least 10 percent**, inhalation or electrical burns, **all burns in infants**, and burns in poor-risk patients.
* **Management goals:** maintain function and prevent complications of prolonged immobilization; parental education (lack of it is a major cause).
* **Prevention:** cap electric sockets with protection plugs (infants grasp exposed terminals and cords - potentially life threatening); keep hot water below **120 degrees F**."""
            },
            {
                "title": "4. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Chin** most injured, then lip; **laceration** commonest *(TOP p499)*.
* **Accidental tattoo** = small foreign particles in the dermis *(TOP p505)*.
* **12 hours:** primary closure window *(TPD4 p847)*; **5 days:** suture removal and the limit after which edges epithelialize *(TOP p517)*.
* **Drains:** remove within 48 hours or under 25 mL per 24 hours *(TOP p517)*.
* **Bite wounds:** no tight closure, antibiotics 7 days *(TOP p512)*.
* **Catch question:** why avoid hydrogen peroxide in wound cleaning? It kills native cells *(TOP p516)*.
* **Catch question:** which suture goes first in a lip laceration? A key suture at the vermilion border *(TOP p516)*."""
            },
            {
                "title": "5. Must-Draw Diagram: Layered Closure of a Lip Laceration",
                "content": """Draw a **through-and-through lip laceration** in cross-section with the **order of closure**: (1) oral mucosa, (2) muscle with resorbable sutures, (3) **key suture at the vermilion border**, (4) skin with non-resorbable everting sutures. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Primary versus Delayed Primary versus Secondary Closure",
                "headers": ["Feature", "Primary", "Delayed primary", "Secondary"],
                "rows": [
                    ["Wound", "Clean, early (within 12 h, TPD4)", "Contaminated or very edematous", "Infected or over 5 days old"],
                    ["Method", "Layered closure at once", "Open dressing then layered closure", "Excise margins, undermine, close"],
                    ["Aim", "Best esthetics", "Control infection / swelling first", "Healthy granulating wound first"]
                ]
            }
        ],
        "must_draw": "Through-and-through lip laceration in cross-section with the order of closure: oral mucosa, muscle (resorbable), key suture at the vermilion border, skin (non-resorbable, everted).",
        "viva_questions": [
            "Define contusion. (Answer: Injury by blunt trauma causing edema and hematoma in the subcutaneous tissues [TOP p498].)",
            "Define abrasion. (Answer: Friction injury peeling off superficial skin layers leaving a raw, exposed or bleeding surface [TOP p498].)",
            "Types of laceration? (Answer: Simple, stellate, jagged, beveled or flap like [TOP p498]; simple, beveled, tearing, burst or stellate [TOP p506].)",
            "What is accidental tattoo? (Answer: Numerous small foreign particles embedded in the dermis [TOP p505].)",
            "Most frequently injured facial soft tissue site in children? (Answer: Chin, then lip [TOP p499].)",
            "Commonest laceration in 1-4 year olds? (Answer: Small burst type lacerations from falls [TOP p512].)",
            "Within how many hours should a child's facial wound be closed? (Answer: Within 12 hours if required [TPD4 p847].)",
            "How is a gelatinous hematoma managed? (Answer: Incised and evacuated; aspirated after liquefaction [TPD4 p847].)",
            "Why suture the tongue in several layers? (Answer: To lessen the chance of hematoma formation [TPD4 p847].)",
            "Which layer is closed first in a through-and-through wound? (Answer: Oral mucosa, to stop oral fluids contaminating it [TOP p516].)",
            "When is secondary closure needed? (Answer: Infected wounds or more than five days after injury [TOP p517].)",
            "When are drains removed? (Answer: Within 48 hours or when 24-hour drainage is under 25 mL [TOP p517].)",
            "When are facial sutures removed? (Answer: After 5 days [TOP p517].)",
            "Management of dog bite wounds? (Answer: Meticulous debridement, no tight closure, broad spectrum antibiotics for 7 days, review every other day; rabies prophylaxis [TOP p512; TPD4 p847].)",
            "Define a major burn in a child by ABA. (Answer: Second degree over 20 percent BSA, third degree of at least 10 percent, inhalation, electrical, all infant burns, poor-risk patients [TOP p517].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 3: MANDIBULAR FRACTURES
    # ------------------------------------------------------------------
    {
        "id": "surg_ch65_mandibular_fractures",
        "title": "Mandibular Fractures in Children, Dentoalveolar Fractures and Mandibular Dislocation",
        "badge": "15-Mark Essay Model",
        "category": "Oral Surgery and Trauma",
        "reading_time": "15 min read",
        "key_points": [
            "Mandibular fractures are the second most common facial fractures in children after nasal bones; OPG with Towne's view gives excellent imaging (TPD4 Reference, p847-848).",
            "Fixation is planned by dental age: infancy-2 years open cap splint with circumferential wires for 2-3 weeks; 2-4 years eyelet wiring or arch bar; 5-8 years Gunning-type splints; 9-11 years cap splints, arch bars, plating (TPD4 Reference, p848).",
            "Dentoalveolar injuries are 8 to 50 percent of pediatric mandibular fractures (10 to 50 percent in the points to remember); a small mobile fragment with only primary teeth is removed (TPD4 Reference, p847, p855).",
            "Condylar fractures: shortened ramus, chin deviated to the affected side, open bite on the unaffected side; closed treatment is the standard; no MMF for intracapsular fractures (TPD4 Reference, p851).",
            "Condylar injury before 3 years can distort mandibular growth significantly; after 12 years it has little effect (TOP Reference, p522).",
            "Fixation lasts 4-6 weeks in children versus 6-8 weeks in adults; monocortical screws avoid the developing teeth (TOP Reference, p518, p520).",
            "Anterior dislocation is the commonest; reduce by downward and backward thumb pressure on the mandibular molars (TPD4 Reference, p854-855)."
        ],
        "clinical_pearl": "A child's mandible is a box of developing teeth with a growth centre at each condyle: fix it gently and briefly (splints, circummandibular wires, monocortical screws), move the jaw early, and follow every condylar fracture until growth is complete because ankylosis and asymmetry show up years later.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Classification",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe the etiology, clinical features and management of mandibular fractures in children. (Questionnaire item 3, *TPD4 Reference, p856*.)
* **Short Notes (5 Marks each):** (a) What are dentoalveolar fractures? (item 4); (b) Write a note on mandibular dislocation (item 7); (c) How does the treatment of condylar fractures differ in children? (*TOP p532*); (d) How does fixation of facial fractures in children differ from adults? (*TOP p532*).
* **Brief Answers (2 Marks each):** (1) Splint used in a 1-year-old with a body fracture; (2) Why are monocortical screws used? (3) Duration of MMF in condylar fractures; (4) Commonest type of TMJ dislocation; (5) Which screws give no risk to tooth germs?

### Classification of Facial Fractures *(TOP Reference, p506)*
**A. Type:** 1. closed (simple); 2. open (compound); 3. greenstick; 4. comminuted; 5. displaced; 6. undisplaced.
**B. Location:** upper face (frontal bone, temporal bone, frontal sinus / glabella, supraorbital); middle third (nasal bones and septum, maxillary sinuses, orbital bones, zygoma and arch, maxilla Le Fort I, II or III, alveolar process, maxillary dentition); **lower third** (mandibular dentition, alveolar process, symphysis, corpus or body, angle, ascending ramus, condyle, coronoid process).

### Dental injuries commonly seen *(TOP Reference, p506)*
(a) Subluxation (loosening without displacement); (b) displacement; (c) tooth fracture."""
            },
            {
                "title": "2. Applied Anatomy and Growth Considerations",
                "content": """### The Child's Mandible *(TOP Reference, p520-522; TPD4 Reference, p847, p850-851)*
| Feature | What it is | Why it matters |
| :--- | :--- | :--- |
| Teeth at various stages in the mandible | Fracture patterns change with age | Injury to tooth buds from the fracture and from rough surgery |
| Short, narrow roots, poor crown retention | Poor anchorage | Circumdental wiring unreliable; use splints with circummandibular wires |
| Condylar head | An important growth centre | Injury before skeletal maturity can retard growth, cause asymmetry and malocclusion |
| Condylar neck | Unchanged till 2 years; adult form by **7 or 8 years** | Infant fractures are intra-articular crush injuries; older children extracapsular neck fractures |
| Condylar growth activity | Not constant; peaks at specific times | Injury **before 3 years** - significant distortion; **after 12 years** little effect *(TOP p522)* |
| Nasal septum | Another growth site | Septal injury or edema-induced cartilage necrosis may retard midface growth *(TOP p522)* |
| Remodeling potential | Flexibility in exact reduction | Minor discrepancies may self-correct or be orthodontically corrected - not an excuse for poor treatment *(TOP p520)* |

### Injuries Requiring Special Consideration *(TOP Reference, p522)*
* **Condylar injuries** occur by indirect trauma to the TMJ region; as a (secondary) growth centre trauma can retard growth; especially **before 5 years** they result from **crush injuries** and may lead to a **retrognathic mandible from ankylosis**; delayed mobilization has a similar effect - hence **early mobilization or no immobilization**.
* **Secondary growth distortion** of the maxilla: occlusal canting and shift of skeletal and dental midlines.
* No cookbook solution: assess age, dentition, fracture type and associated injuries; follow condylar fractures **semi-annually** for ankylosis or skeletal deformity **until facial growth is complete**."""
            },
            {
                "title": "3. Clinical Presentation",
                "content": """### Clinical Features *(TOP Reference, p512; TPD4 Reference, p851)*
* Ecchymosis and edema of the lower face; **sublingual hematoma** is diagnostic in most cases; mobility of fragments; **positive compression test**; open bite or cross bite.
* **Condylar fracture:** **shortening of the ramus** on the affected side with **deviation of the chin to the affected side**; on the **unaffected side open bite** and flattening of the body; **preauricular tenderness** and reduced mouth opening; deviation on opening suggests condylar injury.
* **Bilateral parasymphysis fracture** in an unconscious patient: posterior displacement of the tongue may obstruct the airway *(TOP p510)*.

### Dentoalveolar Fractures *(TPD4 Reference, p847)*
* Common in children; **8 to 50 percent** of pediatric mandibular fractures (Fig. 65.1) (Points to remember: **10 to 50 percent**, p855).
* Principles differ little from adults.
* May lead to dental growth disturbances from **dilaceration to ankylosis** with an altered eruption sequence.

### Mandibular Dislocation *(TPD4 Reference, p854-855)*
* **Cause:** direct blow to the chin with the mouth open; more commonly after a **vigorous yawn** in predisposed individuals; opening wide while eating or laughing; seizures; dystonic reaction to neuroleptics.
* **Directions:** anterior, posterior, lateral, superior; **anterior** is the most common - condyle forced in front of the **articular eminence**; occurs in up to **70 percent** of normal individuals but is spontaneously reduced; muscle spasm (**temporalis and lateral pterygoid**) then prevents reduction. Most frequently **bilateral**.
* **Risk factors:** weakness of the temporomandibular ligament; overstretched capsule; **shallow articular eminence**; neurologic diseases.
* **Types:** posterior - direct blow to the chin, condylar head pushed against the **mastoid**; lateral - with a jaw fracture, head forced laterally and superiorly; superior - blow to a partially open mouth, head forced upward.
* **Clinical features:** inability to close the mouth; pain; facial swelling; palpable depression; jaw deviates away; jaw displaced anteriorly."""
            },
            {
                "title": "4. Diagnostic Workup",
                "content": """* **OPG combined with Towne's view** generally gives excellent imaging of mandibular fractures *(TPD4 Reference, p848)*.
* Lateral oblique (condyle to mental foramen), PA (ramus, angle, body), **reverse Towne** (condylar displacement), occlusal (symphyseal displacement), **CT** for the TMJ *(TPD4 Reference, p846)*.
* Post-reduction films after dislocation are not usually required unless reduction was difficult or traumatic *(TPD4 Reference, p855)*."""
            },
            {
                "title": "5. Management of Mandibular Fractures",
                "content": """### General Principles *(TOP Reference, p518, p520)*
* **Reduction:** open (exposure and direct visualization) or closed (approximation without exposure); the **teeth and occlusion** guide anatomical reduction.
* **Fixation:** immobilization for **4-6 weeks in children** and **6-8 weeks in adults**; movement may cause delayed or non-union. Modalities: **Ivy loops; arch bars; Gunning splints; lag and compression screws; bone plates (titanium and resorbable)**.
* Arch bars can be placed even in **2-year-olds**; obstacles overcome with **circummandibular wires and a splint**; internal fixation with direct interosseous wires, microplates or resorbable plates and screws; **monocortical screws** avoid developing teeth.
* Aim: reduction and stabilization in the pre-injury pattern with the teeth in premorbid occlusion until union.

### Dentoalveolar Fracture *(TPD4 Reference, p847)*
* Small, mobile fragment with **only deciduous teeth** - **removed**.
* Fragment with **permanent teeth** - repositioned out of occlusion and fixed with a **wire and composite splint**.
* **Short-term (1-2 weeks) MMF** is sometimes needed; prognosis of bone healing better than adults (vascularity, speed of healing).

### Fixation by Stage of Dentition *(TPD4 Reference, p848)*
| Age | Method |
| :--- | :--- |
| **Infancy to 2 years** - tooth-bearing area | Treat as **edentulous**: prefabricated acrylic **open cap splint** pressed over the lower teeth and alveolus after disimpaction and reduction, retained by **two circumferential wires** placed with a small **awl**, one on either side; **2 or 3 weeks** is sufficient |
| Infancy to 2 years - proximal to teeth (angle) | Acrylic splint adjusted to occlude with maxillary teeth to stabilize the bite, or **nasomandibular fixation** (wires from the piriform aperture margins pass beneath the circumferential wires) |
| **2-4 years** | **Interdental eyelet wiring** if sufficient sound primary teeth; **arch bar** if gaps; a **single one-piece lower cap splint** within the tooth-bearing area avoids immobilizing the jaw |
| **5-8 years** | Greatest problems: anterior roots resorbing (primary) or incomplete (permanent); partial maxillary and mandibular **Gunning-type splints with occlusal blocks**; mandibular splint by circumferential wires; maxillary by **prenasal wires** resting on the nasal floor either side of the septum |
| **9-11 years** | Permanent incisors and first molars can be used: **cap splints or arch bars**, plating or transosseous wiring, arch bar elastics |

### Symphyseal and Parasymphyseal Fractures *(TPD4 Reference, p849-850)*
* Most pediatric mandible fractures are amenable to **closed reduction with MMF** and splints with skeletal fixation (Figs 65.5A to D).
* Bilateral anterior fractures are common; frequently **greenstick** and need no active treatment; if mobile, **acrylic splint and circummandibular wires** (Figs 65.6A to D).
* Undisplaced, immobile: **soft diet** and follow-up.
* Displaced: closed manipulation with a wired acrylic splint, or **open reduction with miniplate** and screws; the splint stays only **2 to 3 weeks**.
* Points to remember: these are the most complex and are managed by miniplates, acrylic splint and circummandibular wires *(p855)*.

### Angle Fractures *(TPD4 Reference, p850)*
* Undisplaced fractures are common - soft diet alone if occlusion is undisturbed.
* **Bilateral:** MMF (Fig. 65.8).
* **Displaced:** open reduction - the proximal fragment cannot be controlled by MMF or splint; developing teeth require **transosseous wiring close to the lower border**, transoral or extraoral; then **MMF for 2 to 3 weeks**.

### Condylar Fractures *(TPD4 Reference, p850-851)*
* Treatment differs from adults owing to increased healing and regeneration; the **younger the patient, the greater the condylar remodeling**.
* **Closed treatment remains the standard** today.
* Aim: normal function and pain-free movement as early as possible - rest and analgesics for the first days, or **MMF (6-9 days)** then active movement; the younger the patient the shorter the MMF.
* **No MMF in intracapsular fractures** (risk of **ankylosis**).
* **Exercise for 3 months**, review every **2 to 3 months for one year**.
* Condylar fracture together with other facial fractures: **open reduction and plating** of facial fractures may allow earlier mobilization.
* **TOP (p520):** most clinicians advocate a conservative approach; **Kent et al** indications for open reduction: bilateral condylar fractures with displacement and **shortened ramus height**, **open** condylar fracture, **foreign body** in the condylar fossa, **upward displacement into the middle cranial fossa**. Mandible is the last facial bone to complete growth.

### Treatment of Mandibular Dislocation *(TPD4 Reference, p855, flowchart)*
1. **Closed reduction** in the emergency room.
2. Reduction may be attempted in dislocations **without fracture**.
3. A **short acting muscle relaxant** helps decrease muscle spasm; an **analgesic** may also be considered.
4. Patient seated facing the examiner, who places **both thumbs in the mouth over the mandibular molars** as far back as possible.
5. The fingers curve beneath the **angle and body** of the mandible.
6. The examiner applies **downward and backward pressure** with the thumbs until the condyle slides back over the articular eminence.
7. If successful, the patient can **close the mouth immediately**.
8. Post-reduction films are not usually required unless difficult or traumatic.
9. Complications are unusual and include **iatrogenic fracture or avulsion of the articular cartilage**.

### Recent Advances *(TPD4 Reference, p855)*
* **Rapid IMF:** an adjustable flexible plastic band around a tooth creating an anchorage point for temporary maxillo-mandibular fixation.
* **Resorbable plates:** initial fixation strength for direct bone healing, then disappear leaving no foreign body; blunt screw tips and resorption give **essentially no risk to developing teeth**, nerves or growth.
* **SonicWeld Rx:** uses polymer characteristics instead of titanium screw designs."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Open cap splint + 2 circumferential wires, 2-3 weeks** in infants *(TPD4 p848)*.
* **Eyelet wiring** 2-4 years; **Gunning-type splints with prenasal wires** 5-8 years; **arch bars** 9-11 years *(TPD4 p848)*.
* **Condyle:** closed treatment; MMF 6-9 days; never MMF in intracapsular; exercise 3 months *(TPD4 p851)*.
* **Kent et al:** four indications for open reduction of condylar fractures *(TOP p520)*.
* **Before 3 years** condylar injury distorts growth; **after 12 years** little effect *(TOP p522)*.
* **4-6 weeks** fixation in children versus 6-8 in adults *(TOP p518)*.
* **Catch question:** chin deviates to which side in a unilateral condylar fracture? The affected side *(TPD4 p851)*.
* **Catch question:** in dislocation, which way does the jaw deviate? Away from the dislocated side *(TPD4 p855)*."""
            },
            {
                "title": "7. Must-Draw Diagram: Fixation by Age and Reduction of Dislocation",
                "content": """Draw (A) a **child mandible with an acrylic open cap splint held by two circumferential (circummandibular) wires** on either side of a body fracture, tooth crypts visible; (B) the **reduction of an anterior TMJ dislocation** with thumbs on the molars pressing **down and back** so the condyle passes behind the articular eminence. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Fixation Methods by Dental Age (TPD4 p848)",
                "headers": ["Age", "Method", "Reason"],
                "rows": [
                    ["0-2 years", "Open cap splint with circumferential wires, 2-3 weeks", "Few teeth; treat as edentulous"],
                    ["2-4 years", "Eyelet wiring or arch bar; one-piece cap splint", "Sound primary teeth available"],
                    ["5-8 years", "Gunning-type splints, prenasal and circumferential wires", "Anterior roots resorbing or incomplete"],
                    ["9-11 years", "Cap splints, arch bars, plates, transosseous wires", "Incisors and first molars usable"]
                ]
            },
            {
                "title": "Intracapsular versus Extracapsular Condylar Fracture",
                "headers": ["Feature", "Intracapsular", "Extracapsular (neck)"],
                "rows": [
                    ["Age", "Infants (crush injury)", "Older children, after 7-8 years"],
                    ["MMF", "Contraindicated (ankylosis)", "Short MMF 6-9 days permissible"],
                    ["Risk", "Ankylosis, growth retardation", "Deviation, open bite"]
                ]
            }
        ],
        "must_draw": "Child mandible with an acrylic open cap splint retained by two circummandibular wires either side of a body fracture with tooth crypts; and thumbs on the molars pressing down and back to reduce an anterior TMJ dislocation.",
        "viva_questions": [
            "Which facial fracture is the commonest in children after nasal fractures? (Answer: Mandibular fracture [TPD4 p847].)",
            "Best radiographic combination for mandibular fractures? (Answer: OPG with Towne's view [TPD4 p848].)",
            "What percentage of pediatric mandibular fractures are dentoalveolar? (Answer: 8 to 50 percent [TPD4 p847]; 10 to 50 percent in points to remember [p855].)",
            "Management of a small mobile dentoalveolar fragment with only primary teeth? (Answer: Remove the fragment [TPD4 p847].)",
            "How is a body fracture fixed in a 1-year-old? (Answer: Acrylic open cap splint with two circumferential wires for 2-3 weeks [TPD4 p848].)",
            "What is nasomandibular fixation? (Answer: Wires from the piriform aperture margins passing beneath the circumferential wires of the lower splint [TPD4 p848].)",
            "Why is the 5-8 year age group most difficult to fix? (Answer: Anterior primary roots resorbing and permanent roots incomplete [TPD4 p848].)",
            "How long does the splint stay for a displaced anterior mandibular fracture? (Answer: 2 to 3 weeks [TPD4 p850].)",
            "How are transosseous wires placed in an angle fracture in a child? (Answer: Close to the lower border to avoid developing teeth; MMF 2-3 weeks [TPD4 p850].)",
            "Clinical features of a unilateral condylar fracture? (Answer: Shortened ramus and chin deviated to the affected side, open bite on the unaffected side, preauricular tenderness [TPD4 p851].)",
            "Duration of MMF in pediatric condylar fractures? (Answer: 6-9 days, shorter the younger the patient [TPD4 p851].)",
            "Why avoid MMF in intracapsular fractures? (Answer: Increased potential for ankylosis [TPD4 p851].)",
            "Give Kent's indications for open reduction of condylar fractures. (Answer: Bilateral displaced with shortened ramus, open fracture, foreign body in fossa, displacement into middle cranial fossa [TOP p520].)",
            "Why are monocortical screws used in children? (Answer: To avoid trauma to developing teeth [TOP p520].)",
            "Fixation period in children versus adults? (Answer: 4-6 weeks versus 6-8 weeks [TOP p518].)",
            "Commonest type of mandibular dislocation? (Answer: Anterior, condyle in front of the articular eminence [TPD4 p854].)",
            "Which muscles resist reduction of a dislocation? (Answer: Temporalis and lateral pterygoid [TPD4 p854].)",
            "What is Rapid IMF? (Answer: Adjustable flexible plastic band around a tooth giving anchorage for temporary MMF [TPD4 p855].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 4: MIDFACE AND UPPER FACE FRACTURES
    # ------------------------------------------------------------------
    {
        "id": "surg_ch65_midface_fractures",
        "title": "Midface, Zygomatic, Orbital, Nasal and Upper Facial Fractures in Children",
        "badge": "15-Mark Essay Model",
        "category": "Oral Surgery and Trauma",
        "reading_time": "14 min read",
        "key_points": [
            "Midfacial fractures up to 12 years are less than 0.5 percent of all facial fractures (Rowe, 1968) because of elastic bones, poor sinus pneumatization, less developed midface, cartilaginous attachments and facial fat (TPD4 Reference, p851).",
            "Le Fort I is not common until 10 years; pyramidal Le Fort II is seen more often, sometimes unilaterally (TPD4 Reference, p851).",
            "Le Fort I (Guerin, floating palate), Le Fort II (pyramidal), Le Fort III (transverse, dish face, CSF rhinorrhea) (TPD4 Reference, p851-852).",
            "In a child 2 weeks of MMF is adequate; the zygomatic buttress is used with caution under 12 years (TPD4 Reference, p853).",
            "Displaced zygomatic fractures rarely occur before 8 years; antimongoloid slant, flat cheek, infraorbital hypoesthesia (TPD4 Reference, p853).",
            "Orbital fractures under 7 years involve the roof more than the floor; blowout by an object smaller than 5 to 6 cm; hanging tear drop sign; antral packing is contraindicated in children (TPD4 Reference, p853-854).",
            "Nasal fractures are the commonest facial fractures in children; the open book fracture is characteristic; drain a septal hematoma to prevent septal necrosis (TPD4 Reference, p854; TOP Reference, p520)."
        ],
        "clinical_pearl": "In the growing midface the danger is not the fracture you see but the growth you cannot: minimally displaced fractures need little or no treatment, exposure must strip as little periosteum as possible, and every screw and wire must keep clear of the unerupted teeth sitting just under the orbit and nose.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Classification",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Explain the Le Fort fractures. (Questionnaire item 5, *TPD4 Reference, p856*.)
* **Short Notes (5 Marks each):** (a) Clinical features and management of orbital fracture (item 6); (b) Classify and describe zygomatic fracture (item 8); (c) What is the impact of nasal and condylar injuries in children? (*TOP p532*); (d) Why are children less prone to midfacial fractures? (*TOP p532*).
* **Brief Answers (2 Marks each):** (1) Other name of Le Fort I; (2) Radiographic sign of blowout fracture; (3) Jug handle view is for? (4) Why is antral packing avoided in children? (5) Characteristic nasal fracture in children.

### Definitions *(TPD4 Reference, p851-853)*
> **Le Fort I fracture:** "Horizontal fracture of the maxilla at the level of the nasal fossa." It is also known as a **Guerin fracture** or **'floating palate'**.

> **Le Fort II fracture:** "Pyramidal fracture through maxilla, nasal bones and medial aspect of the orbits."

> **Le Fort III fracture:** "Transverse fractures involving maxilla, zygoma, nasal bones, ethmoid bones, base of the skull."

> **Naso-ethmoidal-orbital fracture:** "Fractures that extend into the nose through the ethmoid bones."

> **Zygomatic complex fracture (TOP):** "A zygomatic complex fracture (ZMC) denotes a fracture through the frontozygomatic suture, zygomatic buttress, infraorbital rim, and zygomatic arch." *(TOP Reference, p519)*

### Epidemiology *(TPD4 Reference, p845, p851)*
* Midfacial fractures in children up to **12 years** are **less than 0.5 percent** of all facial fractures (**Rowe, 1968**); highest incidence **13 to 15 years**.
* **Zygomatic complex** fractures most frequent after maxillary alveolar and nasal injuries; **Le Fort almost never before 2 years**; **Le Fort I** not common until **10 years**; **Le Fort II** seen more commonly, sometimes **unilaterally**.
* **Orbital** injuries about **20 percent**; **nasal** area the **most frequently fractured** part of the face in children *(TOP p520)*.
* Nasofrontoethmoid fractures are more frequent in adolescents and adults but occur at any age from direct trauma at the **frontonasal suture** *(TOP p519)*.

### Classification
* Zygomatic fractures: **zygomatic arch type** and **zygomatic tripod** fracture (TPD4 p853); **Henderson's classification** for ZMC (TOP p519).
* Nasal fractures: **depressed, laterally displaced, non-displaced** (TPD4 p854).
* Orbital fractures: **true blowout** (energy to the globe) and **buckling** (energy to the infraorbital rim) mechanisms (TPD4 p854)."""
            },
            {
                "title": "2. Applied Anatomy: Why the Child's Midface Resists Fracture",
                "content": """### Reasons for Rare Midfacial Fractures *(TPD4 Reference, p851)*
1. **Higher degree of elasticity** of the facial bones.
2. **Poor pneumatization** of the paranasal sinuses.
3. **Lesser development of the midfacial skeleton** relative to the cranium.
4. Attachment to the **cartilaginous growth plates** of the skull base.
5. Presence of greater **facial fat**.

### TOP Reference *(TOP Reference, p497, p518)*
* The **retrusive midface** is the most protected area; high skull-to-face ratio leaves the **frontal bones, brain, upper orbits and eyes** exposed.
* **Frontal sinus** development is minimal before **5 years**; **maxillary and ethmoid** aeration precede Le Fort fractures in older children.
* **Nasal septum** development is considered a major factor in midface growth; yet extensive midface growth retardation after nasal fracture is rarely documented *(TOP p520)*.

### Diagnostic Difficulty *(TPD4 Reference, p851)*
Fat and edema mask contour deformities, cooperation is poor and plain radiographs are difficult; **axial and coronal CT** is the choice. The typical Le Fort lines are rarely encountered in children."""
            },
            {
                "title": "3. Clinical Presentation and Fracture Lines",
                "content": """### Le Fort Fractures *(TPD4 Reference, p851-853)*
| Feature | Le Fort I | Le Fort II | Le Fort III |
| :--- | :--- | :--- | :--- |
| Type | Horizontal, at the level of the nasal fossa (Guerin, floating palate) | Pyramidal | Transverse (craniofacial dysjunction) |
| Fracture line | Nasal septum to lateral pyriform rims, horizontally above the tooth apices, below the zygomaticomaxillary junction, through the pterygomaxillary junction and pterygoid plates | Nasal bridge at or below the nasofrontal suture, frontal processes of maxilla, lacrimal bones, inferior orbital floor and rim near the infraorbital foramen, anterior wall of the sinus, under the zygoma, pterygomaxillary fissure, pterygoid plates | Nasofrontal and frontomaxillary sutures, medial orbital wall, nasolacrimal groove, ethmoid; the thick sphenoid usually stops it at the optic canal; along the orbital floor and inferior orbital fissure, lateral orbital wall, zygomaticofrontal junction and zygomatic arch; intranasally through the perpendicular plate of the ethmoid, vomer and pterygoid plates to the sphenoid base |
| Clinical | Maxilla moves while the **nasal bridge stays stable**; facial edema; malocclusion | Marked facial edema; **nasal flattening**; **traumatic telecanthus**; epistaxis | **Dish faced deformity**; epistaxis and **CSF rhinorrhea**; motion of maxilla, nasal bones and zygoma; **severe airway obstruction** |
| Bones involved | Nasal aperture, inferior maxilla, lateral wall of maxilla (Figs 65.9A and B) | Nasal bones, medial orbit, maxillary sinus, frontal process of maxilla (Figs 65.10A and B) | Zygomatic-frontal suture, zygoma, medial orbital wall, nasal bone (Figs 65.11A and B) |

### Zygomatic Fractures *(TPD4 Reference, p853; TOP Reference, p519-520)*
* Displacement is due to the weak, easily disrupted **frontozygomatic (FZ) suture**; depressed malunited fractures vary in severity.
* **Clinical features:** residual hypoesthesia of the upper eye, nose and cheek; **flatness of the cheek**; lateral canthus displaced inferiorly giving an **antimongoloid slant** of the palpebral fissure; inferior displacement may impinge on the **coronoid process**, giving an open bite. TOP: periorbital and subconjunctival ecchymosis, anesthesia or paresthesia of the infraorbital nerve; trismus with a depressed arch fracture.
* **Zygomatic arch type:** palpable bony defect; depressed, tender cheek; pain on cheek and jaw movement; **submental (jug handle) view**.
* **Zygomatic tripod:** zygomatic arch, zygomaticofrontal suture and inferior orbital rim and floor; periorbital edema and ecchymosis; hyperesthesia of the infraorbital nerve; **step deformity**; concomitant globe injuries common.

### Naso-Ethmoidal-Orbital Fracture *(TPD4 Reference, p853)*
Lacrimal disruption and dural tears; suspect with trauma to the nose or medial orbit; pain on eye movement; **flattened nasal bridge or saddle nose**; **widening of the nasal bridge (pseudo-telecanthus)**; CSF rhinorrhea or epistaxis; tenderness, crepitus and mobility of the nasal complex; **intranasal palpation moves the medial canthus**. TOP: nasal and nasopharyngeal bleeding with upper airway obstruction may need early intubation *(TOP p519)*.

### Orbital Fractures *(TPD4 Reference, p853-854)*
* **Under 7 years** the **roof** is involved more than the floor, with anterior cranial base injury.
* After automobile accidents: separation of the **FZ junction** with downward displacement of the floor.
* **Blowout fractures** are the commonest: (1) **true blowout** - energy to the globe, which is stronger than the thin floor, so the floor or the medial ethmoid wall breaks; the object must be **smaller than 5 to 6 cm** (fists, small balls); (2) energy to the **infraorbital rim buckles the floor** - entrapment and globe injury less likely.
* **Clinical:** periorbital and subconjunctival hematomas; extraocular muscle dysfunction with **diplopia**; periorbital tenderness, swelling, ecchymosis; **enophthalmos**; impaired ocular motility; **infraorbital anesthesia**; step deformity.

### Nasal Fractures *(TPD4 Reference, p854; TOP Reference, p520)*
* The nose is the most projecting part; nasal fractures more frequent than maxillary and zygomatic; in early childhood the nasal skeleton is more **cartilaginous**, making diagnosis harder.
* **Types:** depressed; laterally displaced; non-displaced.
* **Clinical:** the **'open book' fracture** (nasal bones overriding the frontal processes of the maxilla) is characteristic in children; deformity; edema and tenderness; epistaxis; crepitus and mobility.
* TOP: **laterally deviated greenstick fractures** are commonest; the worst pitfall is failure to recognize fractures extending outside the nose (maxilla, orbits, frontal sinus, frontal bone); **septal hematoma** is more likely in children than adults."""
            },
            {
                "title": "4. Diagnostic Workup",
                "content": """| Fracture | Imaging |
| :--- | :--- |
| Midface / Le Fort | Axial and coronal CT (TPD4 p851); Waters view 30/45 degrees (TOP p513) |
| Zygomatic complex | Waters and Caldwell views for displacement; **submentovertex** or axial CT for posterior displacement of the malar eminence and arch (TPD4 p853); CT axial and coronal or spiral 3-D with ophthalmologic consultation is the standard of care (TOP p519) |
| Zygomatic arch | **Submental (jug handle) view** (TPD4 p853) |
| Zygomatic tripod | Waters, submental and Caldwell views (TPD4 p853) |
| Orbital | **Hanging tear drop sign**; **open trap door** appearance with change in air fluid levels (TPD4 p854) |
| Cranial vault / supraorbital | CT of brain and craniofacial skeleton; neurosurgical and ophthalmologic consultation (TOP p519) |"""
            },
            {
                "title": "5. Management of Midface and Upper Facial Fractures",
                "content": """### Le Fort Fractures *(TPD4 Reference, p853)*
* Treatment depends on anatomic location, mobility and displacement.
* **Minimally displaced** fractures during tooth development and eruption need **no treatment or a short period of MMF**; in a child **2 weeks of MMF** is adequate.
* Closed reduction with wiring and external fixators has given way to **wide exposure, anatomic reduction and plate and screw fixation** through coronal, superior lid or subciliary or transconjunctival and maxillary vestibular incisions.
* The **piriform rim** is relatively thick in children and readily accepts plates and screws.
* The **zygomatic buttress** is used with caution **under 12 years** (thin bone, underlying teeth); plates and screws often obviate MMF.
* **TOP (p519):** Le Fort fractures in older children and adolescents (after sinus aeration) are treated by **ORIF** as in adults; **closed reduction may be preferred in the very young** to avoid injuring unerupted teeth; **maxillary circumvestibular incision** exposes the buttress, anterior maxilla and piriform aperture; add a **subciliary** incision for orbital floor and medial wall; strip periosteum judiciously.

### Zygomatic Fractures *(TPD4 Reference, p853; TOP Reference, p519-520)*
* **Undisplaced:** no treatment.
* **Displaced:** open reduction and **interfragmentary wiring at the FZ suture and infraorbital rim**; exposure through a **subciliary incision** with a skin-muscle flap; comminuted body or arch - **coronal flap**.
* Unlike adults, the **zygomatic buttress** is not useful for plates in children (thin bone, unerupted teeth).
* **Indications for open reduction:** deformity, **enophthalmos**, vertical malposition of the globe, retrusion of the malar eminence, **persistent diplopia**, anesthesia or hypoesthesia of the infraorbital nerve.
* **Arch fracture:** possible open elevation. **Tripod fracture:** admission for **open reduction and internal fixation**.
* TOP: comminuted arch with displaced ZMC - **coronal incision combined with intraoral and subciliary incisions**.

### Orbital Fractures *(TPD4 Reference, p854)*
* Approached as in adults except that **transantral techniques cannot be used until the premolars are fully erupted** with roots clear of the field.
* Despite the small antrum, orbital contents can escape through the floor, giving enophthalmos and diplopia.
* **Antral packing is contraindicated in children**: **open exploration of the orbital floor** is the treatment of choice; conserve comminuted fragments - they consolidate rapidly when realigned.

### Nasal Fractures *(TPD4 Reference, p854; TOP Reference, p520)*
* Direct pressure; topical vasoconstrictor such as **phenylephrine 1 percent or cocaine**; cauterize with **silver nitrate**; nasal packing.
* **Draining a septal hematoma:** anesthetize, incise the **inferior portion** with a **number 11 blade**, let it drain, pack with **vaseline gauze** to prevent reaccumulation; if no epistaxis or deformity, ice and analgesics.
* TOP: in closed reduction, **complete the fracture by manipulation** to avoid incomplete reduction; drain septal hematoma promptly to prevent **septal necrosis and perforation**.

### Cranial Vault and Supraorbital Ridge Fractures *(TOP Reference, p518-519)*
* Frequent in infants and children **under 5 years**; CT, neurosurgical and ophthalmologic assessment; combined plan with neurosurgery if head injury needs intervention.
* Access through overlying lacerations or a **coronal incision** with subperiosteal dissection; fixation with direct interosseous wires or **microplates**; bony defects - **primary cranial bone grafting**; excessive periosteal stripping may hamper growth.

### Nasofrontoethmoid Fractures *(TOP Reference, p519)*
Assessment and incisions as for cranial vault fractures; internal fixation with microplates and screws and primary cranial bone grafting. **Frontal sinus:** anterior table fractures repositioned and stabilized if a contour deformity would result; severely comminuted - replace with a cranial bone graft; debride mucosa maintaining a patent nasofrontal duct; posterior wall fractures need neurosurgical consultation regarding **cranialization**."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Guerin fracture / floating palate** = Le Fort I *(TPD4 p851)*.
* **Traumatic telecanthus** = Le Fort II; **dish face + CSF rhinorrhea** = Le Fort III *(TPD4 p852)*.
* **2 weeks MMF** in children; buttress avoided under 12 years *(TPD4 p853)*.
* **Antimongoloid slant** = zygomatic fracture *(TPD4 p853)*.
* **Jug handle view** = zygomatic arch *(TPD4 p853)*.
* **Hanging tear drop / open trap door** = orbital floor blowout *(TPD4 p854)*.
* **Object smaller than 5-6 cm** for a true blowout *(TPD4 p854)*.
* **Open book fracture** = pediatric nasal fracture *(TPD4 p854)*.
* **Catch question:** why no antral packing in a child? Unerupted teeth and small antrum - open exploration of the floor instead *(TPD4 p854)*.
* **Catch question:** which midface rim readily takes plates in children? The piriform rim *(TPD4 p853)*."""
            },
            {
                "title": "7. Must-Draw Diagram: Le Fort Lines and Zygomatic Complex",
                "content": """Draw a **frontal view of the facial skeleton** with the **Le Fort I** (horizontal above the apices), **Le Fort II** (pyramidal through the nasal bridge and infraorbital rims) and **Le Fort III** (transverse through FZ sutures and orbits) lines in three colours, and mark the **four ZMC fracture sites** (FZ suture, infraorbital rim, zygomatic buttress, arch). View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Le Fort I versus II versus III",
                "headers": ["Feature", "Le Fort I", "Le Fort II", "Le Fort III"],
                "rows": [
                    ["Shape", "Horizontal (floating palate)", "Pyramidal", "Transverse"],
                    ["Mobility", "Maxilla moves, nasal bridge stable", "Nasal flattening", "Maxilla, nasal bones and zygoma move"],
                    ["Key sign", "Malocclusion, mobile maxilla", "Telecanthus, epistaxis", "Dish face, CSF rhinorrhea, airway obstruction"],
                    ["In children", "Uncommon before 10 years", "Commoner, may be unilateral", "Rare"]
                ]
            },
            {
                "title": "Zygomatic Arch versus Tripod Fracture (TPD4 p853)",
                "headers": ["Feature", "Arch", "Tripod"],
                "rows": [
                    ["Sites", "Arch only", "Arch, FZ suture, inferior orbital rim and floor"],
                    ["Signs", "Palpable defect, depressed cheek, pain on jaw movement", "Periorbital ecchymosis, infraorbital hyperesthesia, step, globe injury"],
                    ["View", "Submental (jug handle)", "Waters, submental, Caldwell"],
                    ["Treatment", "Possible open elevation", "Admission, ORIF"]
                ]
            }
        ],
        "must_draw": "Frontal facial skeleton with Le Fort I, II and III lines in three colours and the four zygomatic complex fracture sites (FZ suture, infraorbital rim, buttress, arch).",
        "viva_questions": [
            "Why are midface fractures rare in children? (Answer: Elastic bones, poor sinus pneumatization, small midface, cartilaginous attachments, facial fat [TPD4 p851].)",
            "What percentage of facial fractures under 12 years are midfacial (Rowe 1968)? (Answer: Less than 0.5 percent [TPD4 p851].)",
            "Define Le Fort I fracture. (Answer: Horizontal fracture of the maxilla at the level of the nasal fossa; Guerin fracture, floating palate [TPD4 p851].)",
            "Which Le Fort type is commoner in children? (Answer: Le Fort II, sometimes unilateral [TPD4 p851].)",
            "Clinical features of Le Fort II? (Answer: Marked facial edema, nasal flattening, traumatic telecanthus, epistaxis [TPD4 p852].)",
            "Clinical features of Le Fort III? (Answer: Dish face, epistaxis and CSF rhinorrhea, mobile maxilla, nose and zygoma, airway obstruction [TPD4 p852-853].)",
            "How long is MMF for a child's Le Fort fracture? (Answer: 2 weeks [TPD4 p853].)",
            "Why avoid the zygomatic buttress for plates under 12 years? (Answer: Thin bone and underlying teeth [TPD4 p853].)",
            "Cause of the antimongoloid slant in zygomatic fracture? (Answer: Inferior displacement of the lateral canthus [TPD4 p853].)",
            "Indications for open reduction of zygomatic fractures? (Answer: Deformity, enophthalmos, vertical globe malposition, malar retrusion, persistent diplopia, infraorbital anesthesia [TPD4 p853].)",
            "Which view shows the zygomatic arch? (Answer: Submental (jug handle) view [TPD4 p853].)",
            "Which orbital wall breaks in children under 7? (Answer: The roof, more than the floor [TPD4 p853].)",
            "Size of object causing a true blowout fracture? (Answer: Smaller than 5 to 6 cm, e.g. fists or small balls [TPD4 p854].)",
            "Radiographic signs of orbital blowout? (Answer: Hanging tear drop sign, open trap door appearance with air fluid changes [TPD4 p854].)",
            "Why is antral packing contraindicated in children? (Answer: Unerupted premolars; open exploration of the floor is preferred [TPD4 p854].)",
            "Characteristic pediatric nasal fracture? (Answer: Open book fracture [TPD4 p854].)",
            "How is a septal hematoma drained? (Answer: Incise its inferior portion with a number 11 blade, drain, pack with vaseline gauze [TPD4 p854].)",
            "Classification used for ZMC fractures? (Answer: Henderson's classification [TOP p519].)"
        ]
    }
]
