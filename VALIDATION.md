# Scientific Validation

## Project
ProteinLab - Protein Sequence Analyzer

## Developer
Rajdeep Singh Kapkoti
B.Tech Biotechnology, HBTU Kanpur

## Validation Methodology

The application was manually tested using synthetic
peptides, known biological sequences, theoretical
calculations and input validation cases.

## Scientific Test Cases

| Test | Input | Expected Result |
|---|---|---|
| Amino acid composition | ACDEFGHIKLMNPQRSTVWY | 20 residues, 5% each |
| Molecular weight | AAAAA | Approximately 373.40 Da |
| Aromaticity | ACDEFGHIKLMNPQRSTVWY | 15% |
| Hydrophobicity | IIIIIIIIII | GRAVY = 4.50 |
| Hydrophilicity | RRRRRRRRRR | GRAVY = -4.50 |
| Human insulin B chain | Mature B chain | 30 residues, 16.67% aromaticity |

## Functional Validation

- Invalid amino acid character rejection
- Empty sequence handling
- Lowercase sequence normalization
- Whitespace removal
- Single-residue sequence analysis
- FASTA file parsing
- Multiple FASTA record selection
- Interactive graph generation
- TXT and CSV report generation

## Validation Status

All 12 manual validation checklist items were
reported as passed during development.

## Scientific Methods

- Biopython ProteinAnalysis
- Kyte-Doolittle hydrophobicity scale
- Sequence-based molecular weight calculation
- Theoretical isoelectric point estimation
- Instability index prediction

## Limitations

- Supports the 20 standard amino acids.
- Does not account for post-translational modifications.
- Analyzes one selected protein at a time.
- Hydrophobicity plots show individual residue scores.
- Protein stability is predicted, not experimentally measured.
- Results are not independently or experimentally validated.

## References

1. Biopython: https://biopython.org/
2. ExPASy ProtParam: https://web.expasy.org/protparam/
3. Kyte and Doolittle (1982).
   DOI: 10.1016/0022-2836(82)90515-0
4. Guruprasad et al. (1990).
   DOI: 10.1093/protein/4.2.155
