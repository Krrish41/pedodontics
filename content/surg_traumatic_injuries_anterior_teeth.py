# -*- coding: utf-8 -*-
"""
Pedodontics Pro - Section 12: Oral Surgical Procedures in Children
Chapter 63: Traumatic Injuries to Anterior Teeth
Sources: TPD4 Reference (4th edition) Ch 63 (PDF p801-835), merged with TOP Reference 10.4
(PDF p497-532, dental parts; the maxillofacial parts are in Chapter 65) and the
IADT Guidelines 2020 (0 General introduction, 1 Fractures and luxations,
2 Avulsion, 3 Primary dentition), tagged as guideline. The 3rd edition (TPD Reference,
PDF p736-769) has the same clinical text except the cause-of-injury table on p737, kept and
tagged. New in the 4th edition: the classifications of Fried and Erickson and of Spinas
(p810), the lettered key to Figs 63.4 (p811) and the research box (p832). The survey charts
(p804) and the splinting flowchart (p829) were read from page images.

Essay topics:
1. Traumatic Dental Injuries: Tissue Response, Etiology, Epidemiology, Mechanism and Classification
2. Examination and Diagnosis of the Traumatized Child
3. Crown, Crown-Root and Root Fractures of Permanent Anterior Teeth
4. Luxation Injuries: Concussion, Subluxation, Intrusive, Extrusive and Lateral Luxation
5. Avulsion, Reimplantation, Storage Media and Periodontal Healing Reactions
6. Splinting of Traumatized Teeth
7. Trauma to the Primary Dentition, Effects on the Developing Dentition, Sequelae and Prevention
"""

CHAPTERS = [
    # ------------------------------------------------------------------
    # TOPIC 1: CLASSIFICATION, ETIOLOGY, EPIDEMIOLOGY
    # ------------------------------------------------------------------
    {
        "id": "surg_ch63_classification_etiology",
        "title": "Traumatic Dental Injuries: Tissue Response, Etiology, Epidemiology, Mechanism and Classification",
        "badge": "15-Mark Essay Model",
        "category": "Oral Surgery and Trauma",
        "reading_time": "18 min read",
        "key_points": [
            "An injury can be defined as an interruption in the continuity of tissues; healing is either repair (continuity restored, anatomy and function differ) or regeneration (both restored) (TPD4 Reference, p801).",
            "Prevalence: primary dentition 11 to 30 percent; permanent dentition 5 to 29 percent (TPD4 Reference, p802) or 6 to 29 percent (TOP Reference, p499).",
            "Teeth involved: upper central incisor 37 percent, lower central incisor 18 percent, lower lateral incisor 6 percent, upper lateral incisor 3 percent (TPD4 Reference, p802; TOP Reference, p499).",
            "Most frequent injury: luxation in primary teeth, uncomplicated crown fracture in permanent teeth (TPD4 Reference, p802).",
            "Hallet (1954) gave four factors governing the extent of trauma: energy of impact, resilience, shape and direction of the impacting object or force (TPD4 Reference, p802; TOP Reference, p505).",
            "Ellis and Davey classification has nine classes; Class IX is traumatic injuries of primary teeth (TPD4 Reference, p805; TOP Reference, p507).",
            "Andreasen (1981) modified the WHO system into four groups: hard dental tissues and pulp, periodontal tissues, supporting bone, gingiva and oral mucosa; it applies to both dentitions (TPD4 Reference, p810; TOP Reference, p507-509).",
            "New in the 4th edition: Fried and Erickson (1995) for primary teeth, six classes plus concussion, subluxation and luxation; Spinas (2002) for crown lesions, classes A to D with subclasses b1, c1 and d1 for pulp exposure (TPD4 Reference, p810).",
            "Accident-prone profile: increased overjet with protruding upper incisors and insufficient lip closure, Class II division 1 malocclusion (TOP Reference, p503)."
        ],
        "clinical_pearl": "A classification is only useful if it tells you what to do next: Ellis and Davey is the quick numeric shorthand examiners still ask for, but Andreasen's (WHO-based) groups describe tooth, periodontium, bone and soft tissue separately, which is how injuries are actually treated and recorded for medico-legal purposes.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Enumerate the classifications of traumatic injuries to anterior teeth and explain Andreasen's classification in detail. (Textbook questionnaire item 1, *TPD4 Reference, p833*.)
* **Long Essay (15 Marks):** Explain the Ellis and Davey classification and give the management of a Class IV injury. (Questionnaire item 2, *TPD4 Reference, p833*.)
* **Short Notes (5 Marks each):** (a) Hallet's factors influencing dental trauma; (b) Etiology and predisposing factors of dental injuries in children; (c) Response of oral tissues to trauma; (d) Classify injuries to the permanent teeth in a pediatric patient (*TOP Reference, p532*).
* **Brief Answers (2 Marks each):** (1) Which tooth is most commonly injured and in what percentage? (2) Most common injury in primary and in permanent teeth? (3) Give Ellis Class IX; (4) Who gave the four factors of impact and in which year? (5) Which WHO code denotes avulsion? (6) What does subclass c1 of Spinas mean? (7) Give Fried and Erickson Class IV.

### Formal Verbatim Definitions
> **Injury (TPD4):** "An injury can be defined as an interruption in the continuity of tissues. The result of this process can either be tissue repair, where the continuity is restored but the healed tissue differs in anatomy and function or tissue regeneration, where both anatomy and function are restored." *(TPD4 Reference, p801)*

> **Trauma (TOP):** "Trauma refers to injury; damage; impairment; external violence producing injury or degeneration." *(TOP Reference, p498)*

> **Traumatic (TOP):** "Traumatic means pertaining to or occurring as a result of or causing trauma." *(TOP Reference, p498)*

> **Traumatology (TOP):** "Is a branch of surgery that deals with wounds and disabilities from injuries." *(TOP Reference, p498)*

> **Injury (TOP):** "Injury refers to a damage or an insult sustained by the tissue. It may evoke dystrophic and / or inflammatory response from the affected part." *(TOP Reference, p498)*

> **Traumatic injury (TOP):** "It may be defined as a damage to a part of the body tissue." *(TOP Reference, p498)*

Dental tissues are unique in comparison to most other tissues in the body due to their ability to completely regenerate *(TPD4 Reference, p801)*. Traumatic injuries often have medico-legal implications, so accurate documentation with a simple and systematic recording method is essential *(TOP Reference, p506)*."""
            },
            {
                "title": "2. Epidemiology: Incidence, Age, Sex and Teeth Involved",
                "content": """### Incidence and Prevalence *(TPD4 Reference, p802)*
* Prevalence in primary dentition is **11 to 30 percent** and permanent dentition **5 to 29 percent** (Table 63.1).
* Boys show more frequency than girls in permanent teeth; **no significant sex difference in primary teeth**.
* Peak incidence in boys is **2 to 4 years and 9 to 10 years**, and in girls **2 to 3 years**.
* Facial injuries are more common in boys of 6 to 12 years of age; the mandible is most affected.
* Most frequent injury in primary teeth is **luxation**; in permanent teeth, **uncomplicated crown fracture**.

### TOP Reference figures *(TOP Reference, p499)*
* The average incidence of anterior tooth injuries in the literature ranges from **4 to 46 percent**, with **11 to 30 percent in the primary** and **6 to 29 percent in the permanent dentition**.
* **Age:** children of **1 to 2 1/2 years** injure the primary dentition most frequently (the age a child learns to toddle and is relatively uncoordinated); **8 to 11 years** in school-going children shows a high prevalence in the permanent dentition.
* **Sex:** boys are more susceptible, ratio **1.5:1**; no sex predilection in the primary dentition.
* **Seasonal variation:** the frequency of injuries increases during the **winter months**.
* One peak incidence period for dental injuries is just before school age, mainly the result of falls *(TOP Reference, p503)*.

### Teeth Involved *(TPD4 Reference, p802; TOP Reference, p499)*
| Tooth | Percentage |
| :--- | :--- |
| Upper central incisor | 37 percent |
| Lower central incisor | 18 percent |
| Lower lateral incisor | 6 percent |
| Upper lateral incisor | 3 percent |

### IADT Guideline figures *(IADT Guideline 3, p1)*
* For children aged 0 to 6 years, oral injuries account for **18%** of all physical injuries and the mouth is the second most common area injured; world prevalence of TDIs to primary teeth **22.7%**; most commonly between **2 and 6 years**, injuries to periodontal tissues occurring most frequently.

### Survey Charts in an 11 to 13 Year Sample (Figs 63.1A to H) *(TPD4 Reference, p804)*
| Chart | Values |
| :--- | :--- |
| A. Sample by sex | Male 57.20%, female 42.80% |
| B. Sample by age | 11 years 45.9%, 12 years 29.7%, 13 years 24.5% |
| C. Prevalence of traumatic dental injury (TDI) | Present **11.5%**, absent 88.5% |
| D. TDI by gender | Male **78.5%**, female 21.5% |
| E. TDI by age (present / absent) | 11 years 34.2% / 47.4%; 12 years 33.8% / 29.3%; 13 years 32% / 23.4% |
| F. Number of fractured teeth per child | One 86.1%, two 12.7%, three 1.3% |
| G. Cause of fracture | **Fall 57.0%**, sports 15.2%, accidents 12.7%, fight 6.3%, collision 5.1%, assaults 3.8% |
| H. Ellis and Davey class | **Class I 39.2%**, Class II 35.4%, Class III 20.3%, Class IV 2.5%, Class IX 2.5% |

The book prints the charts without naming the study they come from.

### Research on Dental Traumatology: Epidemiology *(TPD4 Reference, p832)*
| Study | Finding |
| :--- | :--- |
| **Oikarinen et al (1987)** | Falls were the commonest cause (**64.46%**): while playing sports, chasing each other, walking unguardedly, walking along a swimming pool, slipping in rain or snow. Most injuries were outdoors (**51.17%**); most indoor injuries happened at school |
| **Ge L et al (2005)** | Crown fracture without pulp exposure commonest (**37.3%**), then crown fracture with pulp exposure (**33.9%**); no difference of patient distribution in the other trauma types |
| **Onetto JE et al (1994)** | Highest occurrence at **9 to 10 years**: children are more active and often lack motor coordination, so they cannot precisely evaluate velocity and danger |
| **Castro JC et al (2005)** | Maxillary anterior teeth affected in **97.07%**; one tooth involved in 54.49%, both central incisors in 31.45% |
| **Bhavya DP et al (2013)** | Primary teeth, cross-sectional survey: enamel fracture **55.6%**, dentin fracture 9.6%; least prevalent were fractures involving pulp (2%) and tooth discoloration (3.6%) |
| **Arikan V et al (2010)** | Most trauma between **2 and 4 years**; lateral luxation commonest (**33.3%**); most injuries (33.3%) presented in **May**; treatment was follow-up only 39.4%, extraction 29.3%, RCT 12.1% |

**Differences to note:** TPD4 text gives luxation as the commonest primary tooth injury *(p802)*, as Arikan found, but Bhavya found enamel fracture. Arikan's peak month is May; TOP says injuries increase in the winter months *(TOP Reference, p499)*.

### Distribution of Cause of Injury *(TPD Reference, p737; table not repeated in the 4th edition)*
| Cause of tooth fracture | Frequency | Percent |
| :--- | :--- | :--- |
| Fall | 107 | 66.0 |
| Sports | 5 | 5.0 |
| Traffic accident | 19 | 19.0 |
| Violence | 4 | 4.0 |
| Other | 6 | 6.0 |

### Summary of Causes of Injuries of Anterior Teeth (Table 10.9) *(TOP Reference, p504)*
| Cause | Number of subjects | Percentage |
| :--- | :--- | :--- |
| Falls | 321 | 76.06 |
| Fights | 41 | 9.72 |
| Sports | 27 | 6.10 |
| Removing bottle caps with teeth | 17 | 4.03 |
| Bite on bone | 5 | 1.66 |
| Walked into door | 3 | 0.71 |
| Lifting bucket with teeth | 1 | 0.24 |
| **Total** | 422 | 100.00 |

### Prevalence in the Primary Dentition (Table 10.6) *(TOP Reference, p502)*
| Country | Author | Year | Age | Prevalence |
| :--- | :--- | :--- | :--- | :--- |
| Germany | Kessler | 1922-37 | Preschooler | 4.5% |
| United Kingdom | Schrieber | 1950-55 | 1 1/2 - 2 1/2 | 10.9% |
| Scotland | Kraig | 1967 | 4 years onward | 5.9% |
| Denmark | Andreason | 1972 | 3-7 years | 30.2% |
| Denmark | Ravn | 1976 | 1-3 years | 70.0% |
| Iraq | Yagot | 1988 | 1-4 years | 24.4% |
| Mexico | Sanchez and Gracia | 1990 | 4 years | 72.2% |
| Nigeria | Otuyemi | 1996 | 1-5 years | 30.8% |
| South India (Manipal) | Tandon | 1997 | 3-5 years | 23.1% |
| Brazil | Carvalho | 1998 | 3-5 years | 18% |
| South Africa | Hargreaves | 1999 | 1-5 years | 15% |

### Prevalence in the Permanent Dentition (Table 10.7) *(TOP Reference, p502)*
| Country | Author | Year | Age | Prevalence |
| :--- | :--- | :--- | :--- | :--- |
| Canada | Ellis | 1948 | Schooler | 4.2% |
| United Kingdom | Grundy Davies | 1959 / 1967 | 5-15 years / 7-17 years | 5.9% / 22.8 |
| Denmark | Andreason and Ravn | 1972 | 7-16 years | 22.3% |
| Dominican Republic | Goday | 1981 | 7-14 years | 18.1% |
| Iraq and Sudan | Bhagady | 1981 | Schooler | 7.7% |
| India | Sarkar and Basu | 1981 | 1-14 years | 0.73% |
| Australia | Burton | 1985 | Schooler | 16.0% |
| South India (Manipal) | Prabhu and Tandon | 1989 | 8-14 years | 13.8% |
| Nigeria | Naqvi | 1990 | Schooler | 19.6% |
| Mexico | Sanchez and Goday | 1990 | 11 years | 37.0% |
| Italy | Zerman | 1993 | 6-21 years | 7.3% |
| France | Belattre | 1995 | 6-15 years | 13.6% |
| Jordan | Hamdan | 1995 | 10-12 years | 19.2% |
| South Africa | Hargreaves | 1995 | 11 years | 15% |
| Sweden | Borssen | 1997 | 1-16 years | 35% |
| Spain | Zaragosa | 1998 | 6-12 years | 5.7% |

### Reported Frequencies in Various Countries (Table 63.1) *(TPD4 Reference, p803)*
| Examiner | Year | Country | Age | Sample | Injured (No.) | % |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Kessler | 1922-37 | Germany | - | 40.203 | 1.857 | 4.6 |
| Marcus | 1951 | USA | 8-17 | 150 | 25 | 16.0 |
| Kessler | 1951-58 | Germany | 6-14 / 10-18 | 20.000 | - | 7-9.8 / 13.8 |
| Grundy | 1959 | England | 5-15 | 625 | 37 | 5.9 |
| Ellis | 1960 | Canada | - | 4.251 | 178 | 4.2 |
| McEwen et al. | 1967 | England | 13 | 2.905 | 239 | 8.2 |
| Wallentin | 1967 | Germany | - | 11.966 | 893 | 7.5 |
| Beck | 1968 | New Zealand | 15-21 | 2.145 | 201 | 9.4 |
| Buttner | 1968 | Switzerland | - | 1.000 | 81 | 8.1 |
| Akpata | 1969 | Nigeria | 6-25 | 2.819 | 410 | 14.5 |
| Hargreaves and Craig | 1970 | England | 4-18 | 17.831 | - | 5.9 |
| Land et al. | 1970 | Sweden | 0-7 | 702 | 88 | 12.5 |
| Schutzmannsky | 1970 | Germany | 2-6 / 7-18 | 3.098 / 22.708 | 338 / 1.202 | 10.9 / 5.2 |
| Gutz | 1971 | USA | 6-13 | 1.166 | 236 | 20.2 |
| O'Mullane | 1972 | Ireland | 6-19 | 2.792 | 357 | 12.8 |
| Andreasen and Ravn | 1972 | Denmark | 3-7 / 7-16 | 487 / 487 | 147 / 109 | 30.2 / 22.3 |
| Bergink | 1972 | Holland | 11-16 | 943 | 142 | 15.1 |
| Zadik et al. | 1972 | Israel | 6-14 | 10.903 | 948 | 8.7 |
| Clarkson et al. | 1973 | England | 11-17 / 15-59 | 756 / 1.604 | 74 / 148 | 9.8 / 9.2 |
| Holm and Arvidsson | 1974 | Sweden | 3 | 208 | 50 | 24.0 |
| Patkowska-Indyka and Plonka | 1974 | Poland | 10-15 | 1.946 | 191 | 9.8 |
| Ravn | 1974 | Denmark | 14-15 | 75.000 | 9.665 | 12.9 |
| Wieslander and Lind | 1974 | Sweden | 6-16 | 2.065 | 180 | 8.7 |
| Zadik | 1976 | Israel | 6-14 | 965 | - | 11.1 |
| York et al. | 1978 | New Zealand | 11-13 | 430 | 72 | 16.7 |
| Jarvinen | 1979 | Finland | 6-16 | 1.614 | - | 19.8 |
| Sanchez et al. | 1981 | Dominican Republic | 3-6 | 278 | 59 | 16.6 |
| Baghadi et al. | 1981 | Iraq | 6-12 | 6.090 | 467 | 7.6 |
| Baghadi et al. | 1981 | Sudan | 6-12 | 3.507 | 180 | 5.1 |
| Garcia-Godoy et al. | 1981 | Dominican Republic | 7-14 | 596 | 108 | 18.1 |
| Garcia-Godoy et al. | 1983 | Dominican Republic | 3-5 | 800 | 280 | 35.0 |
| Garcia-Godoy | 1984 | Dominican Republic | 5-14 | 1.633 | 81 | 10.0 |
| Garcia-Godoy et al. | 1985 | Dominican Republic | 6-17 | 1.200 | 146 | 12.2 |
| Holland et al. | 1988 | Ireland | 15 | 1.106 | 403 | 16.4 |
| Uji and Teramoto | 1988 | Japan | 6-18 | 15 | 822 | 21.8 |
| Yagat et al. | 1988 | Iraq | 1-4 | 2.389 | 584 | 24.4 |
| Kaba and Marechaux | 1989 | Switzerland | 6-18 | 262 | - | 10.8 |
| Ravn | 1989 | Denmark | 6 | 391 | 86 | 22.0 |
| Hunter et al. | 1990 | UK | 11-12 | 968 | - | 15.3 |
| Forsberg and Tedestam | 1990 | Sweden | 7-15 | 1.635 | 483 | 30.3 |
| Sanchez and Garcia-Godoy | 1990 | Mexico | 3-13 | 1.010 | 287 | 28.4 |
| Bijella et al. | 1990 | Brazil | 1-6 | 576 | 174 | 30.2 |

(Sample sizes are printed with a point as the thousands separator, for example 40.203 = 40,203. The Uji and Teramoto row is reproduced as printed.)"""
            },
            {
                "title": "3. Etiology and Predisposing Factors",
                "content": """### Etiology *(TPD4 Reference, p802)*
1. Falls in infancy.
2. Child abuse - battered child syndrome.
3. Sports injuries.
4. Horse riding.
5. Automobile injury.
6. Assault torture.
7. Mental retardation, epilepsy.
8. Drug related injuries.
9. Developmental defects of enamel and dentin like dentinogenesis imperfecta.

### Etiology *(TOP Reference, p503)*
1. **Fall:** infrequent in the first year (fall from a stroller, bed or chair); increase as the child crawls, stands or walks, related to lack of motor coordination.
2. **Accidents:** bicycle accidents more common in young children; motor vehicle accidents (MVA) on the rise.
3. **Sports:** football, baseball, basketball, ice hockey, soccer and wrestling in the teenage years; fighting and boxing.
4. **Battered child:** oral injuries in battered child syndrome, a clinical condition of children who have suffered serious physical abuse.

### Predisposing Factors *(TOP Reference, p503)*
1. **WHO** suggests that children who are careless and come from broken homes are more prone to injuries.
2. **Accident-prone facial profiles:** (a) increased overjet with protrusion of the upper incisors and insufficient lip closure; (b) Angle's Class II type 1 malocclusion; (c) Angle's Class I type 2 malocclusion (as printed).
3. **Cerebral palsy:** abnormal muscle tone and function producing protrusion of maxillary anterior teeth; poor skeletal and muscle coordination with frequent falls.
4. **Epileptic patients** present special problems.
5. **Dentinogenesis imperfecta:** decreased microhardness of dentin and abnormal tapering of roots.

### Etiology of Orofacial Injuries (Table 10.8) *(TOP Reference, p504)*
| Author [year] | Falls | Accidents | Sports related | Battered child | Altercations / assaults |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Morgan et al [1975] | 19% | 60.3% | 9.6% | - | 6.4% |
| Fortunato et al [1982] | 32.8% | 47.7% | 4.5% | 3% | - |
| Carroll et al [1987] | 42.6% | 34.4% | 14% | - | 8.75% |
| McGraw [1990] | 7% | 42% | 8% | - | 16.7% |
| Posnick et al [1993] | 23% | 50% | 15% | - | 4% |"""
            },
            {
                "title": "4. Classification of Traumatic Injuries (Part 1): History and Numeric Systems",
                "content": """### History of Dental Traumatic Injury Classifications (Table 63.2) *(TPD4 Reference, p805)*
| Year | Author and contribution |
| :--- | :--- |
| 1936 | Brauer classified fractures of anterior teeth |
| 1944 | Adams divided traumatized young teeth into 6 classes |
| 1946 | Hogeborn classified fracture of incisors according to the degree of the break |
| 1955 | Sweet classified anterior teeth |
| 1956 | Rabinowitch classified injuries of the primary teeth |
| 1961 | Ellis classified anterior teeth fracture into six groups: (1) enamel fracture; (2) dentin fracture; (3) crown fracture with pulp exposure; (4) root fracture; (5) tooth luxation; (6) tooth intrusion |
| 1963 | Bennet classified anterior teeth |
| 1968 | Garcia-Godoy gave classification for traumatic injuries to primary and permanent teeth |
| 1970 | Ellis and Davey modified Ellis classification and classified anterior teeth fracture |
| 1970 | Hargreaves and Craig modify Ellis and Davey classification |
| 1978 | Silvestri and Singh classified posterior teeth fractures |
| 1978 | WHO classified oral structures injuries using code numbers, considering both primary and permanent teeth |
| 1981 | Andreasen modified WHO classification by including the terms uncomplicated / complicated crown-root fracture and concussion / subluxation / lateral luxation |
| 1981 | Johnson classified traumatic injuries to anterior teeth |
| 1982 | Heithersay and Morile gave classification of subgingival fracture in relation to various horizontal planes of periodontium |
| 1982 | Pulver combined the classifications of Ellis and Davey, Andreasen, Hargreaves and Craig and McDonald and Avery |
| 1983 | McDonald, Avery and Lynch modified Ellis and Davey classification |
| 1984 | Leubke classified root fractures into complete and incomplete, or supraosseous and intraosseous |
| 1985 | Ulfohn classified crown fractures into three simple classes |
| 1986 | Dean et al. classified teeth fracture based on the orientation of the fracture plane to the long axis of the tooth |
| 1992 | Application of International Classification of Diseases to Dentistry and Stomatology (WHO) classified traumatic dental injuries and appointed codes |
| 1995 | Feiglin classified transverse root fracture into three zones |
| 2001 | Dentofacial injuries classification adopted by International Association of Dental Traumatology |
| 2002 | Spinas and Altana classified crown fractures of teeth |
| 2007 | Berman, Blanco and Cohen classified tooth injuries into crown fractures, root fractures and luxation injuries |

### Sweet's Classification (1955) *(TPD4 Reference, p805)*
Based on the anatomy and morphology of the tooth; **disadvantage:** no stress on injuries to supporting structures, soft tissue and bone; indicated more towards permanent than primary teeth.

| Class | Description (as printed) |
| :--- | :--- |
| I | A simple of crown exposing no dentition |
| II | A parallel of crown involving little dentin |
| III | Extensive fracture of crown involving more dentin but no pulp exposure |
| IV | Extensive fracture of crown exposing pulp |
| V | Complete fracture of crown exposing pulp |
| VI | Fracture of root with or without loss of crown structure |
| VII | Tooth loss as a result of trauma |

### Ellis and Davey Classification *(TPD4 Reference, p806, Figs 63.3A to I; TOP Reference, p507)*
| Class | Description |
| :--- | :--- |
| **I** | Simple fracture of crown involving only enamel with little or no dentin |
| **II** | Extensive fracture of crown involving considerable dentin but not exposing dental pulp |
| **III** | Extensive fracture of crown involving considerable dentin and exposing dental pulp |
| **IV** | The traumatized tooth that becomes nonvital with or without loss of crown structure |
| **V** | Total tooth loss - avulsion (TOP: teeth lost as a result of trauma) |
| **VI** | Fracture of the root with or without loss of crown structure |
| **VII** | Displacement of tooth with neither crown nor root fracture |
| **VIII** | Fracture of crown en masse and its displacement (**TPD4**); fracture of crown en masse and its **replacement** (**TOP**) |
| **IX** | Traumatic injuries of primary teeth: according to Cohen - cracked tooth; according to Mathewson - cyclic dislocation of tooth (TPD4) |

* **Year:** TPD4 heads it "(1960)" but its Table 63.2 dates the Ellis and Davey modification to **1970**; TOP gives **1960**. TOP calls it "one of the most widely accepted methods of classification based on the numeric system"; injuries to primary teeth are considered separately because of the different treatment criteria and techniques *(TOP Reference, p507)*.

### Bennett's Classification (1963) *(TPD4 Reference, p807)*
According to injuries to periodontium and alveolus, considering the anatomy and morphology of the teeth; partially applicable to primary and permanent teeth.

| Class | Description |
| :--- | :--- |
| I | Traumatized tooth: Ia firm in alveolus; Ib subluxed in alveolus |
| II | Coronal fracture: IIa fracture of enamel; IIb fracture of enamel and dentin |
| III | Coronal fracture with pulp exposure |
| IV | Root fracture: IVa without coronal fracture; IVb with coronal fracture |
| V | Avulsion of tooth |

### Modified Ellis Classification - McDonald, Avery and Lynch (1983) *(TPD4 Reference, p808; TOP Reference, p509)*
Class I simple fracture of crown involving little or no dentin; Class II extensive fracture involving considerable dentin but not the pulp; Class III extensive fracture involving considerable dentin and exposing the pulp; **Class IV loss of the entire crown**.

### Subgingival Fracture Classification - Heithersay and Morile *(TPD4 Reference, p808)*
Based on the level of fracture in relation to horizontal planes of the periodontium: **Class I** fracture line does not extend below the level of attached gingiva; **Class II** below the attached gingiva but not below the alveolar crest; **Class III** extends below the level of alveolar crest; **Class IV** within the coronal third of root but below the alveolar crest. (The accompanying figure is labelled Classes I to IX; the text defines Classes I to IV only.)

### Hargreaves and Craig Classification (1970) *(TPD4 Reference, p808)*
Class I no fracture or fracture of enamel only, with or without displacement; Class II fracture of crown involving enamel and dentin without pulp exposure, with or without displacement; Class III fracture of crown exposing the pulp, with or without displacement; Class IV fracture of root with or without coronal fracture, with or without displacement; Class V total displacement of tooth.

### Garcia-Godoy Classification (1984) *(TPD4 Reference, p808)*
Numerically descriptive, for primary and permanent teeth, based on Andreasen's modification of WHO (Table 63.2 dates it 1968, *p805*; the heading says 1984): **0** enamel crack; **1** enamel fracture; **2** enamel-dentin fracture without pulp exposure; **3** enamel-dentin fracture with pulp exposure; **4** enamel-dentin-cementum fracture without pulp exposure; **5** enamel-dentin-cementum fracture with pulp exposure; **6** root fracture; **7** concussion; **8** luxation; **9** lateral displacement; **10** intrusion; **11** extrusion; **12** avulsion.

### David Classification (1988) *(TPD4 Reference, p808)*
Simple and clear; injuries to supporting and soft tissue not described. Class I enamel chip off; Class II enamel + dentin involvement; Class III pulpal involvement; Class IV displacement.

### Fried and Erickson Classification (1995) - Primary Teeth *(TPD4 Reference, p810)*
| Hard tissue fractures | Description |
| :--- | :--- |
| Class I | Simple fracture of enamel only |
| Class II | Fracture involving enamel and dentin |
| Class III | Fracture extends farther into the tooth, with a **small pulpal exposure** |
| Class IV | Fracture involves a **significant amount of pulpal exposure** |
| Class V | Complete loss of the tooth |
| Class VI | Fracture of the root |

**Trauma affecting the periodontium:** *concussion* - sensitivity of the tooth to trauma without abnormal loosening or mobility; *subluxation* - "loosening of the tooth without mobility" (as printed; Andreasen's wording is abnormal loosening **without displacement**); *luxation* - displacement of the traumatized teeth.

### Spinas Classification (2002) - Crown Lesions *(TPD4 Reference, p810)*
An "easy to use" classification of dental crown lesions that helps to gather data easily, choose the right materials and improve communication among practitioners, including by electronic means. It has **4 classes (A, B, C, D) and 3 subclasses (b1, c1, d1)**; the subclass means the pulp is exposed. Table 63.2 credits it to Spinas and Altana *(p805)*.

| Class | Lesion | With pulp exposure |
| :--- | :--- | :--- |
| **A** | All simple **enamel** lesions involving a mesial or distal crown angle, or only the incisal edge | - |
| **B** | All **enamel-dentin** lesions involving a mesial or distal angle and the incisal edge | b1 |
| **C** | All enamel-dentin lesions involving the incisal edge and **at least a third of the crown surface** | c1 |
| **D** | All enamel-dentin lesions involving a mesial or distal crown angle and the incisal or palatal surface, **with root cement involvement** (crown-root fracture) | d1 |

### Rabinowitch (1956) - Primary Teeth *(TOP Reference, p507)*
1. Fractures of the enamel or slightly into the dentin. 2. Fractures into the dentin. 3. Fractures into the pulp. 4. Fractures of the root. 5. Comminuted fractures. 6. Displaced teeth.

### Ulfohn (1985) *(TOP Reference, p509)*
Evolved from a clinical endodontic point of view: **A.** fracture of enamel; **B.** fracture of the crown with indirect pulp exposure through the dentin; **C.** fracture of the crown with direct pulp exposure."""
            },
            {
                "title": "5. Classification of Traumatic Injuries (Part 2): WHO, ICD and Andreasen",
                "content": """### WHO Classification (1993) *(TPD4 Reference, p808)*
| Code | Injury |
| :--- | :--- |
| 873.60 | Enamel fracture |
| 873.61 | Enamel and dentin fracture without pulp exposure |
| 873.62 | Enamel and dentin fracture with pulp exposure |
| 873.63 | Root fracture |
| 873.64 | Crown-root fracture |
| 873.66 | Concussion, luxation |
| 873.67 | Intrusion, extrusion |
| 873.68 | Avulsion |
| 873.69 | Soft tissue injuries |

TOP: "Recently, WHO has recommended Andreasen's classification following only injuries to hard dental tissues and periodontal tissues" *(TOP Reference, p509)*.

### International Classification of Diseases (1992) - Table 63.3 *(TPD4 Reference, p809)*
| Injury | Code | Description |
| :--- | :--- | :--- |
| Enamel infraction | N 502.50 | An incomplete fracture (crack) of the enamel without loss of tooth substance |
| Enamel fracture (uncomplicated crown fracture) | N 502.50 | Loss of tooth substance confined to the enamel |
| Enamel-dentin fracture (uncomplicated crown fracture) | N 502.51 | Loss of tooth substance confined to enamel and dentin, not involving the pulp |
| Complicated crown fracture | N 502.52 | Involving enamel and dentin and exposing the pulp |
| Complicated crown-root fracture | N 502.54 | Involving enamel, dentin and cementum and exposing the pulp |
| Root fracture | N 502.53 | Involving dentin, cementum and the pulp |
| Concussion | N 503.20 | Injury to supporting structures without abnormal loosening or displacement, but with marked reaction to percussion |
| Subluxation | N 503.20 | Abnormal loosening, but without displacement |
| Extrusive luxation (peripheral dislocation, partial avulsion) | N 503.20 | Partial displacement of the tooth out of its socket |
| Lateral luxation | N 503.20 | Displacement other than axially, with comminution (TPD4 prints "communication") or fracture of the alveolar socket |
| Intrusive luxation (central dislocation) | N 503.21 | Displacement into the alveolar bone, with comminution or fracture of the socket |
| Avulsion (exarticulation) | N 503.22 | Complete displacement of the tooth out of its socket |
| Comminution of mandibular or maxillary alveolar socket | N 502.40 / N 502.60 | Crushing and compression of the socket; found with intrusive and lateral luxations |
| Fracture of the alveolar socket wall | N 502.40 / N 502.60 | Confined to the facial or oral socket wall |
| Fracture of the alveolar process | N 502.40 / N 502.60 | May or may not involve the alveolar socket |
| Fracture of mandible or maxilla | N 502.61 / N (502.42) | Involving the base of mandible or maxilla and often the alveolar process (jaw fracture) |
| Laceration of gingiva or oral mucosa | S 01.50 | Shallow or deep wound from a tear, usually by a sharp object |
| Contusion of gingiva or oral mucosa | S 00.50 | Bruise from a blunt object without a break in the mucosa, usually submucosal hemorrhage |
| Abrasion of gingiva or oral mucosa | S 00.50 | Superficial wound from rubbing or scraping, leaving a raw, bleeding surface |

### Andreasen Classification (1981) *(TPD4 Reference, p810, Figs 63.4A to R; TOP Reference, p507-509 with codes)*
Based on the WHO application of ICD to Dentistry and Stomatology, adding entities WHO had not defined; based on **anatomical, therapeutic and prognostic considerations**; applies to **both primary and permanent dentition** (TOP).

**A. Injuries to hard dental tissues and pulp**

| Injury | TOP code | Definition |
| :--- | :--- | :--- |
| Enamel (crown) infraction | N873.60 | Incomplete fracture (crack) of enamel without loss of tooth substance |
| Enamel fracture (uncomplicated crown fracture) | N873.60 | Loss of tooth substance confined to enamel only |
| Enamel-dentin fracture (uncomplicated crown fracture) | N873.61 | Loss of tooth substance confined to enamel and dentin, not involving pulp |
| Complicated crown fracture | N873.62 | Involving enamel and dentin and exposing pulp |
| Uncomplicated crown-root fracture | N873.64 | Involving enamel, dentin and cementum, not exposing pulp |
| Complicated crown-root fracture | N873.64 | Involving enamel, dentin and cementum and exposing pulp |
| Root fracture | N873.63 | Involving dentin, cementum and pulp; may also be classified by displacement of the coronal fragment (TPD4) |

**B. Injuries to periodontal tissues**

| Injury | TOP code | Definition |
| :--- | :--- | :--- |
| Concussion | N873.66 | Injury to supporting structures without abnormal loosening or displacement, but with marked reaction to percussion |
| Subluxation | N873.66 | Abnormal loosening but without displacement |
| Extrusive luxation (peripheral dislocation, partial avulsion) | N873.66 | Partial displacement of tooth out of its socket |
| Lateral luxation | N873.66 | Displacement in any direction other than axial, accompanied by fracture (TOP: comminution or fracture) of the alveolar socket |
| Intrusive luxation (central dislocation) | N873.67 | Displacement into the alveolar bone (socket), accompanied by comminution or fracture of the socket |
| Avulsion (exarticulation) | N873.68 | Complete displacement of tooth out of its socket |

**C. Injuries to supporting bone** (TOP codes: mandible N802.20, maxilla N802.40; jaw fracture mandible N802.21, maxilla N802.42)
* **Comminution of alveolar socket:** crushing and compression, found with intrusive and lateral luxation.
* **Fracture of alveolar socket wall:** confined to the facial or lingual socket wall.
* **Fracture of alveolar process:** may or may not involve the socket.
* **Fracture of mandible or maxilla:** involving the base of mandible or maxilla and often the alveolar process (jaw fracture); may or may not involve the socket. (TPD4's list attaches the "base of the mandible" wording to the alveolar process fracture; TOP lists it as a separate fourth item.)

**D. Injuries to gingiva or oral mucosa** (TOP codes: laceration N873.69; contusion N 902.x; abrasion N 910.00)
* **Laceration:** shallow or deep wound in the mucosa from a tear, usually by a sharp object.
* **Contusion:** bruise from a blunt object, no break in mucosa, usually submucosal hemorrhage.
* **Abrasion:** superficial wound from rubbing or scraping, leaving a raw bleeding surface.

### Other Classifications *(TPD4 Reference, p807-810)*
* **Zerman Cavalleri G (1995):** anatomic, morphological and supporting tissue categories, more for permanent dentition: fracture of enamel including chipping; enamel-dentin without pulp; enamel-dentin with pulp; root; crown-root without pulp; crown-root with pulp; concussion; subluxation; intrusive luxation; extrusive luxation; lateral luxation; avulsion.
* **Hargreaves (1999):** by type of injury to individual teeth and to supporting tissues and alveolar bone: fracture of enamel only; fracture involving dentin; fracture involving dental pulp; displacement or excessive mobility with no fracture; with fracture of enamel; with fracture of dentin; with fracture to dental pulp; discoloration but no other sign of injury; tooth lost because of trauma (luxation).
* **Al-Majed (2001):** maxillary incisors, both dentitions, anatomic with therapeutic and prognostic considerations: Code 0 no trauma; 1 discoloration; 2 enamel fracture; 3 enamel and dentin; 4 enamel, dentin and pulp; 5 missing due to trauma; 6 acid etch composite restoration; 7 permanent replacement (crown, denture, bridge pontic); 8 temporary restoration; 9 assessment could not be made, when the tooth was either missing or badly broken by dental cases (as printed).
* **Rocha MJC (2001):** by type of injury with due consideration to coronal fractures, radicular fractures and supporting tissue injuries. Crown fracture types: enamel fracture, radicular fracture, crown fracture with pulp exposure, crown fracture without pulp exposure, coronoradicular fracture with pulp exposure. Luxations: subluxation, intrusive luxation, avulsion, concussion, lateral luxation, extrusive luxation."""
            },
            {
                "title": "6. Pathophysiology: Response of Oral Tissues and Mechanism of Injury",
                "content": """### Injury and its Sequelae in Important Structures *(TPD4 Reference, p801-802)*
| Structure | Response to trauma | Significance |
| :--- | :--- | :--- |
| **Dental follicle** | When parts of the follicle are removed, ankylosis forms between the tooth surface and the crypt | Injuries are transmitted easily from primary to permanent dentition |
| **Cervical loop** | Highly resistant; only profound contusion from intrusion of a primary incisor totally arrests odontogenesis | Explains why intrusion is the most dangerous primary injury |
| **Inner enamel epithelium** | Total loss of ameloblasts in the secretory phase: no regeneration; partial damage: matrix formation and maturation affected; total loss in maturation stage: hypomineralized enamel | Enamel defects of the successor |
| **Reduced enamel epithelium** | Minor injury repaired by thin squamous epithelium; larger destruction gives ankylosis and tooth retention | Eruption disturbance |
| **Enamel and enamel matrix** | Trauma to the primary tooth may contuse the permanent matrix; ameloblasts destroyed, maturation arrested | Permanent hypomineralized enamel defect |
| **Hertwig's epithelial root sheath (HERS)** | Chronic trauma (orthodontic intrusion of immature teeth) leads to fragmentation; acute trauma (intrusion of a primary tooth) can damage HERS | Partial or complete arrest of root development |
| **Gingival and periosteal complex** | Gingival attachment often torn in luxation; cortical plate loses part of its vascular supply and the cellular cover of the innermost periosteum is partially or totally removed | Bone healing depends on it |
| **Periodontal ligament - cementum complex** | Temporary compressive, tensile or shearing stresses cause hemorrhage, edema, rupture or contusion of the PDL | Basis of luxation findings |
| **Dentin - pulp complex** | Deviation in organic structure of dentin may lead to fracture (dentinogenesis imperfecta: high risk); exposed tubules allow bacterial invasion with permanent or transitory pulpal inflammation | Pulpal wound healing: damaged tissue replaced by newly formed pulpal tissue along the pulpo-dentinal border |

### Mechanism of Dental Injuries *(TPD4 Reference, p802; TOP Reference, p505)*
* **Direct trauma:** occurs when the tooth itself is struck, e.g. against a table or chair (TPD4). TOP adds: or when an object strikes a tooth, e.g. playground equipment or the floor; it usually involves the **anterior dentition**.
* **Indirect trauma:** the lower dental arch is forcefully closed against the upper, e.g. a blow to the chin (TPD4). TOP adds: it favours **crown or crown-root fractures in the premolar or molar region** and the possibility of **jaw fractures in the condylar and/or symphysis regions**.

### Hallet's Factors (1954) - Extent of Trauma *(TPD4 Reference, p802, Fig. 63.2; TOP Reference, p505)*
| Factor | TPD4 Reference | TOP Reference |
| :--- | :--- | :--- |
| **1. Energy of impact** | Energy = Mass x Velocity; more mass or high velocity gives a greater impact | Includes mass and velocity: high velocity, low mass (gun shot) or high mass, minimal velocity (ground). **Low velocity blows** cause the greatest damage to supporting structures, tooth fractures less frequent; **high velocity impacts** result in crown fractures, usually without damage to supporting structures |
| **2. Resilience of impacting object** | Hard or soft; more injury with the former, less with the latter | A resilient or cushioned object, or a lip that absorbs the impact, reduces the chance of crown fracture but **increases the risk of luxation and alveolar fracture** |
| **3. Shape of impacting object** | Nature of wound depends on whether sharp or blunt | **Sharp** impact favours clean crown fractures with minimum displacement; **blunt** impact transmits force apically, causing **luxation or root fracture** |
| **4. Direction of impacting force** | Type of fracture depends directly on direction | Most often on the facial surface, perpendicular to the root axis. **Enamel is weakest parallel to the enamel rods**; **dentin fractures most easily perpendicular to the dentinal tubules** |

### Why Primary Teeth Luxate and Permanent Teeth Fracture *(TOP Reference, p506)*
In the primary dentition teeth are more frequently displaced or luxated than fractured because the alveolar bone in the young child has **large marrow spaces and is relatively pliable**; it yields to blows, so the teeth are moved rather than held firmly. In the permanent dentition injuries more often lead to crown or root fractures."""
            },
            {
                "title": "7. Comparison Tables",
                "content": """### Ellis and Davey versus Andreasen
| Feature | Ellis and Davey | Andreasen (1981) |
| :--- | :--- | :--- |
| Basis | Numeric, by extent of fracture and outcome | WHO / ICD, anatomical, therapeutic and prognostic |
| Groups | 9 classes | 4 groups: hard tissue and pulp; periodontal; supporting bone; gingiva and mucosa |
| Primary teeth | Separate Class IX | Applies to both dentitions |
| Supporting bone and soft tissue | Not described | Described with codes |
| Crown-root fracture | Not separate | Uncomplicated and complicated |

### Primary versus Permanent Dentition Trauma
| Feature | Primary | Permanent |
| :--- | :--- | :--- |
| Prevalence | 11 to 30 percent | 5 to 29 percent (TPD4) / 6 to 29 percent (TOP) |
| Peak age | 2 to 4 years boys, 2 to 3 girls (TPD4); 1 to 2 1/2 years (TOP) | 9 to 10 years boys (TPD4); 8 to 11 years (TOP) |
| Sex | No significant difference | Boys more (1.5:1, TOP) |
| Commonest injury | Luxation (pliable bone, large marrow spaces) | Uncomplicated crown fracture |"""
            },
            {
                "title": "8. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Hallet 1954:** energy, resilience, shape, direction *(TPD4 p802)*.
* **37 / 18 / 6 / 3 percent:** upper central, lower central, lower lateral, upper lateral *(TPD4 p802)*.
* **Low velocity** damages supporting structures; **high velocity** fractures crowns *(TOP p505)*.
* **Ellis Class IV** = traumatized tooth that becomes nonvital; **Class IX** = primary teeth *(TPD4 p806)*.
* **McDonald, Avery and Lynch 1983:** Class IV = loss of the entire crown *(TPD4 p808)*.
* **Spinas 2002:** A enamel; B enamel-dentin; C at least a third of the crown; D crown-root; b1, c1, d1 = pulp exposed *(TPD4 p810)*.
* **Fried and Erickson 1995:** primary teeth, Classes I to VI; III small and IV significant pulp exposure *(TPD4 p810)*.
* **Falls** cause most injuries: 57.0% *(TPD4 p804)*, 64.46% (Oikarinen, *TPD4 p832*), 76.06% *(TOP p504)*.
* **Garcia-Godoy 1984:** 13 classes, 0 (enamel crack) to 12 (avulsion) *(TPD4 p808)*.
* **WHO 873.68** = avulsion; **873.69** = soft tissue *(TPD4 p808)*.
* **Catch question:** which tissue of the tooth germ is most resistant to trauma? The cervical loop *(TPD4 p801)*.
* **Catch question:** a cushioned blow (lip absorbs it) gives fewer crown fractures but more luxations and alveolar fractures *(TOP p505)*."""
            },
            {
                "title": "9. Must-Draw Diagram: Ellis and Davey Classes and Hallet's Factors",
                "content": """Draw a **maxillary central incisor in longitudinal section** marked with fracture lines for **Class I (enamel)**, **Class II (enamel and dentin)**, **Class III (pulp exposed)** and **Class VI (root fracture)**; beside it a small box listing **Hallet's four factors** (energy = mass x velocity, resilience, shape, direction). View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Fried and Erickson versus Spinas (TPD4 p810)",
                "headers": ["Feature", "Fried and Erickson (1995)", "Spinas (2002)"],
                "rows": [
                    ["Teeth", "Primary teeth", "Dental crown lesions"],
                    ["Classes", "I to VI", "A to D"],
                    ["Pulp exposure", "Class III small, Class IV significant", "Subclasses b1, c1, d1"],
                    ["Root", "Class VI, root fracture", "Class D, crown-root fracture"],
                    ["Periodontal injuries", "Concussion, subluxation, luxation", "Not included"]
                ]
            },
            {
                "title": "Ellis and Davey versus Andreasen Classification",
                "headers": ["Feature", "Ellis and Davey", "Andreasen (1981)"],
                "rows": [
                    ["Basis", "Numeric, extent of fracture", "WHO / ICD; anatomical, therapeutic, prognostic"],
                    ["Groups", "9 classes", "4 groups incl. bone and soft tissue"],
                    ["Primary teeth", "Separate Class IX", "Applies to both dentitions"],
                    ["Crown-root fracture", "Not separate", "Uncomplicated and complicated"]
                ]
            },
            {
                "title": "Direct versus Indirect Trauma",
                "headers": ["Feature", "Direct", "Indirect"],
                "rows": [
                    ["Mechanism", "Tooth itself is struck", "Lower arch forced against upper (blow to chin)"],
                    ["Teeth affected", "Anterior dentition", "Premolar and molar crown or crown-root fractures"],
                    ["Associated", "-", "Condylar and symphysis jaw fractures (TOP p505)"]
                ]
            }
        ],
        "must_draw": "Maxillary central incisor in longitudinal section with fracture lines for Ellis Classes I, II, III and VI, and a side box listing Hallet's four factors (energy = mass x velocity, resilience, shape, direction).",
        "viva_questions": [
            "Define injury. (Answer: An interruption in the continuity of tissues; healing is by repair or regeneration [TPD4 p801].)",
            "Which part of the tooth germ is highly resistant to trauma? (Answer: The cervical loop; only profound contusion from primary incisor intrusion arrests odontogenesis [TPD4 p801].)",
            "What happens if ameloblasts are totally lost in the maturation stage? (Answer: Hypomineralized enamel develops [TPD4 p801].)",
            "What is the prevalence of trauma in primary and permanent dentitions? (Answer: 11 to 30 percent and 5 to 29 percent [TPD4 p802]; TOP gives 6 to 29 percent for permanent [TOP p499].)",
            "Which tooth is most commonly injured? (Answer: Upper central incisor, 37 percent [TPD4 p802].)",
            "Most common injury in primary versus permanent teeth? (Answer: Luxation versus uncomplicated crown fracture [TPD4 p802].)",
            "Why do primary teeth luxate rather than fracture? (Answer: Alveolar bone has large marrow spaces and is pliable [TOP p506].)",
            "Who gave the factors influencing dental trauma? (Answer: Hallet, 1954 - energy, resilience, shape, direction [TPD4 p802].)",
            "Which type of blow damages supporting structures most? (Answer: Low velocity blows; high velocity causes crown fractures [TOP p505].)",
            "In which direction does enamel fracture most easily? (Answer: Parallel to the enamel rods; dentin perpendicular to the tubules [TOP p505].)",
            "Give Ellis and Davey Class VII. (Answer: Displacement of tooth with neither crown nor root fracture [TPD4 p806].)",
            "What is Ellis Class IX according to Cohen and Mathewson? (Answer: Cracked tooth; cyclic dislocation of tooth [TPD4 p806].)",
            "Name the four groups of Andreasen's classification. (Answer: Hard dental tissues and pulp; periodontal tissues; supporting bone; gingiva and oral mucosa [TPD4 p810].)",
            "Define concussion according to Andreasen. (Answer: Injury to supporting structures without abnormal loosening or displacement but with marked reaction to percussion [TPD4 p810].)",
            "Who classified subgingival fractures by horizontal planes of the periodontium? (Answer: Heithersay and Morile, 1982 [TPD4 p805, p808].)",
            "What are the classes of Spinas (2002)? (Answer: A enamel lesions, B enamel-dentin with an angle and the incisal edge, C enamel-dentin with at least a third of the crown, D crown-root; subclasses b1, c1, d1 mean pulp exposure [TPD4 p810].)",
            "Classify trauma to primary teeth after Fried and Erickson. (Answer: I enamel, II enamel and dentin, III small pulp exposure, IV significant pulp exposure, V complete loss of tooth, VI root fracture; plus concussion, subluxation and luxation [TPD4 p810].)",
            "What did Oikarinen et al find in 1987? (Answer: Falls were the commonest cause, 64.46 percent, and 51.17 percent of injuries occurred outdoors [TPD4 p832].)",
            "At what age did Onetto et al find most dental injuries? (Answer: 9 to 10 years [TPD4 p832].)",
            "Name two accident-prone dentofacial features. (Answer: Increased overjet with insufficient lip closure; Class II division 1 malocclusion [TOP p503].)",
            "In which season do dental injuries increase? (Answer: Winter months [TOP p499].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 2: EXAMINATION AND DIAGNOSIS
    # ------------------------------------------------------------------
    {
        "id": "surg_ch63_examination_diagnosis",
        "title": "Examination and Diagnosis of the Traumatized Child",
        "badge": "15-Mark Essay Model",
        "category": "Oral Surgery and Trauma",
        "reading_time": "13 min read",
        "key_points": [
            "A dental injury should always be considered as an emergency and treated immediately to relieve pain, facilitate reduction of displaced teeth and improve prognosis (TPD4 Reference, p810).",
            "Amnesia, unconsciousness, drowsiness, vomiting or headache indicate cerebral involvement (TPD4 Reference, p812).",
            "The place of injury may indicate tetanus (TPD4) and antibiotic (TOP) prophylaxis (TPD4 Reference, p812; TOP Reference, p511).",
            "A blow to the chin gives crown-root fractures in premolars and molars and possible condylar or symphysis fracture (TPD4 Reference, p812; TOP Reference, p511).",
            "A hard metallic percussion sound means the tooth is locked into bone; a dull sound means subluxation or extrusive luxation (TPD4 Reference, p812-813).",
            "Vitality tests: heat with gutta percha, ethyl chloride, ice, electric pulp tester, carbon dioxide snow; special tests: mechanical, CT, MRI, laser Doppler flowmetry (Gazelius 1986), pulse oximeter (Goho 1999) (TOP Reference, p514).",
            "IADT: sensibility tests assess neural activity, not blood supply, so a negative response is not conclusive of necrosis; in primary teeth sensibility tests are not recommended (IADT Guideline 1, p13; IADT Guideline 3, p2)."
        ],
        "clinical_pearl": "Examine the child before the tooth: rule out head injury first (amnesia, vomiting, drowsiness), then the face and soft tissues, and only then each injured tooth - always testing an uninjured tooth first so the child's response to percussion and pulp tests is reliable.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Principles",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Describe the history, clinical and radiographic examination of a child with traumatic injury to the anterior teeth.
* **Short Notes (5 Marks each):** (a) Pulp testing after dental trauma; (b) Radiographic examination of dental injuries (IADT series); (c) Telephone advice to a parent after avulsion.
* **Brief Answers (2 Marks each):** (1) What does a metallic percussion sound indicate? (2) Within what angle must the central beam lie to show a root fracture? (3) What is a Periotest? (4) Who introduced laser Doppler flowmetry for the pulp? (5) Why are pulp sensibility tests unreliable after trauma?

### Principle *(TPD4 Reference, p810)*
"A dental injury should always be considered as an emergency and be treated immediately to relieve pain, facilitate reduction of displaced teeth and improve prognosis. Rational therapy depends upon a correct diagnosis, which can be achieved with the help of various examination techniques." Most injuries can be broken down into several smaller components; information from the examination helps define these components and set treatment priorities.

### Psychological Approach *(TOP Reference, p509)*
A sound psychological approach to both the child and the parent is important; parents often feel guilty that they were not watching the child, and anxiety about prognosis and appearance is usually present. Sedation may help in some cases but **should not be used in children with a suspected head injury** (chloral hydrate or meperidine HCl, chlorpromazine and promethazine HCl may be used); extensive injuries may require general anesthesia *(TOP Reference, p511)*."""
            },
            {
                "title": "2. History and Clinical Presentation",
                "content": """### History Questions and their Significance *(TPD4 Reference, p812; TOP Reference, p511, p513)*
| Question | Why it matters |
| :--- | :--- |
| Name, age, sex, address, telephone | Ability to give the information gives clues to cerebral involvement or mental status (TPD4) |
| When did the injury occur? | Time between injury and treatment significantly influences the result, e.g. reimplantation of avulsed teeth |
| Where did it occur? | May indicate need for tetanus prophylaxis (TPD4); tetanus and antibiotic prophylaxis (TOP) |
| How did it occur? | A blow to the chin gives crown-root fractures in premolar and molar regions (TPD4) and symphysis and/or condylar fracture (TOP); a fall with an object in the mouth (pacifier, toy) dislocates teeth labially |
| Treatment elsewhere / source of referral? | Immobilization, reduction or reimplantation must be considered; how the avulsed tooth was stored (tap water, sterilizing solution, dry) |
| Previous dental injuries? | Repeated injuries influence sensibility tests and the recuperative capacity of pulp and periodontium |
| General health | Allergy, epilepsy, bleeding disorders like hemophilia (TPD4); cardiac disorders (TOP) influence emergency and later treatment |
| Drowsiness, vomiting or headache? | Amnesia, unconsciousness, drowsiness, vomiting or headache indicate cerebral involvement; amnesia shown by repeated "Where am I?" / "What happened?" |
| Spontaneous pain? | Damage to supporting structures (hyperemia, extravasation into PDL) or pulp damage from crown or crown-root fracture |
| Tender to touch, thermal or sweet/sour reaction? | Exposed dentin or pulp, roughly proportional to the area exposed |
| Disturbance in the bite? | Suspect extrusive luxation, lateral luxation or alveolar fracture (TPD4); jaw or crown-root fracture (TOP) |

### Neurological Warning Signs *(TOP Reference, p510)*
H/O loss of consciousness; altered mental status; dilated and unreactive pupil; blurring of vision; severe headache; dizziness; drowsiness; seizures; vomiting; loss of smell, taste, hearing and/or sight; discharge from the nose and ears. The Glasgow coma scale cannot be applied to the pediatric population as such, but is a good guideline for a rapid neurological examination.

### Clinical Examination *(TPD4 Reference, p812-813; TOP Reference, p513)*
| Step | What to look for |
| :--- | :--- |
| Extraoral wounds and palpation of facial skeleton | Wound under the chin suggests premolar / molar injuries and condyle or symphysis fracture; palpation discloses jaw fractures |
| Oral mucosa and gingiva | Through-and-through lip wounds (two parallel wounds) may hide tooth fragments |
| Crowns | Clean blood and debris first; extent of fracture (enamel or dentin), pulp exposure (size and location), colour change |
| Displacement | Visual; minor ones via occlusion and radiographs at various angulations |
| Occlusion and mobility | Occlusal abnormality suggests jaw or alveolar fracture; test horizontal and axial mobility; axial mobility means disrupted pulpal blood supply; several teeth moving together suggests bony fracture |
| Percussion | Tap with mirror handle vertically and horizontally, starting on a **non-injured tooth**; pain means PDL injury; **hard metallic sound = tooth locked in bone**; **dull sound = subluxation or extrusive luxation**. **Periotest** is a calibrated percussion instrument but its force may add trauma, as in root fractures |
| Pulp testing | Controversial at the initial visit (needs a cooperative, relaxed patient); serves as a reference for later follow-up; the principle is to transmit stimuli to the sensory receptors of the pulp and register the reaction |

TOP adds the signs to record: pain, crepitation, limited mandibular opening or excursions, step defects in bone contour, anesthesia or paresthesia *(TOP Reference, p513)*. Enamel infractions are easily visualized when the light beam is directed parallel to the vertical axis of the tooth *(TOP Reference, p519)*."""
            },
            {
                "title": "3. Diagnostic Workup: Radiographs, Pulp Tests and Special Tests",
                "content": """### Radiographs
* **TOP Reference (p514):** intraoral - IOPA and occlusal; extraoral - OPG. They reveal the **stage of root formation** and injuries to the root and supporting tissues.
* **TPD4 Reference (p816):** a root fracture is normally visible only if the central beam is within a maximum range of **15 to 20 degrees** of the fracture plane; crown-root fracture lines are almost perpendicular to the beam and seldom seen *(p815)*.
* **IADT Guideline 1 (p2) - recommended series:** (1) one parallel periapical aimed through the midline to show both maxillary centrals; (2) one parallel periapical at the maxillary right lateral incisor; (3) one at the maxillary left lateral incisor; (4) one maxillary occlusal radiograph; (5) at least one parallel periapical of the lower incisors centred on the two mandibular centrals. The occlusal view is particularly helpful for **lateral luxations, root fractures and alveolar fractures**. **CBCT** gives enhanced visualization of root fractures, crown-root fractures and lateral luxations. Use film holders; initial radiographs are a baseline.
* **IADT Guideline 3 (p2):** in children apply **ALARA**; use a thyroid collar and a lead apron when parents hold the child; CBCT is rarely indicated in young children.

### Vitality (Sensibility) Tests *(TOP Reference, p514)*
Heat test with gutta percha; ethyl chloride; ice; electric pulp tester; carbon dioxide snow. **Disadvantage:** they do not produce a reaction intensity easily and may give false readings if root formation is incomplete or the tooth has a temporary crown or splint.

### Special Tests *(TOP Reference, p514)*
1. **Mechanical vitality testing:** fracture without exposure - cut a test cavity without anesthesia or scratch with a probe; fracture with exposure - a cotton pledget soaked in saline elicits the pulp's reaction; **a dental probe should never be used on an exposure** (additional injury).
2. **CT scan:** 3 mm sections in axial and coronal planes; spiral CT for 3-D reconstruction in pan-facial trauma; standard of care in the USA.
3. **MRI:** visualizes soft tissues; no important role in maxillofacial trauma management.
4. **Laser Doppler flowmeter:** non-invasive; recommended by **Gazelius et al (1986)**; detects pulp circulation through enamel and dentin, distinguishes vital from non-vital teeth, reproducible. Doppler ultrasound evaluates vascular trauma to the neck.
5. **Pulse oximeter:** measures pulpal circulation directly; suggested by **Curt Goho (1999)** as an alternative to electrical and thermal methods.

### Guideline View of Pulp Testing *(IADT Guideline 1, p13)*
* **Sensibility tests** (cold, electric) assess neural activity, not vascular supply; may be unreliable due to transient lack of response or undifferentiated A-delta fibres in young teeth; temporary loss is frequent after luxation. **Lack of response is not conclusive for pulp necrosis.** Still test initially (baseline) and at each follow-up.
* **Vitality tests:** pulse oximetry measures actual blood flow; limited by sensor size; laser and ultrasound Doppler flowmetry are promising.
* **Photographs** are strongly recommended for documentation and medico-legal use.
* **Primary teeth:** pulp sensibility tests are unreliable and **not recommended**; record mobility, colour, tenderness, position at each visit; knee-to-knee examination helps *(IADT Guideline 3, p2)*."""
            },
            {
                "title": "4. Management Priorities and First Contact",
                "content": """### Priorities *(TOP Reference, p509-510)*
1. Life-threatening problems first: ATLS principles of the American College of Surgeons; cervical spine precautions in head and neck trauma.
2. Evaluate head, cervical spine and systemic injuries; if stable, evaluate soft tissue injuries and facial fractures along with injuries to teeth.

### Telephone Contact and Emergency Advice *(TOP Reference, p522-523)*
* After a brief history on the phone, ask the patient to report immediately to the clinic or hospital; alleviate the caller's anxiety.
* **Avulsed tooth instructions:** insert the sink drain plug to avoid tooth loss and rinse the tooth in tap water or saline; gently insert the tooth into the socket holding the crown and not disturbing the root; if not possible, place it **under the patient's tongue** and report immediately; or keep it in **milk** while coming.
* **Parent management:** a little blood in saliva looks like copious hemorrhage; a quick examination and explanation alleviates concern.

### Phases of Treatment *(TOP Reference, p522-523)*
1. **Emergency (immediate care):** e.g. band adaptation after trauma to a permanent central incisor (Fig. 10.26).
2. **Intermediate treatment:** after rest, if the tooth remains vital, an esthetic restoration needing minimum preparation during growth; if nonvital, pulp therapy.
3. **Permanent procedures:** a jacket crown should not be undertaken before growth has ceased and occlusion is established; not advisable until about **17 years** of age.

### Review *(TOP Reference, p529)*
All traumatized teeth are reviewed initially after **1 month, at 3 months and then every 6 months for at least 2 years**, with sensitivity tests and radiographs. IADT: combined injuries carry a worse prognosis, so the more frequent luxation follow-up regimen prevails *(IADT Guideline 1, p13)*."""
            },
            {
                "title": "5. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Metallic sound** = locked in bone (lateral luxation, intrusion); **dull** = subluxation or extrusion *(TPD4 p812-813)*.
* **15 to 20 degrees:** beam to fracture plane for a root fracture to show *(TPD4 p816)*.
* **Gazelius 1986:** laser Doppler; **Goho 1999:** pulse oximeter *(TOP p514)*.
* **Never a probe on an exposed pulp** - use a saline pledget *(TOP p514)*.
* **Review:** 1 month, 3 months, then every 6 months for 2 years *(TOP p529)*.
* **Catch question:** why test an uninjured tooth first? To assure a reliable patient response *(TPD4 p812)*.
* **Catch question:** a negative sensibility test straight after trauma does not mean necrosis *(IADT 1, p13)*."""
            },
            {
                "title": "6. Must-Draw Diagram: Trauma Examination Flowchart",
                "content": """Draw a **flowchart**: ABC and cervical spine -> neurological signs (refer if present) -> history (when, where, how, previous treatment) -> extraoral and soft tissue -> each tooth (fracture, displacement, mobility, percussion, sensibility) -> radiographs (IADT series, occlusal) -> diagnosis by Andreasen group. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Sensibility versus Vitality Tests",
                "headers": ["Feature", "Sensibility tests", "Vitality tests"],
                "rows": [
                    ["Examples", "Cold, heat, EPT, CO2 snow, ethyl chloride", "Pulse oximetry, laser Doppler flowmetry"],
                    ["Measures", "Neural response", "Blood flow"],
                    ["After trauma", "Often falsely negative", "More reliable; limited by sensors"],
                    ["Primary teeth (IADT)", "Not recommended", "-"]
                ]
            }
        ],
        "must_draw": "Trauma examination flowchart: ABC and cervical spine, neurological signs, history (when, where, how), extraoral and soft tissue, each tooth (fracture, displacement, mobility, percussion, sensibility), radiographs, diagnosis.",
        "viva_questions": [
            "Why is a dental injury treated as an emergency? (Answer: To relieve pain, facilitate reduction of displaced teeth and improve prognosis [TPD4 p810].)",
            "What signs indicate cerebral involvement? (Answer: Amnesia, unconsciousness, drowsiness, vomiting or headache [TPD4 p812].)",
            "What does the place of injury tell you? (Answer: Need for tetanus prophylaxis [TPD4 p812]; tetanus and antibiotic prophylaxis [TOP p511].)",
            "A wound under the chin suggests what? (Answer: Premolar and molar injuries and condylar or symphysis fracture [TPD4 p812].)",
            "A child fell with a toy in the mouth - which way are the teeth displaced? (Answer: Labially [TPD4 p812].)",
            "What does a hard metallic percussion sound indicate? (Answer: Tooth locked into bone [TPD4 p812-813].)",
            "What is a Periotest and its drawback? (Answer: Calibrated percussion instrument; its force may cause new trauma as in root fractures [TPD4 p812].)",
            "Name five thermal and electric vitality tests. (Answer: Heat with gutta percha, ethyl chloride, ice, electric pulp tester, carbon dioxide snow [TOP p514].)",
            "How is a pulp exposure tested mechanically? (Answer: Cotton pledget soaked in saline; never a dental probe [TOP p514].)",
            "Who recommended laser Doppler flowmetry for the pulp? (Answer: Gazelius et al, 1986 [TOP p514].)",
            "Who suggested pulse oximetry for pulp? (Answer: Curt Goho, 1999 [TOP p514].)",
            "List the IADT radiographic series for maxillary incisor trauma. (Answer: Three parallel periapicals - midline, right lateral, left lateral - one maxillary occlusal and one lower incisor periapical [IADT 1, p2].)",
            "Why are pulp sensibility tests unreliable after trauma? (Answer: They assess nerves not blood supply; transient loss of response and undifferentiated A-delta fibres [IADT 1, p13].)",
            "When should a permanent jacket crown be given to a traumatized incisor? (Answer: Not before growth ceases, about 17 years [TOP p523].)",
            "State the review schedule for traumatized teeth. (Answer: 1 month, 3 months, then every 6 months for at least 2 years [TOP p529].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 3: FRACTURES
    # ------------------------------------------------------------------
    {
        "id": "surg_ch63_crown_root_fractures",
        "title": "Crown, Crown-Root and Root Fractures of Permanent Anterior Teeth",
        "badge": "15-Mark Essay Model",
        "category": "Oral Surgery and Trauma",
        "reading_time": "17 min read",
        "key_points": [
            "Enamel infractions are crazing within enamel that does not cross the DEJ; treatment is layering with composite (TPD4 Reference, p813).",
            "Uncomplicated crown fracture: immediate Ca(OH)2 on exposed dentin and restore; permanent treatment by reattachment, composite or full coverage crown (TPD4 Reference, p814).",
            "One square millimetre of dentin exposes 20,000 to 45,000 dentinal tubules; dentin exposed less than 24 hours has a good prognosis (TOP Reference, p519).",
            "Complicated crown fracture: small exposure, exposed not more than 4 to 5 minutes - pulp capping; large exposure, more than 5 minutes - pulpotomy or RCT (TPD4 Reference, p814).",
            "TOP: pulp capping for exposure less than 1 mm, not over 24 hours, minimal hemorrhage; pulpotomy for larger exposure seen within 72 hours; pulpectomy when exposure is more than 72 hours (TOP Reference, p520-521).",
            "Root fractures: 0.5 to 7 percent in permanent and 2 to 4 percent in primary teeth; visible only if the beam is within 15 to 20 degrees of the fracture plane (TPD4 Reference, p816).",
            "TPD4: rigid acid etch splint for 2 to 3 months; IADT: passive flexible splint for 4 weeks, up to 4 months for cervical fractures (TPD4 Reference, p817; IADT Guideline 1, Table 7, p7)."
        ],
        "clinical_pearl": "In a fractured young incisor the clock and the apex decide everything: the sooner the dentin is sealed and the smaller and fresher the exposure, the more pulp you can keep - and in an open-apex tooth keeping the pulp alive (cap or partial pulpotomy) matters more than anything else because only a living pulp completes the root.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Classify root fractures and explain their management. (Questionnaire item 3, *TPD4 Reference, p833*.)
* **Long Essay (15 Marks):** Discuss the management of Ellis Class II and Class III fractures in a young permanent incisor.
* **Short Notes (5 Marks each):** (a) Enamel infraction; (b) Crown-root fracture; (c) Vertical root fracture; (d) Reattachment of a fractured fragment.
* **Brief Answers (2 Marks each):** (1) Within how many minutes of exposure is pulp capping advised? (2) How many tubules per square mm of dentin? (3) Splinting period for root fracture? (4) Another name for vertical root fracture; (5) Which IADT material is placed on a traumatic pulp wound?

### Formal Verbatim Definitions
> **Crown-root fracture:** "It is defined as a fracture involving enamel, dentin, and cementum." *(TPD4 Reference, p815)*

> **Root fracture:** "It is defined as fractures involving dentin, cementum, and pulp." *(TPD4 Reference, p816)*

> **Apexogenesis (TOP):** "physiological root end development and formation". *(TOP Reference, p520)*

> **Apexification (TOP):** "Apexification is defined as a method of inducing apical closure by the formation of osteocementum or a similar hard tissue or the continued apical development of the root(s) of an incompletely formed tooth in which the pulp is no longer vital." *(TOP Reference, p520)*

> **Uncomplicated crown fracture, enamel-dentin (IADT):** "A fracture confined to enamel and dentin without pulp exposure." *(IADT Guideline 1, Table 3, p3)*

> **Complicated crown fracture (IADT):** "A fracture confined to enamel and dentin with pulp exposure." *(IADT Guideline 1, Table 4, p4)*"""
            },
            {
                "title": "2. Classification of Root Fractures",
                "content": """### Classification of Root Fractures *(TPD4 Reference, p817)*
| Basis | Types |
| :--- | :--- |
| **Direction of fracture line to long axis** | Horizontal (perpendicular to long axis); Oblique (at an angle); Vertical (parallel to long axis) |
| **Location** | Cervical third; Middle third; Apical third |
| **Number of fracture lines** | Simple (one line, two fragments); Multiple (more than two fragments); Comminuted (multiple lines) |
| **Extension of fracture line** | Partial (portion of root); Total (entire root) |
| **Position of fragments** | Without displacement (segments face each other); With displacement (segments not aligned) |

* **Leubke (1984):** complete and incomplete, or supraosseous and intraosseous *(TPD4 Reference, p805)*.
* **Feiglin (1995):** transverse root fracture in three zones *(TPD4 Reference, p805)*.
* **IADT:** the fracture may be horizontal, oblique or a combination of both; located at any level *(IADT Guideline 1, Table 7, p7)*.
* **Crown-root fractures** are grouped by pulpal involvement into **uncomplicated and complicated** *(TPD4 Reference, p815)*.

### Mechanism *(TPD4 Reference, p815, p816)*
* Crown-root fractures anteriorly are usually from **direct trauma**; fractures of buccal or lingual cusps of premolars and molars from **indirect trauma**; the direction of impact determines the type.
* Root fractures: a **frontal impact** creates compression zones labially and lingually; the resulting **shearing stress zone dictates the plane** of fracture."""
            },
            {
                "title": "3. Clinical and Radiographic Features",
                "content": """| Injury | Clinical features | Radiographic features |
| :--- | :--- | :--- |
| **Enamel infraction** *(TPD4 p813)* | Very common, often overlooked; crazing within enamel not crossing the DEJ, with or without loss of tooth substance; direct impact (traffic accidents), so frequent on labial surfaces of upper incisors; best seen along the long axis from the incisal edge; fibreoptic light and transillumination help | - |
| **Enamel fracture** *(TPD4 p813)* | More common than complicated crown fractures in both dentitions; usually a single maxillary tooth; loss of enamel only | - |
| **Uncomplicated crown fracture** *(TPD4 p813)* | Enamel and dentin without exposure; clean with water spray first; assess dentin exposed and search for minute exposure; sensitivity to thermal changes and mastication proportional to area exposed | IADT: one periapical; radiographs of lip or cheek to find missing fragments |
| **Complicated crown fracture** *(TPD4 p814)* | Enamel, dentin and pulp exposure; fractured segment with **frank bleeding** from exposed pulp | IADT: exposed pulp sensitive to stimuli (air, cold, sweets) |
| **Crown-root fracture** *(TPD4 p815)* | Fracture line begins a few mm incisal to the marginal gingiva on the facial aspect, oblique course below the gingival crevice orally; IADT: coronal, mesial or distal fragment usually present and mobile; tender to percussion | Seldom contributes because the oblique line is almost perpendicular to the beam; IADT: apical extension usually not visible, CBCT helpful |
| **Root fracture** *(TPD4 p816)* | Predominantly maxillary centrals, **11 to 20 years**; coronal fragment displaced lingually or slightly extruded; temporary loss of sensitivity; IADT: bleeding from sulcus, may be tender | Line usually oblique and at an optimal angle; visible only if the beam is within **15 to 20 degrees** of the plane; IADT: three angulations plus occlusal; CBCT if insufficient |
| **Vertical root fracture** *(TPD4 p817-818)* | Also called **cracked tooth syndrome**; runs lengthwise from crown towards apex; mostly posterior teeth; iatrogenic (screws, after pulp therapy) or traumatic occlusion; persistent dull pain of long standing; pain on pressure; **occlusal pressure test:** sharp pain on biting a cotton applicator or rubber polishing wheel | Radiolucent line only if the beam lies in the plane of fracture; thickened PDL |

### Incidence *(TPD4 Reference, p816)*
Root fractures are relatively uncommon: **0.5 to 7 percent** in the permanent and **2 to 4 percent** in the primary dentition."""
            },
            {
                "title": "4. Management of Crown Fractures (Permanent Teeth)",
                "content": """### Enamel Infraction *(TPD4 Reference, p813; TOP Reference, p519)*
* TPD4: treatment is **layering with composite**.
* TOP: no treatment required, but because of associated injury to blood vessels, **vitality tests at regular intervals**.

### Enamel Fracture (Ellis Class I) *(TPD4 Reference, p813; TOP Reference, p519; IADT Guideline 1, Table 2, p3)*
* TPD4: restoration with **composite resin**; corrective grinding and removal of sharp edges is also useful.
* TOP: a radiograph to determine the full extent; **smoothening and fluoride application** to strengthen the surface layer is usually the treatment of choice; alternatively acid etch composite.
* IADT: bond the fragment back if available; or smooth the edges or place composite; follow up at **6-8 weeks and 1 year**.

### Uncomplicated Crown Fracture - Enamel and Dentin (Ellis Class II)
* **TPD4 (p814):** immediate provisional treatment - place **Ca(OH)2** on exposed dentin and restore; permanent treatment - **reattachment** of the crown fragment, composite, or full coverage crown.
* **TOP (p519):** radiograph and vitality tests; one square mm of dentin exposes **20,000 to 45,000 tubules**, so any exposure needs immediate attention. Prognosis depends on: (1) time dentin has been exposed (**less than 24 hours** good); (2) remaining dentin thickness over the pulp; (3) state of pulp development. Apply **Ca(OH)2 or glass ionomer** at the earliest; restore with acid etch composite or a temporary crown; recall to check vitality; an **orthodontic band** may serve as a temporary matrix for the dressing; or **reattach** the fragment with composite after cleaning with saline.
* **IADT Guideline 1 (Table 3, p3):** if the fragment is available and intact, bond it back, after **rehydrating in water or saline for 20 min**; cover exposed dentin with **glass ionomer or bonding agent and composite**; if exposed dentin is **within 0.5 mm of the pulp (pink, no bleeding)**, place a **calcium hydroxide lining** covered with glass ionomer. Follow up at 6-8 weeks and 1 year.

### Complicated Crown Fracture (Ellis Class III)
* **TPD4 (p814):** treatment depends on extent and time of exposure. **Small exposure, not exposed more than 4 to 5 minutes: pulp capping.** **Large exposure, exposed more than 5 minutes: pulpotomy / RCT** (Figs 63.10A to E: RCT and reattachment).
* **TOP (p519-521):** factors - size of exposure; contamination (duration and place of injury); pulp vitality; root development. Procedures: direct pulp capping, pulpotomy (apexogenesis), pulpectomy, apexification, extraction.

| Procedure (TOP) | Indications | Technique |
| :--- | :--- | :--- |
| **Pulp capping** | Exposure **less than 1 mm** (minimal); **not over 24 hours**; **minimal hemorrhage**; a wide incompletely formed apex favours it | Hard-setting **calcium hydroxide cement** over the exposure; composite over the protective base |
| **Pulpotomy (apexogenesis)** | **Relatively large exposure**; seen **within 72 hours**; **moderate hemorrhage**; open apex, incomplete root | LA, isolation, conventional access; amputate coronal pulp with sterile round bur in slow handpiece or sharp spoon excavator or curette; control hemorrhage; Ca(OH)2 over the stump; composite; **after apical closure, endodontic treatment** and crown form restored |
| **Apexification** | Nonvital immature tooth with blunderbuss (divergent) apex | LA, isolation, access, extirpate necrotic pulp; instrument **0.5 mm short** of the radiographic apex; fill with Ca(OH)2 or Ca(OH)2 with camphorated monochlorophenol; seal with ZOE / IRM; **change dressing every 3 months** until apexification; then conventional obturation |
| **Pulpectomy** | Pulp degenerated, putrescent or of questionable vitality; exposure **greater than 72 hours**; method of choice for a **nonvital tooth with a closed apex** | Extirpate completely, clean, prepare and obturate with gutta percha and sealer; restore crown |

### Management of a Traumatized Permanent Incisor (Table 10.11) *(TOP Reference, p531)*
| Trauma present | Pulp treatment | Restoration |
| :--- | :--- | :--- |
| Enamel (Class I) | Observe | Smoothen rough edges and fluoride application, acid etch composite resin |
| Enamel and dentin (Class II) | Calcium hydroxide liner | Acid etch composite resin; sometimes, to retain the restoration, a temporary crown like open faced stainless steel, acrylic and polycarbonate crown, orthodontic band |
| Enamel, dentin and pulp (Class III) | Open apex: direct pulp capping (rare); **calcium hydroxide pulpotomy (1-2 hours duration, free of contamination)**; apexification. Closed apex: direct pulp capping (rare); pulpectomy | Temporary crown as above; acid etch composite; jacket crown; post core crown |
| Intrusion | Observe, note change in colour or vitality, wait to re-erupt | - |
| Concussion with mobility | Mild - observe; severe - splint | Relieve from occlusion |
| Displacement | Mild - observe; severe - splint | Immobilization |
| Avulsion | Reimplant, splint for 10-14 days, observe | - |
| Root fracture | Cervical one-third: root canal, extraction; middle one-third: splint; apical one-third: splint | Gold core with porcelain fused to metal crown, space maintainer, fixed prosthetic appliance |
* **IADT Guideline 1 (Table 4, p4):** in immature teeth preserve the pulp - **partial pulpotomy or pulp capping**; partial pulpotomy also preferred in teeth with **completed root development**; place **non-setting calcium hydroxide or non-staining calcium silicate cements** on the pulp wound; if a post is needed in a mature tooth, root canal treatment is preferred; bond the fragment after rehydration and pulp treatment, else cover with glass ionomer or composite. Follow up **6-8 weeks, 3 months, 6 months, 1 year**.
* **IADT Guideline 1 (p13):** pulp capping, partial pulpotomy, shallow or partial pulpotomy and cervical pulpotomy all aim to maintain the pulp and allow continued root development; revascularization / revitalization can be used in immature teeth with necrotic pulps."""
            },
            {
                "title": "5. Management of Crown-Root, Root and Vertical Root Fractures",
                "content": """### Crown-Root Fracture *(TPD4 Reference, p815-816)*
1. **Emergency:** stabilize the coronal fragment with an **acid etch splint** to adjacent teeth; definitive treatment must begin **within a few days**.
2. **Uncomplicated, premolar and molar region:** remove the loose fragment and cover supragingival dentin with **GIC**; **anterior teeth:** stabilize the mobile segment with adhesive bonding.
3. **Vertical fractures of immature permanent incisors** slightly apical to the alveolar crest: **orthodontic extrusion** to bring the fracture to a level where pulp capping and restoration are possible.
4. **Complicated, anterior teeth:** remove and preserve the mobile segment; complete **RCT** if access allows, else minor orthodontic extrusion or **gingivectomy** for access; reattach the preserved segment; full coverage crown later (Figs 63.12A to D: RCT with post, reattachment after raising a flap).

**IADT Guideline 1 (Tables 5 and 6, p5-6):** until a plan is finalized, temporarily stabilize the loose fragment to adjacent teeth or the non-mobile fragment. Uncomplicated: remove the coronal fragment and restore, or cover dentin with GIC / bonding and composite. Complicated: in **immature teeth preserve the pulp by partial pulpotomy** (rubber dam is challenging but should be tried); in **mature teeth pulp removal** is usually indicated. **Future options:** completion of RCT and restoration; **orthodontic extrusion** of the apical segment (may need periodontal re-contouring); **surgical extrusion**; RCT if pulp becomes necrotic (uncomplicated); **root submergence**; **intentional replantation with or without rotation**; **extraction**; **autotransplantation**. Follow up 1 week, 6-8 weeks, 3 months, 6 months, 1 year, then yearly for at least 5 years.

### Root Fracture
* **TPD4 (p817):** principle - **reduction of displaced coronal fragments and firm immobilization** with a **rigid acid etch splint**; fixation **2 to 3 months** for hard tissue consolidation. By fracture line (Figs 63.14A to C): **middle third - extraction**; **apical third - obturation to the possible working length and apical surgery to remove the fragment**; **near the gingival margin - orthodontic or surgical extrusion** of the fragment, immobilization and later crown.
* **TOP (p528):** apical and middle third fractures may keep pulp vitality for a long time; **coronal third** fractures near the gingival margin are susceptible to bacterial invasion and necrosis. Digital reduction under LA and **splinting**; Andreasen (1981) and Jain et al (1996) recommend a splint period of **2 to 3 months** with radiographic and vitality evaluation. TOP Table 10.11: cervical third - root canal or extraction; middle and apical third - splint; gold core with PFM crown, space maintainer or fixed prosthesis.
* **IADT Guideline 1 (Table 7, p7):** reposition a displaced coronal fragment as soon as possible and check radiographically; stabilize with a **passive and flexible splint for 4 weeks**; **cervical fractures up to 4 months**; cervical fractures can heal, so do not remove the coronal fragment at the emergency visit; **no endodontic treatment at the emergency visit**; monitor healing for at least one year; necrosis usually occurs in the **coronal fragment only**, so endodontic treatment of the coronal segment only (apexification approach may be needed); in mature teeth with a cervical line above the alveolar crest and a very mobile coronal fragment, remove the fragment, RCT and a post-retained crown. Follow up 4 weeks (splint removal), 6-8 weeks, 4 months (splint removal for cervical), 6 months, 1 year, then yearly for 5 years.

### Research and Case Reports on Fractures *(TPD4 Reference, p832)*
| Study | Finding |
| :--- | :--- |
| **Mendonca DHDS et al (2012)** | Direct composite resin is a viable conservative treatment, esthetic and functional, for an oblique crown fracture with extensive involvement of the incisal angle and no pulp exposure |
| **Fidel SR et al (2011)** | Complicated crown-root fracture of a maxillary left central incisor with a wide open apex, 10-year-old boy: cervical pulpotomy and adhesive reattachment of the fragment; after 1 year **pulp necrosis and a periapical lesion**; then calcium hydroxide dressing, root canal filling, orthodontic extrusion, post-core and crown |
| **Sahebi S et al (2011)** | Crown-root fracture of maxillary central incisors treated by **forceps eruption with 180 degree rotation** to restore the biological width; at 18 months normal function and no inflammatory root resorption |
| **Prabhakar AR et al (2016)** | Fragments stored in dry air, milk, coconut water or egg white before reattachment with G-aenial Universal Flo: along with milk, **coconut water** can be considered a viable alternative storage medium for fragments |

### Vertical Root Fracture *(TPD4 Reference, p817-818)*
* **Single-rooted teeth:** extraction.
* **Multi-rooted teeth:** **hemisection**, endodontic treatment of the remaining tooth and a crown."""
            },
            {
                "title": "6. Specialty Considerations: Where the Sources Differ",
                "content": """| Point | TPD4 Reference | TOP Reference | IADT Guideline |
| :--- | :--- | :--- | :--- |
| Pulp capping criterion | Small exposure, exposed not more than 4 to 5 minutes (p814) | Exposure less than 1 mm, not over 24 hours, minimal hemorrhage (p520) | Partial pulpotomy or pulp capping in immature teeth (Table 4) |
| Pulpotomy criterion | Large exposure, more than 5 minutes (p814) | Large exposure within 72 hours, moderate hemorrhage (p520); Table 10.11: "1-2 hours duration" | Partial pulpotomy also preferred in mature teeth |
| Root fracture splint | Rigid acid etch splint 2 to 3 months (p817) | 2 to 3 months (Andreasen 1981, Jain 1996) (p528) | Passive flexible splint 4 weeks; cervical up to 4 months (Table 7) |
| Middle third root fracture | Extraction (p817) | Splint (Table 10.11) | Reposition and splint; heal potential |
| Pulp material | Ca(OH)2 | Hard-setting Ca(OH)2 cement | Non-setting Ca(OH)2 or non-staining calcium silicate cement |

The exam answer is the textbooks'; the guideline is quoted as current best practice *(subject rule)*."""
            },
            {
                "title": "7. High-Yield Viva Pearls & Rapid Review",
                "content": """* **4 to 5 minutes** (TPD4) / **24 hours and 1 mm** (TOP) for pulp capping after trauma.
* **72 hours:** pulpotomy limit; beyond - pulpectomy *(TOP p520-521)*.
* **20,000 to 45,000 tubules per square mm** *(TOP p519)*.
* **Rehydrate a fragment 20 minutes** in water or saline before bonding *(IADT 1, Table 3)*.
* **0.5 mm from pulp, pink:** Ca(OH)2 lining *(IADT 1, Table 3)*.
* **Root fracture:** 11 to 20 years; 15-20 degrees beam; splint 2-3 months (TPD4) or 4 weeks / 4 months cervical (IADT).
* **Forceps eruption with 180 degree rotation** can restore the biological width in a crown-root fracture (Sahebi 2011) *(TPD4 p832)*.
* **Cracked tooth syndrome** = vertical root fracture; hemisection in multi-rooted teeth *(TPD4 p817-818)*.
* **Catch question:** after root fracture which fragment becomes necrotic? Usually the coronal fragment only *(IADT 1, Table 7)*."""
            },
            {
                "title": "8. Must-Draw Diagram: Root Fracture Levels and Management",
                "content": """Draw an **incisor with three horizontal fracture lines** - **cervical (near gingival margin): extrusion and crown**, **middle third: extraction (TPD4) / splint (TOP, IADT)**, **apical third: obturation to working length and apical surgery** - with a passive flexible wire-composite splint on the labial surface. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Uncomplicated versus Complicated Crown Fracture",
                "headers": ["Feature", "Uncomplicated (Ellis II)", "Complicated (Ellis III)"],
                "rows": [
                    ["Tissues", "Enamel and dentin", "Enamel, dentin and pulp"],
                    ["Sign", "Thermal sensitivity", "Frank bleeding from pulp"],
                    ["Emergency", "Ca(OH)2 / GIC over dentin", "Pulp capping or pulpotomy"],
                    ["Definitive", "Reattachment, composite, crown", "Pulpotomy / RCT and reattachment"]
                ]
            },
            {
                "title": "Pulp Capping versus Pulpotomy (Apexogenesis) after Trauma (TOP p520)",
                "headers": ["Feature", "Pulp capping", "Pulpotomy"],
                "rows": [
                    ["Exposure size", "Less than 1 mm", "Relatively large"],
                    ["Time since injury", "Not over 24 hours", "Within 72 hours"],
                    ["Hemorrhage", "Minimal", "Moderate"],
                    ["Material", "Hard-setting Ca(OH)2", "Ca(OH)2 over the stump"]
                ]
            }
        ],
        "must_draw": "Incisor with cervical, middle and apical third root fracture lines and their management (extrusion and crown; extraction / splint; obturation and apical surgery), with a labial wire-composite splint.",
        "viva_questions": [
            "Define crown-root fracture. (Answer: A fracture involving enamel, dentin and cementum [TPD4 p815].)",
            "Define root fracture. (Answer: Fractures involving dentin, cementum and pulp [TPD4 p816].)",
            "How is an enamel infraction best seen? (Answer: Along the long axis from the incisal edge; fibreoptic light and transillumination [TPD4 p813].)",
            "Treatment of an enamel infraction? (Answer: Layering with composite [TPD4 p813]; TOP: no treatment, periodic vitality tests [TOP p519].)",
            "Immediate treatment of an uncomplicated crown fracture? (Answer: Ca(OH)2 on exposed dentin and restore [TPD4 p814].)",
            "How many tubules are exposed per square mm of dentin? (Answer: 20,000 to 45,000 [TOP p519].)",
            "When is pulp capping advised in a complicated crown fracture? (Answer: Small exposure exposed not more than 4 to 5 minutes [TPD4 p814].)",
            "Give TOP's three criteria for pulp capping after trauma. (Answer: Exposure less than 1 mm, not over 24 hours, minimal hemorrhage [TOP p520].)",
            "Indications of pulpotomy (apexogenesis) after trauma? (Answer: Relatively large exposure, seen within 72 hours, moderate hemorrhage [TOP p520].)",
            "How often is the apexification dressing changed? (Answer: Every 3 months; canal instrumented 0.5 mm short [TOP p521].)",
            "Why are crown-root fractures hard to see on radiographs? (Answer: The oblique line is almost perpendicular to the central beam [TPD4 p815].)",
            "What is the incidence of root fractures? (Answer: 0.5 to 7 percent permanent, 2 to 4 percent primary [TPD4 p816].)",
            "How long is a root-fractured tooth splinted? (Answer: 2 to 3 months rigid [TPD4 p817]; IADT 4 weeks flexible, up to 4 months for cervical [IADT 1, Table 7].)",
            "Management of a middle third root fracture per TPD4? (Answer: Extraction [TPD4 p817].)",
            "What is the occlusal pressure test? (Answer: Sharp pain on biting a cotton applicator or rubber wheel in vertical root fracture [TPD4 p818].)",
            "Treatment of vertical root fracture in a multi-rooted tooth? (Answer: Hemisection, endodontic treatment of the remaining part and crown [TPD4 p818].)",
            "Which storage media suit a broken crown fragment before reattachment? (Answer: Milk, with coconut water as a viable alternative; Prabhakar et al 2016 [TPD4 p832].)",
            "How did Sahebi et al (2011) treat crown-root fractures? (Answer: Forceps eruption with 180 degree rotation to restore the biological width [TPD4 p832].)",
            "Which materials does IADT place on a traumatic pulp wound? (Answer: Non-setting calcium hydroxide or non-staining calcium silicate cements [IADT 1, Table 4].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 4: LUXATION INJURIES
    # ------------------------------------------------------------------
    {
        "id": "surg_ch63_luxation_injuries",
        "title": "Luxation Injuries: Concussion, Subluxation, Intrusive, Extrusive and Lateral Luxation",
        "badge": "15-Mark Essay Model",
        "category": "Oral Surgery and Trauma",
        "reading_time": "14 min read",
        "key_points": [
            "Concussion: crushing injury to apical vasculature and PDL with inflammatory edema, marked reaction to percussion, no loosening or displacement (TPD4 Reference, p818).",
            "Subluxation: abnormal loosening without clinically or radiographically demonstrable displacement; bleeding at the gingival margin (TPD4 Reference, p818).",
            "Intrusion: crown appears shorter, apical PDL space obliterated; minor (1 to 2 mm) intrusion - wait up to 3 months for spontaneous eruption (TPD4 Reference, p819).",
            "Extrusion (peripheral displacement, partial avulsion): crown appears longer, PDL widened; reposition digitally and splint 2 to 3 weeks (TPD4 Reference, p820).",
            "Lateral luxation: PDL widened on one side and lamina dura crushed on the other; splint 2 weeks, 6 to 8 weeks with marginal bone breakdown (TPD4 Reference, p821).",
            "IADT splinting: subluxation up to 2 weeks only if needed; extrusion 2 weeks; lateral luxation 4 weeks; intrusion 4 weeks after surgical repositioning (IADT Guideline 1, Tables 10-13).",
            "IADT intrusion of mature teeth: less than 3 mm wait 8 weeks; 3 to 7 mm surgical or orthodontic; beyond 7 mm surgical; RCT at 2 weeks (IADT Guideline 1, Table 13, p12)."
        ],
        "clinical_pearl": "Read the crown height and the percussion note: a shorter crown with a metallic sound is an intrusion locked in bone, a longer crown with a dull note is an extrusion, and a displaced but immobile tooth that rings is a lateral luxation whose apex must first be disengaged before it can be pushed home.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Give the detailed management of luxation injuries. (Questionnaire item 4, *TPD4 Reference, p833*.)
* **Short Notes (5 Marks each):** (a) Intrusive luxation; (b) Concussion versus subluxation; (c) Lateral luxation.
* **Brief Answers (2 Marks each):** (1) Radiographic feature of lateral luxation; (2) How long to wait for re-eruption of a 2 mm intrusion? (3) Another name for extrusive luxation; (4) Which luxation shows the crown shorter? (5) Splinting period for extrusion.

### Formal Verbatim Definitions
> **Concussion (TPD4):** "An injury to tooth supporting structures, when there is some crushing injury to apical vasculature and PDL with resultant inflammatory edema with marked reaction to percussion but without abnormal loosening or displacement." *(TPD4 Reference, p818)*

> **Subluxation (TPD4):** "An injury to tooth supporting structures with abnormal loosening but without clinically or radiographically demonstrable displacement of the tooth." *(TPD4 Reference, p818)*

> **Intrusive luxation (TPD4):** "Term used to describe displacement of tooth into alveolar bone." *(TPD4 Reference, p819)*

> **Extrusive luxation (TPD4):** "It is also called peripheral displacement or partial avulsion. It is partial displacement of tooth out of its socket." *(TPD4 Reference, p820)*

> **Lateral luxation (TPD4):** "It is displacement of tooth in any direction other than axial." *(TPD4 Reference, p821)*

> **Intrusive luxation (IADT):** "Displacement of the tooth in an apical direction into the alveolar bone." *(IADT Guideline 1, Table 13, p12)*

> **Extrusive luxation (IADT):** "Displacement of the tooth out of its socket in an incisal/axial direction." *(IADT Guideline 1, Table 11, p10)*

> **Lateral luxation (IADT):** "Displacement of the tooth in any lateral direction, usually associated with a fracture or compression of the alveolar socket wall or facial cortical bone." *(IADT Guideline 1, Table 12, p11)*"""
            },
            {
                "title": "2. Clinical Presentation and Radiographic Features",
                "content": """| Injury | Clinical features | Radiographic features |
| :--- | :--- | :--- |
| **Concussion** *(TPD4 p818)* | Tooth sore; tender to percussion; sensitive to biting forces. IADT: normal mobility; likely responds to sensibility tests | Widening of PDL space apically; reduction in size of pulp after a few months. IADT: no abnormalities |
| **Subluxation** *(TPD4 p818)* | Tender on palpation; mobility; hemorrhage at the gingival margin. IADT: may not respond to sensibility testing initially (transient damage) | Widening of PDL space; reduction in pulp size after a few months. IADT: usually normal |
| **Intrusive luxation** *(TPD4 p819)* | Displacement with fracture or crushing of alveolar bone; tooth mobile (TPD4); bleeding from crevice; tender to percussion and mastication; **crown appears shorter**. IADT: tooth **immobile**, high **metallic (ankylotic) sound** | **Obliteration of apical PDL space**; crushing of lamina dura. IADT: PDL may not be visible; CEJ more apical than in adjacent teeth |
| **Extrusive luxation** *(TPD4 p820)* | Mobile; bleeding from crevice; tender to percussion and mastication; **crown appears longer**. IADT: likely no response to sensibility tests | **Widening of PDL space**. IADT: increased PDL space apically and laterally; tooth not seated |
| **Lateral luxation** *(TPD4 p821)* | Mobile and displaced; bleeding from crevice; tender. IADT: usually palatal / lingual or labial; usually alveolar fracture; **frequently immobile as the apex is locked**; high metallic (ankylotic) sound | **PDL widened on one side and lamina dura crushed on the other side**. IADT: best seen with horizontal angle shifts or occlusal exposures |

### Research on Intrusion *(TPD4 Reference, p832)*
* **Andreasen:** after intrusion of permanent incisors pulp necrosis occurred in **100%** of teeth with closed apices and in **62.5%** with open apices, so with a closed apex endodontic treatment should start as early as possible to prevent inflammatory external root resorption.
* Luxative intrusion is most frequent between **6 and 12 years** and makes up **1.9%** of traumatic injuries to permanent teeth.

### Pathophysiology *(TPD4 Reference, p802, p812-813)*
* The PDL responds to compressive, tensile or shearing stresses with hemorrhage, edema, rupture or contusion.
* **Axial mobility** means disruption of the vascular supply to the pulp; a **dull** percussion sound indicates subluxation or extrusion; a **metallic** sound indicates the tooth is locked into bone."""
            },
            {
                "title": "3. Management of Luxation Injuries (Permanent Teeth)",
                "content": """### Concussion
* **TPD4 (p818):** slight adjustment of the opposing tooth to relieve occlusion; **soft diet for 10 to 14 days**.
* **TOP Table 10.11 (p531), concussion with mobility:** mild - observe; severe - splint; relieve from occlusion.
* **IADT (Table 9, p9):** no treatment needed; monitor pulp for at least one year; follow up at 4 weeks and 1 year.

### Subluxation
* **TPD4 (p818, Fig. 63.18):** slight occlusal adjustment; **splinting for 10 days**; soft diet 10 to 14 days; clinical and radiographic follow-up.
* **TOP (p529):** no active treatment if slightly mobile; soft diet a few days and avoid pushing the tongue against the tooth; healing usually occurs in **1 to 2 weeks**; splint if marked loosening.
* **IADT (Table 10, p9):** normally no treatment; a passive flexible splint for **up to 2 weeks** only if excessive mobility or tenderness on biting; follow up at 2 weeks (splint removal), 12 weeks, 6 months, 1 year.

### Intrusive Luxation
* **TPD4 (p819-820):** spontaneous eruption, orthodontic or surgical repositioning (Figs 63.21 to 63.24), depending on degree of intrusion.
  1. **Minor (1-2 mm):** wait **up to 3 months** for spontaneous eruption before any treatment.
  2. **Severe:** **orthodontic extrusion** - methodical; indicated for incomplete root / apex formation; brings the tooth slowly without compromising blood and nerve supply; drawbacks: time-consuming, used for isolated single-tooth trauma. **Surgical extrusion** - more rigid, immediate result, indicated in multiple trauma, but may cause nonvitality by severing the blood supply.
  3. Suture the gingival laceration; **splint 2 to 3 weeks** after the tooth reaches normal position; soft diet **14 days**; follow up **1 year**.
* **TOP (p529):** re-eruption potential is present in young permanent teeth - leave for **3 months**; if no re-eruption, **orthodontic extrusion** is the treatment of choice.
* **IADT (Table 13, p12):**
  * **Immature teeth:** allow re-eruption without intervention **regardless of the degree** of intrusion; if none within **4 weeks**, orthodontic repositioning; RCT only if necrosis or inflammatory resorption appears.
  * **Mature teeth:** intruded **less than 3 mm** - allow re-eruption; if none within **8 weeks**, reposition surgically and **splint 4 weeks**, or orthodontically before ankylosis; **3-7 mm** - surgically (preferably) or orthodontically; **beyond 7 mm** - surgically. The pulp almost always becomes necrotic: start **RCT at 2 weeks** with corticosteroid-antibiotic or calcium hydroxide medicament.

### Extrusive Luxation
* **TPD4 (p820-821, Fig. 63.24):** LA if forceful repositioning is anticipated; reposition with **digital pressure**; **splint 2 to 3 weeks**; soft diet; follow up **1 year**.
* **TOP (p529):** push gently but firmly into position and splint for **2-3 weeks**; regular monitoring.
* **IADT (Table 11, p10):** reposition by gently pushing back under LA; **splint 2 weeks** (passive, flexible); if marginal bone breakdown or fracture, **an additional 4 weeks**; RCT appropriate to root stage if necrosis.

### Lateral Luxation
* **TPD4 (p821):** LA; reposition with digital pressure; **splint 2 weeks**, or **6 to 8 weeks if marginal bone breakdown**; soft diet; follow up 1 year.
* **TOP (p529):** reposition under LA holding the tooth between finger and thumb (gauze improves the grip); **if the apex is locked in bone, extrude slightly before repositioning**; splint **2 to 3 weeks**; with alveolar fracture **4 to 8 weeks**; a **delayed** case is commonly locked in its new position and is left displaced; a quick acrylic removable splint over the incisal surface may be used.
* **IADT (Table 12, p11):** reposition digitally by **disengaging it from its locked position** - palpate the apex in the gingiva, push down over the apex with one finger and push the tooth back with another finger or thumb - under LA; **splint 4 weeks**; endodontic evaluation at **about 2 weeks**; immature teeth may revascularize; mature teeth will likely become necrotic - start RCT.

### Endodontic Considerations *(IADT Guideline 1, p13)*
Early endodontic treatment is advisable for fully developed teeth that have been intruded, severely extruded or laterally luxated: **calcium hydroxide 1-2 weeks after trauma for up to 1 month** then obturation, or a **corticosteroid / antibiotic paste immediately for at least 6 weeks**. For external inflammatory resorption, Ca(OH)2 for **3 weeks then replaced every 3 months** until radiolucencies disappear. **Pulp canal obliteration** is common after extrusion, intrusion and lateral luxation in open-apex teeth and usually indicates viable tissue."""
            },
            {
                "title": "4. Where the Sources Differ",
                "content": """| Injury | TPD4 Reference | TOP Reference | IADT Guideline |
| :--- | :--- | :--- | :--- |
| Concussion | Relieve occlusion, soft diet 10-14 days | Mild observe, severe splint | No treatment |
| Subluxation | Splint 10 days | Splint only if marked loosening; heals 1-2 weeks | Splint up to 2 weeks only if needed |
| Intrusion | 1-2 mm wait 3 months; splint 2-3 weeks after repositioning | Wait 3 months then orthodontic | Immature: wait 4 weeks; mature: less than 3 mm wait 8 weeks, splint 4 weeks |
| Extrusion | Splint 2-3 weeks | Splint 2-3 weeks | Splint 2 weeks (+4 if bone breakdown) |
| Lateral luxation | 2 weeks; 6-8 weeks with marginal bone breakdown | 2-3 weeks; 4-8 weeks with alveolar fracture | 4 weeks |"""
            },
            {
                "title": "5. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Shorter crown** = intrusion; **longer crown** = extrusion *(TPD4 p819-820)*.
* **Lateral luxation radiograph:** PDL widened one side, lamina dura crushed other side *(TPD4 p821)*.
* **Intrusion radiograph:** apical PDL obliterated *(TPD4 p819)*.
* **Wait 3 months** for a minor intrusion *(TPD4 p819; TOP p529)*.
* **Pulp necrosis after intrusion:** closed apex 100%, open apex 62.5% *(TPD4 p832)*.
* **Orthodontic vs surgical extrusion:** slow and vessel-sparing (immature, single) versus immediate (multiple) but devitalizing *(TPD4 p819)*.
* **Catch question:** a laterally luxated tooth is often immobile - why? The apex is locked by the bone fracture *(IADT 1, Table 12)*.
* **Catch question:** IADT splint for extrusion? 2 weeks; lateral luxation 4 weeks *(IADT 1, Tables 11-12)*."""
            },
            {
                "title": "6. Must-Draw Diagram: The Five Luxation Injuries",
                "content": """Draw **five incisors in their sockets** side by side: **concussion** (normal position, inflamed PDL), **subluxation** (loose, bleeding at margin), **intrusion** (crown shorter, apex into bone, PDL obliterated), **extrusion** (crown longer, empty apical socket), **lateral luxation** (crown palatal, apex labial, PDL widened one side and crushed other). View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Concussion versus Subluxation",
                "headers": ["Feature", "Concussion", "Subluxation"],
                "rows": [
                    ["Mobility", "None", "Abnormal loosening"],
                    ["Bleeding at margin", "No", "Yes"],
                    ["Percussion", "Marked reaction", "Tender"],
                    ["Treatment (TPD4)", "Relieve occlusion, soft diet", "Plus splint 10 days"]
                ]
            },
            {
                "title": "Intrusive versus Extrusive Luxation",
                "headers": ["Feature", "Intrusion", "Extrusion"],
                "rows": [
                    ["Crown", "Appears shorter", "Appears longer"],
                    ["Radiograph", "Apical PDL obliterated, lamina dura crushed", "PDL widened"],
                    ["Percussion (IADT)", "Metallic, immobile", "Mobile, dull"],
                    ["Treatment", "Wait / orthodontic / surgical extrusion", "Digital repositioning and splint"]
                ]
            }
        ],
        "must_draw": "Five incisors side by side - concussion, subluxation, intrusion (crown shorter, apical PDL obliterated), extrusion (crown longer), lateral luxation (PDL widened one side, crushed other side).",
        "viva_questions": [
            "Define concussion. (Answer: Crushing injury to apical vasculature and PDL with inflammatory edema, marked percussion reaction, no loosening or displacement [TPD4 p818].)",
            "Radiographic feature of concussion? (Answer: Apical PDL widening; pulp size reduces after a few months [TPD4 p818].)",
            "How long is a subluxated tooth splinted per TPD4? (Answer: 10 days, with soft diet 10 to 14 days [TPD4 p818].)",
            "When does a subluxated tooth heal per TOP? (Answer: 1 to 2 weeks [TOP p529].)",
            "Which luxation makes the crown appear shorter? (Answer: Intrusive luxation [TPD4 p819].)",
            "What is the radiographic sign of intrusion? (Answer: Obliteration of the apical PDL space and crushing of lamina dura [TPD4 p819].)",
            "How long to wait for re-eruption of a 1-2 mm intrusion? (Answer: Up to 3 months [TPD4 p819].)",
            "How often does the pulp die after intrusion of a permanent incisor? (Answer: 100 percent with a closed apex, 62.5 percent with an open apex; Andreasen [TPD4 p832].)",
            "Orthodontic versus surgical extrusion? (Answer: Orthodontic slow, spares vessels, for incomplete apex; surgical immediate, for multiple trauma but may devitalize [TPD4 p819].)",
            "Other names for extrusive luxation? (Answer: Peripheral displacement or partial avulsion [TPD4 p820].)",
            "Splinting period after extrusion per TPD4 and IADT? (Answer: 2 to 3 weeks; IADT 2 weeks [TPD4 p821; IADT 1, Table 11].)",
            "Radiographic feature of lateral luxation? (Answer: PDL widening on one side, crushed lamina dura on the other [TPD4 p821].)",
            "How long is lateral luxation splinted with marginal bone breakdown? (Answer: 6 to 8 weeks [TPD4 p821].)",
            "How do you reposition a laterally luxated tooth locked in bone? (Answer: Extrude it slightly first / disengage the apex then push it back [TOP p529; IADT 1, Table 12].)",
            "IADT management of a 5 mm intrusion in a mature tooth? (Answer: Reposition surgically (preferably) or orthodontically; RCT at 2 weeks [IADT 1, Table 13].)",
            "For how long is calcium hydroxide used as intracanal medicament after luxation? (Answer: Placed 1-2 weeks after trauma for up to 1 month [IADT 1, p13].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 5: AVULSION
    # ------------------------------------------------------------------
    {
        "id": "surg_ch63_avulsion_reimplantation",
        "title": "Avulsion, Reimplantation, Storage Media and Periodontal Healing Reactions",
        "badge": "15-Mark Essay Model",
        "category": "Oral Surgery and Trauma",
        "reading_time": "20 min read",
        "key_points": [
            "Avulsion (exarticulation): complete displacement of tooth from its alveolus, most often maxillary teeth; bleeding socket with missing tooth (TPD4 Reference, p821-822).",
            "Prognosis: tooth survival 51 to 89 percent, PDL healing 9 to 50 percent, pulp healing 4 to 15 percent (TPD4 Reference, p822).",
            "DCNA 1995 protocol: extraoral time less than 20 minutes, 20 to 60 minutes and more than 60 minutes, each for open and closed apex (TPD4 Reference, p824).",
            "Dry root more than 1 hour: citric acid 5 minutes, 2 percent stannous fluoride 5 minutes, doxycycline 5 minutes, extraoral endodontics (TPD4 Reference, p824).",
            "Hank's balanced salt solution: pH 7.2, 320 mOsm/kg, shelf life 2 years, sold as Save-A-Tooth; milk: use within 20 minutes, good for 6 hours (TPD4 Reference, p825-826).",
            "IADT: after 30 minutes dry most PDL cells are non-viable; storage preference milk, HBSS, saliva, saline; splint 2 weeks with wire up to 0.4 mm; RCT within 2 weeks for closed apex (IADT Guideline 2, p2-5).",
            "Healing reactions: normal PDL, surface resorption, replacement resorption (ankylosis), inflammatory resorption (TPD4 Reference, p827-828)."
        ],
        "clinical_pearl": "For an avulsed permanent tooth the periodontal ligament cells are the patient: every dry minute kills them, so the best treatment is replantation on the spot, the next best a physiological medium (milk or HBSS), and the clock (under 20, 20 to 60, over 60 minutes) plus the apex (open or closed) decide what you do when the child reaches the chair.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** What is avulsion? Explain its management in the dental office with reference to reimplantation. (Questionnaire item 5, *TPD4 Reference, p833*.)
* **Long Essay (15 Marks):** Explain the different types of storage media available for avulsed teeth. (Questionnaire item 6.)
* **Short Notes (5 Marks each):** (a) Healing reactions after avulsive injury (item 8); (b) Ideal requirements of a storage medium; (c) Hank's balanced salt solution; (d) Precautions by parents after an avulsed tooth (*TOP Reference, p532*).
* **Brief Answers (2 Marks each):** (1) pH and osmolality of HBSS; (2) Composition of Eagle's medium; (3) What is tunneling resorption? (4) Within how many minutes should milk be used? (5) Endodontic timing after reimplantation of a closed-apex tooth.

### Formal Verbatim Definitions
> **Avulsion (TPD4):** "Term used to describe complete displacement of tooth from its alveolus. It is also called as exarticulation and most often involves the maxillary teeth." *(TPD4 Reference, p821)*

> **Avulsion (Andreasen):** "Avulsion (Exarticulation): Complete displacement of tooth out of its socket." *(TPD4 Reference, p810)*

### Epidemiology
* Avulsion of permanent teeth is seen in **0.5% to 16%** of all dental injuries; one of the most serious dental injuries *(IADT Guideline 2, p1)*.
* Replantation is in most situations the treatment of choice; not replanting is an **irreversible decision** *(IADT Guideline 2, p1)*.
* **Situations where replantation is not indicated (IADT):** severe caries or periodontal disease, uncooperative patient, severe cognitive impairment requiring sedation, severe medical conditions such as immunosuppression and severe cardiac conditions *(IADT Guideline 2, p1)*."""
            },
            {
                "title": "2. Pathophysiology: Periodontal Healing Reactions",
                "content": """### Sequence after Reimplantation *(TPD4 Reference, p827)*
* A **coagulum** forms between the two parts of the severed PDL; separation usually in the middle of the PDL (sometimes at the insertion of Sharpey's fibres).
* **3 to 4 days:** gap obliterated by young connective tissue.
* **1 week:** epithelium reattached at the **CEJ** - clinically important because it reduces gingival infection and bacterial invasion of the canal via the pocket.
* **2 weeks:** split line healed; collagen fibres extend from cementum to alveolar bone.

### Four Healing Modalities *(TPD4 Reference, p827-828)*
| Healing | Histology | Clinical and radiographic | Significance |
| :--- | :--- | :--- | :--- |
| **1. Normal PDL** (Fig. 63.31) | Complete regeneration of PDL in **2 to 4 weeks**; only if innermost cell layers on the root are vital | Normal PDL space, no resorption; normal position and percussion tone | Probably never occurs, as avulsion always injures the innermost PDL layer at least minimally |
| **2. Surface resorption** (Fig. 63.32) | Localized superficial resorption lacunae repaired by **new cementum**; localized PDL or cementum damage healed by PDL-derived cells | Normal position and percussion tone | Self-limiting |
| **3. Ankylosis (replacement resorption)** (Fig. 63.33) | **Fusion of alveolar bone and root surface**, demonstrable **2 weeks** after reimplantation; cause: absence of vital PDL cover; PDL repopulated from adjacent bone marrow cells with osteogenic potential | Root gradually replaced by bone; **progressive** if entire PDL removed or extensive drying; **transient** if minor damage (ankylosis later resorbed by adjacent vital PDL) | Late: resorption intensified along the root canal filling - **tunneling resorption** |
| **4. Inflammatory resorption** (Fig. 63.34) | **Bowl-shaped resorption cavities** in cementum and dentin with inflammation in the adjacent PDL; minor PDL / cementum injury or bacteria create cavities; if tubules are exposed and the canal holds infected necrotic tissue, toxins pass along tubules and intensify resorption towards the canal - the entire root can be resorbed **within a few months** | Radiolucent bowl-shaped cavitations along the root with excavations in adjacent bone; tooth loose, extruded, sensitive to percussion with a **dull tone** | Prevented by timely endodontics |

IADT terms: **infection-related (inflammatory) resorption** and **ankylosis-related (replacement) resorption**; absence of PDL space, replacement of root by bone and a **metallic** percussion sound indicate ankylosis; both may occur together *(IADT Guideline 2, p5)*."""
            },
            {
                "title": "3. Clinical and Radiographic Features; Prognosis",
                "content": """### Clinical Features *(TPD4 Reference, p822)*
Bleeding socket with missing tooth (Fig. 63.29).

### Radiographic Features *(TPD4 Reference, p822)*
* Empty socket.
* Associated bone fractures.
* If the wound is recent the lamina dura is visible; otherwise it is obliterated.

### Treatment Outline *(TPD4 Reference, p822)*
* Reimplantation depends on extraoral time.
* **Apical foramen not closed:** endodontic therapy delayed till first signs of apical closure.
* **Apical foramen closed:** endodontic therapy after **1 to 2 weeks** depending on type of reimplantation.

### Prognosis *(TPD4 Reference, p822)*
| Outcome | Percentage |
| :--- | :--- |
| Tooth survival | 51 to 89 percent |
| PDL healing | 9 to 50 percent |
| Pulp healing | 4 to 15 percent |

### PDL Cell Status Groups *(IADT Guideline 2, p2)*
After an extra-alveolar **dry time of 30 minutes, most PDL cells are non-viable**.
1. **PDL cells most likely viable:** replanted immediately or within a very short time (**about 15 minutes**).
2. **Viable but compromised:** kept in a storage medium (milk, HBSS, saliva, saline) and total extra-oral dry time **less than 60 minutes**.
3. **Likely non-viable:** total extra-oral dry time **more than 60 minutes**, regardless of storage."""
            },
            {
                "title": "4. Reimplantation: Office Management",
                "content": """### Conditions Before Replanting a Permanent Tooth *(TPD4 Reference, p822)*
History must record the exact time between injury and reimplantation and the storage conditions (saline, saliva, milk, tap water or dry).
* The alveolar socket should be reasonably intact to provide a seat.
* The extra-alveolar period: **short extra-alveolar storage** - tooth placed in a suitable medium and the time elapsed is short; **long extra-alveolar storage** - extraoral dry period is long (Figs 63.30A to F: extraoral RCT, repositioning, splinting and suturing).

### Management of Avulsion in the Dental Office - DCNA 1995 *(TPD4 Reference, p824)*
**Preparation of the root**

| Extraoral time | Open apex | Closed apex |
| :--- | :--- | :--- |
| **Less than 20 minutes** | Revascularization of pulp and root development possible; soak in **1 mg doxycycline in 20 mg physiologic saline for 5 minutes** (inhibits bacteria in the pulp lumen, removing the major obstacle to revascularization); rinse root with saline or water without disturbing PDL fibres and replant gently; follow up **every month till apex closes** | Revitalization not possible, but dry less than 20 minutes so PDL attachment chances are excellent; rinse with saline or water without disturbing PDL and replant gently |
| **20 to 60 minutes** | Soak in saline or **HBSS for 30 minutes** (reduces ankylosis, improves survival of PDL cells; necrotic cells, debris and bacteria float off); additional doxycycline 5 minutes helpful; follow up every month; endodontics later if pain or swelling | Same soaking (saline or HBSS 30 minutes, doxycycline 5 minutes); follow up every month |
| **More than 60 minutes** | Soaking not effective - almost all PDL cells dead; prepare root to resist resorption: **citric acid 5 minutes, 2 percent stannous fluoride 5 minutes, doxycycline 5 minutes**; extraoral endodontics; **seal the blunderbuss open apex extraorally** and replant; follow up every month for 6 months, then once in 6 months | Same chemical preparation; extraoral endodontics; replant; follow up monthly for 6 months, then 6-monthly |

**Preparation of the socket:** the socket plays a negligible role in complications and is left undisturbed till replantation. Just before replantation: **slightly aspirate** a blood clot; if the alveolar bone is collapsed, insert a **blunt instrument** carefully to reposition the wall, then replant.

### TOP Reference *(TOP Reference, p529, p531)*
* Treatment of choice is **reimplantation**; recall regularly for **at least three years**.
* Table 10.11: reimplant, **splint for 10-14 days**, observe.

### IADT Guideline 2 (2020) Office Protocol *(IADT Guideline 2, p2-4)*
**Closed apex**
1. **Replanted before arrival:** clean with water, saline or chlorhexidine; verify position clinically and radiographically; leave in place (correct malposition with slight digital pressure); LA preferably without vasoconstrictor; if replanted in the wrong socket or rotated, reposition **up to 48 hours**; splint; suture; **RCT within 2 weeks**; systemic antibiotics; check tetanus; instructions; follow up.
2. **Stored physiologically or non-physiologically, dry time less than 60 minutes:** rinse visible contamination with saline or osmolality-balanced media; keep in storage medium while history and examination are done; LA; **irrigate socket with sterile saline**; reposition fractured socket wall; removing the coagulum may help; **replant slowly with slight digital pressure** (no excessive force); verify; splint; suture; RCT within 2 weeks; antibiotics; tetanus.
3. **Dry time more than 60 minutes:** remove debris by agitating in medium or with saline gauze; LA; irrigate socket; replant slowly; verify; splint 2 weeks; suture; RCT within 2 weeks; antibiotics; tetanus. **Delayed replantation has a poor long-term prognosis**: the PDL becomes necrotic, the expected outcome is **ankylosis-related (replacement) resorption**; replantation still keeps options open and maintains alveolar bone; parents should know **decoronation or autotransplantation** may be needed if the tooth becomes ankylosed and infra-positioned.

**Open apex:** the same steps, but **pulp revascularization** is the goal; short immature teeth may need longer splinting; if spontaneous revascularization does not occur, **apexification, pulp revitalization / revascularization or RCT** as soon as necrosis and infection are identified; endodontic treatment is not started unless there are definite signs of necrosis.

### Splinting, Antibiotics and Instructions *(IADT Guideline 2, p2-5)*
* **Splint:** passive flexible wire up to **0.016 inch or 0.4 mm**, or nylon fishing line **0.13-0.25 mm**, bonded with composite on the labial surfaces, away from gingiva and proximal areas; **2 weeks**; with alveolar or jaw fracture a **more rigid splint for about 4 weeks**. Nylon splints are not recommended when only a few permanent teeth are present. More than **60%** of the mechanical properties of the injured PDL return within 2 weeks (animal study).
* **Systemic antibiotics:** **amoxicillin or penicillin** first choice; alternatives for penicillin allergy; **doxycycline** has antimicrobial, anti-inflammatory and anti-resorptive effects, but **tetracycline / doxycycline is generally not recommended under 12 years** (discoloration).
* **Topical antibiotics** on the root: effect on revascularization controversial; cannot be recommended from human studies.
* **Tetanus:** refer to a physician to evaluate need for a booster.
* **Patient instructions:** avoid contact sports; **soft diet up to 2 weeks**; soft toothbrush after each meal; **chlorhexidine 0.12% twice a day for 2 weeks**.
* **Endodontics (closed apex):** start **within 2 weeks**; Ca(OH)2 for **up to 1 month** then obturation, or a corticosteroid / antibiotic medicament immediately for **at least 6 weeks**.
* **Follow-up:** closed apex - **2 weeks (splint removal), 4 weeks, 3 months, 6 months, 1 year, yearly for at least 5 years**; open apex - 2 weeks, 1, 2, 3, 6 months, 1 year, then yearly for 5 years.
* **Unfavourable outcomes:** infection-related (inflammatory) resorption, ankylosis-related (replacement) resorption with metallic percussion sound, infra-position in a growing patient."""
            },
            {
                "title": "5. First Aid at the Place of Accident",
                "content": """### TOP Telephone Instructions *(TOP Reference, p522-523)*
Insert the sink drain plug and rinse the tooth in tap water or saline; gently insert it into the socket holding the crown, not touching the root; if not possible, place it **under the patient's tongue**; or keep it in **milk**; report immediately.

### IADT First Aid *(IADT Guideline 2, p2)*
1. Keep the patient calm.
2. Find the tooth and pick it up by the **crown (the white part)**; avoid touching the root; attempt to replant immediately.
3. If dirty, rinse gently in **milk, saline or the patient's saliva** and replant.
4. Encourage replantation at the emergency site.
5. Bite on gauze, a handkerchief or napkin to hold it.
6. If replantation is not possible, place it quickly in a storage medium - in **descending order: milk, HBSS, saliva (spit into a glass), saline**; water is poor but better than air-drying.
7. Bring the tooth with the patient.
8. See a dentist immediately.
Make sure it is a **permanent tooth: primary teeth should not be replanted**. Resources: "Save a Tooth" poster; free **ToothSOS** app."""
            },
            {
                "title": "6. Storage Media for Avulsed Teeth",
                "content": """### Factors Influencing Success of Reimplantation *(TPD4 Reference, p824)*
Age, width and length of the root canal, stage of root development, mechanical damage during trauma and reimplantation, type of splinting, mastication, treatment of the socket, endodontic treatment, antibiotics, time of reimplantation, macroscopic contamination, storage media and storage period.

### Effect of Storage on Periodontal Healing *(TPD4 Reference, p824-825)*
* Dry storage is detrimental; storage media must have correct **osmolarity and pH**.
* **Andreasen (1981):** even **30 minutes** of dry storage elicited greater inflammatory resorption than saline and saliva storage.
* **Hammarstrom (1986):** logistic regression confirmed teeth stored in saliva, milk or saline did better than those allowed to dry.
* **Patil (1994):** teeth stored dry for **120 min** had significantly fewer viable PDL cells.
* With nonphysiological storage the chances of pulpal revascularization are minimal.

* **Cvek et al:** teeth soaked in isotonic saline for **30 minutes** before replantation resorbed less than teeth stored dry for 15 to 40 minutes; so a tooth kept dry for **more than 15 minutes** should go into isotonic saline for about 30 minutes first, presuming that PDL cells may be reconditioned *(TPD4 Reference, p832)*.

### Ideal Requirements of a Storage Medium *(TPD4 Reference, p825)*
1. Antimicrobial characteristics.
2. Maintains viability of periodontal fibres for an acceptable time.
3. Favours proliferative capacity of the cells; same osmolarity as body fluids.
4. Does not react with body fluids.
5. Produces no antigen-antibody reactions.
6. Reduces risk of post-reimplantation root resorption or ankylosis.
7. Good shelf-life.
8. Effective in different climates and conditions.
9. Washes off extraneous materials and toxic waste products.
10. Aids reconstitution of depleted cellular metabolites.

### Types of Storage Media *(TPD4 Reference, p825-827)*
| Medium | Key facts | Verdict |
| :--- | :--- | :--- |
| **Saline** | Osmolality **280 mOsm/kg**; compatible with PDL cells but lacks nutrients; Blomlof (1981), Courts 1983 and Krasner 1992: harmful if used **longer than two hours** | Short-term only |
| **Tap water** | Blomlof 1981: storing cultured PDL cells in tap water for **1 hour** caused more damage than other media; cell lysis from very low osmolarity | **Unacceptable** |
| **Saliva** | Short period only; damages PDL cells if used **longer than an hour**; osmolality much lower than saline (**60-70 mOsm/kg**); boosts bacterial contamination; only advantage is availability | Short-term |
| **Milk** | Indicated by the **American Association of Endodontists**; pH and osmolality compatible with PDL cells, easy to obtain, essentially free of bacteria; must be used in the **first 20 minutes**; nutrients (amino acids, carbohydrates, vitamins); pasteurization reduces bacteria and inactivates harmful enzymes; Blomlof (1983) and Trope and Friedman (1992): excellent for **6 hours**, but cannot revive degenerated cells | Excellent, practical |
| **Hank's balanced salt solution (HBSS)** | Standard saline used in biomedical research; non-toxic, biocompatible, **pH 7.2**, osmolality **320 mOsm/kg**; composition per litre: sodium chloride 8 g, D-glucose 0.4 g, potassium chloride 0.4 g, sodium bicarbonate 0.35 g, sodium phosphate 0.09 g, potassium phosphate 0.14 g, calcium chloride 0.14 g, magnesium chloride 0.1 g, magnesium sulfate 0.1 g; glucose, calcium and magnesium sustain and reconstitute PDL cells; **no refrigeration, shelf life 2 years**; sold as **Save-A-Tooth** (Pottstown, PA) with an inner net | **Best** |
| **ViaSpan** (Dupont, USA) | Cold transport organ storage medium; osmolarity **320 mOsm/L**, **pH 7.4**; Hiltz and Trope (1991): **33 percent vital cells at 144 hours**; Trope: dog incisors stored up to **12 hours** showed no replacement or inflammatory resorption; even less available than HBSS. Research box (p832): Belzer UW-type organ transport solution (printed "Belzer VW-CSS"), 320 mOsm/kg, pH about 7.4 at room temperature; Hiltz and Trope stored **lip fibroblasts** in milk, HBSS and ViaSpan, and ViaSpan was best at all times, with **37.6 percent** living cells after 18 hours | Effective, impractical |
| **Gatorade** (Quaker Oats, USA) | Sports drink at sporting events; water, sucrose, glucose, fructose syrups, citric acid, sodium chloride, sodium citrate, monopotassium phosphate, flavouring; **pH 3**, osmolarity **280-360 mOsm/L**; more viable cells than tap water but fewer than all others | Only if nothing better |
| **Propolis** | Sticky resin from buds or bark of trees, chiefly conifers; resin, waxes, fatty acids, oils, pollen, proteins, minerals; antiseptic, antibiotic, antibacterial, antifungal, antiviral, antioxidant, anticarcinogenic, antithrombotic, immunomodulatory; Margaret and Pileggi (2004): highest PDL viability vs HBSS, milk and saline; Shaher (2004): viable for **20 hours** | Good natural alternative |
| **Contact lens solution** | Available in schools, grounds and homes; buffered isotonic saline with preservatives; better than tap water and Gatorade, not as good as HBSS and milk | Convenient |
| **Emdogain** | Ashkenazi and Shaked (2006): diminishes colony-forming PDL fibroblasts and their ability to repopulate the root; **delays but does not stop replacement resorption**; alone not efficient in regenerating injured periodontium | Not a storage medium on its own |
| **Egg white** | Khademi (2008): teeth stored **6 to 10 hours** in egg white repaired better than in milk | Good |
| **Eagle's medium** | **4 mL L-glutamine; 105 IU/L penicillin; 100 microgram/mL streptomycin; 10 microgram/mL nystatin; calf serum 10% v/v**; high viability, mitogenic and clonogenic capacity up to **8 hours at 4 degrees C**; at 24 hours less effective than milk or HBSS (low temperature induces aggregation) | Laboratory medium |
| **L-Dopa** (levodopa; Sigma chemicals, Perth, Australia) | Possible mitogenic effects; stimulates anterior pituitary dopaminergic systems to secrete growth hormone (a healing promoter); local effect on PDL cell growth | Experimental |
| **Coconut water** | Biologically pure tender coconut water replenishes fluids, electrolytes and sugar; **Gopikrishna (2008):** superior to HBSS, milk or propolis in maintaining PDL viability | Promising |"""
            },
            {
                "title": "7. High-Yield Viva Pearls & Rapid Review",
                "content": """* **51-89 / 9-50 / 4-15 percent:** survival, PDL healing, pulp healing *(TPD4 p822)*.
* **DCNA 1995 cut-offs:** 20 and 60 minutes; **IADT:** 15, 60 minutes; most PDL cells dead after **30 minutes** dry.
* **More than 60 minutes:** citric acid, 2% stannous fluoride, doxycycline, 5 minutes each *(TPD4 p824)*.
* **HBSS:** pH 7.2, 320 mOsm/kg, 2 year shelf life, Save-A-Tooth *(TPD4 p825-826)*.
* **Saline 280, saliva 60-70 mOsm/kg; Gatorade pH 3** *(TPD4 p825-826)*.
* **Milk:** within 20 minutes, good for 6 hours *(TPD4 p825)*.
* **ViaSpan:** 33 percent vital cells at 144 hours *(TPD4 p826)*.
* **Cvek:** dry for more than 15 minutes - soak in isotonic saline for 30 minutes, then replant *(TPD4 p832)*.
* **Tunneling resorption** = late replacement resorption along the canal filling *(TPD4 p828)*.
* **Catch question:** under 12 years, why not doxycycline systemically? Tooth discoloration *(IADT 2, p5)*.
* **Catch question:** which medium is unacceptable? Tap water (hypotonic, lyses cells) *(TPD4 p825)*."""
            },
            {
                "title": "8. Must-Draw Diagram: Reimplantation Decision Chart and Healing Types",
                "content": """Draw a **decision chart**: avulsed permanent tooth -> extraoral time **less than 20 min / 20-60 min / more than 60 min** -> open or closed apex -> doxycycline soak / HBSS 30 min / citric acid + 2% SnF2 + doxycycline and extraoral RCT -> replant, flexible splint 2 weeks. Beside it draw **four root outlines** showing normal PDL, surface resorption, replacement resorption (bone fused to root) and inflammatory resorption (bowl-shaped cavities). View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Replacement versus Inflammatory Resorption",
                "headers": ["Feature", "Replacement (ankylosis)", "Inflammatory"],
                "rows": [
                    ["Cause", "Loss of vital PDL cover", "Infected necrotic pulp plus PDL damage"],
                    ["Histology", "Bone fused to root", "Bowl-shaped cavities with inflammation"],
                    ["Percussion", "Metallic", "Dull; tooth loose and extruded"],
                    ["Prevention", "Minimize dry time, physiological storage", "Timely endodontics"]
                ]
            },
            {
                "title": "Milk versus HBSS",
                "headers": ["Feature", "Milk", "HBSS"],
                "rows": [
                    ["Availability", "Everywhere", "Commercial (Save-A-Tooth)"],
                    ["Use window", "First 20 minutes; good for 6 hours", "Best medium; shelf life 2 years"],
                    ["pH / osmolality", "Compatible with PDL cells", "pH 7.2, 320 mOsm/kg"],
                    ["IADT order", "First", "Second"]
                ]
            }
        ],
        "must_draw": "Reimplantation decision chart by extraoral time (less than 20, 20-60, more than 60 minutes) and apex (open or closed), with four root outlines showing normal PDL, surface, replacement and inflammatory resorption.",
        "viva_questions": [
            "Define avulsion. (Answer: Complete displacement of tooth from its alveolus; also called exarticulation [TPD4 p821].)",
            "Radiographic features of avulsion? (Answer: Empty socket, associated bone fractures, lamina dura visible if recent [TPD4 p822].)",
            "Give the prognosis figures for avulsion. (Answer: Survival 51-89, PDL healing 9-50, pulp healing 4-15 percent [TPD4 p822].)",
            "When is endodontic treatment done in a reimplanted closed-apex tooth? (Answer: After 1 to 2 weeks [TPD4 p822]; IADT within 2 weeks [IADT 2, p3].)",
            "How is an open-apex tooth with less than 20 minutes dry time prepared? (Answer: 1 mg doxycycline in 20 mg saline for 5 minutes, rinse and replant [TPD4 p824].)",
            "How is the root prepared when dry for more than 60 minutes? (Answer: Citric acid 5 min, 2 percent stannous fluoride 5 min, doxycycline 5 min, extraoral RCT [TPD4 p824].)",
            "How is the socket prepared? (Answer: Left undisturbed; aspirate clot just before replanting; reposition collapsed wall with a blunt instrument [TPD4 p824].)",
            "State the pH and osmolality of HBSS. (Answer: pH 7.2, 320 mOsm/kg [TPD4 p825].)",
            "Why is tap water unacceptable? (Answer: Very low osmolarity causes PDL cell lysis [TPD4 p825].)",
            "Within what time must milk be used? (Answer: In the first 20 minutes after avulsion [TPD4 p825].)",
            "What did Cvek et al advise for a tooth dry for more than 15 minutes? (Answer: Soak it in isotonic saline for about 30 minutes before replantation [TPD4 p832].)",
            "Composition of Eagle's medium? (Answer: L-glutamine, penicillin, streptomycin, nystatin and 10 percent calf serum [TPD4 p827].)",
            "Who found coconut water superior to HBSS? (Answer: Gopikrishna, 2008 [TPD4 p827].)",
            "List the IADT order of storage media. (Answer: Milk, HBSS, saliva, saline [IADT 2, p2].)",
            "After how many dry minutes are most PDL cells non-viable? (Answer: 30 minutes [IADT 2, p2].)",
            "What is tunneling resorption? (Answer: Late intensification of replacement resorption along the root canal filling [TPD4 p828].)",
            "When is ankylosis demonstrable after reimplantation? (Answer: 2 weeks [TPD4 p828].)",
            "What splint does IADT recommend for an avulsed tooth? (Answer: Passive flexible wire up to 0.4 mm or nylon 0.13-0.25 mm for 2 weeks [IADT 2, p2].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 6: SPLINTING
    # ------------------------------------------------------------------
    {
        "id": "surg_ch63_splinting",
        "title": "Splinting of Traumatized Teeth",
        "badge": "Short Note Model",
        "category": "Oral Surgery and Trauma",
        "reading_time": "9 min read",
        "key_points": [
            "Splint: a rigid or flexible device that maintains in position a displaced or movable part; also used to keep in place and protect an injured part (TPD4 Reference, p828).",
            "Biologic rationale: rest, redistribution of forces, preservation of arch integrity, restoration of functional stability, psychological well-being (TPD4 Reference, p828).",
            "Classified by Ross, Wiesgold and Wright (1968) and by Grant (1988) (TPD4 Reference, p829).",
            "Composite splint: middle 1/3rd of the crown etched with 37 percent phosphoric acid for 30 seconds; wire includes at least one abutment tooth on either side (TPD4 Reference, p829).",
            "Functions of a trauma splint: immobilize the loose tooth, hold repositioned teeth in alignment, protect damaged tissue from occlusal forces (TOP Reference, p528).",
            "IADT: short-term, passive, flexible splints; stainless steel wire up to 0.4 mm diameter; keep composite away from gingiva and proximal areas (IADT Guideline 1, p13)."
        ],
        "clinical_pearl": "A trauma splint should let the tooth move a little: physiological micro-movement helps the periodontal ligament heal and reduces ankylosis, which is why modern splints are thin flexible wires bonded on the labial surface for weeks, not rigid arch bars for months.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Short Note (5 Marks):** Write a note on splinting. (Questionnaire item 7, *TPD4 Reference, p833*.)
* **Short Note (5 Marks):** Procedure for composite (wire-composite) splinting.
* **Brief Answers (2 Marks each):** (1) Define a splint; (2) Two contraindications of splinting; (3) What is a SVED splint? (4) IADT wire diameter; (5) Etching time for a composite splint.

### Formal Verbatim Definition
> **Splint:** "a rigid or flexible device that maintains in position a displaced or movable part; also used to keep in place and protect an injured part". *(TPD4 Reference, p828)*"""
            },
            {
                "title": "2. Classification of Splints",
                "content": """### Ross, Wiesgold and Wright (1968) *(TPD4 Reference, p829)*
* **Temporary stabilization:** removable extracoronal splints; fixed extracoronal splints; intracoronal splints; etched metal resin-bonded splints.
* **Provisional stabilization:** acrylic splints; metal-band-and-acrylic splints.
* **Long-term stabilization:** removable splints; fixed splints; combination removable and fixed splints.

### Grant (1988) *(TPD4 Reference, p829)*
* **Temporary**
  * External (extracoronal): ligature splint; enamel bonding material; welded band splints; continuous splints; night guards.
  * Internal (intracoronal): acrylic splints; composite splints; acrylic full crown.
* **Provisional splinting:** stabilizes a permanently mobile dentition from initial tooth preparation until the dentition is periodontally stable enough for permanent restorations.
* **Permanent splints**
  * Removable (external): continuous clasp devices; swing lock devices; over denture.
  * Fixed internal: full coverage; 3/4 crowns and inlays; posts in root canals; horizontal pin splints.
  * Cast metal resin bonded FPD (Maryland splints).
  * Combined: partial dentures and splinted abutments; removable fixed splints; full or partial dentures on splinted roots; fixed bridges incorporated in partial dentures seated on posts and copings.
  * Endodontic.

### Trauma Splints *(TOP Reference, p528)*
**I. Fixed splints:** acid etch resin composite splint; orthodontic brackets and wire splint; interdental wiring; arch wire and acid etch resin composite splint; full arch vacuum molded acrylic splint. Simpler acid-etch resin splints, alone or reinforced with wire, avoid the trauma and delay of conventional splints; reinforced woven fibres embedded in composite (**plasma treated polyethylene ribbon**) are now used.
**II. Removable splint (SVED splint):** a removable acrylic appliance extending over the occlusal / incisal surface of the tooth, fixing and stabilizing it."""
            },
            {
                "title": "3. Rationale, Indications & Contraindications",
                "content": """### Biologic Rationale *(TPD4 Reference, p828)*
Rest; redistribution of forces; preservation of arch integrity; restoration of functional stability; psychological well-being.

### Clinical Rationale *(TPD4 Reference, p828)*
Occlusal therapy; effects of splinting; implant and treatment planning paradigm shift.

### Functions of Splinting after Trauma *(TOP Reference, p528)*
* Immobilize the loose tooth.
* Hold repositioned teeth in alignment.
* Protect the damaged tissue from occlusal forces.

### Indications *(TPD4 Reference, p828-829)*
1. Stabilize moderate-to-advanced tooth mobility that cannot be treated by any other means.
2. Stabilize teeth in secondary occlusal trauma.
3. Stabilize teeth when increased mobility interferes with mastication and comfort.
4. Prevent tipping or drifting of teeth.
5. Stabilize teeth following orthodontic movement.
6. Create adequate occlusal stability when replacing missing teeth.
7. Prevent extrusion of unopposed teeth.
8. Stabilize teeth following acute trauma.

### Contraindications *(TPD4 Reference, p829)*
1. Moderate-to-severe increased mobility in the presence of periodontal inflammation and/or primary occlusal trauma.
2. Prior occlusal adjustment has not been done on teeth with occlusal interference and trauma.
3. Insufficient numbers of immobile teeth to stabilize the mobile teeth.
4. Inadequate oral hygiene maintenance."""
            },
            {
                "title": "4. Step-by-Step Procedure for Composite Splinting",
                "content": """### Procedure *(TPD4 Reference, p829, flowchart)*
1. The teeth to be splinted are **repositioned** together with crowns of adjacent teeth, which act as support for the splint.
2. An **orthodontic wire** of the desired gauge is selected and the required length fabricated so that it includes **at least one abutment tooth on either side**.
3. The **middle 1/3rd of the crown** is etched with **37% phosphoric acid for 30 seconds**, followed by bonding agent.
4. A **small blob of composite** is placed on the bonded area; the wire is placed on the composite and cured. Curing starts from **one end to the other**, and the **tooth to be splinted is cured last**.
5. Composite resin can be added to ensure the wire is secured and cured.

### Guideline Specifications *(IADT Guideline 1, p13; IADT Guideline 2, p5)*
* Short-term, **passive and flexible** splints for luxated, avulsed and root-fractured teeth; for alveolar fractures splinting immobilizes the bone segment.
* Physiological stabilization with **stainless steel wire up to 0.4 mm (0.016 inch)**; or **nylon fishing line 0.13-0.25 mm**.
* Keep composite and bonding agents **away from the gingiva and proximal areas** (plaque retention, secondary infection).
* Place on the **labial surfaces** to avoid occlusal interference and allow palatal access for endodontics.
* On removal the tooth may be mobile; an additional week only if the opposing teeth would traumatize it or it cannot stay in position."""
            },
            {
                "title": "5. Splinting Durations by Injury",
                "content": """| Injury | TPD4 Reference | TOP Reference | IADT Guideline |
| :--- | :--- | :--- | :--- |
| Subluxation | 10 days (p818) | Only if marked loosening (p529) | Up to 2 weeks, only if needed (Table 10) |
| Extrusion | 2-3 weeks (p821) | 2-3 weeks (p529) | 2 weeks; +4 weeks with bone breakdown (Table 11) |
| Lateral luxation | 2 weeks; 6-8 weeks with marginal bone breakdown (p821) | 2-3 weeks; 4-8 weeks with alveolar fracture (p529) | 4 weeks (Table 12) |
| Intrusion | 2-3 weeks after normal position (p820) | - | 4 weeks after surgical repositioning (Table 13) |
| Root fracture | 2-3 months, rigid (p817) | 2-3 months (p528) | 4 weeks; cervical up to 4 months (Table 7) |
| Alveolar fracture | - | - | 4 weeks (Table 8) |
| Avulsion | - | 10-14 days (Table 10.11) | 2 weeks; rigid 4 weeks with alveolar / jaw fracture (IADT 2) |"""
            },
            {
                "title": "6. High-Yield Viva Pearls & Rapid Review",
                "content": """* **37% phosphoric acid, 30 seconds, middle third** of the crown *(TPD4 p829)*.
* **At least one abutment tooth on either side** *(TPD4 p829)*.
* **Cure the injured tooth last** *(TPD4 p829)*.
* **0.4 mm wire / 0.13-0.25 mm nylon** *(IADT)*.
* **SVED splint** = removable acrylic splint over the incisal surface *(TOP p528)*.
* **Catch question:** why flexible? Slight mobility and function promote PDL and pulp healing *(IADT 2, p5)*."""
            },
            {
                "title": "7. Must-Draw Diagram: Wire-Composite Splint",
                "content": """Draw the **labial view of maxillary incisors** (13 to 23) with a **thin wire** bonded by **composite blobs on the middle third** of each crown, the injured central marked, **one abutment on either side**, composite kept away from the gingiva and contacts. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Rigid versus Flexible Splint",
                "headers": ["Feature", "Rigid", "Flexible (passive)"],
                "rows": [
                    ["Use", "Root fracture (TPD4), alveolar / jaw fracture", "Luxation, avulsion, root fracture (IADT)"],
                    ["Material", "Arch bar, heavy wire, acrylic", "Wire up to 0.4 mm, nylon line, fibre ribbon"],
                    ["Healing", "Risk of ankylosis", "Micro-movement aids PDL healing"]
                ]
            }
        ],
        "must_draw": "Labial view of maxillary incisors with a thin wire bonded by composite on the middle third of each crown, one abutment tooth on either side, composite clear of gingiva and contacts.",
        "viva_questions": [
            "Define a splint. (Answer: A rigid or flexible device that maintains in position a displaced or movable part; also keeps in place and protects an injured part [TPD4 p828].)",
            "Give the biologic rationale for splinting. (Answer: Rest, redistribution of forces, arch integrity, functional stability, psychological well-being [TPD4 p828].)",
            "Name two contraindications of splinting. (Answer: Mobility with periodontal inflammation; insufficient immobile teeth; poor oral hygiene [TPD4 p829].)",
            "Who classified splints in 1968? (Answer: Ross, Wiesgold and Wright [TPD4 p829].)",
            "What are Maryland splints? (Answer: Cast metal resin bonded FPDs used as permanent splints [TPD4 p829].)",
            "Which area of the crown is etched for a composite splint and for how long? (Answer: Middle 1/3rd, 37 percent phosphoric acid for 30 seconds [TPD4 p829].)",
            "Which tooth is cured last in a composite splint? (Answer: The tooth to be splinted [TPD4 p829].)",
            "Three functions of a trauma splint? (Answer: Immobilize, hold alignment, protect from occlusal forces [TOP p528].)",
            "What is a SVED splint? (Answer: Removable acrylic splint extending over the incisal surface [TOP p528].)",
            "Which fibre reinforcement is used in modern splints? (Answer: Plasma treated polyethylene ribbon in composite [TOP p528].)",
            "Maximum wire diameter for an IADT flexible splint? (Answer: 0.4 mm (0.016 inch) [IADT 1, p13].)",
            "Why is the splint placed labially? (Answer: Avoids occlusal interference and allows palatal access for endodontics [IADT 2, p5].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 7: PRIMARY DENTITION
    # ------------------------------------------------------------------
    {
        "id": "surg_ch63_primary_dentition_trauma",
        "title": "Trauma to the Primary Dentition, Effects on the Developing Dentition, Sequelae and Prevention",
        "badge": "15-Mark Essay Model",
        "category": "Oral Surgery and Trauma",
        "reading_time": "17 min read",
        "key_points": [
            "Injuries to the primary dentition affect an estimated 30 percent of preschool children; treatment is dictated by concern for the safety of the permanent successor (TPD4 Reference, p829).",
            "Most serious primary injuries for the successor: intrusion, avulsion (52 percent), extrusion and subluxation (each 34 percent) (TPD4 Reference, p829).",
            "Primary intrusion: less than three-quarters of the crown intruded - allow re-eruption, usually in 2 to 4 months; more than three-quarters may need extraction (TPD4 Reference, p830).",
            "Avulsed primary teeth are not reimplanted; if the tooth is not found take a chest radiograph (TOP) or refer to an emergency room (IADT) (TPD4 Reference, p830; TOP Reference, p525; IADT Guideline 3, Table 12).",
            "IADT 2020: immediate extraction of an intruded primary tooth displaced toward the germ is no longer advised; spontaneous re-eruption usually within 6 months (IADT Guideline 3, p2; Table 11).",
            "Effects on successors: white or yellow-brown discoloration (23 percent), with circular hypoplasia (12 percent), crown dilaceration, odontoma-like malformation, root duplication, root angulation, arrest of root formation (2 percent), sequestration, eruption disturbance (TPD4 Reference, p830-831).",
            "Primary prevention (Welbury and Murray 1990): general measures, early treatment of large overjet, mouthguards in sports (TOP Reference, p532)."
        ],
        "clinical_pearl": "With a primary incisor injury you are treating two teeth - the one you can see and the successor you cannot - so the safest choice is usually the least invasive one that removes pain and any risk of aspiration, while warning the parents early about possible defects in the permanent tooth.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Principles",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Describe trauma to the primary dentition and its management. (Questionnaire item 9, *TPD4 Reference, p833*.)
* **Short Notes (5 Marks each):** (a) Effects of trauma to primary teeth on the developing permanent dentition; (b) Management of an intruded primary incisor; (c) Sequelae of dental injuries; (d) Prevention of dental injuries.
* **Brief Answers (2 Marks each):** (1) Why are avulsed primary teeth not replanted? (2) What is root duplication? (3) Colour change meaning in a traumatized primary tooth (black versus yellow); (4) Frequency of enamel discoloration after primary trauma; (5) Who classified prevention into primary and secondary?

### Principles *(TPD4 Reference, p829-830)*
* Young children are unstable on their feet as they start to walk and then run; the roots of primary teeth are in close relationship to the developing successors, so an acute impact is easily transmitted.
* Treatment should first relieve pain or discomfort and then restore, keeping the prognosis of the successor foremost; cooperation is the main problem; it may be necessary to advise analgesia, soft diet and oral hygiene and review the following week, especially if this is the child's first dental experience.

### TOP Principles *(TOP Reference, p523)*
* Never rely on the patient's assessment of the damage; it may be necessary to postpone radiographs and definitive treatment until the soft tissue bruise heals and the child calms down; examine for loose and cracked fragments, trauma to opposing teeth and pulp exposure; correlate the extent of injury with the remaining expected life span of the tooth.

### IADT Principles *(IADT Guideline 3, p1-2, p13)*
* Minimize anxiety; **knee-to-knee examination**; structured history; photographs.
* **Observation** is often the most appropriate emergency option unless there is risk of **aspiration, ingestion or occlusal interference**.
* Options that maintain the primary dentition are the priority where cooperation allows; avoid extractions at the acute visit where possible (dental anxiety).
* **Rapid referral within several days** to a child-oriented team for crown and crown-root fractures involving pulp, root fractures and luxations.
* Splinting is used for alveolar fractures, occasionally root fractures and lateral luxations.
* Analgesics: **ibuprofen and/or acetaminophen (paracetamol)**.
* No evidence for systemic antibiotics in luxation injuries; **tetanus booster** may be required if contamination - refer within **48 hours** if in doubt.
* **Homecare:** soft brush or cotton swab with **alcohol-free chlorhexidine 0.12%** (tables: 0.1-0.2%) applied topically **twice a day for one week**.
* Root canal treatment is not indicated for discolored teeth unless there are signs of infection; discoloration may fade over weeks or months.
* Document that parents were informed of possible complications to the permanent teeth, especially after **intrusion, avulsion and alveolar fractures**."""
            },
            {
                "title": "2. Effects of Traumatic Injuries on the Developing Dentition",
                "content": """### Classification of Deviations *(TPD4 Reference, p830-831)*
1. White or yellow-brown discoloration of enamel.
2. White or yellow-brown discoloration of enamel with circular enamel hypoplasia.
3. Crown dilaceration.
4. Odontoma-like malformation.
5. Root duplication.
6. Vestibular root angulation.
7. Lateral root angulation or dilaceration.
8. Partial or complete arrest of root formation.
9. Sequestration of permanent tooth germs.
10. Disturbance in eruption.

### Description *(TPD4 Reference, p831)*
| Disturbance | Features | Frequency / mechanism |
| :--- | :--- | :--- |
| **White or yellow-brown discoloration** | Sharply demarcated stained enamel opacities, mostly on the facial surface; small spots to large fields; not seen on radiographs before eruption - diagnosed clinically | **23 percent** after primary trauma, commonly maxillary incisors |
| **Discoloration with circular enamel hypoplasia** | More severe; a **narrow horizontal groove encircles the crown cervically** to the discoloured area | **12 percent**; displaced primary tooth traumatizes tissue adjacent to the germ and odontogenic epithelium |
| **Crown dilaceration** | Traumatic **nonaxial displacement** of already formed hard tissue relative to the developing soft tissue | - |
| **Odontoma-like malformation** | Conglomerate of hard tissue like a complex odontoma or separate tooth elements | After intrusive luxation or avulsion |
| **Root duplication** | Two separate roots | Rare, after intrusion; **traumatic division of the cervical loop** |
| **Vestibular root angulation** | Marked curvature confined to the root; tooth usually impacted, crown palpable in the labial sulcus; thickened cementum at the angulation without acute changes | Incisor obstacle forces labial eruption while HERS stays in place |
| **Lateral root angulation** | Mesial or distal bending confined to the root | Most **erupt spontaneously** |
| **Partial or complete arrest of root formation** | Some impacted, others with inadequate support; a **calciotraumatic line** separates hard tissue formed before and after injury | **2 percent** of permanent teeth after avulsion of primary incisors; direct HERS injury |
| **Sequestration of permanent germs** | Infection complicating jaw fracture healing | - |
| **Eruption disturbances** | Abnormal connective tissue over the germ; eruption delayed after premature loss of a primary incisor; early loss causes **ectopic eruption** (lack of guidance) | - |"""
            },
            {
                "title": "3. Sequelae of Dental Injuries",
                "content": """### Sequelae *(TOP Reference, p529)*
**A. Primary teeth:** failure to continue eruption; colour change; infection, abscess; loss of space in the arch; ankylosis; injury to the developing permanent tooth (enamel hypoplasia, crown dilaceration, odontoma-like malformation, sequestration of the germ, eruption disturbances); abnormal exfoliation; resorption of root.

**B. Permanent teeth:** colour change; infection and abscess; loss of space; ankylosis; resorption of the root; abnormal root development.

**C. Pathologic sequelae:** pulpal hyperemia; pulpal hemorrhage; calcific metamorphosis of the pulp; pulp necrosis; internal resorption; external resorption; replacement resorption.

### Unfavourable Outcomes in Primary Teeth *(IADT Guideline 3, Tables 1-12)*
Symptoms; crown discoloration; signs of pulp necrosis and infection (sinus tract, gingival swelling, abscess, increased mobility, **persistent dark grey discoloration** with one or more signs of root canal infection); no further root development; ankylosis; negative impact on the development or eruption of the successor. **Favourable:** normal colour or **transient red / grey or yellow discoloration and pulp canal obliteration**."""
            },
            {
                "title": "4. Management of Primary Tooth Injuries",
                "content": """| Injury | TPD4 Reference (p830) | TOP Reference (p523-526, Table 10.10) | IADT Guideline 3 (Tables 1-12) |
| :--- | :--- | :--- | :--- |
| **Enamel infraction / fracture** | Infraction: no treatment; enamel fracture: composite, selective grinding | Generally no treatment; smoothen rough edges and **apply fluoride**; slight incisal recontouring; acid etch composite; open faced SSC or **strip crown** if considerable loss; 6-monthly checks (**Tahmassebi 1999**: enamel injuries often accompany luxations); may need extraction for internal resorption | Smooth sharp edges; no radiographs; no follow-up needed |
| **Enamel-dentin fracture** | Ca(OH)2 and restoration | Radiographs mandatory; Ca(OH)2 or **glass ionomer** lining, then composite; if bonding not possible, preformed polycarboxylate, composite or esthetic crown; 6-monthly visits | Cover dentin with glass ionomer or composite; follow up 6-8 weeks |
| **Crown fracture with pulp exposure** | **Pulpotomy**; if root resorption advanced - extraction | Radiograph a must; pulp capping **not recommended** (high failure); **pulpectomy with ZOE or Vitapex provided three-fourth of the root is present**; or extraction with prosthetic replacement; Table: formocresol pulpotomy, pulpectomy if devital; open faced SSC, composite, strip crown | **Partial pulpotomy**: non-setting Ca(OH)2 paste covered by glass ionomer then composite; **cervical pulpotomy** for large exposures; often no treatment if rapid referral possible; follow up 1 week, 6-8 weeks, 1 year |
| **Crown-root fracture** | - | - | Remove loose fragment; Option A: restorable - glass ionomer, or pulpotomy / RCT if pulp exposed; Option B: unrestorable - extract loose fragments leaving firm root fragments, or extract whole tooth |
| **Root fracture** | Unusual (short roots); **apical third best prognosis** - keep if incisal segment stable (stays vital, resorbs normally); **middle third very mobile - extract**, avoiding the bud; an infrabony vital root tip may be left and monitored | Apical third best; stable coronal segment monitored; middle third mobile - extraction; **communicating with gingival margin - poor prognosis, extract**; never chase an apical fragment unless easily grasped with forceps | Not displaced - no treatment; displaced, not too mobile - leave to reposition; displaced, mobile, interfering: **Option A** extract coronal fragment only (apical left to resorb); **Option B** reposition and **flexible splint 4 weeks** |
| **Concussion / luxation** | Slight luxation, not at risk of coming out - leave, soft diet, hygiene; palatal luxation - reposition and splint **only if displacement less than 2 mm**; **more than 2 mm - extraction** may be better | Slight (no occlusal interference) - leave; tongue pressure repositions a palatal tooth; palatal luxation - gently reposition and splint if necessary; **no improvement in 2-4 weeks - extract**; **buccal displacement** tips the root toward the successor - extract | Concussion and subluxation: no treatment, observation; follow up 1 week, 6-8 weeks |
| **Lateral luxation** | (as above) | (as above) | Minimal interference - spontaneous repositioning, usually **within 6 months**; severe: **Option A** extract if risk of ingestion or aspiration; **Option B** reposition and splint **4 weeks** |
| **Intrusion** | If not obstructing the successor, allow to erupt; if obstructing, extract; **less than three-quarters of crown intruded - re-erupt, normally within 2 to 4 months**; more than three-quarters may cause pain and need extraction | Radiographs locate the tooth and check the crypt; impinging on the bud - extract; otherwise **wait and watch**: re-erupts **within 6 months**; no movement after **6 to 12 months - suspect ankylosis, extract**; swelling, abscess, necrosis during re-eruption - extract | Allow spontaneous repositioning **irrespective of direction**; improvement usually **within 6 months**, sometimes up to **1 year**; rapid referral; follow-up at 6 years of age for severe intrusion. Apex toward labial plate - image **foreshortened**; toward the germ - **elongated** |
| **Extrusion** | Usually interferes with occlusion - **extraction often indicated** | Survival depends on less force (occlusion); slight - leave and monitor; severe - lost vitality, extract | Not interfering - let it reposition; **excessively mobile or extruded more than 3 mm - extract** under LA |
| **Displacement (general)** | Most frequent primary injury (Andreasen); because of fear of damage some recommend extracting all displaced primary teeth (**McTigue**), others retain them until need arises (**Andreasen and Andreasen**); **Hardings**: teeth that cannot be repositioned or interfere with occlusion should be removed | Most frequent (resilient bone, short roots); very mobile teeth not retained (**danger of aspiration**) | Previous advice to extract an intruded tooth displaced toward the germ is **no longer advised** |
| **Avulsion** | Maxillary centrals most often (Andreasen); locate the entire tooth to rule out intrusion or displacement into soft tissue; check crown and root complete; **not reimplanted** - pulp necrosis, infection, damage to the successor | Locate the tooth; if not found, **chest X-ray** to rule out airway; not replanted (damage to bud, ankylosis disturbs exfoliation); replacement prosthesis; Table: space maintainer if required | **Should not be replanted**; radiograph essential to ensure not intruded; if not found refer to an **emergency room**, especially with respiratory symptoms; follow up 6-8 weeks and at 6 years |
| **Alveolar fracture** | - | - | Reposition mobile or interfering segment under LA; **flexible splint 4 weeks**; follow up 1 week, 4 weeks (splint removal), 8 weeks, 1 year, 6 years |

### Case Reports on Primary Teeth *(TPD4 Reference, p832)*
| Report | What was done |
| :--- | :--- |
| **Kambalimath et al (2015)** | Avulsed primary canine, 7-year-old: extraoral intentional Metapex pulpectomy, reimplantation and splinting; review at 7 and 21 days confirmed the immobilization |
| **Acharya et al (2017)** | 3-year-old: avulsed primary left lateral incisor, displaced primary right lateral and central incisors and fractured alveolar bone; reimplantation and **semirigid splinting** |
| **Kapur et al (2014)** | 3-year-old: avulsed primary central incisor; pulpectomy, then reimplantation with a multiflex wire and composite splint |
| **Shanmugam HV et al (2011)** | 4-year-old girl: **surgical repositioning** as an alternative treatment for an intruded primary tooth |

**Answer: do not replant an avulsed primary tooth.** The text says avulsed primary teeth are not reimplanted *(p830)* and that reimplantation is contraindicated *(p833)*, while the research box reports three replanted cases. In the exam answer "not replanted", as `TOP Reference` and the IADT guideline also say, and mention the case reports as isolated exceptions.

### Treatment Modalities for a Traumatized Primary Incisor (Table 10.10) *(TOP Reference, p530)*
| Trauma present | Pulp treatment | Restoration |
| :--- | :--- | :--- |
| Enamel only | Observation; note any colour change | Smoothen rough edges; apply fluoride |
| Enamel and dentin only | Calcium hydroxide or glass ionomer lining; note any colour change | Acid etch composite resin, open faced stainless steel crown, celluloid crown, polycarbonate crown |
| Enamel, dentin and pulp | Formocresol pulpotomy; pulpectomy (if devital or irreversible pulpitis) | Open faced stainless steel crown, composite resin, strip crown |
| Root fracture | Observation, extraction, splinting | Space maintainer if required |
| Avulsion | None | Space maintainer if required |
| Displacement | Observation, reposition, extraction | Immobilization; space maintainer if required |
| Concussion / intrusion | Observe for colour change, wait to re-erupt; **if it turns black - non-vital pulp - pulpectomy**; **if it turns yellow - calcific pulp - observe** | - |"""
            },
            {
                "title": "5. Prevention of Dental Injuries",
                "content": """### Prevention *(TOP Reference, p532)*
According to **Welbury and Murray (1990)** prevention can be primary or secondary.

**Primary prevention**
1. General measures and educational programmes: never leave a child alone at home; always stay with the child near water; protect pools and ponds; gates at the top and bottom of stairs until the child can navigate steps; sturdy screens and guards on windows; always use a seat belt in the car; awareness programmes for parents and the public.
2. **Early treatment of large overjet.**
3. **Provision of mouthguards in sports.**

**Secondary prevention**
Prompt intervention after accidental damage reduces the complications of trauma; careful and timely treatment from an accurate diagnosis offsets most effects; untreated injuries can cause defects of developing teeth and jaws and poor esthetics with low self-esteem.

### IADT *(IADT Guideline 3, p2)*
Dental and facial trauma can be intentional; check that the history matches the injuries and refer per local protocols if abuse is suspected."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Rapid Review",
                "content": """* **30 percent** of preschool children (TPD4); **22.7 percent** world prevalence (IADT).
* **52 percent** avulsion / intrusion, **34 percent** extrusion and subluxation affect the successor most *(TPD4 p829)*.
* **Three-quarters of the crown:** intrusion threshold; re-eruption 2-4 months (TPD4) / within 6 months (TOP, IADT).
* **2 mm:** palatal luxation limit for repositioning (TPD4); **3 mm:** extrusion limit for extraction (IADT).
* **23 / 12 / 2 percent:** discoloration, discoloration with hypoplasia, root arrest *(TPD4 p831)*.
* **Black = necrotic, pulpectomy; yellow = calcific, observe** *(TOP Table 10.10)*.
* **Catch question:** most important reason not to replant a primary tooth? To avoid aspiration (medical emergency) *(IADT 3, p13)*.
* **Catch question:** root duplication results from division of which structure? The cervical loop *(TPD4 p831)*."""
            },
            {
                "title": "7. Must-Draw Diagram: Primary Incisor and Successor Germ",
                "content": """Draw a **primary maxillary incisor** with its **permanent successor germ palatal and apical** to it; show (A) **intrusion with the apex displaced labially** (away from the germ - allow re-eruption) and (B) **apex displaced into the germ**, with arrows to the possible defects (enamel opacity, circular hypoplasia, dilaceration). View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Primary versus Permanent Avulsion",
                "headers": ["Feature", "Primary tooth", "Permanent tooth"],
                "rows": [
                    ["Replant?", "Never", "Yes, ideally immediately"],
                    ["Reason", "Aspiration risk, damage to successor, necrosis", "Preserve tooth and alveolar bone"],
                    ["If tooth not found", "Chest X-ray / emergency room", "Search, storage medium"],
                    ["Follow-up", "Eruption of successor at 6 years", "Splint 2 weeks, RCT, 5 years"]
                ]
            }
        ],
        "must_draw": "Primary maxillary incisor with its successor germ palatal and apical; intrusion with apex displaced labially versus into the germ, with arrows to possible successor defects (opacity, circular hypoplasia, dilaceration).",
        "viva_questions": [
            "What percentage of preschool children have primary tooth injuries? (Answer: 30 percent [TPD4 p829].)",
            "Which primary injuries most damage the successor? (Answer: Intrusion, avulsion (52 percent), extrusion and subluxation (34 percent each) [TPD4 p829].)",
            "How is an intruded primary incisor managed? (Answer: Allow re-eruption if less than three-quarters intruded and not obstructing the successor; else extract [TPD4 p830].)",
            "When should an intruded primary tooth re-erupt? (Answer: 2 to 4 months [TPD4 p830]; within 6 months [TOP p525; IADT 3, Table 11].)",
            "What does IADT now say about immediate extraction of a primary tooth intruded toward the germ? (Answer: No longer advised [IADT 3, p2].)",
            "Why are avulsed primary teeth not replanted? (Answer: Necrosis, infection, damage to the successor; most importantly to avoid aspiration [TPD4 p830; IADT 3, p13].)",
            "Has replantation of primary teeth ever been reported? (Answer: Yes, isolated case reports - Kapur 2014, Kambalimath 2015, Acharya 2017 [TPD4 p832]; the text still calls it contraindicated [TPD4 p833].)",
            "What if an avulsed primary tooth cannot be found? (Answer: Chest X-ray to rule out airway [TOP p525]; refer to emergency room [IADT 3, Table 12].)",
            "Management of a palatally luxated primary incisor displaced 1 mm? (Answer: Gently reposition and splint, as displacement is less than 2 mm [TPD4 p830].)",
            "Treatment of complicated crown fracture in a primary incisor per TOP? (Answer: Pulpectomy with ZOE or Vitapex if three-fourth of the root is present [TOP p523].)",
            "A traumatized primary incisor turns yellow - what does it mean? (Answer: Calcific pulp; observe [TOP p530].)",
            "What is the frequency of white or yellow-brown enamel discoloration after primary trauma? (Answer: 23 percent [TPD4 p831].)",
            "What is circular enamel hypoplasia? (Answer: A narrow horizontal groove encircling the crown cervically to the discoloured area, 12 percent [TPD4 p831].)",
            "What causes root duplication? (Answer: Traumatic division of the cervical loop after intrusion [TPD4 p831].)",
            "What is a calciotraumatic line? (Answer: Line separating hard tissue formed before and after injury in arrested root formation [TPD4 p831].)",
            "Who described primary and secondary prevention of dental injuries? (Answer: Welbury and Murray, 1990 [TOP p532].)",
            "Which chlorhexidine regimen does IADT advise after primary injuries? (Answer: Alcohol-free 0.1-0.2 percent applied twice a day for 1 week [IADT 3, tables].)"
        ]
    }
]
