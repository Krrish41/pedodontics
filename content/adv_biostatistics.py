# -*- coding: utf-8 -*-
"""
Pedodontics Pro - Section 19: Research Methodology in Pedodontics
Chapter 87: Biostatistics in Dentistry
Sources: TPD4 Reference Ch 87 (PDF p1075-1085) and TOP Reference 14.2, biostatistics part (PDF p703-706).
The 3rd edition (TPD Reference Ch 82, p976-984) was compared: a few sampling lines only it has are tagged TPD.
The epidemiology part of TOP 14.2 is in the Chapter 88 module.

Essay topics:
1. Biostatistics: Definition, Uses, Data and its Presentation
2. Sampling: Methods, Sample Size and Errors
3. Measures of Central Tendency, Variability and Normal Distribution
4. Tests of Significance
"""

CHAPTERS = [
    {
        "id": "adv_ch87_data",
        "title": "Biostatistics: Definition, Uses, Data and its Presentation",
        "badge": "Long Essay Model",
        "category": "Advances and Research",
        "reading_time": "12 min read",
        "key_points": [
            "Biostatistics: statistics applied to data from biological sciences (TPD4 Reference, p1075).",
            "John Graunt (1620-1674): father of health statistics (TPD4 p1075).",
            "Qualitative data: nominal, ordinal, dichotomous. Quantitative: interval, ratio (TPD4 p1076).",
            "Interval scale has no absolute zero (centigrade); ratio scale has one (Kelvin) (TPD4 p1076).",
            "First regular census in India 1881; Census Act 1948 (TPD4 p1076).",
            "Two presentations: tabulation, and charts and diagrams (TPD4 p1079).",
            "Pie chart angle = class frequency x 360 / total observations (TPD4 p1082)."
        ],
        "clinical_pearl": "Match the chart to the question: trend over time, line diagram; two variables, scatter diagram; geography, spot map; the common man, pictogram (TPD4 p1081-1082).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** (a) Define biostatistics and explain its uses in dentistry; (b) Classify the different types of charts for presentation of data *(TPD4 questionnaire, p1085)*.
* **Short Notes (5 Marks each):** (a) Types of data; (b) Histogram and frequency polygon; (c) Census.
* **Brief Answers (2 Marks each):** (1) Nominal and ordinal data; (2) Interval and ratio scale; (3) Pie chart; (4) Pictogram; (5) John Graunt."""
            },
            {
                "title": "2. Definitions",
                "content": """> **Statistic or datum:** "is measured or counted fact or piece of information stated as figure." *(TPD4 p1075)*

> **Statistics:** "Principles and methods for collection, presentation, analysis, and interpretation of numerical data" *(TPD4 p1075)*

> **Biostatistics:** "Tool of statistics applied to the data that is derived from biological sciences." *(TPD4 p1075)*

> **Data:** "A collective recording of observations either numeric or otherwise is called data." *(TPD4 p1076)*

* **Origin of the word:** Italian "Statista" (statesman); German "Statistik" (political state).
* **John Graunt (1620-1674):** father of health statistics.
* **Lord Kelvin** opens the chapter: when you can measure and express in numbers, you know something about it."""
            },
            {
                "title": "3. Uses of Biostatistics",
                "content": """*(TPD4 p1075-1076)*

| Field | Use |
| :--- | :--- |
| **Physiology, anatomy** | Limits of normality for height, weight, blood pressure; variation beyond them may be pathological. Correlation between two variables such as height and weight |
| **Pharmacology** | Action of drugs; comparison of two drugs or two successive doses; relative potency against a standard drug |
| **Medicine** | Efficiency of a drug, operation or treatment; association of two attributes such as cancer and smoking; signs and symptoms of disease |
| **Community medicine, public health** | Usefulness of sera or vaccines in the field; role of causative factors in epidemiology |
| **Research** | Compilation of data, conclusions, recommendations. Statistical methods apply from beginning to end of a study *(TOP Reference, p703)* |
| **Students** | Evaluate articles and papers; learn basic methods of observation |"""
            },
            {
                "title": "4. Types of Data",
                "content": """*(TPD4 p1076)*

| Type | Meaning | Example |
| :--- | :--- | :--- |
| **Nominal** | Named categories with no measurement scale | Blood groups; reasons for extraction (caries, periodontitis, therapeutic, others) |
| **Ordinal (ranked)** | More than two variables with a clear direction, but no measurement scale | Pain: none, mild, moderate, severe |
| **Dichotomous (binary)** | Only two values | Male/female; disease present/absent |
| **Interval** | No absolute zero | Centigrade temperature |
| **Ratio** | True or absolute zero | Kelvin temperature |

* Nominal, ordinal and dichotomous are **qualitative**, together called **categorical data**.
* Interval and ratio are **quantitative**."""
            },
            {
                "title": "5. Collecting Data: Census and Sampling",
                "content": """> **Census:** "It is the total process of collecting, compiling, and publishing demographic, economic, and social data pertaining at a specified time or times, to all persons in a country or delimited territory" *(TPD4 p1076)*

* **First regular census in India: 1881. Census Act: 1948.**
* **Functions:** demographic, social and economic conditions; baseline data.
* **Advantage:** complete information.
* **Disadvantages:** expensive, time-consuming, more manpower, less accuracy.

**Sampling** is the other method: a portion of the population is selected. See the sampling topic."""
            },
            {
                "title": "6. Presentation of Data: Tabulation",
                "content": """**Why present data** *(TPD4 p1079)*: to arouse interest, reduce data, bring out points clearly and strikingly, allow easy grasp and meaningful conclusions, help further analysis and communication.

**Tabulation** is the commonest method: columns and rows.

* **Simple table:** for example, patients per month.
* **Frequency distribution table:** data split into groups (**class interval**) with the number of items (**frequency**) in each.

| Number of cavities | Number of patients *(example, p1080)* |
| :--- | :--- |
| 0 to 3 | 78 |
| 3 to 6 | 67 |
| 6 to 9 | 32 |
| 9 and above | 16 |"""
            },
            {
                "title": "7. Charts and Diagrams",
                "content": """*(TPD4 p1080-1082)*

| Chart | What it shows |
| :--- | :--- |
| **Bar chart** | Length proportional to frequency; bars equally spaced, vertical or horizontal. **Simple; multiple** (two or more variables grouped); **component** (bar divided into parts) |
| **Histogram** | Pictorial frequency distribution: a series of rectangles, **area proportional to frequency** |
| **Frequency polygon** | Straight lines joining the **midpoints of histogram blocks** |
| **Frequency curve** | Many observations and small class intervals smooth the polygon into a curve |
| **Line diagram** | **Trend over time** |
| **Cumulative frequency (ogive)** | Adds the frequency of the previous classes |
| **Scatter or dot diagram** | **Relationship between two variables**; dots in a straight line mean a linear relation |
| **Pie chart** | Segments of a circle: angle = class frequency x 360 / total observations |
| **Pictogram** | Popular method for the common man |
| **Spot map, map diagram** | Geographic distribution |

**[NOTE]** The text says the class interval of a histogram is on the vertical axis *(p1080)*. Its own figures (87.5, 87.6) put classes along the horizontal axis and frequency on the vertical, which is the usual way (extra)."""
            },
            {
                "title": "8. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** is centigrade a ratio scale? No, interval: its zero is not absolute *(TPD4 p1076)*.
* **Catch question:** bar chart or histogram? Bars stand apart; histogram rectangles represent a frequency distribution and area counts *(p1080)*.
* **Catch question:** census is less accurate than a sample? Yes, the text lists lesser accuracy as a disadvantage *(p1076)*."""
            },
            {
                "title": "9. Must-Draw Diagram: Chart Gallery",
                "content": """Draw small sketches of a **bar chart, histogram with polygon, line diagram, scatter diagram, ogive and pie chart**. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Bar Chart versus Histogram (TPD4 p1080)",
                "headers": ["Feature", "Bar chart", "Histogram"],
                "rows": [
                    ["Data", "Separate categories", "Frequency distribution, class intervals"],
                    ["Bars", "Equally spaced apart", "Series of rectangles, touching in the figure"],
                    ["Proportional to frequency", "Length", "Area"],
                    ["Types", "Simple, multiple, component", "-"]
                ]
            },
            {
                "title": "Qualitative versus Quantitative Data (TPD4 p1076)",
                "headers": ["Feature", "Qualitative", "Quantitative"],
                "rows": [
                    ["Scale", "No measurement scale", "Interval or ratio"],
                    ["Types", "Nominal, ordinal, dichotomous", "Interval, ratio"],
                    ["Example", "Blood group, severity of pain", "Temperature"]
                ]
            }
        ],
        "must_draw": "Gallery of charts: bar, histogram with polygon, line, scatter, ogive, pie.",
        "viva_questions": [
            "Define biostatistics. (Answer: The tool of statistics applied to data derived from biological sciences [TPD4 p1075].)",
            "Father of health statistics? (Answer: John Graunt, 1620-1674 [TPD4 p1075].)",
            "Name the qualitative data types. (Answer: Nominal, ordinal, dichotomous [TPD4 p1076].)",
            "Example of ordinal data? (Answer: Pain graded none, mild, moderate, severe [TPD4 p1076].)",
            "Interval versus ratio scale? (Answer: Interval has no absolute zero, ratio has [TPD4 p1076].)",
            "First regular census in India? (Answer: 1881 [TPD4 p1076].)",
            "Year of the Census Act? (Answer: 1948 [TPD4 p1076].)",
            "Two main ways to present data? (Answer: Tabulation, and charts and diagrams [TPD4 p1079].)",
            "Three types of bar chart? (Answer: Simple, multiple, component [TPD4 p1080].)",
            "What is proportional to frequency in a histogram? (Answer: The area of the rectangle [TPD4 p1080].)",
            "How is a frequency polygon made? (Answer: By joining the midpoints of histogram blocks with straight lines [TPD4 p1081].)",
            "Which chart shows a trend in time? (Answer: Line diagram [TPD4 p1081].)",
            "Which chart relates two variables? (Answer: Scatter diagram [TPD4 p1081].)",
            "Formula for a pie chart angle? (Answer: Class frequency x 360 / total observations [TPD4 p1082].)",
            "Chart for the common man? (Answer: Pictogram [TPD4 p1082].)"
        ]
    },
    {
        "id": "adv_ch87_sampling",
        "title": "Sampling: Methods, Sample Size and Errors",
        "badge": "Long Essay Model",
        "category": "Advances and Research",
        "reading_time": "14 min read",
        "key_points": [
            "Sampling is the cornerstone of research design (TPD4 Reference, p1076).",
            "Random: simple, systematic, stratified, cluster, multistage, multiphase (TPD4 p1077-1078).",
            "Purposive or non-probability: judgment, convenience, quota, area, sequential (TPD4 p1077).",
            "Systematic: K = N/n; 3,000/150 = 20 (TPD4 p1077).",
            "Heterogeneous population: stratified. Natural groups: cluster (TPD4 p1077-1078).",
            "Sampling error is least in stratified and more in cluster and multistage (TOP Reference, p704).",
            "Pathfinder survey: stratified cluster sampling (TPD4 p1078).",
            "Non-sampling errors: coverage, processing, observational (TPD4 p1079)."
        ],
        "clinical_pearl": "Multistage narrows the place step by step; multiphase examines the same people more and more closely, for example visible caries, then history, vitality test and radiograph (TPD4 p1078).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** What are sampling methods? *(TPD4 questionnaire, p1085)*
* **Short Notes (5 Marks each):** (a) Stratified random sampling; (b) Cluster sampling *(TOP self-assessment, p706)*; (c) Multistage sampling *(TOP p706)*; (d) Pathfinder survey; (e) Errors in sampling.
* **Brief Answers (2 Marks each):** (1) What is sampling? *(TOP p706)*; (2) Sampling frame; (3) Sample interval; (4) Pilot study; (5) Nonresponse."""
            },
            {
                "title": "2. Definitions",
                "content": """> **Sample:** "a part of a population generally selected so as to be representative of the population whose variables are under study." *(TPD4 p1076)*

> **Sampling:** "is the process or technique of selecting a sample of appropriate characteristics and adequate size." *(TPD4 p1076)*

> **Sampling:** "The process of selecting a representative small group of the total study population is called sampling." *(TOP p703)*

> **Population:** "Group of all individuals who are the focus of investigation." *(TPD4 p1077)*

> **Sampling units:** "Individuals who form the focus of study." **Sampling frame:** "List of sampling units." *(TPD4 p1077)*

> **Element:** "is the unit of observation or unit about which information is collected and which is the subject of analysis." *(TPD4 p1076)*

The population need not be people: it may be vital events (births, deaths), records, or time (Wednesday clinics, February births) *(p1076)*."""
            },
            {
                "title": "3. Why Sample",
                "content": """| TPD4 p1078 | TOP p703 |
| :--- | :--- |
| Less cost, time and personnel | Less finance, manpower, material and time |
| Important when tests are highly technical or need experts | May be the only feasible way |
| Thorough investigation of each unit | May be **more accurate**: non-sampling errors and non-response bias are kept low |
| More depth than a total population | Ethics may not allow study of the whole population |"""
            },
            {
                "title": "4. Classification",
                "content": """| Group | TPD4 p1077-1078 | TOP p703-704 |
| :--- | :--- | :--- |
| **Random (probability)** | Simple, systematic, stratified, cluster, multistage, **multiphase** | Simple, stratified, systematic, cluster, multistage |
| **Purposive (non-probability)** | Judgment, convenience, quota, **area, sequential** | Convenience, quota, judgment. "not advised usually for scientific studies" |

**Advantages of probability sampling** *(TOP p703)*

1. Every member has a **known probability** of being included.
2. The sample is drawn by a method of random selection consistent with these probabilities.
3. The probabilities are used when estimates are calculated."""
            },
            {
                "title": "5. Purposive Sampling",
                "content": """*(TPD4 p1077)*

| Method | How | Comment |
| :--- | :--- | :--- |
| **Judgment** | Left to the investigator | For small populations and **pilot studies**. Accuracy depends on the investigator; bias affects the hypothesis |
| **Convenience** | A **chunk** that is conveniently available, such as areas near the investigator's house | Rarely representative, generally biased |
| **Quota** | Each investigator interviews a fixed quota with set characteristics, such as 10 housewives and 6 professionals | - |
| **Area** | Maps used rather than lists; area divided and a random sample taken from smaller areas | The text itself calls it "a type of random sampling" |
| **Sequential** | A small sample first; enlarged gradually until conclusions can be drawn | - |"""
            },
            {
                "title": "6. Random Sampling",
                "content": """| Method | How | Indication | For and against |
| :--- | :--- | :--- | :--- |
| **Simple** (unrestricted) | Every item has an **equal chance**. **Lottery** or **table of random numbers** *(TPD4 p1077)* | Small, homogeneous, readily available population | Removes selection bias. Costly, slow, hard for large samples. Minority groups may be missed *(TOP p704)* |
| **Systematic** | One unit at random, then every **K-th** | Large, scattered, homogeneous; a complete list is available *(TPD Reference, p977)* | Simple, quick, accurate. Needs a list. Biased if a **hidden periodicity** matches K *(TOP p704)* |
| **Stratified** | Heterogeneous population divided into homogeneous **strata** (area, class, age, sex), each sampled with the same sampling fraction *(TOP p704)* | Heterogeneous population, such as caries prevalence; large surveys *(TPD p977)* | Greater precision, **least sampling error** *(TOP)*. Technical, slow, expensive |
| **Cluster** | Clusters chosen at random; **all individuals** in them studied, or a set number *(TOP p704)* | Vast scattered population with natural groups: wards, villages, school children *(TPD p977)*; **vaccination coverage** *(TOP)* | Simpler, cheaper. More sampling error *(TOP)* |
| **Multistage** | Several stages: district, revenue division, town or village, residents *(TPD4 p1078)* | Very large, nationwide | Cuts cost, raises sampling error *(TOP)* |
| **Multiphase** | Part of the information from the whole sample, part from a **subsample** *(TPD4 p1078)* | Study of a specific disease *(TPD p977)* | Economic, purposeful, saves time |

**Systematic sampling, worked example** *(TPD4 p1077)*

* **K = N / n**, where K = sample interval, N = population, n = sample.
* 150 patients from 3,000: K = 3000/150 = **20**.
* TOP: pick the r-th unit from the first K, then r+K, r+2K ... r+(n-1)K *(p704)*.

**Multiphase example** *(TPD4 p1078)*: children who need root canal treatment. (1) visible caries; (2) history of pulp necrosis; (3) vitality tests; (4) IOPA radiographs."""
            },
            {
                "title": "7. Pathfinder Survey",
                "content": """*(TPD4 p1078)*

* Uses the **stratified cluster sampling** technique.
* The most important population subgroups (**index groups**) likely to differ in disease are chosen: a standard number of subjects in a specific group in a selected location.
* Evaluates **overall prevalence** of oral diseases and variations in disease level, severity and treatment needs.
* Can be a pilot or a national survey."""
            },
            {
                "title": "8. Requisites and Sample Size",
                "content": """**Requisites of a reliable sample** *(TPD4 p1078-1079)*: efficiency, representativeness, measurability, size, coverage, goal orientation, feasibility, economy and cost efficiency.

**Factors and steps** *(table, p1078)*

| Factor influencing | Step |
| :--- | :--- |
| Degree of difference expected | Determine difference |
| Degree of variation among subjects | Determine SD of groups |
| Level of significance desired | Set alpha error |
| Power of the study | Decide power |
| Dropout rate | Select the formula |
| Noncompliance to treatment | Calculate; allow for dropout and noncompliance |

**Formulae** *(p1078)*

* n = (2 SD / SE)^2, with SD and SE from previous studies, 95% CI
* n = z^2 pq / e^2, where p = sample proportion, e = acceptable error
* The mean-based formula is printed "n = z2 σ p2/e2". The usual form is **n = z^2 σ^2 / e^2**, with σ = SD of the population (extra)

**Two approaches** *(p1079)*

| Empirical | Analytical |
| :--- | :--- |
| Size used by others in similar work; **least recommended** | Uses sampling error, hypothesis testing, significance and power; **statistically sound** |

A **pilot study** gives an idea of the size; statisticians should be consulted."""
            },
            {
                "title": "9. Errors in Sampling",
                "content": """*(TPD4 p1079)*

| Error | Cause |
| :--- | :--- |
| **Sampling: faulty design** | Inappropriate method of collection |
| **Sampling: small size** | Too few to represent the population |
| **Non-sampling: coverage** | Inadequate frame or coverage; worse with postal questionnaires and interviews. Failure to observe all assigned units is **nonresponse** |
| **Non-sampling: processing** | Theoretical, clerical and computational mistakes |
| **Non-sampling: observational** | Investigator's fault, imperfect instruments and techniques |"""
            },
            {
                "title": "10. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** multistage or multiphase? Stages change the unit, phases change the information *(TPD4 p1078)*.
* **Catch question:** strata are homogeneous within; which method studies everyone in the chosen group? Cluster *(p1078)*.
* **Catch question:** can a sample be more accurate than the whole population? Yes *(TOP p703)*."""
            },
            {
                "title": "11. Must-Draw Diagram: Sampling Methods",
                "content": """Draw **four boxes of dots**: simple (scattered picks), systematic (every K-th), stratified (picks from each band) and cluster (whole groups). View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Stratified versus Cluster Sampling (TPD4 p1077-1078; TOP p704)",
                "headers": ["Feature", "Stratified", "Cluster"],
                "rows": [
                    ["Population", "Heterogeneous", "Vast, in natural groups"],
                    ["Picked from", "Every stratum", "Only the selected clusters"],
                    ["Studied", "Random sample in each", "All units, or a set number"],
                    ["Sampling error", "Least", "More"],
                    ["Cost", "High", "Low"]
                ]
            },
            {
                "title": "Multistage versus Multiphase Sampling (TPD4 p1078)",
                "headers": ["Feature", "Multistage", "Multiphase"],
                "rows": [
                    ["Principle", "Random sampling in stages", "Whole sample, then subsamples"],
                    ["Example", "District, division, village, resident", "Caries, history, vitality, radiograph"],
                    ["Use", "Nationwide survey", "Specific disease"]
                ]
            }
        ],
        "must_draw": "Four boxes of dots showing simple, systematic, stratified and cluster sampling.",
        "viva_questions": [
            "Define sampling. (Answer: Selecting a sample of appropriate characteristics and adequate size [TPD4 p1076].)",
            "What is a sampling frame? (Answer: The list of sampling units [TPD4 p1077].)",
            "Name the random methods. (Answer: Simple, systematic, stratified, cluster, multistage, multiphase [TPD4 p1077-1078].)",
            "Name the non-probability methods. (Answer: Judgment, convenience and quota [TOP p704]; TPD4 adds area and sequential [p1077].)",
            "Two ways of simple random selection? (Answer: Lottery and table of random numbers [TPD4 p1077].)",
            "Formula for the sample interval? (Answer: K = N/n [TPD4 p1077].)",
            "When is stratified sampling used? (Answer: When the population is heterogeneous [TPD4 p1078].)",
            "What is cluster sampling? (Answer: Random selection of groups, then study of all individuals in them [TPD4 p1078].)",
            "Common use of cluster sampling? (Answer: Evaluation of vaccination coverage [TOP p704].)",
            "Which method has the least sampling error? (Answer: Stratified random sampling [TOP p704].)",
            "Danger of systematic sampling? (Answer: Bias if a hidden periodicity coincides with the interval [TOP p704].)",
            "Sampling used in a pathfinder survey? (Answer: Stratified cluster [TPD4 p1078].)",
            "Three non-sampling errors? (Answer: Coverage, processing, observational [TPD4 p1079].)",
            "Which approach to sample size is sound? (Answer: Analytical; the empirical one is least recommended [TPD4 p1079].)",
            "Use of a pilot study? (Answer: Gives an idea of the sample size needed [TPD4 p1079].)"
        ]
    },
    {
        "id": "adv_ch87_measures",
        "title": "Measures of Central Tendency, Variability and Normal Distribution",
        "badge": "Long Essay Model",
        "category": "Advances and Research",
        "reading_time": "12 min read",
        "key_points": [
            "Mean, median and mode measure central tendency (TOP Reference, p705; TPD4 Reference, p1082-1083).",
            "The mean is moved by extreme values; the median and mode are not (TOP p705).",
            "Standard deviation is the root mean square deviation (TPD4 p1083).",
            "SD = square root of (sum of squared deviations / n - 1) (TPD4 p1083); TOP divides by N (p706).",
            "Coefficient of variation = SD x 100 / mean (TPD4 p1083).",
            "Normal curve: mean = median = mode; bell shaped and symmetric (TOP p706).",
            "Mean plus or minus 1, 2, 3 SD holds 68%, 95%, almost 100% (TOP p706)."
        ],
        "clinical_pearl": "One child with a very high DMFT pulls the mean up but leaves the median almost where it was (principle TOP p705; example extra).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe the measures of central tendency and dispersion.
* **Short Notes (5 Marks each):** (a) Standard deviation *(TPD4 questionnaire, p1085)*; (b) Normal distribution; (c) Mean, median and mode; (d) Coefficient of variation.
* **Brief Answers (2 Marks each):** (1) Formula for standard deviation *(TOP self-assessment, p706)*; (2) Median; (3) Mode; (4) Range; (5) Gaussian curve."""
            },
            {
                "title": "2. Measures of Central Tendency",
                "content": """> **Average** "gives an idea about the location of the data whereas dispersion explains the variation within the data." *(TOP p704)*

| Measure | Definition | Merits | Demerits *(TOP p705)* |
| :--- | :--- | :--- | :--- |
| **Mean** | Sum of all observations / total number *(TPD4 p1082)* | Simple, rigid, uses all the data; best for continuous data | Influenced by **extreme values**; cannot be computed if one value is missing |
| **Median** | "Arrange the observations in ascending or descending order. The middle observation is the median." *(TPD4 p1083)* | Little affected by extremes; possible with a few missing values | - |
| **Mode** | "that value which in a series of observation occurs with greatest frequency." *(TPD4 p1083)* | Not affected by extremes | May be more than one, or none |

**Mean for grouped data** *(TPD4 p1082-1083)*

* Total (value x frequency) / total frequency
* With a range: total (midpoint of class interval x frequency) / total frequency"""
            },
            {
                "title": "3. Worked Examples",
                "content": """**Median** *(TPD4 p1083)*: DMFT of seven children 7, 4, 5, 6, 7, 3, 4. In order: 3, 4, 4, **5**, 6, 7, 7. Median = 5.

**Mode** *(TPD4 p1083)*: 1, 2, 2, 8, 5, 2, 7, 3, 2. Mode = **2**.

**Ages of 10 children** *(TOP p705)*: 2, 3, 4, 5, 5, 5, 5, 6, 7, 8. Sum 50.

* Mean = 50/10 = **5**; median = **5**; mode = **5**; range = **2-8**.

**[NOTE]** TOP's first listing of these ages prints eleven values (an extra 7); its ordered list and table have the correct ten."""
            },
            {
                "title": "4. Measures of Variability",
                "content": """> **Range:** "is the interval between the lowest and the highest value in that data." *(TOP p705)* Easy, but much affected by extreme values, so not a good measure.

> **Standard deviation:** "Root mean square deviation." "Summary measure of differences of each observation from mean of all observations." *(TPD4 p1083)*

* **Greater SD:** greater dispersion from the mean. **Small SD:** more uniform observations.
* **Uses** *(TPD4 p1083)*: summarizes deviations of a large distribution; shows whether variation from the mean is by chance or real; helps find the **standard error** and a suitable **sample size**.
* The most widely used measure of dispersion, consistent and based on all observations *(TOP p705-706)*.

**Mean deviation** = sum of (X - mean) / N *(TPD4 p1083)*. The sign must be ignored, otherwise the sum is zero (extra; TOP's table shows this sum as 0).

> **Coefficient of variation** = SD x 100 / mean *(TPD4 p1083)*

CV compares variability of **one character in two groups** with different magnitude, or **two characters in one group**, as a percentage. **Higher CV, greater variability.**"""
            },
            {
                "title": "5. Calculating Standard Deviation",
                "content": """**Steps** *(TPD4 p1083)*

1. Calculate the mean.
2. Find the difference of each observation from the mean, d.
3. Square each: d^2.
4. Add them: sum of d^2.
5. Divide by number of observations minus 1: this is the **variance**.
6. Take the **square root**: this is the **SD**.

**TOP example** *(p705-706)*

| x | x - mean | Squared |
| :--- | :--- | :--- |
| 2 | -3 | 9 |
| 3 | -2 | 4 |
| 4 | -1 | 1 |
| 5 (four times) | 0 | 0 |
| 6 | 1 | 1 |
| 7 | 2 | 4 |
| 8 | 3 | 9 |
| **Sum** | **0** | **28** |

SD = square root of (28/10) = **1.67**.

**Two divisors:** TOP uses **N** *(p706)*; TPD4 uses **n - 1** *(p1083)*. With n - 1 the same data give square root of (28/9) = 1.76 (extra).

**TPD4 grouped example** *(table, p1083)*: 25 observations, sum of midpoint x frequency 26.25, mean **1.05**.

| Class | f | Midpoint | f x midpoint | Deviation | Squared x f |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 0.2-0.3 | 1 | 0.25 | 0.25 | -0.8 | 0.64 |
| 0.4-0.5 | 1 | 0.45 | 0.45 | -0.6 | 0.36 |
| 0.6-0.7 | 1 | 0.65 | 0.65 | -0.4 | 0.16 |
| 0.8-0.9 | 5 | 0.85 | 4.25 | -0.2 | 0.20 |
| 1.0-1.1 | 10 | 1.05 | 10.5 | 0 | 0 |
| 1.2-1.3 | 4 | 1.25 | 5.0 | 0.2 | 0.16 |
| 1.4-1.5 | 1 | 1.45 | 1.45 | 0.4 | 0.16 |
| 1.6-1.7 | 1 | 1.65 | 1.65 | 0.6 | 0.36 |
| 1.8-1.9 | 0 | 1.85 | 0 | 0.8 | 0 |
| 2.0-2.1 | 1 | 2.05 | 2.05 | 1.0 | 1.00 |
| **Total** | **25** | | **26.25** | | **3.04** |

**[WARNING]** The book prints 0.3 for the 1.6-1.7 row, totals 2.98, writes 2.90 in the formula and gives "SD = 0.124". That number is the **variance**: the square root was not taken. Recalculated: 3.04/24 = 0.127, SD = **0.36** (extra). Show the square root in the exam."""
            },
            {
                "title": "6. Normal Distribution",
                "content": """*(TOP p706)* Also called the **Gaussian law**, after **C.F. Gauss**.

1. The curve is **bell shaped**.
2. It is **symmetric about the mean**.
3. **Mean, median and mode coincide.**
4. Areas under the curve:

| Interval | Data contained |
| :--- | :--- |
| Mean +/- 1 SD | About **68%** |
| Mean +/- 2 SD | About **95%** |
| Mean +/- 3 SD | Almost **100%** |

If data are normal, the mean and SD describe them completely. Data that are not normal can be converted by **mathematical transformations**."""
            },
            {
                "title": "7. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** which average cannot be found if one value is missing? The mean *(TOP p705)*.
* **Catch question:** variance or SD? SD is the square root of variance *(TPD4 p1083)*.
* **Catch question:** compare height and weight variation in one group? Coefficient of variation *(p1083)*."""
            },
            {
                "title": "8. Must-Draw Diagram: Normal Curve",
                "content": """Draw a **bell curve** with mean, median and mode at the center and brackets for 68%, 95% and almost 100%. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Mean versus Median versus Mode (TOP p705)",
                "headers": ["Feature", "Mean", "Median", "Mode"],
                "rows": [
                    ["Meaning", "Average", "Middle value", "Most frequent"],
                    ["Extreme values", "Affected", "Little affected", "Not affected"],
                    ["Missing value", "Cannot compute", "Can, if few", "Not stated"],
                    ["Number possible", "One", "One", "None, one or more"]
                ]
            },
            {
                "title": "Range versus Standard Deviation (TOP p705-706; TPD4 p1083)",
                "headers": ["Feature", "Range", "Standard deviation"],
                "rows": [
                    ["Based on", "Two extreme values", "All observations"],
                    ["Ease", "By observation", "Needs calculation"],
                    ["Reliability", "Poor", "Consistent"]
                ]
            }
        ],
        "must_draw": "Normal curve with 68%, 95% and almost 100% areas, mean, median and mode at the center.",
        "viva_questions": [
            "Three measures of central tendency? (Answer: Mean, median, mode [TOP p705].)",
            "Define median. (Answer: The middle observation after arranging in order [TPD4 p1083].)",
            "Define mode. (Answer: The value that occurs with greatest frequency [TPD4 p1083].)",
            "Which average do extreme values disturb most? (Answer: The mean [TOP p705].)",
            "What is standard deviation? (Answer: Root mean square deviation [TPD4 p1083].)",
            "Formula for SD? (Answer: Square root of sum of squared deviations over n - 1 [TPD4 p1083]; TOP uses N [p706].)",
            "What does a small SD mean? (Answer: More uniform observations [TPD4 p1083].)",
            "Uses of SD? (Answer: Summarizes deviation, tests chance, gives standard error and sample size [TPD4 p1083].)",
            "Formula for the coefficient of variation? (Answer: SD x 100 / mean [TPD4 p1083].)",
            "When is CV used? (Answer: To compare variability of groups or characters with different magnitudes [TPD4 p1083].)",
            "What is the range? (Answer: Interval between the lowest and highest value [TOP p705].)",
            "Another name for the normal distribution? (Answer: Gaussian law [TOP p706].)",
            "How much data lies within 2 SD? (Answer: About 95% [TOP p706].)",
            "Relation of the averages in a normal curve? (Answer: Mean, median and mode coincide [TOP p706].)"
        ]
    },
    {
        "id": "adv_ch87_significance",
        "title": "Tests of Significance",
        "badge": "Long Essay Model",
        "category": "Advances and Research",
        "reading_time": "10 min read",
        "key_points": [
            "They tell whether a difference is due to chance or to an external factor (TPD4 Reference, p1083-1084).",
            "Parametric tests assume a normal distribution, similar variances and true numerical data (TPD4 p1084).",
            "Parametric: Student's t, ANOVA (TPD4 p1084); normal test (TOP Reference, p706).",
            "Nonparametric: Mann-Whitney, chi-square, phi, Fisher's exact, sign, Friedman (TPD4 p1084); Wilcoxon (TOP p706).",
            "Chi-square: Karl Pearson; sum of (O - E)^2 / E (TPD4 p1084).",
            "ANOVA: more than two samples; F = mean square between / within (TPD4 p1084).",
            "F above the 1% table value: highly significant; below 5%: not significant (TPD4 p1085)."
        ],
        "clinical_pearl": "Two groups, t test. Three or more groups, ANOVA. Counts or proportions, chi-square (TPD4 p1084; summary extra).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** What are tests of significance? *(TPD4 questionnaire, p1085)*
* **Short Notes (5 Marks each):** (a) Chi-square test; (b) ANOVA; (c) Parametric and nonparametric tests.
* **Brief Answers (2 Marks each):** (1) Karl Pearson; (2) F ratio; (3) Goodness of fit; (4) Student's t test; (5) Mann-Whitney test."""
            },
            {
                "title": "2. Purpose and Definition",
                "content": """* Sample statistics always differ from population parameters, and two samples or two workers differ from each other *(TPD4 p1083)*.
* The question is whether the variation is:
    * due to **chance or biological variation**: statistically **not significant**; or
    * due to **external factors**: statistically **significant** *(p1084)*.

> "The statistical procedures used for these comparisons are called tests of significance." *(TOP p706)*"""
            },
            {
                "title": "3. Classification",
                "content": """| Feature | Parametric | Nonparametric (distribution free) |
| :--- | :--- | :--- |
| **Assumption** | Made about the population | None about population parameters |
| **Distribution** | Normal | Not known |
| **Variance** | Samples do not differ significantly | - |
| **Data** | Truly numerical, arithmetic possible | May not be true numbers |
| **Tests, TPD4 p1084** | Student's t (paired, unpaired); ANOVA; test of significance between two means | Mann-Whitney; chi-square; phi coefficient; Fisher's exact; sign; Friedman's |
| **Tests, TOP p706** | Student's t; normal test; analysis of variance | Mann-Whitney U; Wilcoxon |

Parametric tests are usually used to test a **difference** *(TPD4 p1084)*."""
            },
            {
                "title": "4. Chi-square Test",
                "content": """*(TPD4 p1084)* Nonparametric, unlike the Z and t tests. Developed by **Karl Pearson**.

> **Chi-square = sum of (O - E)^2 / E**, where O = observed value and E = expected value.

| Application | Use |
| :--- | :--- |
| **Test of proportion** | Significance of difference in two or more proportions |
| **Test of association** | Probability of association between two discrete attributes, such as smoking and cancer |
| **Test of goodness of fit** | Whether observed values differ from expected by chance or by an external factor |"""
            },
            {
                "title": "5. ANOVA and the F Test",
                "content": """**When** *(TPD4 p1084)*: more than two samples, or several factors at once. Examples: vertical dimension by phonetics, swallowing and Niswonger's method; factors in denture retention. It shows which factors matter more.

**Requirements:** groups independent and normally distributed; random sampling.

| Type | Factors |
| :--- | :--- |
| **One-way** | One factor |
| **Two-way** | Two factors |
| **Multiway** | Three or more |

> **F = mean square between samples / mean square within samples** (variance ratio)

* **Between samples:** sample means of all groups against the population mean.
* **Within samples:** the text describes it as the difference between the means of different samples *(p1084)*. The usual meaning is the variation **inside** each sample (extra).
* Mean squares come from the sum of squares and the degrees of freedom.

**Reading F** *(p1085)*

| Observed F | Result |
| :--- | :--- |
| More than the table value at **1%** | **Highly significant** |
| Between the **1% and 5%** values | **Statistically significant** |
| Less than the table value at **5%** | **Not significant** |"""
            },
            {
                "title": "6. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Catch question:** is chi-square parametric? No *(TPD4 p1084)*.
* **Catch question:** why not many t tests for three groups? ANOVA is meant for more than two samples *(p1084)*.
* **Catch question:** O and E? Observed and expected *(p1084)*."""
            },
            {
                "title": "7. Must-Draw Diagram: Which Test",
                "content": """Draw a **flowchart**: is the data normal and numerical? Then two samples or more? Ending at t test, ANOVA, or the nonparametric tests. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Parametric versus Nonparametric Tests (TPD4 p1084)",
                "headers": ["Feature", "Parametric", "Nonparametric"],
                "rows": [
                    ["Distribution", "Normal, assumed", "No assumption"],
                    ["Data", "Truly numerical", "May not be numerical"],
                    ["Examples", "t test, ANOVA", "Chi-square, Mann-Whitney"]
                ]
            },
            {
                "title": "t Test versus ANOVA versus Chi-square (TPD4 p1084)",
                "headers": ["Feature", "t test", "ANOVA", "Chi-square"],
                "rows": [
                    ["Groups", "Two", "More than two", "Two or more proportions"],
                    ["Type", "Parametric", "Parametric", "Nonparametric"],
                    ["Statistic", "t", "F, variance ratio", "Sum of (O-E)^2/E"]
                ]
            }
        ],
        "must_draw": "Decision flowchart from type of data to the test of significance.",
        "viva_questions": [
            "Purpose of a test of significance? (Answer: To see if a difference is due to chance or an external factor [TPD4 p1084].)",
            "Assumptions of parametric tests? (Answer: Normal distribution, similar variances, truly numerical data [TPD4 p1084].)",
            "Name parametric tests. (Answer: Student's t test and ANOVA [TPD4 p1084].)",
            "Name nonparametric tests. (Answer: Mann-Whitney, chi-square, phi, Fisher's exact, sign, Friedman's [TPD4 p1084]; Wilcoxon [TOP p706].)",
            "Who developed chi-square? (Answer: Karl Pearson [TPD4 p1084].)",
            "Formula of chi-square? (Answer: Sum of (O - E) squared over E [TPD4 p1084].)",
            "Three applications of chi-square? (Answer: Proportion, association, goodness of fit [TPD4 p1084].)",
            "Expand ANOVA. (Answer: Analysis of variance [TPD4 p1084].)",
            "When is ANOVA used? (Answer: More than two samples or several factors [TPD4 p1084].)",
            "What is one-way ANOVA? (Answer: Only one factor affects the result [TPD4 p1084].)",
            "What is F? (Answer: Mean square between samples over mean square within samples [TPD4 p1084].)",
            "F above the 1% value means? (Answer: Highly significant [TPD4 p1085].)",
            "F below the 5% value means? (Answer: Not significant [TPD4 p1085].)"
        ]
    }
]
