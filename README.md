# ProteinLab | Protein Sequence Analyzer

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Biopython](https://img.shields.io/badge/Biopython-Bioinformatics-green?style=flat-square)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=flat-square&logo=plotly&logoColor=white)
[![Live Application](https://img.shields.io/badge/Live%20Application-Launch%20ProteinLab-00897B?style=for-the-badge&logo=streamlit&logoColor=white)](https://proteinlab-rajdeep.streamlit.app/)

## Live Application

**Access ProteinLab:** https://proteinlab-rajdeep.streamlit.app/

No installation required. Analyze protein sequences directly in your browser.

## Overview

ProteinLab is an interactive bioinformatics web application
for sequence-based protein characterization and visualization.

Built using Python and Biopython, the application integrates
physicochemical analysis, amino acid composition profiling,
FASTA file processing, interactive visualization and
downloadable scientific reports into a single interface.

## Features

### Protein Characterization

- Protein sequence length
- Molecular weight
- Theoretical isoelectric point (pI)
- GRAVY score
- Instability index
- Aromaticity
- Molar extinction coefficients in exported reports

### Sequence Processing

- Manual protein sequence input
- FASTA file upload
- Multiple FASTA record selection
- Input validation and normalization
- Built-in biological example sequences

### Data Visualization

- Interactive amino acid composition bar chart
- Amino acid distribution donut chart
- Kyte-Doolittle residue hydrophobicity profile

### Report Generation

- Protein analysis report (TXT)
- Amino acid composition data (CSV)
- Hydrophobicity profile data (CSV)

## Technology Stack

| Technology | Application |
|---|---|
| Python | Core programming |
| Biopython | Biological sequence analysis |
| Streamlit | Web application interface |
| Pandas | Data processing |
| Plotly | Interactive scientific visualization |

## Application Workflow

```mermaid
flowchart TD
    A[Protein Sequence Input] --> B[Sequence Validation]
    B --> C[Biopython Analysis]
    C --> D[Physicochemical Properties]
    C --> E[Amino Acid Composition]
    C --> F[Hydrophobicity Profiling]
    D --> G[Interactive Dashboard]
    E --> G
    F --> G
    G --> H[TXT and CSV Reports]
```

## Installation

Clone the repository:

```bash
git clone https://github.com/rajdeepkapkoti/protein-sequence-analyzer.git
cd protein-sequence-analyzer
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Launch the application:

```bash
python -m streamlit run app.py
```

## Example Sequence

```text
FVNQHLCGSHLVEALYLVCGERGFFYTPKT
```

This sequence represents the mature human insulin B chain,
containing 30 amino acid residues.

## Scientific Validation

The application was manually tested using synthetic peptides,
known biological sequences, theoretical calculations and
invalid input cases.

See [VALIDATION.md](VALIDATION.md) for test cases,
methodology and scientific limitations.

## Project Structure

```text
protein-sequence-analyzer/
├── app.py
├── requirements.txt
├── sample.fasta
├── VALIDATION.md
├── README.md
└── .gitignore
```

## Limitations

- Supports the 20 standard amino acids.
- Analyzes one selected protein sequence at a time.
- Does not account for post-translational modifications.
- Hydrophobicity plots represent individual residue scores.
- Stability predictions require experimental confirmation.
- Intended for educational and research exploration.

## Future Improvements

- Sliding-window hydrophobicity analysis
- Batch protein sequence analysis
- Protein charge versus pH visualization
- Secondary structure estimation
- UniProt API integration
- Automated unit testing

## Scientific References

- [Biopython](https://biopython.org/)
- [ExPASy ProtParam](https://web.expasy.org/protparam/)
- [UniProt](https://www.uniprot.org/)
- Kyte and Doolittle (1982): A simple method for displaying
  the hydropathic character of a protein.
- Guruprasad et al. (1990): Correlation between stability
  of a protein and its dipeptide composition.

## Developer

**Rajdeep Singh Kapkoti**

B.Tech Biotechnology | Harcourt Butler Technical University, Kanpur

Interests: Bioinformatics, Computational Biology and Data Science

[GitHub](https://github.com/rajdeepkapkoti)

---

Developed as an independent biotechnology and
bioinformatics learning project.
