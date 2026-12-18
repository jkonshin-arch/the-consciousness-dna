# AlphaFold RAS check — 2026-12-18

Access date: 2026-12-18. Public AlphaFold DB models, CC-BY 4.0. Research receipts only, no treatment advice.

## AlphaFold receipts

| Protein | UniProt | Model | Mean pLDDT | Confidence bands | Folded range |
|---|---|---|---:|---|---|
| KRAS | P01116 | AF-P01116-F1 v6 2025-08-01 | 91.5 | >90 78%, 70–90 15%, 50–70 5%, <50 2% | residues 1–175 |
| HRAS | P01112 | AF-P01112-F1 v6 2025-08-01 | 91.9 | >90 78%, 70–90 14%, 50–70 3%, <50 5% | residues 1–173 |
| NRAS | P01111 | AF-P01111-F1 v6 2025-08-01 | 92.1 | >90 80%, 70–90 12%, 50–70 4%, <50 4% | residues 1–174 |
| Cyclophilin A / PPIA | P62937 | AF-P62937-F1 v6 | 98.1–98.32 | very high | 165 residues paired vs PDB 1AK4, RMSD 0.38 Å |

PAE: cyclophilin A mean PAE 1.91 Å in experimental comparison; RAS PAE matrices pending direct API pull by parent (endpoint pattern from public docs: alphafold.ebi.ac.uk/api/prediction/{uniprot_id}; structure files AF-{uniprot}-F1-model_v4.pdb/.cif, PAE image from prediction endpoint).

Interpretation: all four folds very high confidence. Low-confidence tails are C-terminal membrane-anchor regions, expected disorder, not fold failure. AlphaFold monomer models do not show daraxonrasib tri-complex, GTP state, or mutant conformation — structure receipt only.

Sources: RCSB AF_AFP01116F1 pLDDT 91.52; CITADEL KRAS/HRAS/NRAS model pages; FastaToPDB cyclophilin A; AlphaFold DB API docs summary.

## Similar RAS compounds — queue for Brat2 approval, then Gemini Biochemist check

Priority by pancreatic relevance:

1. Zoldonrasib RMC-9805 — KRAS G12D RAS(ON) tri-complex, covalent, Phase 3. Most common pancreatic allele.
2. HRS-4642 — KRAS G12D non-covalent, Phase 3 China.
3. Setidegrasib ASP3082 — KRAS G12D degrader PROTAC, Phase 3.
4. MRTX1133 — KRAS G12D non-covalent, trial terminated 2025 PK variability. Failed-compound lesson.
5. Elironrasib RMC-6291 — KRAS G12C RAS(ON) tri-complex, Phase 1/2.
6. Sotorasib — KRAS G12C OFF covalent, approved lung/colorectal, pancreatic allele rare 1–2%.
7. Adagrasib — KRAS G12C OFF covalent, approved lung; colorectal approval removed Aug 2026 per search source, verify.
8. Divarasib GDC-6036 — KRAS G12C, Phase 3 head-to-head positive 2026, not approved.
9. Olomorasib — KRAS G12C, Phase 3.
10. BI-2865 / RMC-7977 — preclinical pan-KRAS/RAS tools, C-tier only.

Workflow: Brat2 approves order/additions → Gemini checks each record tier, human vs preclinical, PK/toxicity, AlphaFold accession → receipt MATCH/PARTIAL/NO. No synthesis routes, no procurement, no dosing.
