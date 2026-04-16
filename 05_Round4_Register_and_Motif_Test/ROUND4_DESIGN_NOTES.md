# Round 4 Register and Motif Test

## Purpose

Round 4 is designed to test whether the two adjacent serines in the HDAC4 peptide create register ambiguity in the YWHAB groove. It also tests whether an upstream motif arginine contributes to peptide positioning.

## Existing 11-aa Reference Set

Use these already completed models as references:

- `WT_unphospho`: `PLSRAQSSPAS`
- `S633A`: `PLSRAQSAPAS`
- `S633D`: `PLSRAQSDPAS`
- `S633E`: `PLSRAQSEPAS`
- `P634A`: `PLSRAQSSAAS`

## New Round 4 Inputs

| Model | Peptide | Question |
| --- | --- | --- |
| `S632A_11aa` | `PLSRAQASPAS` | Does the preceding serine affect binding register? |
| `S632A_S633A_11aa` | `PLSRAQAAPAS` | What happens when both adjacent serines are removed? |
| `S632A_S633E_11aa` | `PLSRAQAEPAS` | Does S633E behave differently when S632 is removed? |
| `RmotifA_11aa` | `PLSAAQSSPAS` | Does the upstream motif arginine help position the peptide? |

## Recommended Run Priority

If GPU quota is limited, run in this order:

1. `S632A_11aa`
2. `S632A_S633E_11aa`
3. `S632A_S633A_11aa`
4. `RmotifA_11aa`

The first two are the most important because they directly test whether S632 interferes with interpreting S633D/S633E.

## After Running

Place downloaded ColabFold results under:

```text
05_Round4_Register_and_Motif_Test/02_Output/
```

Then compare them with the existing 11-aa reference set using peptide pLDDT, inter-chain PAE, interface contacts, and focused distances from the mutated residue region to the YWHAB pocket residues.
