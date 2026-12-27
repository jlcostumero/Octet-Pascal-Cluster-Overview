# Six Algebraic Lifts on a Directed Octet-Truss Lattice Family: An Overview (`OP-2026-FIN`)

[![License: CC BY 4.0](https://img.shields.io/badge/Manuscript%20%26%20Data-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![License: MIT](https://img.shields.io/badge/Code-MIT-blue.svg)](LICENSE)

**Author:** José Luis Costumero Burgos ([ORCID: 0009-0009-6913-6954](https://orcid.org/0009-0009-6913-6954))  
**Manuscript:** [`publication/paper_op2026_fin.pdf`](publication/paper_op2026_fin.pdf) (7 pages, Preprint v1.0)

## Overview

This repository archives the compact **program overview** (`OP-2026-FIN`) of the 12 Zenodo preprints in the `Octet-Pascal-Research` cluster, organized across **6 algebraic and operator families** on a family of related directed lattices centered on $\mathbb{Z}_{\ge 0}^3$ with body-diagonal coupling $(1,1,1)$.

It provides:
1. A unified model dictionary indexing all 12 Concept DOIs, critical thresholds, and geometric domain exceptions (`OP-2026-06` without $(1,1,1)$; `OP-2026-01E` in $d \ge 3$; `OP-2026-10` on $d \ge 3$ odd piles).
2. Syntheses and technical refinements across all six families, including an elementary four-line proof of $a_1(m) = \frac{m^2}{3}(F_m + F_{m-1})$, a pure exact-rational verification of $A_{m,p} < c_p$ for all 860 pairs ($1 \le m \le 40$), and the exact non-smooth singular locus $\nabla D_B = \mathbf{0}$ for Model B of `OP-2026-08`.
3. Compact exact boundary remarks on the known Möbius $e_2 \leftrightarrow e_3$ reduction (Kauers–Zeilberger 2008 / Straub 2008), absorbing-sink transfer spectra ($P(2/3) = \frac{4}{27}(I-T_x)(I-T_y)$ and open-boundary $\{1/3,0\}$ collapse), and noiseless partial-boundary tomography limits ($\operatorname{rank}(A_{\mathrm{sub}})=|A|$, $z_{\max}=N-3$).
4. Five falsifiable open problems.

## Reproducibility

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Run all exact symbolic and rational verifications
python scripts/verify_overview_notes.py

# Run the standalone unit test suite
pytest tests/
```

All archived artifacts are cryptographically hashed in [`publication/manifest.json`](publication/manifest.json).

## Archived Cluster Corpus (12 Zenodo Concept DOIs)

| Family | Study ID | Zenodo Concept DOI | Repository |
| :---: | :--- | :--- | :--- |
| I | `OP-2026-01` | `10.5281/zenodo.25465861` | `jlcostumero/Octet-Pascal-Deformed` |
| I | `OP-2026-01B` | `10.5281/zenodo.25466122` | `jlcostumero/Octet-Pascal-GRZ-ACSV` |
| I | `OP-2026-01C` | `10.5281/zenodo.25501660` | `jlcostumero/Octet-Pascal-Picard-Fuchs-Mahler` |
| I | `OP-2026-01D` | `10.5281/zenodo.25541019` | `jlcostumero/Octet-Pascal-Supercongruences` |
| I | `OP-2026-01E` | `10.5281/zenodo.25627288` | `jlcostumero/Octet-Pascal-Catalan-Shielding` |
| II | `OP-2026-03` | `10.5281/zenodo.25595735` | `jlcostumero/Octet-Spacetime-Dispersion` |
| III | `OP-2026-06` | `10.5281/zenodo.25635707` | `jlcostumero/Octet-Quantum-Walk` |
| II/III | `OP-2026-13` | `10.5281/zenodo.25637299` | `jlcostumero/Octet-Butterfly-Scrambling` |
| IV | `OP-2026-07` | `10.5281/zenodo.25641576` | `jlcostumero/Octet-Combinatorial-Tomography` |
| V | `OP-2026-08` | `10.5281/zenodo.25612085` | `jlcostumero/Octet-Temperley-Lieb` |
| VI | `OP-2026-09` | `10.5281/zenodo.25654128` | `jlcostumero/Octet-Tropical-KPZ` |
| VI | `OP-2026-10` | `10.5281/zenodo.25651906` | `jlcostumero/Octet-Wythoff-Games` |

## License

Code (`scripts/`, `tests/`) is licensed under the MIT License; manuscript, tables, and data (`publication/`, `data/`, `docs/`, `kb/`) are licensed under CC-BY-4.0. See [`LICENSE`](LICENSE).
