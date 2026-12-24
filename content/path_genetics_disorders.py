# -*- coding: utf-8 -*-
"""
Pedodontics Pro - Genetics in Pediatric Dentistry, Part 1: Basics and Disorders
Source: TOP Reference 12.1 to 12.3 (PDF p621-648). TPD4 Reference and TPD Reference have no chapter on genetics.
In the scan, p635-636 repeat p633-634, and p645-646 repeat p643-644.

Essay topics:
1. Basic Concepts in Genetics
2. Chromosomal Abnormalities
3. Genetic Basis of Dental Disorders
4. Single Gene, Multifactorial and Cancer Genetics
"""

CHAPTERS = [
    {
        "id": "path_top12_basic_concepts",
        "title": "Basic Concepts in Genetics: Phenotype, Genotype, Chromosome and Gene",
        "badge": "Long Essay Model",
        "category": "Oral Pathology and Forensics",
        "reading_time": "16 min read",
        "key_points": [
            "Phenotype is what can be observed; genotype is the inherited ability to produce it (TOP Reference, p621).",
            "The environment can alter the phenotype but not the genotype (TOP p621).",
            "Human diploid number 46; 22 pairs of autosomes (TOP p623, p625).",
            "Short arm p, long arm q, joined at the centromere; telomeres close the ends (TOP p625).",
            "Shapes: metacentric, submetacentric, acrocentric (TOP p627).",
            "Exons are kept in mature RNA; introns are spliced out (TOP p627).",
            "Telomeres shorten with each division; telomerase prevents this in cancer cells (TOP p628).",
            "Mitochondrial DNA has no introns (TOP p628)."
        ],
        "clinical_pearl": "A tanned skin is a changed phenotype with an unchanged genotype. The same idea explains a phenocopy, an environmental mimic of a genetic disorder (TOP p621, p624).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Describe the structure of a chromosome and a gene. Add a note on the branches of genetics.
* **Short Notes (5 Marks each):** (a) Phenotype and genotype; (b) Telomere; (c) Types of genes; (d) Exons and introns.
* **Brief Answers (2 Marks each), from the TOP self-assessment (p628):** (1) Why is DNA an acid? (2) Why does DNA have four bases instead of two? (3) Why are grooves necessary for DNA? (4) Why is telomeric DNA single stranded? (5) Why is mitochondrial DNA without introns? (6) Does the direction of coiling change the features of DNA? (7) What is the role of the 97% of junk DNA?"""
            },
            {
                "title": "2. Phenotype and Genotype",
                "content": """> **Genetics:** "is the study of genes at all levels from molecules to populations." *(TOP p621)*

> **Phenotype:** "The numerous features by which we recognize an organism form its phenotype." *(TOP p621)*

> **Genotype:** "The genotype represents a genetic identity card of an organism. It is the material that is transmitted from one generation to the next." *(TOP p621)*

* **Genetics** is also defined as "the scientific study of variation and heredity" *(TOP p624)*.
* Phenotype includes microscopic features and the capacity for reproduction, not only height and color.
* Offspring do not inherit phenotypes. They inherit the **ability to produce** them, which lies in the **genome** (total DNA of a cell).
* The environment changes expression but not the genotype: a caged animal loses its movement skills and regains them on release; skin tans *(TOP p621)*."""
            },
            {
                "title": "3. Branches of Genetics",
                "content": """*(TOP p622)*

| Branch | Studies |
| :--- | :--- |
| **1. Classical (Mendelian)** | External features from parents to offspring |
| **2. Cytogenetics** | Chromosomes of parents and siblings, or of one cell against others in a dividing tissue |
| **3. Molecular** | Chromosomal address, length and composition of genes |
| **4. Radiation** | Effect of radiation on chromosomes and nucleic acids |
| **5. Pharmacogenetics** | Role of genes in modifying drug effect |
| **6. Behavioural** | Genetic basis of behavior |
| **7. Reverse** | From mutant gene to its transcript; classical genetics goes from phenotype to gene |
| **8. Immunogenetics** | Hereditary and molecular side of immune reactions |
| **9. Biochemical** | Genetic mechanisms in biochemical pathways |
| **10. Population** | Factors changing gene frequency |
| **11. Developmental** | Genes in the development of organs |
| **12. Cancer** | Chromosomal and molecular basis of malignancy |
| **13. Clinical** | Correlates chromosomal and molecular data with symptoms |
| **14. Genetic counselling** | Predicts genetic disease in a family |
| **15. Gene therapy** | Transfers a normal gene to correct a defect |
| **16. DNA chip research** | DNA grafted on a silicon chip for rapid diagnosis, such as breast cancer |
| **17. Bioinformatics** | Software for protein, RNA and DNA databases |"""
            },
            {
                "title": "4. Glossary: Chromosomes and Cells",
                "content": """*(TOP p622-625)*

| Term | Meaning |
| :--- | :--- |
| Acentric fragment | Chromosome material lacking a centromere |
| Acrocentric chromosome | Eccentrically placed centromere |
| Aneuploidy | Number does not match a multiple of the haploid number |
| Autosomes | Chromosomes other than sex chromosomes, **22 pairs** |
| Banding | Differential staining: Q, G, C, R and T banding |
| Bivalent | Paired homologous chromosomes in meiosis |
| Cell cycle | Period from one division to the next |
| Centromere | Region that holds chromatids together |
| Chiasma | Crossing of chromatid strands in meiosis |
| Chromatids | Identical copies of a chromosome made by replication |
| Chromatin | DNA and protein of the interphase cell |
| Chromosomes | Small discrete nuclear bodies of genetic material |
| Clone (cytogenetics) | Two cells with the same extra or rearranged chromosome, or three with the same loss |
| Clone (molecular; tissue culture) | Identical plasmid copies; a cell line from one cell |
| Crossing over | Exchange between homologous chromosomes in meiosis |
| Culture; culture medium | Growth of cells in vitro; its nutrient solution |
| Double minutes | Small acentric paired fragments |
| Eukaryotes | Organisms with a nucleus and nuclear membrane |
| Fragile site | Most easily breakable region |
| Fragile X syndrome | Fragile site near the end of the long arm of X; causes mental retardation (as printed) |
| Homologous | Similar in size, shape and genetic composition |
| Idiogram | Graphic of a karyotype, to scale |
| In vitro; in vivo | Outside the body; within the body |
| Karyotype | Chromosomes arranged from largest to smallest by international guidelines |
| Marker chromosome | Abnormal, with a peculiar morphology |"""
            },
            {
                "title": "5. Glossary: Genes and Inheritance",
                "content": """*(TOP p622-625)*

| Term | Meaning |
| :--- | :--- |
| Acquired characteristics | Obtained fresh by an organism |
| Alleles | Alternative forms of a gene at the same locus |
| Antisense | Noncoding strand of DNA |
| Association | An allele in patients more often than chance explains |
| Carrier | Recessive heterozygote |
| cDNA | DNA complementary to a messenger RNA |
| Codon | Three adjacent bases that specify an amino acid |
| Dominant; recessive | Expressed in heterozygotes; only in homozygotes |
| Enhancers | DNA elements that magnify transcription |
| Euchromatin | DNA that actively transcribes |
| Exon; introns | Coding region; noncoding sequences that interrupt it |
| Gene | "an entire DNA sequence that is necessary for the synthesis of a functional polypeptide or RNA sequence" |
| Gene pool | All genes at a given locus in the population |
| Gene therapy | Introducing foreign genetic material to correct a defect |
| Genetic engineering | Artificial new combinations of DNA |
| Genetic marker | Feature used to follow inheritance |
| Genome | Complete set of genes of a species |
| Heterozygotes | One dominant and one recessive allele |
| Pedigree | Diagram of a family history |
| Penetrance | Magnitude of phenotypic effect of a gene |
| Phenocopy | Environmental mimic of a genetic disorder |
| Promoter | Signals RNA polymerase to start transcription |
| Restriction enzymes | Cleave DNA at specific sites |
| Reverse transcriptase | Makes DNA from RNA |
| Satellite DNA | Highly repetitive short DNA, not transcribed |
| Sex limited; sex linked | Expressed in one sex; gene carried on a sex chromosome |
| Transcription; translation | DNA to RNA; mRNA to polypeptide |
| Wild type | Most frequent form of the normal allele |
| X-linked | Genes on the X chromosome |"""
            },
            {
                "title": "6. Structure of a Chromosome",
                "content": """**Light microscope** *(TOP p625-627)*

* Seen in mitosis and meiosis at **1000 times** magnification. Diploid number **46**.
* **p arm** is upper and short, **q arm** is lower and long; the nonstaining gap is the **centromere**.
* **Telomeres** close the ends and stop fusion with neighbors.
* Types: **metacentric, submetacentric, acrocentric**.

| Chromatin | State | Note |
| :--- | :--- | :--- |
| **Heterochromatin** | Condensed | Reversible (X chromosome) or fixed (distal Y) |
| **Euchromatin** | Decondensed | Mostly active genes |

**Ultramicroscopic** *(TOP p625-626)*

* Nucleotide = nitrogen base + deoxyribose + phosphate. It is an **acid** because nucleotides are esters of phosphoric acid.
* Double helix of **Watson and Crick**: right handed B type. A, C, D, E and Z forms also exist; **only Z-DNA is left handed**.
* **Grooves:** wide **22** and narrow **12 Angstroms**; they bind histones and nonhistone proteins.
* Chromatin is attached to the nuclear scaffold, which joins the cytoskeleton at the nuclear envelope.
* **Four bases, not two:** AT-only DNA would code only 4 amino acids and GT-only 7, and folding would be restricted; 20 are needed.

| Level *(Fig. 12.1b, p626)* | Value |
| :--- | :--- |
| Helix width | 2 nm |
| Core histone; linker histone | 146 base pairs; 60 base pairs |
| Turns of DNA round the core | 1.8 |
| Nucleosome | 10-11 nm |
| Solenoid | 25-30 nm |
| Chromosome | 800-1200 nm; packing ratio 5,000 to 10,000 |
| Active DNA | 3% |

The figure prints 0.34 nm against a full turn; 0.34 nm is the distance between base pairs and a turn is 3.4 nm (extra)."""
            },
            {
                "title": "7. The Gene and Its Types",
                "content": """> **Gene:** "A gene is a combination of DNA segments that together constitute an expressible unit, leading to the formation of one or more RNA molecules." *(TOP p627)*

* **Parts:** the transcribed region and the regulatory sequences that flank it.
* **Length:** several hundred to over **2 million** base pairs, in alternating exons and introns.

| Type | Feature *(TOP p627-628)* |
| :--- | :--- |
| Antioncogene (tumor suppressor) | Controls growth; its inactivation leads to cancer |
| Oncogene | In tumor cells; activation turns normal cells into cancer cells |
| Proto-oncogene | Normal gene that becomes an oncogene by slight change |
| Housekeeping | Expressed in all cells for basic function |
| Luxury | Abundant in one cell type, such as ovalbumin in eggs |
| Tissue specific | Active only in a particular cell or time |
| Leaky | Mutant protein with partial enzyme activity |
| Lethal | Kills the organism or allows survival only in special conditions |
| Mimic | Different genes with the same effect |
| Overlapping | Extends over neighboring genes |
| Recessive | Controls a recessive character |
| Regulatory | Makes a repressor that switches off structural genes |
| Silent | Mutant with no detectable effect |"""
            },
            {
                "title": "8. Telomeres, Repetitive DNA and Other Forms",
                "content": """**Telomere** *(TOP p628)*

* The only region with a **single helical** DNA, as a hairpin.
* The lagging strand cannot be copied to its very end, so telomeres **shorten** at each division: a **"mitotic clock"**.
* In cancer cells **telomerase** prevents shortening.
* Genes near telomeres are repressed, as they get buried when DNA folds.

**Repetitive sequences** *(TOP p628)*: unique, moderately repetitive (LINE and Alu families) and highly repetitive. Unique and highly repetitive sequences are often in constitutive heterochromatin, suggesting a structural role.

**Other forms** *(TOP p628)*

* **Triple helix:** explored for treating AIDS and cancer.
* **Tetrahelix:** in guanine-rich DNA.
* **Mitochondrial DNA** has no introns, since mitochondria began as bacteria living in symbiosis."""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** which DNA is left handed? Z-DNA *(TOP p625)*.
* **Catch question:** which arm is short? The p arm *(TOP p625)*.
* **Catch question:** exon or intron leaves the nucleus? The exon reaches the cytoplasm *(TOP p627)*."""
            },
            {
                "title": "10. Must-Draw Diagram: Chromosome and Its Packing",
                "content": """Draw a **metaphase chromosome** with telomere, p arm, centromere and q arm, the three shapes, and the ladder of packing. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Phenotype versus Genotype (TOP p621)",
                "headers": ["Feature", "Phenotype", "Genotype"],
                "rows": [
                    ["Meaning", "Observable features", "Genetic material"],
                    ["Inherited", "No, only the ability is", "Yes"],
                    ["Environment", "Can change it", "Does not change it"]
                ]
            },
            {
                "title": "Exon versus Intron (TOP p624, p627)",
                "headers": ["Feature", "Exon", "Intron"],
                "rows": [
                    ["Codes", "Yes", "No"],
                    ["Mature RNA", "Present", "Spliced out"],
                    ["Mitochondrial DNA", "Present", "Absent"]
                ]
            }
        ],
        "must_draw": "Metaphase chromosome with labels, three chromosome shapes and the levels of DNA packing.",
        "viva_questions": [
            "Define phenotype. (Answer: The numerous features by which we recognize an organism [TOP p621].)",
            "Define genotype. (Answer: The genetic identity card, transmitted from one generation to the next [TOP p621].)",
            "Does tanning alter the genotype? (Answer: No, only the phenotype [TOP p621].)",
            "How many autosomes? (Answer: 22 pairs [TOP p623].)",
            "What is a karyotype? (Answer: Chromosomes arranged by size, largest first [TOP p624].)",
            "What is a codon? (Answer: Three adjacent bases that specify an amino acid [TOP p623].)",
            "What is a phenocopy? (Answer: An environmentally induced mimic of a genetic disorder [TOP p624].)",
            "Three types of human chromosome? (Answer: Metacentric, submetacentric, acrocentric [TOP p627].)",
            "Why is DNA an acid? (Answer: Its nucleotides are esters of phosphoric acid [TOP p625].)",
            "Why are there grooves on DNA? (Answer: To bind histones and nonhistone proteins [TOP p625].)",
            "Which DNA is left handed? (Answer: Z-DNA [TOP p625].)",
            "Parts of a gene? (Answer: Transcribed region and flanking regulatory sequences [TOP p627].)",
            "What is a proto-oncogene? (Answer: A normal gene that becomes an oncogene by slight alteration [TOP p627].)",
            "Why is the telomere a mitotic clock? (Answer: Its length shows the number of divisions [TOP p628].)",
            "What does telomerase do? (Answer: Prevents telomere shortening in cancer cells [TOP p628].)",
            "Why does mitochondrial DNA lack introns? (Answer: It is of prokaryotic origin [TOP p628].)"
        ]
    },
    {
        "id": "path_top12_chromosomal",
        "title": "Chromosomal Abnormalities: Structural and Numerical",
        "badge": "Long Essay Model",
        "category": "Oral Pathology and Forensics",
        "reading_time": "10 min read",
        "key_points": [
            "Chromosomal disorders are severe because many genes are involved (TOP Reference, p629).",
            "A change must be about 10 million base pairs long to be seen under the microscope (TOP p629).",
            "Structural: deletion, inversion, translocation, duplication, isochromosome; insertion in the figure (TOP p629, p631).",
            "Robertsonian translocation: two acrocentric chromosomes fuse (TOP p629).",
            "Aneuploidy: 45 or 47. Polyploidy: 69 or 92 (TOP p630).",
            "Causes: nondisjunction, anaphase lag, multiple gametic fertilization (TOP p630).",
            "Monosomy: Turner. Trisomy: Down, Edwards, Klinefelter (TOP p631).",
            "Deletion: cri-du-chat. Translocation: leukemia, lymphoma (TOP p631)."
        ],
        "clinical_pearl": "One feature alone, such as short stature, proves nothing. Suspect a syndrome only when features occur in combination (TOP p630).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Classify chromosomal abnormalities. Describe the mechanisms by which structural aberrations arise *(TOP self-assessment, p640)*.
* **Short Notes (5 Marks each):** (a) Aneuploidy and polyploidy; (b) Nondisjunction; (c) Translocation; (d) Clinical features of Turner and Klinefelter syndromes.
* **Brief Answers (2 Marks each):** (1) Why are chromosomal disorders severe? *(TOP p639)*; (2) Microdeletion syndrome *(TOP p639)*; (3) Ring chromosome; (4) Isochromosome; (5) Anaphase lag. TOP also asks (p640): Why are X-chromosomal disorders found more often than autosomal ones? Why is no Y-linked disorder reported? Which disease gene has been identified in Down syndrome?"""
            },
            {
                "title": "2. Definition and General Principles",
                "content": """*(TOP p629)*

* Every disease results from interaction between genetic makeup and environment: physical (X-rays, ultraviolet), chemical or gaseous.
* When the abnormal genes act so strongly that no outside insult is needed and the disease runs in the family with predictable accuracy, it is a **genetic disease**.
* Seen at birth, it is **congenital**; others take decades.
* **Chromosomal disorders are severe** as large segments with many genes are involved.
* A single base mutation is not visible. A change must cover about **10 million base pairs** to be detected.

> **Microdeletion syndromes:** "Syndromes warranting a high resolution analysis of prophase or prometaphase chromosomes are called microdeletion syndromes." *(TOP p629)*

> **Syndrome:** "A syndrome represents a collection of symptoms and signs caused by a particular genetic makeup." *(TOP p630)*"""
            },
            {
                "title": "3. Structural Abnormalities",
                "content": """*(TOP p629)* TOP says "four mechanisms" but lists five, and Fig. 12.4 adds insertion.

| Mechanism | What happens | Result *(Fig. 12.4, p631)* |
| :--- | :--- | :--- |
| **Deletion** | A portion breaks away. Two terminal deletions with fusion of the ends form a **ring chromosome** | **Cri-du-chat** |
| **Inversion** | Broken part reattaches in reverse | More miscarriages |
| **Translocation** | **Reciprocal:** two chromosomes exchange segments. **Robertsonian:** two acrocentrics fuse near the centromere and lose the short arms | **Leukemia, lymphoma** |
| **Duplication** | A region is over-represented | Abnormal segregation in carriers of translocation or inversion |
| **Transverse centromeric division** | Centromere splits transversely: **isochromosome**, one arm duplicated and the other lost | - |
| **Insertion** | (Figure only) | Gene disruption |

Fig. 12.3 (p630) also shows double minutes and dicentric chromosomes."""
            },
            {
                "title": "4. Numerical Abnormalities",
                "content": """*(TOP p630-631)*

| Type | Meaning | Number | Outcome |
| :--- | :--- | :--- | :--- |
| **Aneuploidy** | Not an exact multiple of the haploid number | **45, 47** | Monosomy: **Turner**. Trisomy: **Down, Edwards, Klinefelter** |
| **Polyploidy** | More than diploid, and an exact multiple | **69, 92** | Triploidy, tetraploidy: embryo usually aborts |

**How they arise**

1. **Nondisjunction:** both chromatids go to one pole. One monosomic and one trisomic cell.
2. **Anaphase lag:** one chromosome is slow and left out. One monosomic and one normal cell.
3. **Multiple gametic fertilization:** dispermy, two sperms with one ovum, gives a triploid zygote.

Failure of **cytokinesis** also gives polyploidy."""
            },
            {
                "title": "5. Clinical Features in the TOP Figures",
                "content": """| Down (Fig. 12.5a, p632) | Turner (Fig. 12.5b, p633) | Klinefelter (Fig. 12.5c, p634) |
| :--- | :--- | :--- |
| Mental retardation (as printed), round cranium | Short stature | Tall, slim, eunuchoid stature |
| Epicanthic folds, **hypertelorism** | Low posterior hairline, **webbed neck** | Weak facial hair, coarse voice |
| Dysplastic ears, short nose with upturned nares | Auditory defects | Normal or mildly reduced intelligence |
| Small mouth, protruding wrinkled tongue | Broad chest, widely spaced nipples, small breasts | **Gynecomastia** |
| Abundant neck skin | Coarctation of the aorta | Low plasma testosterone |
| Congenital heart defects | Cubitus valgus, hypoplastic nails | Hypogonadism, feminized habitus |
| Intestinal stenosis, megacolon, umbilical hernia | Pigmented nevi | Osteoporosis |
| Short broad hands, **simian crease**, gap between 1st and 2nd toes, short feet | Streak ovaries, infertility, amenorrhea | |
| Hypotonia, acute lymphoblastic leukemia, weak libido | Sparse pubic hair, underdeveloped genitalia | |

**Answer: hypotelorism.** Radiographic studies measured a reduced distance between the orbits (extra), as TPD4 prints *(p960)*; TOP prints hypertelorism. The oral findings are in the Chapter 74 topic "Chromosomal Syndromes"."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** 69 chromosomes, aneuploid or polyploid? Polyploid (triploid) *(TOP p630)*.
* **Catch question:** which accident leaves one normal cell? Anaphase lag *(TOP p630)*.
* **Catch question:** which chromosomes take part in a Robertsonian translocation? Acrocentric *(TOP p629)*."""
            },
            {
                "title": "7. Must-Draw Diagram: Classification and Mechanisms",
                "content": """Draw the **tree** of numerical and structural changes with sketches of each rearrangement. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Nondisjunction versus Anaphase Lag (TOP p630)",
                "headers": ["Feature", "Nondisjunction", "Anaphase lag"],
                "rows": [
                    ["Fault", "Both chromatids go to one pole", "One chromosome moves slowly"],
                    ["Cell 1", "Trisomic", "Normal diploid"],
                    ["Cell 2", "Monosomic", "Monosomic"]
                ]
            },
            {
                "title": "Reciprocal versus Robertsonian Translocation (TOP p629)",
                "headers": ["Feature", "Reciprocal", "Robertsonian"],
                "rows": [
                    ["Event", "Exchange of segments", "Fusion near the centromere"],
                    ["Chromosomes", "Any two (extra)", "Two acrocentrics"],
                    ["Loss", "None stated", "Short arms"]
                ]
            }
        ],
        "must_draw": "Tree of chromosomal abnormalities with sketches of deletion, inversion, translocation, duplication and isochromosome.",
        "viva_questions": [
            "Why are chromosomal disorders severe? (Answer: Huge DNA segments with many genes are involved [TOP p629].)",
            "Smallest change visible under the microscope? (Answer: About 10 million base pairs [TOP p629].)",
            "How is a ring chromosome formed? (Answer: Two terminal deletions, then fusion of the broken ends [TOP p629].)",
            "What is an inversion? (Answer: The broken part reattaches in reverse orientation [TOP p629].)",
            "What is an isochromosome? (Answer: Transverse division of the centromere with one arm duplicated and the other lost [TOP p629].)",
            "What is aneuploidy? (Answer: Number not an exact multiple of the haploid, such as 45 or 47 [TOP p630].)",
            "What is polyploidy? (Answer: More than diploid and an exact multiple, such as 69 or 92 [TOP p630].)",
            "What does nondisjunction produce? (Answer: One monosomic and one trisomic cell [TOP p630].)",
            "What is dispermy? (Answer: Two sperms fertilize one ovum, giving a triploid zygote [TOP p630].)",
            "Example of monosomy? (Answer: Turner syndrome [TOP p631].)",
            "Example of a deletion syndrome? (Answer: Cri-du-chat [TOP p631].)",
            "Diseases linked with translocation? (Answer: Leukemia and lymphoma [TOP p631].)",
            "Neck in Turner syndrome? (Answer: Webbed [TOP p633].)",
            "Build in Klinefelter syndrome? (Answer: Tall, slim, eunuchoid [TOP p634].)"
        ]
    },
    {
        "id": "path_top12_dental_disorders",
        "title": "Genetic Basis of Dental Disorders",
        "badge": "Long Essay Model",
        "category": "Oral Pathology and Forensics",
        "reading_time": "10 min read",
        "key_points": [
            "Three common dental problems with a genetic basis: malocclusion, periodontal disease, caries (TOP Reference, p630).",
            "Most malocclusion is multifactorial (TOP p637).",
            "X chromosome mainly regulates enamel thickness; Y affects enamel and dentin (TOP p637).",
            "Amelogenin gene: distal short arm of X and pericentromeric region of Y (TOP p637).",
            "47,XXY: facial prognathism. 45,X: retrognathic face (TOP p637).",
            "Class I and II HLA antigens are studied in early onset periodontal disease (TOP p638).",
            "Caries in rats: about 50% genetic contribution (TOP p639).",
            "Dentinogenesis imperfecta: types I, II and III (TOP p639)."
        ],
        "clinical_pearl": "When a child has early onset periodontitis, examine the brothers, sisters and parents too. Close relatives need screening (TOP p639).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Discuss the role of genetics in malocclusion, periodontal disease and dental caries.
* **Short Notes (5 Marks each):** (a) DNA probe *(TOP self-assessment, p640)*; (b) Genetic contribution to caries *(TOP p640)*; (c) Biomimetic materials *(TOP p640)*; (d) Gene replacement therapy in dentistry *(TOP p640)*.
* **Brief Answers (2 Marks each):** (1) Amelogenin gene; (2) Proline-rich proteins; (3) HLA and periodontitis; (4) Types of dentinogenesis imperfecta; (5) Drawbacks of DNA probes."""
            },
            {
                "title": "2. Occlusal Variation and Craniofacial Growth",
                "content": """*(TOP p637)*

* Occlusion depends on tooth size, arch size and shape, number and arrangement of teeth, jaw size and relation, and soft tissues.
* Most malocclusion is a **variation from normal** without a clear cause, with **multifactorial inheritance**. Some follow syndromes, embryological defects or trauma. Racial admixture is said to increase it.

| Chromosome | Effect |
| :--- | :--- |
| **X** | Mainly **enamel thickness**; cranial base (growth at the synchondroses); mandibular shape |
| **Y** | **Enamel and dentin** |
| **47,XXY (Klinefelter)** | Marked facial **prognathism**, mostly mandibular |
| **45,X (Turner)** | **Retrognathic** face, short mandible, flattened cranial base angle |

**Amelogenin**

* A major enamel matrix protein secreted by ameloblasts; directs growth of hydroxyapatite crystals.
* Gene on **both X and Y**, mainly X: **distal part of the short arm of X** and **pericentromeric region of Y**.
* Its mutation is linked to some X-linked types of **amelogenesis imperfecta**.

**Functional matrix concept:** skeletal form is determined by surrounding soft tissue. Twin studies show genetic variance in **masseter** activity and form."""
            },
            {
                "title": "3. Periodontal Disease",
                "content": """*(TOP p637-639)*

* Plaque is necessary but **not sufficient**. Some patients with heavy plaque have little disease; others with little plaque lose much support.
* **HLA:** Class I and II antigens are associated with early onset disease.
* **Modifying factors** alter host response to bacteria. **Predisposing factors** increase plaque or hinder its removal.

| Factor with a genetic side | How it acts |
| :--- | :--- |
| Crown and root form | Plaque accumulation |
| Enamel and dentin anomalies | Rough surface; poor appearance lowers motivation for hygiene |
| Cementopathia, cemental tears | Poor attachment of ligament fibers |
| Diabetes, rheumatoid arthritis | Host response cannot cope with bacteria |

**Clinical value:** explains variability, helps diagnosis, tells us to screen close relatives, and may reveal a syndrome."""
            },
            {
                "title": "4. DNA Probes",
                "content": """> "DNA probe identifies species-specific sequences of nucleic acid that make up DNA, thereby permitting identification of organisms." *(TOP p638)*

**Principle:** two complementary strands separate and rebind.

1. Lyse the marker pathogen and remove its DNA.
2. Denature to single strands; label with a **radioactive isotope**.
3. Lyse and denature the plaque sample; fix its strands to filter paper.
4. Expose to the **DNA library**.

**Library:** A. actinomycetemcomitans, P. gingivalis, B. intermedius, C. rectus, E. corrodens, F. nucleatum, T. denticola.

**Drawbacks:** only a few putative pathogens; no information on **antibiotic sensitivity**."""
            },
            {
                "title": "5. Dental Hard Tissues and Caries",
                "content": """*(TOP p639)*

* **Amelogenesis imperfecta:** autosomal dominant, autosomal recessive or X-linked. In X-linked disease there is **no male to male transmission**, since the father gives his son the Y.
* **Dentinogenesis imperfecta** (Shields, printed 1967): **type I** with osteogenesis imperfecta; **type II** without; **type III** brandywine type. Types II and III can occur in one family.
* **Dentinal dysplasia:** autosomal dominant.
* **Caries:** about **50%** genetic contribution in rats. **Yu et al, 1988:** caries experience is associated with salivary **proline-rich proteins**, inherited as autosomal dominant. No linkage study yet.

Shields' classification is usually dated 1973 (extra)."""
            },
            {
                "title": "6. Gene Replacement and Biomimetic Materials",
                "content": """*(TOP p639)*

* **Gene replacement** for host and parasite genomes is a growing field in periodontal disease.
* A beneficial gene put into blood immune cells from HIV patients can **block replication** of the virus. It does not eliminate it, but prevents activation.
* **Biomimetic materials:** genetically engineered, on trial, to mimic tooth and regenerate it. TOP reports a **"BRAX-I" gene** (as printed) controlling enamel growth, used as a **gel** on a cavity to regrow enamel.

These are statements of an older book and are not current treatment (extra)."""
            },
            {
                "title": "7. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** can plaque alone cause periodontitis? It is needed but not sufficient *(TOP p637)*.
* **Catch question:** can a father pass X-linked amelogenesis imperfecta to his son? No *(TOP p639)*.
* **Catch question:** which sex chromosome acts on dentin? Y *(TOP p637)*."""
            },
            {
                "title": "8. Must-Draw Diagram: Genes and the Mouth",
                "content": """Draw the **X and Y chromosomes** with the amelogenin sites and arrows to enamel, dentin and jaws, and the steps of a DNA probe. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Effect of X and Y Chromosomes (TOP p637)",
                "headers": ["Feature", "X", "Y"],
                "rows": [
                    ["Tooth tissue", "Mainly enamel thickness", "Enamel and dentin"],
                    ["Amelogenin gene", "Distal short arm, predominant", "Pericentromeric region"],
                    ["Face", "Extra X: prognathic; one X: retrognathic", "Influences growth"]
                ]
            },
            {
                "title": "Modifying versus Predisposing Factors (TOP p638)",
                "headers": ["Feature", "Modifying", "Predisposing"],
                "rows": [
                    ["Acts on", "Host response", "Plaque accumulation or removal"],
                    ["Example", "Diabetes", "Rough enamel, root form"]
                ]
            }
        ],
        "must_draw": "X and Y chromosomes with amelogenin sites and their dental effects, and the steps of a DNA probe.",
        "viva_questions": [
            "Three common dental problems with a genetic basis? (Answer: Malocclusion, periodontal disease and dental caries [TOP p630].)",
            "Inheritance of most malocclusion? (Answer: Multifactorial [TOP p637].)",
            "What does the X chromosome regulate in teeth? (Answer: Mainly enamel thickness [TOP p637].)",
            "Face in 47,XXY? (Answer: Prognathic, mostly the mandible [TOP p637].)",
            "Face in 45,X? (Answer: Retrognathic with a short mandible [TOP p637].)",
            "Where is the amelogenin gene? (Answer: Distal short arm of X and pericentromeric region of Y [TOP p637].)",
            "Function of amelogenin? (Answer: Directs growth of hydroxyapatite crystals [TOP p637].)",
            "Which antigens are linked to early onset periodontitis? (Answer: HLA Class I and II [TOP p638].)",
            "What is a DNA probe? (Answer: Identifies species-specific nucleic acid sequences to identify organisms [TOP p638].)",
            "Drawbacks of DNA probes? (Answer: Few pathogens covered; no antibiotic sensitivity [TOP p638].)",
            "Genetic share in caries? (Answer: About 50% in rats [TOP p639].)",
            "Which salivary protein is associated with caries? (Answer: Proline-rich proteins, Yu et al 1988 [TOP p639].)",
            "Type I dentinogenesis imperfecta? (Answer: With osteogenesis imperfecta [TOP p639].)",
            "Type III? (Answer: Brandywine type [TOP p639].)"
        ]
    },
    {
        "id": "path_top12_single_gene",
        "title": "Single Gene, Multifactorial and Cancer Genetics",
        "badge": "Long Essay Model",
        "category": "Oral Pathology and Forensics",
        "reading_time": "14 min read",
        "key_points": [
            "About 1200 single gene disorders; over 5% of hospital admissions (TOP Reference, p641).",
            "Autosomal dominant: every generation, 50% risk, structural proteins (TOP p641).",
            "Autosomal recessive: appears suddenly, consanguinity, defective enzymes (TOP p643).",
            "X-linked: no male to male transmission (TOP p643, p647).",
            "X-linked recessive: males affected through carrier females; may skip a generation (TOP p647).",
            "Multifactorial: cleft lip and palate, diabetes, hypertension, spina bifida (TOP p647).",
            "Imprinting on 15q11-q13: Angelman from maternal, Prader-Willi from paternal deletion (TOP p647-648).",
            "CML t(9;22) bcr-abl; Burkitt t(8;14) c-myc; retinoblastoma 13q14 (TOP p648)."
        ],
        "clinical_pearl": "First look for father to son transmission in the pedigree. If it is present, the disorder is not X-linked (TOP p641-643).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Describe the patterns of inheritance of single gene disorders with dental examples.
* **Short Notes (5 Marks each):** (a) Multifactorial inheritance; (b) Genomic imprinting; (c) X-linked recessive inheritance; (d) Mechanism of malignant change by oncogenes *(TOP self-assessment, p648)*.
* **Brief Answers (2 Marks each), from TOP p648:** (1) Why is autosomal recessive disease less frequent than dominant? (2) Why are more females affected by X-linked disorders? (3) Why are Y-linked disorders very rare? Also: (4) Trinucleotide repeats; (5) Philadelphia translocation."""
            },
            {
                "title": "2. Definitions",
                "content": """> **Mutations:** "Variations that influence gene function are usually referred to as mutations." *(TOP p641)*

> **Polymorphisms:** "Other variations that do not affect health or functioning of an organism are called polymorphisms." *(TOP p641)*

* Mutations arise in somatic or germ cells; only **germ cell** changes are heritable.
* Genes are never dominant or recessive; their **protein products** produce the pattern.
* About **1200** single gene disorders, over **5%** of hospital admissions. Autosomal or sex chromosome linked."""
            },
            {
                "title": "3. Autosomal Dominant and Recessive",
                "content": """| Feature | Autosomal dominant *(Table 12.1, p641)* | Autosomal recessive *(Table 12.2, p643)* |
| :--- | :--- | :--- |
| **Genes affected** | At least one of the pair | Both |
| **Family** | Each generation, vertical; affected parent | Appears **suddenly**; most offspring normal; parent may or may not be affected |
| **Onset** | Delayed | Early |
| **Expression** | Variable | Less variable; homozygotes uniform |
| **Protein** | **Structural** | **Enzymes** |
| **Sex** | Equal; both parents transmit equally | Equal |
| **Risk** | **50%** for each child | **25%** when both parents are carriers *(p652)* |
| **Special** | Most patients heterozygotes | **Consanguinity** greatly raises incidence |
| **Confounding factor** | Without male to male transmission looks like X-linked dominant | Multiple cases may not occur in small families |
| **Examples** | Osteogenesis imperfecta, mesiodens, hypocalcified type I (amelogenesis imperfecta, extra), hereditary dentinogenesis imperfecta, dentin dysplasia (radicular), Apert's syndrome | Dentin dysplasia (coronal), amelogenesis imperfecta (hypocalcified type II), hypophosphatasia, Hurler's syndrome |

Recessive disease is rarer because **two** abnormal genes are needed *(p643)*."""
            },
            {
                "title": "4. X-Linked Dominant and Recessive",
                "content": """A female may be heterozygous or homozygous. A male has one X (**hemizygous**) and shows the full effect. Severely affected male fetuses are often aborted, so affected females predominate *(TOP p643)*.

| Feature | X-linked dominant *(Table 12.3, p643)* | X-linked recessive *(Table 12.4, p647)* |
| :--- | :--- | :--- |
| **Who** | Both sexes, males more severely | Mostly **males** |
| **Father to son** | **Never** | **Never** |
| **Affected father** | **All daughters affected** | Gives the gene only to daughters |
| **Mother** | Affected heterozygote transmits equally to both sexes | Carrier has **25%** chance of an affected son; affected female transmits equally to her children |
| **Family** | Female to female transmission; few liveborn sons | Males related through **carrier females**; may **skip a generation** |
| **Confounding factor** | Resembles autosomal dominant; excess females and no male to male transmission settle it | Consanguinity can make it resemble X-linked dominant |
| **Examples** | Xg blood group, vitamin D resistant rickets, orofacial digital syndrome type I, Melnick-Needles syndrome | Duchenne and Becker muscular dystrophy, Lesch-Nyhan, hemophilia A and B, Fabry, amelogenesis imperfecta (hypoplastic hypomature) |

Table 12.4 also prints "capability of transmission is the same in both the affected parents", "most patients are heterozygotes" and "50% risk" for each child. These match Table 12.1 for autosomal dominant and look like a printing error.

The text on p643 says X-linked recessive disorders arise "in female recessive homozygotes or less frequently male hemizygotes". Table 12.4 and the usual teaching (extra) are the opposite: **mostly males**."""
            },
            {
                "title": "5. Sex-Limited, Sex-Influenced and Y-Linked",
                "content": """*(TOP p643, p647)*

* **Male limited sexual precocity:** autosomal; adolescence at about **4 years** in boys. Females are unaffected but transmit it.
* **Male pattern baldness:** like an autosomal dominant trait, but needs male testosterone levels. Female carriers show thinning of hair, more so if given testosterone.
* **Hemochromatosis** (sex-influenced): massive iron deposits in the liver, commoner in males; menstrual loss protects females.
* **Y-linked:** ruled out by TOP, as Y carries little beyond the **testis determining factor (TDF)**. Hairy ears and webbed toes are now linked to modified autosomal inheritance."""
            },
            {
                "title": "6. Multifactorial Disease, Imprinting and Trinucleotide Repeats",
                "content": """**Multifactorial** *(TOP p647)*

* Two or more mutant genes with the **environment**. "Polygenic" is misleading as it leaves out the environment.
* **Threshold:** beyond it the environment decides severity.
* Recurrence is the **same for all first degree relatives** and falls with distance.
* **Examples:** essential hypertension, coronary heart disease, diabetes mellitus, peptic ulcer, schizophrenia, **cleft lip and palate**, spina bifida.

**Genomic imprinting** *(TOP p647-648)*: a gene or region is inactivated according to the parent it came from. Region **15q11-q13**:

| Syndrome | Deletion on |
| :--- | :--- |
| **Angelman** | **Maternal** chromosome 15 |
| **Prader-Willi** | **Paternal** chromosome 15 |

**Trinucleotide repeats** *(TOP p648)*: expansion of triplets such as CTG and CGG. Fragile X, myotonic dystrophy, Huntington disease."""
            },
            {
                "title": "7. Cancers from Gene Changes",
                "content": """Cancer follows from **oncogenes** present or **tumor suppressor genes** absent. "Tumor suppressor" is better than "antioncogene", as these genes have many normal roles *(TOP p648)*.

| Cancer | Change | Mechanism *(TOP p648)* |
| :--- | :--- | :--- |
| **Chronic myeloid leukemia** | Exchange between **9q34 and 22q11** | c-abl joins bcr: **Bcr-Abl** fusion protein. First consistent chromosome aberration in any cancer (Nowell and Hungerford, **1960**; printed "Novel") |
| **Burkitt's lymphoma** | **8q24 and 14q32** | c-myc joins IgH, which has a high transcription rate: c-myc amplified **2-10 times** |
| **Retinoblastoma** | Deletion of **13q14**, RB gene | RB normally checks growth in G1 and S; loss of **both copies** gives uncontrolled growth |"""
            },
            {
                "title": "8. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** a hemophiliac father and a healthy noncarrier mother: are the sons safe? Yes, he gives them only his Y *(TOP p647)*.
* **Catch question:** structural protein or enzyme? Dominant means structural, recessive means enzyme *(TOP p641, p643)*.
* **Catch question:** Prader-Willi, father or mother? Paternal deletion *(TOP p647-648)*."""
            },
            {
                "title": "9. Must-Draw Diagram: Four Pedigrees",
                "content": """Draw **four small pedigrees**, one for each pattern. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Autosomal Dominant versus Recessive (TOP p641-643, p652)",
                "headers": ["Feature", "Dominant", "Recessive"],
                "rows": [
                    ["Risk to child", "50%", "25%"],
                    ["Generations", "Every one", "Appears suddenly"],
                    ["Protein", "Structural", "Enzyme"],
                    ["Onset", "Delayed", "Early"]
                ]
            },
            {
                "title": "Angelman versus Prader-Willi (TOP p647-648)",
                "headers": ["Feature", "Angelman", "Prader-Willi"],
                "rows": [
                    ["Region", "15q11-q13", "15q11-q13"],
                    ["Deleted copy", "Maternal", "Paternal"]
                ]
            }
        ],
        "must_draw": "Four pedigrees: autosomal dominant, autosomal recessive, X-linked dominant and X-linked recessive.",
        "viva_questions": [
            "Mutation or polymorphism? (Answer: Mutation influences gene function; polymorphism does not affect health [TOP p641].)",
            "Risk in autosomal dominant disease? (Answer: 50% for each child of an affected parent [TOP p641].)",
            "Dental examples of autosomal dominant disease? (Answer: Dentinogenesis imperfecta, radicular dentin dysplasia, mesiodens [TOP p641].)",
            "Why is recessive disease less common? (Answer: Both genes must be abnormal [TOP p643].)",
            "Effect of consanguinity? (Answer: Greatly increases recessive disease [TOP p643].)",
            "Examples of recessive disease? (Answer: Hypophosphatasia, Hurler's syndrome [TOP p643].)",
            "Hallmark of X-linked inheritance? (Answer: No male to male transmission [TOP p643, p647].)",
            "Children of a father with X-linked dominant disease? (Answer: All daughters affected, no sons [TOP p643].)",
            "Example of X-linked dominant disease? (Answer: Vitamin D resistant rickets [TOP p643].)",
            "Example of X-linked recessive disease? (Answer: Hemophilia A and B [TOP p647].)",
            "Why are Y-linked disorders ruled out? (Answer: Y carries little beyond the testis determining factor [TOP p647].)",
            "Inheritance of cleft lip and palate? (Answer: Multifactorial [TOP p647].)",
            "Which parent's chromosome is deleted in Angelman syndrome? (Answer: The mother's [TOP p647].)",
            "Diseases with trinucleotide repeats? (Answer: Fragile X, myotonic dystrophy, Huntington disease [TOP p648].)",
            "Translocation in chronic myeloid leukemia? (Answer: 9q34 with 22q11, giving Bcr-Abl [TOP p648].)",
            "Gene amplified in Burkitt's lymphoma? (Answer: c-myc, 2 to 10 times [TOP p648].)",
            "Site of the RB gene? (Answer: 13q14 [TOP p648].)"
        ]
    }
]
