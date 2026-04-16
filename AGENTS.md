# Repository Guidelines

## Project Structure & Module Organization
This repository is organized as a numbered HDAC4/14-3-3 modeling workflow. Keep new material in the stage where it is produced:

- `00_Project_Notes/` and `01_Sequences/`: planning notes and reference sequences.
- `02_Model_Input/`: FASTA and optional AlphaFold 3 JSON inputs, especially `FASTA_files/`.
- `03_AlphaFold_Output/`: raw AlphaFold result folders and zip archives by variant (`WT_unphospho`, `S633D`, `S633E`, `P634A`).
- `04_Model_Screening/selected_models/`: selected PDBs plus Python metric scripts and CSV summaries.
- `05_Round2_Length_and_Site_Test/`: second-round inputs, outputs, selected models, analysis, and notes.
- `05_Structural_Analysis/`: derived measurements such as RMSD, interface area, hydrogen bonds, and raw tables.
- `06_Figures/`, `07_PyMOL_Sessions/`, `08_Report/`: publication figures, PyMOL sessions, and report drafts.
- `09_Backup/`: backups only; do not use it as a working area.

## Build, Test, and Development Commands
There is no application build step. Use targeted analysis commands from the repository root:

- `python 04_Model_Screening/selected_models/measure_hdac4_ywhab_metrics.py`: regenerate screening metrics when selected PDBs change.
- `python 04_Model_Screening/selected_models/measure_hdac4_ywhab_hbonds.py`: regenerate hydrogen-bond summaries.
- `python 04_Model_Screening/selected_models/measure_round2_metrics.py`: recompute round-2 model metrics.
- `python 04_Model_Screening/selected_models/analyze_alphafold_rank_confidence.py`: summarize peptide pLDDT and inter-chain PAE across all AlphaFold ranks.

Run scripts only after confirming their input paths still match the current folder layout. Treat rank-001-only comparisons as preliminary.

## Coding Style & Naming Conventions
Python scripts should use 4-space indentation, descriptive function names, and clear variable names for residues, chains, distances, and model variants. Prefer structured parsing of CSV, JSON, PDB, or CIF files over ad hoc text slicing. Preserve the existing variant naming pattern, for example `S633D_68b46`, `P634A_1e00f`, and `WT_unphospho_ba4b9`. Keep generated summaries in CSV format with stable column names.

## Testing Guidelines
No formal test suite is present. Validate changes by rerunning the relevant metric script and comparing regenerated CSV outputs against prior summaries. Report all five AlphaFold ranks when possible, especially peptide pLDDT and inter-chain PAE. For manual structural work, record the PyMOL session or command file in `07_PyMOL_Sessions/` and place exported figures under the matching `06_Figures/Fig*_*/` directory.

## Commit & Pull Request Guidelines
Git history was not available in the current sandbox, so use concise, imperative commit subjects such as `Update S633E interface metrics` or `Add round-2 RMSD table`. Pull requests should state the analysis question, list changed inputs or selected models, identify regenerated outputs, and include figure previews when visual outputs change. Avoid committing transient files, duplicate archives, or exploratory outputs outside the numbered workflow.

## Agent-Specific Instructions
Do not overwrite raw AlphaFold outputs in `03_AlphaFold_Output/`. Add derived files to screening, structural analysis, figure, or report folders. Do not present S633D/S633E as true phosphorylated S633 models; describe them as imperfect phosphomimetic substitutions. When changing scripts, keep paths relative to the repository root or the script location and document any required external tools.
