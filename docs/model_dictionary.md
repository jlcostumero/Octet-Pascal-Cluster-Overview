# Model Dictionary — `OP-2026-FIN` (Six Algebraic Families, Twelve Published Studies)

> **Base Directed Lattice (Shared Across All Models):** Non-negative integer octant $\mathbb{Z}_{\ge 0}^3$ with tetrahedral/unit steps $e_x=(1,0,0), e_y=(0,1,0), e_z=(0,0,1)$ and body-diagonal step $(1,1,1)$ (in the standard FCC embedding of $\mathbb{Z}^3$, $(1,1,1)$ joins opposite vertices of the primitive rhombohedron, traversing two tetrahedra and the central octahedral void).

---

## 1. Master Table of the 6 Published Families (12 Zenodo Concept DOIs)

| Overview Family | Study ID | Algebra / Operator | Defining Equation / Generating Function | Exact Threshold / Signature | Status / Pillar Audit Note | Concept DOI (Zenodo) | GitHub Repository |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **I. Scalar / Commutative Rational** | `OP-2026-01` | $(\mathbb{Z}, +, \times)$ scalar $-\alpha$ | $G_\alpha = (1 - e_1 + \alpha e_3)^{-1}$ | $\alpha_c = 4$; Franel diagonal $F_m$; Lucas fractals mod $p$ | Published & frozen | `10.5281/zenodo.25465861` | `jlcostumero/Octet-Pascal-Deformed` |
| **I** | **`OP-2026-01B`** *(Pillar 1)* | ACSV smooth + uniform | $C_\alpha(m) = [x^my^mz^m]G_\alpha$; window $\alpha=4+\kappa/m^2$ | Global minimality ($\alpha>4$); $\mathcal{F}(\kappa)$; $\lim n_{\text{diag}}\sqrt{\alpha-4}=\pi\sqrt{3}$ | Direct 4-line proof of $a_1(m)$; $o(1)$ in $\cos$; exact $m\le 40$ check; pending external human check | `10.5281/zenodo.25466122` | `jlcostumero/Octet-Pascal-GRZ-ACSV` |
| **I** | `OP-2026-01C` | Picard–Fuchs & Mahler | $\mathcal{L}_\alpha(t,\theta_t)$ for $C_\alpha(m)$; $m(\alpha)$ | Elliptic singular fiber collision at $\alpha=4$; $m(\alpha)=\ln|\alpha|$ ($|\alpha|\ge 4$) | Published & frozen | `10.5281/zenodo.25501660` | `jlcostumero/Octet-Pascal-Picard-Fuchs-Mahler` |
| **I** | `OP-2026-01D` | $p$-adic & Hankel | $C_\alpha(p^r m)$, real zeros, Hankel $H_n(\alpha)$ | Supercongruences $\pmod{p^{3r}}$ ($\alpha\in\{0,4\}$), $\pmod{p^{2r}}$ ($\{1,2,3\}$); $6^n \mid H_n$ | Published & frozen | `10.5281/zenodo.25541019` | `jlcostumero/Octet-Pascal-Supercongruences` |
| **I** | `OP-2026-01E` | $d$-dim Catalan / $\mathbb{F}_p$ | $d\ge 3$ mirror planes & $p$-adic valuation | Mirror-plane shielding & Catalan–Octet divisibility | Published & frozen | `10.5281/zenodo.25627288` | `jlcostumero/Octet-Pascal-Catalan-Shielding` |
| **II. Spectral / $(2+1)$D Non-Hermitian** | **`OP-2026-03`** *(Pillar 2)* | $3\times 3$ companion $T(\mathbf{k};\alpha)$ on $\mathbb{T}^2$ | $\lambda^3 - S(\mathbf{k})\lambda^2 + \alpha e^{-i(k_x+k_y)} = 0$ | Steiner deltoid window $\alpha\in[-4/27,4]$; 6 EP2, 3 $M$, 2 $K,K'$ ($\alpha=0$), 1 $\Gamma$ | Explicit model classification; artificial $\lambda=0$ EP2 sheet at $\alpha=0$; $\nu(K)=\mp 3/2$ as $\alpha\to 0$ limit; $\sqrt{3}\epsilon^{1/3}$ separation | `10.5281/zenodo.25595735` | `jlcostumero/Octet-Spacetime-Dispersion` |
| **III. Unitary Quantum & Scrambling** | `OP-2026-06` | Unitary $U(3)$ + Peierls flux $\Phi$ | 3-state chiral DTQW on $(2+1)$D directed cubic lattice | Exact magnetic cell $3q\times 3q$ for $\Phi = 2\pi p/q$ | Published & frozen (note: no $(1,1,1)$ step) | `10.5281/zenodo.25635707` | `jlcostumero/Octet-Quantum-Walk` |
| **II / III** | `OP-2026-13` | Briggs–Bers fronts + $U(3q)$ cones | Perturbation fronts of $T(\mathbf{k};\alpha)$ & DTQW cones | Conic inscribed-disk plateaus (Baryshnikov–Pemantle) & directional group-velocity cones | Published & frozen (bridge of `03` and `06`) | `10.5281/zenodo.25637299` | `jlcostumero/Octet-Butterfly-Scrambling` |
| **IV. Inverse / Combinatorial Tomography** | `OP-2026-07` | Binary defects $\alpha_{i,j,k}\in\{0,1\}$ | $V_{\boldsymbol{\alpha}}|_{\mathcal{B}_N}$ forward shadow vs. Born/peeling | Exact nonlinear peeling vs. linearized Born reconstruction from full base $\mathcal{B}_N$ | Published & frozen | `10.5281/zenodo.25641576` | `jlcostumero/Octet-Combinatorial-Tomography` |
| **V. Non-Commutative $B_3 / TL_3(d)$** | **`OP-2026-08`** *(Pillar 3)* | $TL_3(d) \cong \mathbb{C}\oplus M_2(\mathbb{C})$ ($d^2\neq 1$) | $\mathbf{W}$ with $(\rho(\sigma_1),\rho(\sigma_2),\mathbf{1})$ and $\kappa_A=d^2\mathbf{1}$ vs. $\kappa_B=d(e_1+e_2)$ | Model A collapses to 3 GRZ cubics; Model B yields irreducible quintic $P_5(t,Z)=0$ | Factorizations & $P_5$ exact; asymptotics & Cor. 3.4 conditional on minimality / numerical ($m\le 46$); non-smooth $D_B$ locus at $X=Y=(1-Z)/2$ | `10.5281/zenodo.25612085` | `jlcostumero/Octet-Temperley-Lieb` |
| **VI. Tropical & Combinatorial Games** | `OP-2026-09` | Tropical semiring $(\min, +)$ | Directed first-passage percolation with diagonal cost $c$ | Tropical shockwave threshold $c_c = 3$ & $(2+1)$D KPZ scaling | Published & frozen | `10.5281/zenodo.25654128` | `jlcostumero/Octet-Tropical-KPZ` |
| **VI** | `OP-2026-10` | Sprague–Grundy (`mex` / nimbers) | $s$-bounded odd-pile diagonal Nim ($d\ge 3$ odd) | Exact 2-adic $\mathcal{P}$-position preservation ($\mathcal{P}_{d,s}=\mathcal{Q}_{d,s} \iff k\in\{1,3,5,7\}$) | Published & frozen | `10.5281/zenodo.25651906` | `jlcostumero/Octet-Wythoff-Games` |

---

## 2. Three Fused Exact Notes (Retired as Standalone Studies)

| Retired ID | Target Family | Epistemic Label | Exact Mathematical Content | Attribution / Caveat |
| :--- | :---: | :---: | :--- | :--- |
| `OP-2026-02` | I | `[KNOWN LEMMA]` + `[REMARK]` | Möbius bridge $G_{1,s^2-1,0} \mapsto G_{1,0,2-3/s+1/s^3}$ ($s=1/2 \implies \beta_c=-3/4 \leftrightarrow \alpha_c=4$); $\beta_{\text{pos}}=\beta_{\text{capa}}=-3/4$ (Szegő 1933); $\beta=-1$ closed sum $V_{1,-1,\alpha}=\sum_r (-1-\alpha)^r\binom{i}{r}\binom{j}{r}\binom{k}{r}$ | Cite **Straub (2008)** & `arXiv:0708.3286` (verify exact $s$-range in `T-010`) and **Straub–Zudilin (`arXiv:1312.3732`)**. |
| `OP-2026-11` | II | `[REMARK]` | Open/absorbing outer boundary makes $\mathbf{M}(\alpha,R_H)$ block-triangular with spectrum identically $\{1/3,0\}$ ($\forall\alpha,R_H$); on the torus at $\alpha=4$, $P(2/3)=\frac{4}{27}(I-T_x)(I-T_y)$ gives $\dim\ker P(2/3) = 2L-1$ ($35/26/18$ for $L=18, R_H=0,2,4$). | Compact remark; genuine sink resonances would require feedback/reflection (a different operator). |
| `OP-2026-12` | IV | `[REMARK]` | For any non-empty $A \subseteq \mathcal{B}_N$: $\operatorname{rank}(A_{\text{sub}})=|A|$ identically, $z_{\max}(\mathcal{W}_{\text{causal}}(A))=N-3$, $\Delta\mathcal{W}_{\text{causal}}=0$, and $\mathcal{W}_1^{\mathbb{Z}}(A)$ saturates the cone for $|A|\ge 3$ disks/corners. | Non-trivial open spin-off: partial-boundary recovery under noise, finite precision, or $\pmod p$ residues. |

---

## 3. Excluded Studies (Not Part of `OP-2026-FIN`)
- `OP-2026-04` (`SPEC_03`, `zlib` entropy on mod-$p$ slices) and `OP-2026-05` (`SPEC_08`, cubical homology of sign foam): excluded from the critical path so the overview remains tightly focused on the 6 rigorously developed families.
