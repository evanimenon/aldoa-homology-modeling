# Homology Modeling
Protein: Aldolase A (ALDOA) | UniProt: P04075
Mutations: D34A, E188A
Templates: 6XMH, 6XMO, 1ALD

## How to run
1. Place all template PDBs and FASTA files in the same directory
2. Run align_WT.py -> model_WT.py for wild-type models
3. Run align_MT.py -> model_MT.py for mutant models
4. Run dope_profile.py to generate DOPE score plots

## Requirements
- MODELLER
- matplotlib