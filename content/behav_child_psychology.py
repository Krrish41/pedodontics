# -*- coding: utf-8 -*-
"""
Pedodontics Pro - Section 5: Behavioral Pedodontics
Chapter 18: Child Psychology
Sources: TPD4 Reference (4th edition) Ch 18 (PDF p217-232), merged with TOP Reference 4.1
(PDF p128-136) and TOP appendix item 8, Comparison of psychological theories (PDF p737).
The 3rd edition (TPD Reference, PDF p182-199) has the same clinical content.

Essay topics:

1. Child Psychology: Definitions, Aims, Classification of Theories and Approaches
2. Freud's Psychoanalytic (Psychosexual) Theory
3. Erikson's Psychosocial Theory (Theory of Developmental Tasks)
4. Piaget's Theory of Cognitive Development
5. Learning Theories: Classical Conditioning, Operant Conditioning and Social Learning
6. Maslow's Hierarchy of Needs, Mahler's Theory and Comparison of Psychological Theories
"""

CHAPTERS = [
    # ------------------------------------------------------------------
    # TOPIC 1: DEFINITIONS, AIMS, CLASSIFICATION, APPROACHES
    # ------------------------------------------------------------------
    {
        "id": "behav_ch18_definitions_theories",
        "title": "Child Psychology: Definitions, Aims, Classification of Theories and Approaches",
        "badge": "Short Note Model",
        "category": "Behaviour Management",
        "reading_time": "9 min read",
        "key_points": [
            "Child psychology: the science that deals with the mental power or an interaction through (TPD4) / between (TOP) the conscious and subconscious element in a child (TPD4 Reference, p217; TOP Reference, p128).",
            "Theories are classified into two groups: psychodynamic (Freud 1905, Piaget 1952, Erikson 1963) and theories of learning and development of behavior (Pavlov 1927, Skinner 1938, Maslow 1954, Bandura 1963) (TPD4 Reference, p218).",
            "TOP names the second group 'Behavioural theories' and lists Maslow, Bandura, Pavlov and Skinner (TOP Reference, p129).",
            "Behaviour management (Wright, 1975): the means by which the dental health team effectively and efficiently performs treatment for a child and simultaneously instills a positive dental attitude in the child (TOP Reference, p128).",
            "Seven approaches in psychology: biological, behavioral, cognitive, cross-cultural, evolutionary, humanistic, psychodynamic (TPD4 Reference, p218-219).",
            "History: Darwin (adjustment), Mendel (genetics), Pavlov (conditioned response), Watson (emotional conditioning in infants), Freud (TPD4 Reference, p217)."
        ],
        "clinical_pearl": "The dentist who treats children is a parent surrogate (TOP p128): knowing what a child of each age fears, understands and needs is what lets you talk at the child's level instead of fighting the child.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Short Notes (5 Marks):** Define child psychology and give its aims. (Textbook questionnaire item 1, *TPD4 Reference, p232*.)
* **Short Notes (5 Marks):** Classify theories of child psychology. (Item 2, *TPD4 p232*.)
* **Short Notes (5 Marks):** Importance of child psychology in pediatric dentistry. (*TOP Reference, p128*.)
* **Brief Answers (2 Marks each):** (1) Define behaviour management (Wright); (2) Define behaviour; (3) Name the psychodynamic theories with their authors and years; (4) Name the learning theories with their authors and years; (5) What is the humanistic perspective?

### Definitions (quote word for word)
> **Psychology (TPD4):** "Is the science dealing with human mature function and phenomenon of his soul in the main." *(TPD4 Reference, p217)*

> **Psychology (TOP):** "is the science dealing with human nature, function and phenomenon of his soul in the main." *(TOP Reference, p128)*

> **Child psychology (TPD4):** "Is the science that deals with the mental power or an interaction through the conscious and subconscious element in a child." *(TPD4 Reference, p217)*

> **Child psychology (TOP):** "is the science that deals with the mental power or an interaction between the conscious and subconscious element in a child." *(TOP Reference, p128)*

> **Emotion (TOP):** "An effective state of consciousness in which joy, sorrow, fear, hate or the likes are expressed." / "A feeling or mood manifesting into motor or glandular activity." *(TOP Reference, p128)*

> **Behaviour (TOP):** "is any change observed in the functioning of the organism." *(TOP Reference, p128)*

> **Behaviour management (Wright, 1975):** "The means by which dental health team effectively and efficiently performs treatment for a child and simultaneously instills a positive dental attitude in the child." It "can also be considered as an attempt to alter the child's behaviour and emotion in a beneficial manner according to the laws of society." *(TOP Reference, p128)*

[NOTE] The two books differ by one word in each definition ("mature" vs "nature"; "through" vs "between"). Both are quoted as printed.

### Why Study Child Psychology *(TPD4 Reference, p217)*
* Provides background about children's behavior and psychological growth under a variety of environmental conditions; psychological scales for appraising developmental status; norms of growth for comparison; understanding of learning, motivation, maturation and socialization; general principles to evaluate new trends and fads in child care; practical suggestions for guiding psychological growth.
* Knowing the developmental tasks and behavior of an age group equips the dentist with the knowledge of the fear and needs of the child at that age, and to detect deviations that may interfere with treatment - development viewed in **psychologic, social, cognitive and physical** parameters.

### History *(TPD4 Reference, p217)*
* **Darwin** (19th century, natural evolution): importance of adjustment to survival - ground work for **psychological adjustment**.
* **Mendel:** genetics influenced the study of children.
* **Pavlov:** experimental technique of the **conditioned response**.
* **Watson:** emotional conditioning in infants - treatise on the psychological care of infants.
* **Freud:** from then on a major influence in understanding psychology."""
            },
            {
                "title": "2. Aims and Importance of Child Psychology",
                "content": """### Aims of Child Psychology *(TPD4 Reference, p217)*
Knowledge of child psychology will help us to:

1. Understand the child better and therefore deal with him more effectively and efficiently.
2. Better planning and interaction between treatment plan.
3. Identify the problems of psychosomatic origin.
4. Train the child so that he understands his own oral hygiene.
5. Help modify the child's developmental process.

### Importance of Child Psychology *(TOP Reference, p128)*
1. To understand the child better.
2. To know the problem of psychological origin.
3. To deliver dental services in a meaningful and effective manner.
4. To establish effective communication with the child and the parent.
5. To gain confidence of the child and of the parent.
6. To teach the child and the parents importance of primary and preventive care.
7. To have a better treatment planning and interaction with other discipline.
8. To produce a comfortable environment for the dental team to work on the patient.

### Introduction *(TOP Reference, p128)*
Psychological development is a dynamic process which begins at birth and proceeds in an ascending order through sequential stages, governed by **genetic, familial, cultural, interpersonal and interpsychic** factors. The dentist is a **parent surrogate** and can discharge certain aspects of parent care, as do the physician and the teacher."""
            },
            {
                "title": "3. Classification of Theories of Child Psychology",
                "content": """No one theory accounts for the intricate matrix of psychology, but integrated together they throw light on the child's developmental status *(TPD4 Reference, p217-218)*.

| Group | Theory | Author (year) - TPD4 p218 |
| :--- | :--- | :--- |
| **1. Psychodynamic theories** | Psychosexual / Psychoanalytic theory | Sigmund Freud (1905) |
| | Cognitive theory | Jean Piaget (1952) |
| | Psychosocial theory / Model of personality development | Erik Erikson (1963) |
| **2. Theories of learning and development of behavior** | Classical conditioning | Ivan Pavlov (1927) |
| | Operant conditioning | BF Skinner (1938) |
| | Hierarchy of needs | Abraham Maslow (1954) |
| | Social learning theory | Albert Bandura (1963) |

**TOP version (p129):** I. Psychodynamic theories - psychosexual (Freud), psychosocial (Eric Erickson), cognitive (Piaget); II. **Behavioural theories** - hierarchy of needs (Maslow), social learning (Bandura), classical conditioning (Pavlov), operant conditioning (Skinner). TOP also describes **Mahler's theory (1933)** of object relations (p132).

[NOTE] **Answer:** Erikson **1950** (Childhood and Society; second edition 1963), Maslow **1943** (book 1954). The books: Erikson's theory is dated **1963** in the classification (TPD4 p218, TOP p135) but "proposed by Erikson in **1950** in his book Childhood and Society" (TPD4 p223). Maslow is **1954** in the classification (TPD4 p218, TOP p135) but "given in **1943** ... in his paper A Theory of Human Motivation" (TPD4 p231)."""
            },
            {
                "title": "4. Approaches (Perspectives) in Psychology",
                "content": """An **approach** is a perspective (view) that involves certain assumptions (beliefs) about human behavior: the way they function, which aspects are worthy of study and what research methods are appropriate *(TPD4 Reference, p218)*.

| Perspective | What it is | Key point / names |
| :--- | :--- | :--- |
| **Biological** | Physical and biological bases of behavior (biological psychology) | Grown with advances in exploring the brain and nervous system |
| **Behavioral** | Learned behaviors - how behaviors are learned and reinforced | Dominated early 20th century; lost hold in the 1950s |
| **Cognitive** | Mental processes: memory, thinking, problem solving, language, decision-making | 1960s; Jean Piaget, Albert Bandura |
| **Cross-cultural** | Human behavior across cultures | How culture influences thinking and behavior |
| **Evolutionary** | How evolution (natural selection) explains physiological processes | Mental processes exist because they aid survival and reproduction |
| **Humanistic** | Role of motivation on thought and behavior | 1950s; Carl Rogers, Abraham Maslow; self-actualization |
| **Psychodynamic** | Unconscious mind, early childhood experiences, interpersonal relationships | Originated with Sigmund Freud |

*(TPD4 Reference, p218-219)*"""
            },
            {
                "title": "5. High-Yield Viva Pearls & Rapid Review",
                "content": """* Psychodynamic: **Freud 1905, Piaget 1952, Erikson 1963**; learning: **Pavlov 1927, Skinner 1938, Maslow 1954, Bandura 1963** *(TPD4 p218)*.
* **Wright (1975)** defined behaviour management *(TOP p128)*.
* **Mahler (1933)** - object relations theory, only in TOP *(TOP p132)*.
* **Humanistic** perspective: Carl Rogers and Maslow; **cognitive**: Piaget and Bandura *(TPD4 p218-219)*.
* **Catch question:** who prepared a treatise on the psychological care of infants? Watson, from his work on emotional conditioning *(TPD4 p217)*.
* **Catch question:** the dentist acts as whose surrogate? The parent's *(TOP p128)*."""
            },
            {
                "title": "6. Must-Draw Diagram: Classification Tree of Child Psychology Theories",
                "content": """Draw a **tree**: child psychology theories branching into **psychodynamic** (Freud 1905, Piaget 1952, Erikson 1963) and **learning / behavioural** (Pavlov 1927, Skinner 1938, Maslow 1954, Bandura 1963), with Mahler 1933 added from TOP. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Psychodynamic versus Learning Theories",
                "headers": ["Feature", "Psychodynamic theories", "Learning / behavioural theories"],
                "rows": [
                    ["Authors", "Freud, Piaget, Erikson", "Pavlov, Skinner, Maslow, Bandura"],
                    ["Explains", "Development through stages and inner forces", "Behavior as learned and reinforced"],
                    ["Dental use", "Age-appropriate communication and expectations", "Reinforcement, modeling, extinction of fear"]
                ]
            }
        ],
        "must_draw": "Classification tree of child psychology theories: psychodynamic (Freud 1905, Piaget 1952, Erikson 1963) and learning (Pavlov 1927, Skinner 1938, Maslow 1954, Bandura 1963), plus Mahler 1933 (TOP).",
        "viva_questions": [
            "Define child psychology. (Answer: The science that deals with the mental power or an interaction through the conscious and subconscious element in a child [TPD4 p217]; TOP says 'between' [TOP p128].)",
            "Define psychology. (Answer: The science dealing with human nature, function and phenomenon of his soul in the main [TOP p128]; TPD4 prints 'human mature function' [TPD4 p217].)",
            "Who defined behaviour management and how? (Answer: Wright 1975 - the means by which the dental health team effectively and efficiently performs treatment for a child and simultaneously instills a positive dental attitude [TOP p128].)",
            "Define behaviour. (Answer: Any change observed in the functioning of the organism [TOP p128].)",
            "Into what two groups are theories of child psychology classified? (Answer: Psychodynamic theories and theories of learning and development of behavior [TPD4 p218].)",
            "Name the psychodynamic theories. (Answer: Freud 1905 psychosexual, Piaget 1952 cognitive, Erikson 1963 psychosocial [TPD4 p218].)",
            "Name the learning theories. (Answer: Pavlov 1927, Skinner 1938, Maslow 1954, Bandura 1963 [TPD4 p218].)",
            "Give two aims of child psychology. (Answer: Understand the child better; identify problems of psychosomatic origin [TPD4 p217].)",
            "Which perspective emphasises self-actualization? (Answer: Humanistic - Carl Rogers and Maslow [TPD4 p219].)",
            "Which perspective did Piaget and Bandura influence? (Answer: Cognitive [TPD4 p218].)",
            "What did Darwin contribute to child psychology? (Answer: Importance of adjustment - ground work for psychological adjustment [TPD4 p217].)",
            "Which theory appears only in TOP? (Answer: Mahler's theory, 1933 [TOP p132].)",
            "What factors govern psychological development? (Answer: Genetic, familial, cultural, interpersonal and interpsychic [TOP p128].)",
            "What is an approach in psychology? (Answer: A perspective involving assumptions about human behavior, what is worth studying and which research methods suit [TPD4 p218].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 2: FREUD
    # ------------------------------------------------------------------
    {
        "id": "behav_ch18_freud",
        "title": "Freud's Psychoanalytic (Psychosexual) Theory",
        "badge": "15-Mark Essay Model",
        "category": "Behaviour Management",
        "reading_time": "14 min read",
        "key_points": [
            "Given in 1905 by Sigmund Freud, father of modern day psychiatry; method of free association (TPD4 Reference, p219).",
            "Mind as an iceberg: conscious (tip), preconscious (available memory), unconscious (largest, hidden source of motivations) (TPD4 Reference, p219).",
            "Psychic triad (tripartite structural model, 1923): id (pleasure principle), ego (reality principle), superego (conscience) (TPD4 Reference, p219-220).",
            "Ego develops out of the id in the 2nd to 6th month of life (TOP Reference, p129).",
            "Anxiety: the expression of discomfort as a result of conflict between the three components of the psychic structure (TOP Reference, p129).",
            "Stages (TPD4): oral 0-1.5 y, anal 1.5-3 y, urethral 3-4 y, phallic 4-5 y, latency 5 y-puberty, genital puberty onwards (TPD4 Reference, p220-222).",
            "Oedipus complex (boys), Electra complex (girls), castration anxiety and penis envy belong to the phallic stage (TPD4 Reference, p221; TOP Reference, p129, p131)."
        ],
        "clinical_pearl": "Freud's stages explain why the mouth matters so much to an infant and why a child fixated at the oral stage may later show habits like nail biting - the dentist sees the oral stage every day.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Explain the psychosexual theory by Freud and its dental applications. (Questionnaire item 3, *TPD4 Reference, p232*.)
* **Short Notes (5 Marks each):** (a) Psychic structure / psychic triad (*TOP p136*); (b) Oedipus complex (*TOP p136*); (c) Electra complex (*TOP p136*).
* **Brief Answers (2 Marks each):** (1) Phi and Psi neurons; (2) Archaic discharge; (3) Symptoms of oral fixation; (4) Anal-retentive personality; (5) Free association.

### Key Terms *(TPD4 Reference, p219-220)*
> **Free association:** "the person should say everything that comes to his mind regardless of how trivial and embarrassing it might be." *(TPD4 Reference, p219)*

> **Phi neuron** - concerned with condition of emotion; **Psi neuron** - concerned with storage of emotion. "When the emotions reach a certain level, a discharge is sparked off and this overdisplay of emotions is called **archaic discharge**." *(TPD4 Reference, p219)*

> **ID (TPD4):** "It is the most primitive part of a personality. It is the basic structure of personality, which serves as a reservoir of instincts. It is present at birth as impulse and strives for immediate pleasure and gratification." *(TPD4 Reference, p220)*

> **Superego (TPD4):** "That part of personality that is internalized representation of the values and morals of society as taught to the child by parents and others. It is essentially an individual conscience, and it judges whether the action is right or wrong." *(TPD4 Reference, p220)*

> **Ego (TPD4):** "It is the part of self, that is, concerned with overall functioning and organization of personality through its capacity to test reality and utilization of ego-defense mechanism and other functions like memory, language, and creativity." *(TPD4 Reference, p220)*

> **Anxiety (TOP, Freud):** "The expression of discomfort as a result of conflict between the three components of the psychic structure is defined as anxiety." *(TOP Reference, p129)*

### About the Theory *(TPD4 Reference, p219; TOP Reference, p129)*
* Given in **1905** by **Sigmund Freud**, "father of modern day psychiatry". [NOTE - extra: TPD4 prints "an Australian physician"; Freud was Austrian.]
* Freud's interest in development arose from his desire to explain disorders of personality in adults; personality originates from biological roots, from satisfaction of instincts of which the **sexual instinct** was the most important; at each stage sexual energy is invested in an **erogenous zone** *(TOP p129)*."""
            },
            {
                "title": "2. Topographic Model and Psychic Triad",
                "content": """### Conscious / Unconscious: The Iceberg *(TPD4 Reference, p219)*
| Level | What it is | Why it matters |
| :--- | :--- | :--- |
| **Conscious** | Small part above water: what you are aware of at the moment - present perceptions, memories, thoughts, fantasies | Only a fraction of mental life |
| **Preconscious** | Available memory: anything easily made conscious | Memories readily brought to mind |
| **Unconscious** | Largest, most complex, hidden base: store house of impulses, passions, inaccessible memories | Source of our motivations; often available only in disguised form |

Freud did not invent the conscious versus unconscious idea but made it popular.

### Psychic Triad (Tripartite Structural Model, 1923) *(TPD4 Reference, p219-220; TOP Reference, p129)*
| Component | TPD4 Reference | TOP Reference | Principle |
| :--- | :--- | :--- | :--- |
| **Id** | Most primitive; reservoir of instincts; present at birth; lacks capacity to modify the drive (primary process). Example: young child wants food irrespective of external circumstances | Basic structure; reservoir of instincts or their mental representative; present at birth, impulse ridden | **Pleasure principle** |
| **Ego** | Overall functioning and organization of personality; tests reality; ego defence mechanisms; memory, language, creativity; spans conscious, preconscious, unconscious; executive organ of the psyche; controls motility, perception, contact with reality. Example: hunger must wait until food is given | Develops out of Id in the **2nd to 6th month** of life when the infant distinguishes itself from the outside world; mediation between Id and Super Ego; concerned with memory and judgement; delays, modifies and controls Id impulses | **Reality principle** (substitutes for the pleasure principle) |
| **Superego** | Internalized values and morals of society taught by parents and others; individual conscience; judges right or wrong | Prohibition learned from environment (parents, authorities); censor of acceptability of thoughts, feelings, behavior; ethics and morals; produces feelings of **shame and guilt** | Conscience |

Behavior influenced by **biological drives (id), social rules (superego) and mediating thought processes (ego)**; heavy emphasis on primitive sexual drives (**libido**) made the theory controversial *(TPD4 p220)*."""
            },
            {
                "title": "3. Psychosexual Stages of Development",
                "content": """Freud outlined **five stages** of sexual development (TPD4 also describes a transitional **urethral** stage). Proper resolution of conflicts lets the child progress; failure causes **fixation** - believed to cause many personality and behavioral disorders *(TPD4 Reference, p220)*.

| Stage | Age (TPD4) | Erogenous zone | Gratifying activities / key event | Fixation |
| :--- | :--- | :--- | :--- | :--- |
| **Oral** | 0 to 1.5 years | Mouth | Nursing, eating, sucking, biting, swallowing; breast = food and mother's love; personality controlled by ID; responsive nurturing is key (insufficient and forceful feeding both cause fixation) | Smoking, nail biting, drinking, sarcasm |
| **Anal** | 1.5 to 3 years | Anus | Bowel movement and withholding; **toilet training** | Anal-expulsive (lenient parents): sloppy, disorganized, reckless, careless, defiant. Anal-retentive (excessive pressure, punishment): clean, orderly, intolerant of those not clean |
| **Urethral** | 3 to 4 years | Transitional between anal and phallic | Pleasure in urination and urethral retention; performance and control; may have sadistic quality | Predominant trait: **competitiveness and ambition** (compensation for shame of loss of urethral control); urethral competence gives pride |
| **Phallic** | 4 to 5 years | Genitals | Genital fondling; **Oedipus complex** (boys), **castration anxiety**, **Electra complex** (girls), **penis envy**; identification with same-sex parent - superego begins to form | Men: anxiety and guilt about sex, fear of castration, narcissistic personality. Women: "never progress past this stage fully and will always maintain a sense of envy and inferiority", but no possible fixations |
| **Latency** | 5 years to puberty | None | Sexual feelings suppressed; adjusting to social environment outside home, same-sex friendships, sports, new skills | - |
| **Genital** | Puberty onwards | Genital | Heterosexual relationships; renewed sexual interest; three sources of arousal: memories of earlier periods, physical manipulation, hormonal secretions | Causes no fixation; difficulties come from earlier stages |

*(TPD4 Reference, p220-222)*

### Freud's Stages and Associated Fixations (TPD4 Table) *(TPD4 Reference, p222)*
| Stage | Characteristics associated with fixation |
| :--- | :--- |
| Oral | Many activities centered around the mouth: excessive eating, drinking, smoking, talking |
| Oral eroticism | Sucking and eating predominate; cheerful, dependent, needy, expects to be taken care of |
| Oral sadism | Biting and chewing predominate; cynical and cruel |
| Anal-retentive | Excessively neat, clean, meticulous, obsessive |
| Anal-expulsive | Moody, sarcastic, biting, often aggressive; untidy |
| Phallic | Overly preoccupied with self; vain, arrogant; unrealistic self-confidence |
| Latency | Sexual sublimation and repression |
| Genital | Traditional sex roles and heterosexual orientation |

### Oedipus and Electra Complex
* **Oedipus complex:** named after the young man in a Greek myth who killed his father and married his mother unaware of their identities *(TPD4 p221)*. TOP: young boys are attached to the mother and consider the father their enemy, so they imitate the father to get the mother's affection; Oedipus, King of Thebes *(TOP p129)*.
* **Electra complex:** TPD4 - after Agamemnon's daughter, who arranged for her mother to be murdered; the girl notices she lacks her father's organs, experiences **penis envy**, resents her mother, yet identifies with her *(TPD4 p221)*. TOP - Electra helped her brother slay the lover of their father Agamemnon *(TOP p129)*.

[NOTE] The two books tell the Electra myth differently. **Answer:** it is the girl's attachment to her father, with rivalry toward the mother."""
            },
            {
                "title": "4. TOP Table 4.1: Freud's Stages of Development",
                "content": """*(TOP Reference, p130-131; read from page images)*

| Row | Birth | Oral stage | Anal stage |
| :--- | :--- | :--- | :--- |
| Introduction | 1st experience to affect personality development | Oral cavity is the site for identifying needs; serves as an erogenous zone | Maturation of neuromuscular control; control over sphincters, particularly anal, increases voluntary activity |
| Characteristics | Abrupt change at birth gives psychophysiological emergency reactions (protective shell) similar to fear and anxiety; observed later in personality development; if neonate gets used to stimuli he is no longer anxious | Dependent stage - infant depends on adults for oral needs | Development of personal autonomy and independence; child realizes control over needs and practices it with a sense of shame or self-doubt |
| Objectives | Learn adaptive mechanisms against anxiety-generating stimuli | Satisfaction of oral desires (suckling of milk) helps development of **trust**; later successful achievement of needs | Increasing voluntary control gives a sense of independence and autonomy |
| Pathology | Neonates who fail to adapt get startled easily; more protective mechanism, maladaptive later | Unmet needs give excessive optimism, narcissism, pessimism, demandingness, envy, jealousy | Anal eroticism and defenses give fixation on anal function: disorderliness, abstinence, stubbornness, willfulness, frugality |

| Row | Urethral | Phallic | Latency | Genital |
| :--- | :--- | :--- | :--- | :--- |
| Introduction | Transition between anal and phallic | Begins during the **3rd year till the 5th year** | Resolution of any defects; ends in puberty | Extends from **11 to 13 years to young adulthood** |
| Characteristics | Pleasure from control over the urinary sphincter | Oedipus complex, castration anxiety, penis envy, Electra complex; increase in genital masturbation with fantasies about opposite sex | Maturation of ego; greater control over instinctual impulses; better sense of initiative; adapts to adverse environment | Sense of identity; matured personality; genital potency; goals for reproduction and survival |
| Objectives | Similar to anal stage | Realizes sexual qualities without embarrassment; regulation of drive impulse | Further development of personality; consolidation of sex roles; maturation of ego, mastery over skills | Matures the personality; separation from dependence on parents; acceptance of adult role |
| Pathology | Loss of urethra control gives shame; competitiveness; ambition | Unresolved - balance between male and female roles does not develop | Lack of or excessive inner control - pathological trait; lack gives immature behaviour, fewer skills | Unresolved traits of previous phases in modified form |

[NOTE] **Answer:** phallic **3 to 5 years**, genital **from puberty**. The books: phallic stage **4 to 5 years** (TPD4 p221) versus **3rd to 5th year** (TOP p131); genital stage **puberty onwards** (TPD4 p222) versus **11 to 13 years to young adulthood** (TOP p131)."""
            },
            {
                "title": "5. Summary: Assumptions, Applications, Strengths and Limitations",
                "content": """*(TPD4 Reference, p222 box)*

| Basic assumptions | Areas of application |
| :--- | :--- |
| Major causes of behavior originate in the unconscious | Gender role development |
| Psychic determinism: all behavior has a cause / reason | Therapy (psychoanalysis) |
| Different parts of the unconscious mind are in constant struggle | Attachment |
| Adult behavior and feelings are rooted in childhood experiences | Moral development (super-ego); aggression; personality (Erikson, Freud) |

| Strengths | Limitations |
| :--- | :--- |
| Made the case study method popular | Case studies - subjective, cannot generalize |
| Defence mechanisms | Unscientific (lacks empirical support) |
| Free association | Too deterministic (little free will) |
| Projective tests (TAT, Rorschach) | Biased sample (middle aged women from Vienna) |
| Highlighted the importance of childhood | Rejects free will |
| Highlighted the unconscious mind; dream analysis | Un-falsifiable (difficult to prove wrong) |

### Dental Relevance
* Oral stage: the mouth is the infant's erogenous zone and source of trust *(TOP p130)*; oral fixation shows as nail biting, smoking *(TPD4 p220)*.
* [NOTE - extra, not in the chapter text: oral habits such as nail biting are dealt with in the oral habits chapter of this portal.]"""
            },
            {
                "title": "6. High-Yield Viva Pearls & Rapid Review",
                "content": """* **1905** - psychosexual theory; **1923** - tripartite structural model *(TPD4 p219)*.
* **Phi neuron** = condition of emotion; **Psi neuron** = storage of emotion; over display = **archaic discharge** *(TPD4 p219)*.
* Id - **pleasure principle**; ego - **reality principle**; ego develops at **2-6 months** *(TPD4 p220; TOP p129)*.
* Order (TPD4): oral 0-1.5, anal 1.5-3, urethral 3-4, phallic 4-5, latency 5-puberty, genital puberty on *(TPD4 p220-222)*.
* **Catch question:** which stage causes no fixation? Genital *(TPD4 p222)*.
* **Catch question:** predominant urethral trait? Competitiveness and ambition *(TPD4 p221)*.
* **Catch question:** fixation of oral sadism? Biting and chewing, cynical and cruel *(TPD4 p222)*."""
            },
            {
                "title": "7. Must-Draw Diagram: Freud's Iceberg and the Psychic Triad",
                "content": """Draw an **iceberg** at the water line: conscious above water, preconscious just below, unconscious as the large base; overlay **ego** spanning all three levels, **superego** partly conscious, **id** wholly unconscious; label pleasure principle (id), reality principle (ego), conscience (superego). View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Id versus Ego versus Superego",
                "headers": ["Feature", "Id", "Ego", "Superego"],
                "rows": [
                    ["Present", "At birth", "From 2nd-6th month (TOP)", "Forms in phallic stage (TPD4)"],
                    ["Principle", "Pleasure", "Reality", "Conscience, morals"],
                    ["Example", "Wants food regardless of circumstances", "Hunger must wait until food is given", "Judges right or wrong; shame and guilt"]
                ]
            },
            {
                "title": "Anal-Expulsive versus Anal-Retentive Personality",
                "headers": ["Feature", "Anal-expulsive", "Anal-retentive"],
                "rows": [
                    ["Cause", "Parents too lenient", "Excessive pressure and punishment"],
                    ["Traits", "Sloppy, disorganized, reckless, defiant", "Clean, orderly, intolerant of the unclean"]
                ]
            }
        ],
        "must_draw": "Freud's iceberg: conscious, preconscious and unconscious levels at the water line, with id, ego and superego placed across them and their governing principles labelled.",
        "viva_questions": [
            "Who gave the psychosexual theory and when? (Answer: Sigmund Freud, 1905 [TPD4 p219].)",
            "What is free association? (Answer: The person says everything that comes to mind regardless of how trivial or embarrassing [TPD4 p219].)",
            "What are Phi and Psi neurons? (Answer: Phi - condition of emotion; Psi - storage of emotion [TPD4 p219].)",
            "What is archaic discharge? (Answer: The over display of emotions when they reach a certain level [TPD4 p219].)",
            "To what did Freud compare the mind? (Answer: An iceberg [TPD4 p219].)",
            "When was the tripartite structural model made? (Answer: 1923 [TPD4 p219].)",
            "Which principle governs the id? (Answer: Pleasure principle [TPD4 p220; TOP p129].)",
            "When does the ego develop according to TOP? (Answer: 2nd to 6th month of life [TOP p129].)",
            "How does TOP define anxiety in Freud's terms? (Answer: Discomfort from conflict between the three components of the psychic structure [TOP p129].)",
            "Age of the anal stage? (Answer: 1.5 to 3 years [TPD4 p220].)",
            "Symptoms of oral fixation? (Answer: Smoking, nail biting, drinking, sarcasm [TPD4 p220].)",
            "What is the predominant urethral trait? (Answer: Competitiveness and ambition [TPD4 p221].)",
            "What is the Oedipus complex? (Answer: Boy's attraction to the mother with envy and fear of the father [TPD4 p221].)",
            "In which stage does the superego begin to form? (Answer: Phallic, through identification with the father [TPD4 p221].)",
            "Which stage causes no fixation? (Answer: Genital [TPD4 p222].)",
            "Name two limitations of Freud's theory. (Answer: Unscientific; un-falsifiable; biased sample [TPD4 p222].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 3: ERIKSON
    # ------------------------------------------------------------------
    {
        "id": "behav_ch18_erikson",
        "title": "Erikson's Psychosocial Theory (Theory of Developmental Tasks)",
        "badge": "15-Mark Essay Model",
        "category": "Behaviour Management",
        "reading_time": "13 min read",
        "key_points": [
            "Erik H Erikson: Danish-German-American developmental psychologist; coined 'identity crisis'; Gandhi's Truth won a Pulitzer Prize (TPD4 Reference, p223).",
            "Proposed in 1950 in 'Childhood and Society' (TPD4 Reference, p223); dated 1963 in the classification (TPD4 p218; TOP p135).",
            "Eight stages, each a psychosocial crisis to be resolved before the next; maladaptive coping means more struggle with the same issue later (TPD4 Reference, p223).",
            "Stages 1-4 (TPD4 text): trust vs mistrust 0-1, autonomy vs doubt 1-2, initiative vs guilt 2-6, industry vs inferiority 6-12 years (TPD4 Reference, p223-224).",
            "Identity vs role confusion (12-18 years) is the single most significant conflict a person must face (TPD4 Reference, p224).",
            "First dental visit usually comes in the stage of initiative - an exploratory visit with little work is a good start (TPD4 Reference, p223-224).",
            "Unlike Freud, Erikson emphasises the conscious self as much as unconscious instincts (TOP Reference, p135)."
        ],
        "clinical_pearl": "Erikson gives the dentist a script for each age: hold the infant on the parent's lap, let the toddler 'choose', make the preschool visit an adventure, set the school child achievable goals, and treat the adolescent 'for him, not to him'.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Background",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** What is Erikson's psychosocial theory? Describe its stages and their dental applications. (Questionnaire item 4, *TPD4 Reference, p232*; *TOP p136*.)
* **Short Notes (5 Marks each):** (a) Comparison of Erikson's and Freud's stages (*TOP Table 4.4*); (b) Identity crisis and the adolescent dental patient.
* **Brief Answers (2 Marks each):** (1) Crisis at 6-12 years; (2) Who coined 'identity crisis'? (3) Dental application of the trust vs mistrust stage; (4) Book in which the theory was proposed; (5) 'Firm but tolerant' advice applies to which stage?

### About Erikson *(TPD4 Reference, p223)*
* **Erik H Erikson** - Danish-German-American developmental psychologist and psychoanalyst; theory on social development; coined **identity crisis**; books: *Childhood and Society*, *The Life Cycle Completed*; *Gandhi's Truth* won a **Pulitzer Prize**.
* Proposed in **1950** in *Childhood and Society*; a close friend and student of Freud; elaborated Freud's theory by superimposing **psychosocial and psychosexual** factors.
* Society responds to a child's basic needs or **developmental tasks** in a specific period, ensuring healthy growth and survival in culture and traditions.
* **Eight** stages, each with a different psychological crisis to be resolved before moving on; maladaptive coping gives more struggles with the same issue later.

### TOP Reference *(TOP p135)*
* Covers the entire life cycle from infancy through old age; unlike Freud, emphasises the **conscious self** as much as unconscious instincts.
* Shared assumptions with Freud: development depends upon the child's instincts and responses of those around him; unresolved issues from early stages affect ability to deal with later stages.
* Eight stages marked by **internal crises** defined as the turning points / periods."""
            },
            {
                "title": "2. The Eight Stages with Dental Applications",
                "content": """*(TPD4 Reference, p223-224)*

| Stage (TPD4 text) | Crisis | Positive outcome | Negative outcome | Dental application |
| :--- | :--- | :--- | :--- | :--- |
| **1. Infancy, 0-1 year** | Trust vs Mistrust | Needs met consistently: secure attachment, trust in environment | Mistrust of people, environment and self | Separation anxiety: treat with parent present, preferably parent holding the child |
| **2. Toddler, 1-2 years** | Autonomy vs Doubt | Encouraged initiative, reassured on mistakes: confidence for choice, control, independence; "firm but tolerant" gives self-control and self-esteem | Overprotective or disapproving parents: shame, doubt; unrestricted freedom or doing tasks for the child also fails (shoe-lace example) | Child moves away from mother but retreats in threat: parent's presence essential; make the child believe the treatment is **his choice** |
| **3. Early childhood, 2-6 years** | Initiative vs Guilt | Encouraging but consistent discipline: accepts limits without guilt, no shame in imagination | Sense of guilt; believes independence is wrong | **First dental visit** usually here; visit as a new adventure; success builds independence; poorly managed adds guilt; curious - an **exploratory visit with little work** |
| **4. Elementary and middle school, 6-12 years** | Industry vs Inferiority | Pleasure in intellectual stimulation and success: competence | Too little success (harsh teachers, rejecting peers): inferiority, incompetence | Set **attainable intermediate goals**, outline how to reach them, reinforce success; motivated by peer acceptance - stress how teeth will **look better**, not better occlusion |
| **5. Adolescence, 12-18 years** | Identity vs Role confusion | Strong identity, ready to plan future | Confusion about vocation, sexual orientation, role; inability to separate from group; low self-esteem | Orthodontic treatment if the **child** wants it, not the parents; peer approval vital ("one of the crowd"); treatment done **for him not to him**; appeals to personal health not heeded |
| **6. Young adulthood, 19-40 years** | Intimacy vs Isolation | Close relationships, affiliations and partnerships | Fear of commitment, isolation, prejudices | External appearance important: **orthodontic and esthetic** treatment |
| **7. Middle adulthood, 40-65 years** | Creativity (generativity) vs Stagnation | Nurturing children or helping the next generation | Self-centered, stagnation | - |
| **8. Late adulthood, 65 years to death** | Integrity vs Despair | Fulfillment; accepts death with integrity | Despair, disgust, fear death comes before change | - |

### What Happens in Each Stage *(TPD4 Reference, p223-224)*
| Stage | Description |
| :--- | :--- |
| **1. Infancy** | Depends on others for food, warmth and affection; must blindly trust the parents or caregivers |
| **2. Toddler** | Learns to walk, talk, use toilets and do things for himself; self-control and self-confidence begin |
| **3. Early childhood** | Motor skills and more social interaction; must balance eagerness for adventure with responsibility, and control impulses and childish fantasies |
| **4. School years** | School is the important event; learns to make things, use tools and be a potential provider; passes from the world of home to the world of peers. Influence of **parents decreases**, of the **peer group increases** |
| **5. Adolescence** | Intense physical development; unique personal identity; emerging sexuality complicates relationships; academic responsibility and career possibilities |
| **6. Young adulthood** | Love relationships; intimacy depends on willingness to **compromise and even sacrifice** |
| **7. Middle adulthood** | **Generativity:** looks outside oneself and cares for others through parenting and social services for the next generation. **Stagnation:** self-indulgence and self-centered behavior |
| **8. Late adulthood** | Reflects on life as pleasure and satisfaction, or disappointments and failures |

### Identity Crisis *(TPD4 Reference, p224)*
"Who am I?" - Erikson considered the identity crisis **the single most significant conflict a person must face**; identity includes belonging to a larger group and realizing one can exist outside the family; peers become role models and parents' values are likely to be rejected."""
            },
            {
                "title": "3. Summary Tables and the Ages to Give",
                "content": """### A Summary of Erikson's Stages (TPD4 box) *(TPD4 Reference, p225)*
| Stage | Approximate age | Positive outcomes | Negative outcomes |
| :--- | :--- | :--- | :--- |
| 1. Trust vs Mistrust | Birth to 1.5 years | Feelings of trust from environmental support | Fear and concern regarding others |
| 2. Autonomy vs Shame and doubt | 1.5-3 years | Self-sufficiency if exploration is encouraged | Doubts about self, lack of independence |
| 3. Initiative vs Guilt | 3-6 years | Discovery of ways to initiate actions | Guilt from actions and thoughts |
| 4. Industry vs Inferiority | 6-12 years | Sense of competence | Inferiority, no sense of mastery |
| 5. Identity vs Role confusion | Adolescence | Awareness of uniqueness of self | Inability to identify appropriate roles |
| 6. Intimacy vs Isolation | Early adulthood | Loving, sexual relationships and same sex friendships | Fear of relationships with others |
| 7. Generativity vs Stagnation | Middle adulthood | Contribution to continuity of life | Trivialization of one's activities |
| 8. Ego integrity vs Despair | Late adulthood | Unity in life's accomplishments | Regret over lost opportunities |

### TOP Table 4.4: Erickson's and Freud's Stages Compared *(TOP Reference, p135; read from page image)*
| Age | Erickson's stage | Freud's stage |
| :--- | :--- | :--- |
| 0-1 | Basic trust versus mistrust - infant forms the first trusting relationship with the caregiver | Oral |
| 2-3 | Autonomy versus shame, doubt - toddler pushes for independence | Anal |
| 4-5 | Initiative versus guilt - child more assertive, resulting conflict causes guilt | Phallic |
| 6-12 | Industry versus inferiority - must learn basic cultural skills such as school skills | Latency |
| 13-18 | Identity versus role confusion - teenager realizes who he is and what he shall become | Genital |
| 19-25 | Intimacy versus isolation - need for one truly intimate relationship | - |
| 26-50 | Generativity versus stagnation - rears children or performs creative act, failing which stagnation | - |
| 50+ | Ego integrity versus despair - integrates earlier stages, sense of integrity | - |

[NOTE] **Answer:** stage 2 at **1-3 years**, stage 3 at **3-6**, stage 6 at **19-40**, stage 7 at **40-65** and called **Generativity versus Stagnation**, stage 8 **after 65**. The books: stage 2 is **1-2 years** in the TPD4 text, **1.5-3 years** in the TPD4 box, **2-3** in TOP Table 4.4 and **1-3 years** in the TOP appendix; stage 3 is **2-6 years** (TPD4 text), **3-6** (TPD4 box), **4-5** (TOP), **3-5** (TOP appendix); stage 6 is **19-40** (TPD4) versus **19-25** (TOP); stage 7 is **40-65** (TPD4) versus **26-50** (TOP); stage 8 is **65 to death** (TPD4) versus **50+** (TOP). TPD4's text calls stage 7 "Creativity vs Stagnation", its box "Generativity vs Stagnation"."""
            },
            {
                "title": "4. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Eight stages**, each a crisis *(TPD4 p223)*.
* **1950**, *Childhood and Society* *(TPD4 p223)*; **1963** in the classification *(TPD4 p218; TOP p135)*.
* "**Firm but tolerant**" - autonomy stage *(TPD4 p223)*.
* First dental visit - **initiative vs guilt** *(TPD4 p223-224)*.
* Treatment "**for him not to him**" - adolescent *(TPD4 p224)*.
* **Catch question:** what motivates a 6-12 year old in the chair? Peer acceptance - how the teeth will look *(TPD4 p224)*.
* **Catch question:** who coined 'identity crisis'? Erikson *(TPD4 p223)*."""
            },
            {
                "title": "5. Must-Draw Diagram: Erikson's Staircase of Eight Crises",
                "content": """Draw an **ascending staircase** of eight steps labelled with each crisis and its age (TPD4 ages, TOP ages in brackets), with a dental application written under the first five steps. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Freud versus Erikson",
                "headers": ["Feature", "Freud", "Erikson"],
                "rows": [
                    ["Basis", "Psychosexual: libido and erogenous zones", "Psychosocial: society's response to developmental tasks"],
                    ["Stages", "Five (plus urethral in TPD4)", "Eight, covering the whole life"],
                    ["Emphasis", "Unconscious instincts", "Conscious self as much as unconscious (TOP p135)"],
                    ["Ends", "Genital stage at puberty", "Integrity vs despair in old age"]
                ]
            }
        ],
        "must_draw": "Erikson's staircase: eight steps with crisis and age on each, dental applications written under the first five.",
        "viva_questions": [
            "In which book did Erikson propose his theory? (Answer: Childhood and Society, 1950 [TPD4 p223].)",
            "What phrase did Erikson coin? (Answer: Identity crisis [TPD4 p223].)",
            "How many stages did Erikson describe? (Answer: Eight [TPD4 p223; TOP p135].)",
            "Crisis of infancy and its dental application? (Answer: Trust vs mistrust; treat with the parent holding the child [TPD4 p223].)",
            "Crisis of the toddler and the dentist's approach? (Answer: Autonomy vs doubt; make the child believe treatment is his choice [TPD4 p223].)",
            "In which stage does the first dental visit usually fall? (Answer: Initiative vs guilt [TPD4 p223-224].)",
            "What kind of first visit suits the initiative stage? (Answer: An exploratory visit with little work [TPD4 p223-224].)",
            "Crisis at 6-12 years? (Answer: Industry vs inferiority [TPD4 p224].)",
            "How do you motivate a school-age child? (Answer: Attainable intermediate goals and stressing how teeth will look better [TPD4 p224].)",
            "Which conflict did Erikson call the single most significant? (Answer: Identity crisis [TPD4 p224].)",
            "Why should orthodontic treatment in adolescence be the child's wish? (Answer: Parental authority is being rejected; peer approval matters [TPD4 p224].)",
            "Crisis of young adulthood and its dental focus? (Answer: Intimacy vs isolation; orthodontic and esthetic treatment [TPD4 p224].)",
            "How does Erikson differ from Freud per TOP? (Answer: Emphasises the conscious self as much as unconscious instincts [TOP p135].)",
            "Which Freudian stage pairs with industry vs inferiority? (Answer: Latency [TOP p135].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 4: PIAGET
    # ------------------------------------------------------------------
    {
        "id": "behav_ch18_piaget",
        "title": "Piaget's Theory of Cognitive Development",
        "badge": "15-Mark Essay Model",
        "category": "Behaviour Management",
        "reading_time": "13 min read",
        "key_points": [
            "Jean Piaget proposed the theory in 1952; Geneva school of psychology; over 25 books and 160 articles (TPD4 Reference, p225).",
            "Genetic epistemology: the study of acquisition, modification and growth of abstract ideas on the basis of an inherited substrate (TPD4 Reference, p225).",
            "Key terms: operation, schema, assimilation, accommodation, equilibrium (equilibration) (TPD4 Reference, p225-226; TOP Reference, p134).",
            "TPD4 stages: sensorimotor 0-2, preoperational 2-7 (preconceptual 2-4, intuitive 4-7), concrete operational 7-11, formal operational beyond 11 years (TPD4 Reference, p226).",
            "TOP stages: sensorimotor 0-2, pre-operational 2-6, concrete operation 6-12, formal operation 11-15 years (TOP Reference, p134).",
            "Sensorimotor period has six substages (Table 18.1); object permanence attained by 18 months to 2 years (TPD4 Reference, p226).",
            "Preoperational dental tools: constructivism, cognitive equilibrium, animism ('Whistling Willie' for the handpiece) (TPD4 Reference, p227)."
        ],
        "clinical_pearl": "Talk to the child at the stage of thinking they are in: a 5-year-old understands 'brushing makes your teeth white and smooth', not the chain from plaque to acid to decay; a 12-year-old can be reasoned with about health and prevention.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Describe Piaget's theory of cognitive development and its applications in pediatric dentistry. (Questionnaire item 5, *TPD4 Reference, p232*; *TOP p136*.)
* **Short Notes (5 Marks each):** (a) Preoperational stage and its dental application; (b) Assimilation and accommodation.
* **Brief Answers (2 Marks each):** (1) Define genetic epistemology; (2) What is animism? (3) Glass water experiment; (4) Ages of the concrete operational period; (5) What is object permanence?

### About the Theory *(TPD4 Reference, p225)*
* **Jean Piaget**, world's leading theorist in cognitive development, proposed this theory in **1952**; leading figure of the **Geneva school** since the early 1920s; over **25 books** and **160 articles**.
* Derived from **asking questions to children** - less interested in correct answers than in how the child arrived at them; development proceeds from an **egocentric** position through predictable expansion of learned experience.
* TOP: according to Piaget, the environment does not shape child behaviour but the child and adult **actively seek to understand** the environment; adaptation has 3 functional variants *(TOP p133)*.

### Definitions (quote word for word)
> **Genetic epistemology:** "the study of acquisition, modification, and growth of abstract ideas on the basis of inherited substrate an intelligent functioning that makes growth possible." *(TPD4 Reference, p225)*

> **Operation:** "An action, which the child performs mentally and which has the added property of being reversible." *(TPD4 Reference, p225)*

> **Schema:** "Represent a dynamic process of differentiation and reorganization of knowledge with the resultant evolution of behavior and cognitive functioning apparatus for the age of child. Schemas are categories of knowledge that help us to interpret and understand the world." *(TPD4 Reference, p225)*

> **Assimilation (TPD4):** "New object or idea interpreted in terms of idea or action, the child has already acquired within his age-specific skills." *(TPD4 Reference, p225-226)*. **TOP:** concerns with observing, recognizing, taking up an object and relating it with earlier experiences or categories *(TOP p134)*.

> **Accommodation (TPD4):** "Accommodation involves altering existing schemas, or ideas, as a result of new information or new experiences." *(TPD4 Reference, p225)*. **TOP:** accounts for changing concepts and strategies as a result of new assimilated information; Piaget calls strategies and mental categories 'schemes' *(TOP p134)*.

> **Equilibrium (TPD4):** "State established as a result of new knowledge to the child." Balance between assimilation and accommodation is achieved through **equilibration** *(TPD4 Reference, p226)*. **TOP:** equilibration refers to changing basic assumptions following adjustments in assimilated knowledge so that the facts fit better *(TOP p134)*.

**Schema has two parts:** the category of knowledge and the process of obtaining it; with experience new information modifies, adds to or changes earlier schemas. **Assimilation is somewhat subjective**, because experience is modified to fit pre-existing beliefs *(TPD4 p225)*. **Equilibration** helps explain how children move from one stage of thought into the next *(TPD4 p226)*.

Examples: a child who learns "bird" calls a bee or helicopter a bird (**assimilation**); creating a separate category for helicopters is **accommodation** *(TPD4 p225-226)*."""
            },
            {
                "title": "2. The Four Stages",
                "content": """| Stage | Age (TPD4 p226) | Age (TOP p134) | Features | Dental application |
| :--- | :--- | :--- | :--- | :--- |
| **Sensorimotor** | Birth to 2 years | 0 to 2 years | From reflexes to new behavior; **object permanence**; simple modes of thought, very limited communication; **animism** (imparting life to inanimate objects) | Child interacts with environment - give toys to hold in the dental chair |
| **Preoperational** | 2 to 7 years (preconceptual 2-4, intuitive 4-7) | 2 to 6 years | Transition period; manipulation of symbols or words; logical reasoning limited; dominated by immediate sensory impressions | Simple statements: "brushing makes your teeth white, clear and smooth"; constructivism, cognitive equilibrium, animism |
| **Concrete operational** | 7 to 11 years | 6 to 12 years | Improved reasoning with objects that can be handled; decentres; conservation and reversibility; syllogistic reasoning | Concrete instructions ("this is a retainer, brush like this"); hold the mirror; hold the suction tip |
| **Formal operational** | Beyond 11 years (abstract reasoning by 11-12) | 11 to 15 years | Abstract concepts; thinks about thinking; new egocentrism; hypothetical problems with systematic search | Understands health, disease and prevention; esthetic and corrective treatment |

[NOTE] **Answer:** preoperational **2-7**, concrete **7-11**, formal **11 onwards**. The books: TPD4 2-7 / 7-11 / beyond 11; TOP text 2-6 / 6-12 / 11-15; TOP appendix item 8 gives preoperational 2-7, concrete operational 7-11, formal 11 years through adolescence *(TOP p737)*.

### Sensorimotor Substages (Table 18.1) *(TPD4 Reference, p226)*
| Stage | Age | Schemata | Coordinated reflexes |
| :--- | :--- | :--- | :--- |
| 1st | Birth to 2 months | Automatic inborn reflexes | Inborn motor and sensory reflexes (sucking, grasping, looking) |
| 2nd | 2 to 5 months | Coordination of reflexes improves | **Primary circular reaction** - coordinates own body and five senses (sucking thumb); reality subjective; curiosity |
| 3rd | 5 to 9 months | Perceive and maintain interesting experiences | **Secondary circular reaction** - seeks new stimuli; anticipates consequences; beginning of intentional behavior |
| 4th | 9 months to 1 year | Coordinate sensorimotor scheme | Preliminary object permanence; plays **peekaboo**; imitates novel behaviors |
| 5th | 1 year to 18 months | New sensorimotor schemes invented | **Tertiary circular reaction** - seeks new experiences; novel behaviors |
| 6th | 18 months to 2 years | Invent schemes through mental exploration | **Symbolic thought**; reasoning (uses one toy to get another); **attains object permanence** |

### Preoperational Period *(TPD4 Reference, p227)*
* **Preconceptual (2-4 years):** start of symbolic activity; reactions based on the meaning of a stimulus; a stimulus can represent other objects.
* **Intuitive (4-7 years):** prelogical reasoning unhampered by reversibility; trial and error may give intuitive discovery, but only **one attribute** at a time.
* **Glass water experiment:** water poured from one of two equal glasses into a taller, narrower glass - the child says the tall one has more, dominated by height *(Figs 18.5A-C)*.
* Three main areas: (1) **Constructivism** - explores and observes (surveys the dental chair, air-water syringe); (2) **Cognitive equilibrium** - equipment explained and the child allowed to handle it; (3) **Animism** - handpiece as "**Whistling Willie**" who is happy polishing the teeth.

### Concrete Operational Processes *(TPD4 Reference, p228)*
| Process | Meaning |
| :--- | :--- |
| Seriation | Sorting objects in order of size, shape or other characteristic (colour gradient) |
| Transitivity | Logical relationships in a serial order; transitive inference (A taller than B, B than C, so A than C) |
| Classification | Naming and identifying sets by appearance, size; one set can include another |
| Decentering | Taking multiple aspects of a problem into account |
| Reversibility | Numbers or objects can be changed and returned (if 4+4 = t, t-4 = 4) |
| Elimination of egocentrism | Viewing things from another's perspective |

### TOP Table 4.3: Sequence of Development *(TOP Reference, p134; read from page image)*
* **Sensorimotor:** every child is born with strategies for interacting with the environment; no capacity yet to represent objects or people mentally; simple reflexes become coordinated (looking along with arm movements gives hand watching); by the **10th month** a variety of elementary schemes develop; object permanence develops through coordinating actions and repeated contacts with the environment.
* **Pre-operational:** primitive strategies change as the child assimilates and accommodates; uses symbols in language and play; learns to classify; solves problems by intuitive thinking but cannot explain why.
* **Concrete operation:** thinking becomes logical; complex operations such as addition and subtraction; understands others' point of view.
* **Formal operation:** thinks more abstractly; considers hypothetical situations; inductive or deductive logic; vast imagination."""
            },
            {
                "title": "3. High-Yield Viva Pearls & Rapid Review",
                "content": """* **1952**, Geneva school, **genetic epistemology** *(TPD4 p225)*.
* **Six** sensorimotor substages; object permanence attained at **18 months to 2 years** *(TPD4 p226)*.
* Glass water experiment tests **conservation** - fails in preoperational, passes in concrete *(TPD4 p227-228)*.
* "**Whistling Willie**" - animism *(TPD4 p227)*.
* **Catch question:** which stage has syllogistic reasoning? Concrete operational *(TPD4 p228)*.
* **Catch question:** what is peekaboo evidence of? Preliminary object permanence, 9-12 months *(TPD4 p226)*."""
            },
            {
                "title": "4. Must-Draw Diagram: Piaget's Stages and the Glass Water Experiment",
                "content": """Draw a **timeline** of the four stages with both books' ages, and beneath the preoperational band the **glass water experiment**: two equal glasses, then one poured into a tall narrow glass with the child pointing to the tall one. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Assimilation versus Accommodation",
                "headers": ["Feature", "Assimilation", "Accommodation"],
                "rows": [
                    ["Process", "New object fitted into an existing schema", "Existing schema altered or a new one created"],
                    ["Example", "Calls a helicopter a bird", "Makes a new category for helicopters"],
                    ["Balance", "Equilibration (TPD4 p226)", "Equilibration (TPD4 p226)"]
                ]
            },
            {
                "title": "Preoperational versus Concrete Operational Child in the Clinic",
                "headers": ["Feature", "Preoperational", "Concrete operational"],
                "rows": [
                    ["Reasoning", "One attribute at a time; no conservation", "Decentres; conservation and reversibility"],
                    ["Instruction", "Brushing makes teeth white and smooth", "This is a retainer, brush like this"],
                    ["Involvement", "Explore and handle equipment; animism", "Hold mirror and suction tip"]
                ]
            }
        ],
        "must_draw": "Timeline of Piaget's four stages with TPD4 and TOP ages, and the glass water conservation experiment drawn under the preoperational stage.",
        "viva_questions": [
            "When did Piaget propose his theory? (Answer: 1952 [TPD4 p225].)",
            "Define genetic epistemology. (Answer: Study of acquisition, modification and growth of abstract ideas on the basis of an inherited substrate [TPD4 p225].)",
            "Define operation. (Answer: An action the child performs mentally, with the added property of being reversible [TPD4 p225].)",
            "Difference between assimilation and accommodation? (Answer: Assimilation fits new information into existing schemas; accommodation alters schemas [TPD4 p225-226].)",
            "What balances the two? (Answer: Equilibration [TPD4 p226].)",
            "Name Piaget's four stages with TPD4 ages. (Answer: Sensorimotor 0-2, preoperational 2-7, concrete 7-11, formal beyond 11 [TPD4 p226].)",
            "Subdivisions of the preoperational period? (Answer: Preconceptual 2-4, intuitive 4-7 [TPD4 p226].)",
            "How many sensorimotor substages? (Answer: Six [TPD4 p226].)",
            "What is a primary circular reaction? (Answer: Coordinating own body and five senses, e.g. sucking thumb, 2-5 months [TPD4 p226].)",
            "What is animism? (Answer: Imparting life to inanimate objects [TPD4 p226].)",
            "Give an animism example in the clinic. (Answer: Handpiece called Whistling Willie [TPD4 p227].)",
            "What does the glass water experiment show? (Answer: Preoperational thought is dominated by immediate sensory impressions - no conservation [TPD4 p227].)",
            "Name two concrete operational processes. (Answer: Seriation, transitivity, classification, decentering, reversibility [TPD4 p228].)",
            "Dental application of the formal operational stage? (Answer: Understands health and prevention; esthetic and corrective treatment [TPD4 p228].)",
            "TOP ages for concrete operation stage? (Answer: 6 to 12 years [TOP p134].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 5: LEARNING THEORIES
    # ------------------------------------------------------------------
    {
        "id": "behav_ch18_learning_theories",
        "title": "Learning Theories: Classical Conditioning, Operant Conditioning and Social Learning",
        "badge": "15-Mark Essay Model",
        "category": "Behaviour Management",
        "reading_time": "12 min read",
        "key_points": [
            "Classical conditioning: Ivan Pavlov, 1927 - learning by association (bell-dog experiment) (TPD4 Reference, p228-229).",
            "Principles of classical conditioning: acquisition, generalization, extinction, discrimination (TPD4 Reference, p229); TOP lists generalisation, extinction, discrimination (TOP Reference, p132).",
            "Operant conditioning: BF Skinner, 1938 - the consequence of a behavior is a stimulus affecting future behavior; relation between operant and consequence is contingency (TPD4 Reference, p230).",
            "Four types: positive reinforcement, negative reinforcement, omission (time out), punishment (TPD4 Reference, p230; TOP Reference, p133).",
            "Positive and negative reinforcement are most suitable for the dental office; voice control is a mild form of punishment (TOP Reference, p133; TPD4 Reference, p230).",
            "Social learning theory: Albert Bandura, 1963 - reinforcement is facilitative, not necessary; modeling and reinforcement are its essential components (TPD4 Reference, p230-231).",
            "Modeling processes: attentional, retention, motoric reproduction, reinforcement and motivation (TPD4 Reference, p231)."
        ],
        "clinical_pearl": "A child who screamed at a white coat in a hospital will scream at yours: generalization explains the fear, extinction through painless visits removes it, and letting the child watch a calm sibling in the next chair uses Bandura's modeling.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Explain the behavior learning theories and their dental applications. (Questionnaire item 6, *TPD4 Reference, p232*.)
* **Short Notes (5 Marks each):** (a) Classical conditioning; (b) Operant conditioning (*TOP p136*); (c) Social learning theory (*TOP p136*).
* **Brief Answers (2 Marks each):** (1) Generalization; (2) Negative reinforcement with example; (3) Omission (time out); (4) Contingency; (5) Name the processes of modeling."""
            },
            {
                "title": "2. Classical Conditioning (Pavlov, 1927)",
                "content": """### The Theory *(TPD4 Reference, p228-229; TOP Reference, p132)*
* First described by the Russian psychologist **Ivan Pavlov in 1927**; apparently unassociated stimuli could produce reflexive behavior.
* **Bell-dog experiment:** sight and smell of food gave **unconditional response** (salivation); bell = **neutral stimulus** (no response by itself); food with bell gave salivation; later the bell alone gave the **conditional response** (Figs 18.6, 18.7).
* Operates by association - "**learning by association**".
* TOP: the crucial element is the relation between conditioned and unconditioned stimulus; the more frequent the pairing, the stronger the conditioning *(TOP p132)*.

### Principles *(TPD4 Reference, p229)*
| Principle | Meaning | Example |
| :--- | :--- | :--- |
| **Acquisition** | Learning a new response from the environment by conditioning | - |
| **Generalization** | Conditioning evoked by a band of stimuli centred around a specific conditioned stimulus | Painful experience with a doctor in a white coat - associates any white coat with pain |
| **Extinction** | Removal of conditioned behavior when the association is not reinforced | Later visits without unpleasant experience extinguish the fear |
| **Discrimination** | Opposite of generalization | Child learns a dental office without painful injections differs from the painful clinic |

TOP lists three principles: generalisation, extinction, discrimination *(TOP p132)*.

### Dental Application *(TPD4 Reference, p229)*
* Handpiece sound (unconditioned stimulus) gives anxiety; coupled with the dentist (neutral), then the dentist alone produces conditioned anxiety.
* Occurs readily in young children, with considerable impact on the **1st dental visit**; pain is the unconditioned stimulus, crying and withdrawal the reflex; white coats become the conditioned stimulus.

### Uses (TOP p132)
Developing good habits; breaking habits and elimination of conditioned fear; psychotherapy to decondition emotional fear; developing positive attitudes; teaching alphabets."""
            },
            {
                "title": "3. Operant Conditioning (Skinner, 1938)",
                "content": """### The Theory *(TPD4 Reference, p230; TOP Reference, p132)*
* Given by **BF Skinner in 1938**; a significant extension of classical conditioning; the most complex human behaviors explained by operant conditioning.
* His theories downplay conscious determination in favor of unconscious determined behavior; they met much resistance, but explain social behavior too complicated for classical conditioning.
* Basic principle: the **consequence of a behavior is itself a stimulus** that can affect future behavior.
* Behavior that operates and controls the environment is the **operant**; reinforcement is the critical factor; the relationship between operants and consequences is **contingency**.
* TOP: satisfactory outcomes are repeated, unsatisfactory ones diminish; Skinner described four basic types by the type of consequence *(TOP p132)*.

### Types of Operant Conditioning (Fig. 18.8)
| Type | Definition | Effect on behavior | Example |
| :--- | :--- | :--- | :--- |
| **Positive reinforcement** | Pleasant consequence follows a response | Increases | Toy for behaving well during treatment *(TPD4 p230)* |
| **Negative reinforcement** | Withdrawal of an unpleasant stimulus after a response | Increases | Temper tantrum succeeds in escaping the clinic *(TPD4 p230)*; parent gives in to tantrums *(TOP p133)* |
| **Omission / time out** | Removal of a pleasant stimulus after a response | Decreases | Favourite toy taken away for a short time *(TPD4 p230; TOP p133)* |
| **Punishment** | Unpleasant stimulus presented after a response | Decreases; effective at all ages | **Palatal rake or tongue crib** for tongue thrusting; mild form - **voice control** *(TPD4 p230; TOP p133)* |

> **Voice control:** "speaking to child in a firm voice to gain his/her attention, telling him that his present behavior is unacceptable, and directing him as to how he should behave." *(TPD4 Reference, p230)*

[NOTE] TOP adds: positive and negative reinforcements are the **most suitable** types for a dental office; the other two should be used **with caution** *(TOP p133)*."""
            },
            {
                "title": "4. Social Learning Theory (Bandura, 1963)",
                "content": """### The Theory *(TPD4 Reference, p230-231)*
* Proposed by **Albert Bandura in 1963**; reinforcement is **facilitative rather than necessary**; behavior largely motivated by **social needs**; reinforcement regulates performance but is relatively ineffective for learning behavior.
* Two essential components: **modeling and reinforcement**.

### Principles (Processes of Modeling) *(TPD4 Reference, p231)*
| Process | What it is | Dental significance |
| :--- | :--- | :--- |
| **Attentional** | Child must attend to essential features of the model's behavior; observer must associate and identify with the model | Child watching a cooperative older sibling imitates; if the sibling is rewarded, expects a reward |
| **Retention** | Response pattern memorized and coded in symbolic form; delayed imitation needs cognitive development | - |
| **Motoric reproduction** | Depends on skills attained, refined by performance feedback | Watching the dentist work in an adjacent chair teaches what to expect |
| **Reinforcement and motivation** | Positive incentives translate learning into performance | Modeling weakened if relevant activities are not observed |

### TOP Reference *(TOP p136)*
Social learning theory is "the most complete, clinically useful and theoretically a sophisticated form of behaviour therapy"; compared with operant and classical conditioning it is **less reductionistic**, provides **more explanatory concepts**, encompasses a **broader range** of phenomena. Four principle elements:

1. **Antecedent determinants** - conditioning affected if the person is aware of what is occurring.
2. **Consequent determinants** - perception and expectancy (cognitive factors) determine behaviour.
3. **Modelling** - learning through observation eliminates trial-and-error; involves attentional, retention, reproduction and motivational processes.
4. **Self-regulation** - self-regulation, judgement and evaluation of one's responses to own behaviour."""
            },
            {
                "title": "5. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Pavlov 1927** (learning by association); **Skinner 1938** (operant); **Bandura 1963** (modeling) *(TPD4 p218)*.
* Negative reinforcement **increases** behavior - it is not punishment *(TPD4 p230)*.
* Omission and punishment **decrease** behavior *(TPD4 p230)*.
* **Catch question:** palatal rake for tongue thrust is which operant type? Punishment *(TPD4 p230; TOP p133)*.
* **Catch question:** white coat fear spreading to every doctor? Generalization *(TPD4 p229)*.
* **Catch question:** most complete form of behaviour therapy per TOP? Social learning theory *(TOP p136)*."""
            },
            {
                "title": "6. Must-Draw Diagram: Classical Conditioning and the Operant 2x2 Grid",
                "content": """Draw the **bell-dog sequence** (food - salivation; bell alone - nothing; food plus bell - salivation; bell - conditioned salivation) beside a **2x2 grid**: add/remove versus pleasant/unpleasant stimulus giving positive reinforcement, negative reinforcement, punishment and omission. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Classical versus Operant Conditioning",
                "headers": ["Feature", "Classical (Pavlov 1927)", "Operant (Skinner 1938)"],
                "rows": [
                    ["Learning by", "Association of two stimuli", "Consequences of behavior"],
                    ["Response", "Reflexive", "Operant (acts on environment)"],
                    ["Dental example", "White coat linked to pain", "Toy reward for good behavior"]
                ]
            },
            {
                "title": "Negative Reinforcement versus Punishment",
                "headers": ["Feature", "Negative reinforcement", "Punishment"],
                "rows": [
                    ["Stimulus", "Unpleasant stimulus withdrawn", "Unpleasant stimulus presented"],
                    ["Effect", "Behavior increases", "Behavior decreases"],
                    ["Example", "Tantrum lets child escape the clinic", "Palatal rake; voice control"]
                ]
            }
        ],
        "must_draw": "Pavlov's bell-dog sequence with US, NS, CS and CR labelled, beside Skinner's 2x2 grid of positive reinforcement, negative reinforcement, punishment and omission.",
        "viva_questions": [
            "Who described classical conditioning and when? (Answer: Ivan Pavlov, 1927 [TPD4 p228].)",
            "What is classical conditioning also called? (Answer: Learning by association [TPD4 p229].)",
            "Name the principles of classical conditioning. (Answer: Acquisition, generalization, extinction, discrimination [TPD4 p229].)",
            "Define generalization with a dental example. (Answer: Response evoked by a band of stimuli around the CS - any white coat linked to pain [TPD4 p229].)",
            "How is conditioned dental fear extinguished? (Answer: Subsequent visits without unpleasant experience [TPD4 p229].)",
            "Who gave operant conditioning and when? (Answer: BF Skinner, 1938 [TPD4 p230].)",
            "What is contingency? (Answer: The relationship between operants and the consequences that follow them [TPD4 p230].)",
            "Give an example of negative reinforcement. (Answer: Temper tantrum succeeds in letting the child escape the clinic [TPD4 p230].)",
            "What is omission or time out? (Answer: Removal of a pleasant stimulus after a response, e.g. toy taken away [TPD4 p230].)",
            "Example of punishment in pedodontics? (Answer: Palatal rake or tongue crib for tongue thrusting [TPD4 p230].)",
            "Which operant types suit the dental office best? (Answer: Positive and negative reinforcement [TOP p133].)",
            "Who gave social learning theory and when? (Answer: Albert Bandura, 1963 [TPD4 p230].)",
            "Two essential components of social learning theory? (Answer: Modeling and reinforcement [TPD4 p231].)",
            "Name the processes of modeling. (Answer: Attentional, retention, motoric reproduction, reinforcement and motivation [TPD4 p231].)",
            "Four principle elements of social learning per TOP? (Answer: Antecedent determinants, consequent determinants, modelling, self-regulation [TOP p136].)"
        ]
    },

    # ------------------------------------------------------------------
    # TOPIC 6: MASLOW, MAHLER, COMPARISON
    # ------------------------------------------------------------------
    {
        "id": "behav_ch18_maslow_mahler",
        "title": "Maslow's Hierarchy of Needs, Mahler's Theory and Comparison of Psychological Theories",
        "badge": "Short Note Model",
        "category": "Behaviour Management",
        "reading_time": "10 min read",
        "key_points": [
            "Hierarchy of needs: given in 1943 by Abraham Maslow in 'A Theory of Human Motivation' (TPD4 Reference, p231); dated 1954 in the classification (TPD4 p218; TOP 'Masler (1954)', p135).",
            "Five levels, a triangular hierarchy from instinctive to rational intellectual motives: physiologic, safety, love and belonging, esteem, self-actualization (TPD4 Reference, p231-232).",
            "Maslow believed children need safety more than adults when they feel afraid (TPD4 Reference, p231).",
            "Mahler's theory (1933) categorises early childhood object relations: normal autistic, normal symbiotic and separation-individualisation phases (TOP Reference, p132).",
            "Separation-individualisation (5-36 months): differentiation 5-10, practicing 10-16, rapprochement 16-24, consolidation and object constancy 24-36 months (TOP Reference, p132-133).",
            "Stranger anxiety marks differentiation; separation anxiety marks the practicing period (TOP Reference, p133).",
            "TOP appendix item 8 lines up Mahler, Freud, Piaget and Erikson by age (TOP Reference, p737)."
        ],
        "clinical_pearl": "A frightened child is stuck on Maslow's second step - safety - so no praise or explanation (higher needs) works until the child feels safe; for the toddler, Mahler's stages say that safety means having the mother in sight.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Short Notes (5 Marks each):** (a) Maslow's hierarchy of needs; (b) Mahler's theory of object relations; (c) Comparison of psychological theories (*TOP appendix item 8*).
* **Brief Answers (2 Marks each):** (1) Five levels of Maslow's hierarchy; (2) Rapprochement crisis; (3) Characteristic anxiety of the differentiation subphase; (4) What is self-actualization? (5) Normal autistic phase."""
            },
            {
                "title": "2. Maslow's Hierarchy of Needs",
                "content": """### About the Theory *(TPD4 Reference, p231; TOP Reference, p135)*
* Given in **1943** by **Abraham Maslow** in his paper *A Theory of Human Motivation* (TPD4); "**Masler (1954)**" in TOP (the name is printed so).
* Classification of individual priority needs and motivations during personality development: a **five level triangular hierarchy** from the most basic to the most elaborate, trending from **instinctive** to more **rational intellectual** motives.
* TOP: Maslow believed in the **self-actualisation theory** - the need to understand the totality of a person:
  * Needs are arranged in a hierarchy; as one type is satisfied a higher-order need emerges; psychological needs become important only after basic needs are satisfied.
  * Motivation is constantly required - a never ending, fluctuating complex in almost all organisms.
  * **Pain avoidance, tension reduction and pleasure** act as sources of motivating behaviour.

### Levels (Fig. 18.9) *(TPD4 Reference, p231-232)*
| Level | Need | What it includes | Why it matters |
| :--- | :--- | :--- | :--- |
| 1 (base) | **Physiologic** | Food, water, air, sleep, clothing, oxygen, sex | Must be satisfied before others; unmet gives sickness, irritation, pain, discomfort or death |
| 2 | **Safety** | Physical and psychological safety: protection, stability, pain avoidance; security of home and family | Children need safety more than adults when they feel afraid |
| 3 | **Love and belonging** (social) | Affection, acceptance, inclusion in groups; affection from parents, peers, loved ones | To give and receive love; feeling of belonging |
| 4 | **Esteem** | Self-respect, self-esteem, respect of others; competence, achievement, success, independence | Desire to be acknowledged and appreciated |
| 5 (apex) | **Self-actualization** | All needs met; finding one's "passion or mission" | Reached by a very small group of people |

[NOTE] **Answer: 1943**. The books: **1943** (paper; TPD4 p231) versus **1954** (classification; TPD4 p218, TOP p135)."""
            },
            {
                "title": "3. Mahler's Theory (1933) - TOP Reference Only",
                "content": """This theory **categorises the early childhood object relations** to understand personality development *(TOP Reference, p132)*.

| Phase | Age (TOP p132) | Features |
| :--- | :--- | :--- |
| **1. Normal autistic phase** | 0-1 (TOP text prints "0 - 1 yrs") | State of half-sleep, half-wakefulness; achieving equilibrium with the environment |
| **2. Normal symbiotic phase** | 3-4 weeks to 4-5 months | Infant slightly aware of the caretaker but both still undifferentiated |
| **3. Separation-individualisation** | 5 to 36 months | Four subphases (Table 4.2) |

### Table 4.2: Separation-Individualisation Subphases *(TOP Reference, p133; read from page image)*
| Subphase | Age | Characteristics |
| :--- | :--- | :--- |
| **Differentiation** | 5-10 months | Infant becomes alert as cognitive and neurological maturation occurs; characteristic anxiety is **stranger anxiety**; differentiates between self and other |
| **Practicing period** | 10-16 months | Begins with **upright locomotion**; learns to separate from mother by crawling; **separation anxiety** present as the child still requires the mother for safety |
| **Rapprochement** | 16-24 months | Toddler more aware of physical separateness; shows mother new skills; mother's efforts to help fail, giving **temper tantrums**; **rapprochement crisis** - wants to be soothed but cannot accept help; resolved as skill improves |
| **Consolidation and object constancy** | 24-36 months | Definite sense of individuality; copes with mother's absence knowing she will return; improved sense of time; tolerates delay |

[NOTE] TOP p132 prints the normal autistic phase as "0 - 1 yrs" while the symbiotic phase starts at 3-4 weeks; the appendix places both under age 0-1 *(TOP p737)*. Recorded as printed.

[NOTE - extra, not in the source: the clinical message drawn from this table, that a toddler of 10-24 months is best treated with the mother in sight, follows from the separation anxiety described here and from Erikson's stage 1-2 dental applications (TPD4 p223).]"""
            },
            {
                "title": "4. Comparison of Psychological Theories (TOP Appendix Item 8)",
                "content": """*(TOP Reference, p737; read from page image)*

| Age | Mahler | Freud | Piaget | Eric Erickson |
| :--- | :--- | :--- | :--- | :--- |
| 0-1 | Normal autistic phase; normal symbiotic phase; 1st subphase of separation individuation - differentiation (5-10 months) | Oral phase (birth to 1 year) | Sensorimotor phase (birth to 2 years) | Basic trust vs basic mistrust (birth to 1 year) |
| 1-2 | 2nd subphase - practicing (10-16 months); 3rd subphase - rapprochement (16-24 months) | Anal phase (1 to 3 years) | " | Autonomy vs shame and doubt (1-3 years) |
| 2-3 | 4th subphase - consolidation and object constancy (2 to 3 years) | " | Preoperational phase (2 to 7 years) | " |
| 3-5 | - | Phallic - Oedipal phase (3-5 years) | " | Initiative vs guilt (3-5 years) |
| 5-6 | - | Latency period (5/6 to 11/12 years) | " | - |
| 6-11 | - | " | Concrete operational phase (7-11 years) | Industry vs inferiority (6-11 years) |
| 11+ | - | Genital phase from 11-12 years and beyond | Formal phase (11 years through adolescence) | Identity vs role confusion (11 years through end of adolescence) |

(" = continues from the row above. The appendix prints "Normal symbolic phase" for symbiotic.)

[NOTE] This appendix gives Freud's oral phase as **birth to 1 year** and anal **1 to 3 years**, whereas TPD4 gives **0-1.5** and **1.5-3 years** (TPD4 p220). **Answer:** oral **0-1.5**, anal **1.5-3 years**."""
            },
            {
                "title": "5. High-Yield Viva Pearls & Rapid Review",
                "content": """* Maslow: **5 levels**; base physiologic, apex **self-actualization** *(TPD4 p231-232)*.
* Maslow's paper: *A Theory of Human Motivation*, **1943** *(TPD4 p231)*.
* Mahler **1933**; separation-individualisation **5-36 months** *(TOP p132)*.
* Stranger anxiety - **differentiation**; separation anxiety - **practicing**; temper tantrums - **rapprochement** *(TOP p133)*.
* **Catch question:** who needs safety more when afraid, adult or child? The child (Maslow) *(TPD4 p231)*.
* **Catch question:** which Mahler subphase begins with upright locomotion? Practicing period *(TOP p133)*."""
            },
            {
                "title": "6. Must-Draw Diagram: Maslow's Pyramid",
                "content": """Draw a **five-tier pyramid**: physiologic (base), safety, love and belonging, esteem, self-actualization (apex), with one example per tier and an arrow from instinctive to rational motives. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Mahler's Separation-Individualisation Subphases",
                "headers": ["Subphase", "Age", "Key anxiety or event"],
                "rows": [
                    ["Differentiation", "5-10 months", "Stranger anxiety"],
                    ["Practicing", "10-16 months", "Separation anxiety; upright locomotion"],
                    ["Rapprochement", "16-24 months", "Rapprochement crisis; temper tantrums"],
                    ["Consolidation and object constancy", "24-36 months", "Tolerates mother's absence and delay"]
                ]
            }
        ],
        "must_draw": "Maslow's five-tier pyramid from physiologic needs at the base to self-actualization at the apex, one example per tier.",
        "viva_questions": [
            "Who gave the hierarchy of needs and in which paper? (Answer: Abraham Maslow, A Theory of Human Motivation, 1943 [TPD4 p231].)",
            "Name Maslow's five levels in order. (Answer: Physiologic, safety, love and belonging, esteem, self-actualization [TPD4 p231-232].)",
            "What is self-actualization? (Answer: All needs met; finding one's passion or mission; reached by very few [TPD4 p232].)",
            "Who needs safety more when afraid? (Answer: Children, according to Maslow [TPD4 p231].)",
            "Sources of motivating behaviour per Maslow in TOP? (Answer: Pain avoidance, tension reduction and pleasure [TOP p135].)",
            "What does Mahler's theory categorise? (Answer: Early childhood object relations [TOP p132].)",
            "Three phases of Mahler's theory? (Answer: Normal autistic, normal symbiotic, separation-individualisation [TOP p132].)",
            "Age of the normal symbiotic phase? (Answer: 3-4 weeks to 4-5 months [TOP p132].)",
            "Four subphases of separation-individualisation? (Answer: Differentiation, practicing, rapprochement, consolidation and object constancy [TOP p132].)",
            "Characteristic anxiety of differentiation? (Answer: Stranger anxiety [TOP p133].)",
            "What is the rapprochement crisis? (Answer: The child wants to be soothed by the mother but cannot accept her help [TOP p133].)",
            "What happens in consolidation and object constancy? (Answer: Sense of individuality; copes with the mother's absence knowing she will return [TOP p133].)",
            "Which four theorists does TOP appendix item 8 compare? (Answer: Mahler, Freud, Piaget, Erickson [TOP p737].)"
        ]
    }
]
