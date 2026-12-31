<p align="center"><img src="favicon.svg" width="88" alt="Pedodontics icon"></p>

# Pedodontics

**Year IV** in the [BDS Clinical Vault](https://krrish41.github.io/bds-vault/): Behaviour management, eruption and growth, caries prevention and fluorides, pulp therapy in primary and young teeth, space maintainers, and dental trauma.

**[Open the website](https://krrish41.github.io/pedodontics/)**, **[download the notes as a PDF](https://krrish41.github.io/pedodontics/Pedodontics_Master_Notes.pdf)** or [read them as Markdown](Pedodontics_Master_Notes.md).

If these notes help you, please [star the BDS Clinical Vault repository](https://github.com/Krrish41/bds-vault). It helps students find it.

## What is inside

- **450 topics**: 449 written as 15-mark university answers, and a cheat sheet with the definitions, classifications and numbers that examiners ask for.
- Simple words, types, labelled diagrams, viva questions and flashcards, wherever the topic has them.
- **Voice Walk** reads the notes aloud. **Exam** gives you 25 minutes, then you mark your answer part by part. **Spotters** hides the labels of a drawing.
- **Search** in the topics, exam questions, spotters, flashcards, drawings and the cheat sheet, with filters such as new or missed where they fit. British and American spelling both work.
- Your progress and your own notes are saved in your browser only. There is no account.
- Works on a phone, tablet or laptop, in dark or light mode. Every drawing has a version for both.

## Topics by section

| Section | Topics |
| :--- | ---: |
| Introduction and Practice | 19 |
| Diagnosis and Radiology | 16 |
| Growth and Development | 23 |
| Developing Dentition | 21 |
| Behaviour Management | 31 |
| Preventive Dentistry | 40 |
| Habits and Space Management | 55 |
| Dental Caries | 29 |
| Restorative Dentistry | 33 |
| Pulp Therapy | 31 |
| Gingiva and Periodontium | 11 |
| Oral Surgery and Trauma | 31 |
| Hospital Dentistry and Drugs | 20 |
| Special Child | 33 |
| Oral Pathology and Forensics | 31 |
| Advances and Research | 25 |
| Cheat sheet | 1 |

## How a 15-mark answer is marked here

| Part | Marks | What to write |
| :--- | ---: | :--- |
| Definitions | 2 | The definition with its author. |
| Classification | 2 | Every type or group, with an example of each. |
| Features, Indications & Contraindications | 3 | Clinical and radiographic points, or the indications and contraindications, in a table. |
| Management or Step-by-Step Procedure | 5 | Numbered steps with exact materials, concentrations, doses and times, and how the child is managed. |
| Diagram, Comparisons & Numbers | 3 | A labelled diagram, a difference table and exact values. |

## Books behind the notes

The short name after a fact stands for the book, and the number is its page, so you can open it and check. Where two books differ, the notes give the answer to write first and still cite both.

| Book | Short name | Authors | Page numbers |
| :--- | :--- | :--- | :--- |
| Textbook of Pediatric Dentistry, 4th edition | TPD4 | Nikhil Marwah | Printed page = page shown minus 36. |
| Textbook of Pedodontics | TOP | Shobha Tandon | Printed page = page shown minus 7 (minus 11 from chapter 12.4). |
| Textbook of Pediatric Dentistry, 3rd edition | TPD | Nikhil Marwah | Older edition, cited only where the 4th edition dropped or changed something. |
| American Academy of Pediatric Dentistry guidelines | AAPD |  | Official guideline, cited by name. |
| International Association of Dental Traumatology guidelines | IADT |  | Official guideline, cited by name. |

These are study notes, not clinical guidance. Check every drug dose in a current formulary before using it on a patient.

## The whole vault

| Year | Subject | Topics | Website | Notes (PDF) | Repository |
| :--- | :--- | ---: | :--- | :--- | :--- |
| III | **General Surgery** | 24 | [Open](https://krrish41.github.io/general-surgery/) | [Download](https://krrish41.github.io/general-surgery/General_Surgery_Master_Notes.pdf) | [GitHub](https://github.com/Krrish41/general-surgery) |
| III | **General Medicine** | 21 | [Open](https://krrish41.github.io/General-Medicine/) | [Download](https://krrish41.github.io/General-Medicine/General_Medicine_Master_Notes.pdf) | [GitHub](https://github.com/Krrish41/General-Medicine) |
| III | **Oral Pathology** | 21 | [Open](https://krrish41.github.io/Oral-Pathology/) | [Download](https://krrish41.github.io/Oral-Pathology/Oral_Pathology_Master_Notes.pdf) | [GitHub](https://github.com/Krrish41/Oral-Pathology) |
| IV | **Prosthodontics** | 266 | [Open](https://krrish41.github.io/prosthodontics/) | [Download](https://krrish41.github.io/prosthodontics/Prosthodontics_Master_Notes.pdf) | [GitHub](https://github.com/Krrish41/prosthodontics) |
| IV | **Oral and Maxillofacial Surgery** | 480 | [Open](https://krrish41.github.io/oral-surgery/) | [Download](https://krrish41.github.io/oral-surgery/Oral_Surgery_Master_Notes.pdf) | [GitHub](https://github.com/Krrish41/oral-surgery) |
| IV | **Periodontology** | 308 | [Open](https://krrish41.github.io/periodontology/) | [Download](https://krrish41.github.io/periodontology/Periodontology_Master_Notes.pdf) | [GitHub](https://github.com/Krrish41/periodontology) |
| IV | **Orthodontics** | 115 | [Open](https://krrish41.github.io/orthodontics/) | [Download](https://krrish41.github.io/orthodontics/Orthodontics_Master_Notes.pdf) | [GitHub](https://github.com/Krrish41/orthodontics) |
| IV | **Oral Medicine and Radiology** | 971 | [Open](https://krrish41.github.io/oral-medicine-radiology/) | [Download](https://krrish41.github.io/oral-medicine-radiology/Oral_Medicine_and_Radiology_Master_Notes.pdf) | [GitHub](https://github.com/Krrish41/oral-medicine-radiology) |
| IV | **Pedodontics (this one)** | 450 | [Open](https://krrish41.github.io/pedodontics/) | [Download](https://krrish41.github.io/pedodontics/Pedodontics_Master_Notes.pdf) | [GitHub](https://github.com/Krrish41/pedodontics) |

## For developers

The site is one static page built by a Python script. Nothing in `index.html` is edited by hand.

```text
content/                 the notes, as Python modules (edit these)
build_master_suite.py    builds the website, the Markdown and the PDF
portal-core/             shared design and engine, copied from the bds-vault repository
index.html, data/        the website; each topic loads when it is opened
topics.json              the topic list, also used by the hub
```

```bash
python build_master_suite.py                     # website, Markdown and PDF (needs Chrome or Edge, and pymupdf)
VAULT_SKIP_PDF=1 python build_master_suite.py    # quick build without the PDF
python -m http.server                            # then open http://localhost:8000
```

Every push to `main` publishes the site through GitHub Pages.
