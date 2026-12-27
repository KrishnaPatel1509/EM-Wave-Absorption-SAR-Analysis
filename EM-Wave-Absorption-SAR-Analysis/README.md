# Electromagnetic Wave Absorption and SAR Analysis in Biological Tissues

**A reproducible computational research project** on frequency-dependent tissue dielectric properties, plane-wave attenuation, penetration depth and local Specific Absorption Rate (SAR).

> **Scientific status:** This repository is a structured computational companion to the supplied 29-page academic report. The initial tissue-property inputs are transcribed from that report's Tables 2, 7 and 8 and are explicitly marked **unverified report inputs**. They are not presented as an independently validated IT'IS database export. The project intentionally distinguishes calculated outputs from regulatory compliance assessment.

## Project overview

This study connects four layers of RF/tissue interaction:

1. **Material properties** — relative permittivity, conductivity and mass density.
2. **Wave propagation** — attenuation constant, phase constant and exponential field decay in a homogeneous lossy dielectric.
3. **Penetration depth** — the 1/e field-amplitude depth, \(\delta=1/\alpha\).
4. **Local SAR** — \(SAR=\sigma |E_{\mathrm{rms}}|^2/\rho\), using RMS internal electric-field magnitude.

The included starter analysis processes skin, fat, muscle, bone and grey matter at 900 MHz, 2.45 GHz and 28 GHz.

## Repository structure

```text
EM-Wave-Absorption-SAR-Analysis/
├── data/
│   └── tissue_properties_report_inputs.csv
├── docs/
│   ├── scientific_methodology.md
│   ├── report_audit_and_validation.md
│   ├── data_dictionary.md
│   └── research_roadmap.md
├── results/
│   ├── derived_penetration_depth.csv
│   ├── sar_worked_example.csv
│   └── figures/
├── src/
│   ├── em_models.py
│   └── run_analysis.py
├── tests/
│   └── test_em_models.py
├── requirements.txt
├── LICENSE
└── README.md
```

## Quick start

### 1. Clone

```bash
git clone https://github.com/YOUR-USERNAME/EM-Wave-Absorption-SAR-Analysis.git
cd EM-Wave-Absorption-SAR-Analysis
```

### 2. Create an environment and install dependencies

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

### 3. Run the analysis

```bash
python src/run_analysis.py
```

Generated CSVs and figures are saved under `results/`.

### 4. Run tests

```bash
python -m unittest discover -s tests -v
```

## Key equations and conventions

The implementation uses the \(e^{+j\omega t}\) phasor convention and spatial dependence \(e^{-\gamma z}\).

For a non-magnetic, homogeneous, isotropic lossy dielectric:

\[
\alpha=\omega\sqrt{\frac{\mu\epsilon}{2}
\left[\sqrt{1+\left(\frac{\sigma}{\omega\epsilon}\right)^2}-1\right]}
\]

where \(\epsilon=\epsilon_0\epsilon_r'\), \(\mu=\mu_0\mu_r\), and \(\omega=2\pi f\).

\[
\delta=\frac{1}{\alpha}
\]

This is the depth at which the **field amplitude** falls to \(1/e\) of its value at the surface in the ideal homogeneous plane-wave model. It is not automatically the depth containing all absorbed energy.

For RMS electric field:

\[
SAR_{\mathrm{local}}=\frac{\sigma |E_{\mathrm{rms}}|^2}{\rho}
\]

If the supplied sinusoidal electric field is a **peak amplitude**, the time-average expression includes a factor of \(1/2\).

## Important interpretation limits

- The current model is a **homogeneous plane-wave attenuation model**, not a multilayer anatomical model.
- No 3-D human phantom, FDTD/FEM solver, mesh-convergence study, antenna model or experimental measurement is included.
- The point-SAR worked example is not a 1 g or 10 g spatially averaged SAR result.
- Regulatory compliance cannot be inferred from a point value. Compliance assessment requires the applicable standard, exposure configuration, averaging procedure and validated field solution.
- Above 6 GHz, ICNIRP 2020 uses absorbed power density basic restrictions for local exposure rather than treating the local SAR example as a direct compliance metric.
- Tissue values must be independently checked against a named, versioned source before publication or use in a standards comparison.

## Research questions

- How do reported tissue conductivity and relative permittivity vary across the selected frequencies?
- How do those inputs affect the plane-wave attenuation constant and 1/e penetration depth?
- How sensitive is local SAR to conductivity, tissue density and internal field magnitude?
- Which conclusions are robust to input-data uncertainty, and which require a more realistic anatomical/antenna model?

## References and data provenance

The initial numerical input table is transcribed from the user's source report:
- Table 2: representative tissue properties and density.
- Table 7: conductivity at 900 MHz, 2.45 GHz and 28 GHz.
- Table 8: relative permittivity at the same frequencies.

The source report itself refers to the Gabriel tissue dielectric model and IT'IS Foundation database. The present CSV is **not** claimed to be a direct IT'IS export. See `docs/data_dictionary.md` and `docs/report_audit_and_validation.md`.

External technical references to verify and cite in the final academic report:
- Gabriel, C., Gabriel, S. and Corthout, E. (1996), *The dielectric properties of biological tissues: I. Literature survey*, Physics in Medicine & Biology, 41, 2231–2249.
- Gabriel, S., Lau, R. W. and Gabriel, C. (1996), *The dielectric properties of biological tissues: II. Measurements in the frequency range 10 Hz to 20 GHz*, Physics in Medicine & Biology, 41, 2251–2269.
- ICNIRP (2020), *Guidelines for limiting exposure to electromagnetic fields (100 kHz to 300 GHz)*, Health Physics, 118(5), 483–524.
- IEC/IEEE 62704-3:2017, *Determining the peak spatial-average specific absorption rate (SAR) in the human body from wireless communications devices, 30 MHz to 6 GHz — Part 3: Specific requirements for using the finite-difference time-domain (FDTD) method for SAR calculations of mobile phones*.

## Author

**Krishna Patel**  
B.Tech, Electronics and Communication Engineering  
Institute of Technology, Nirma University

---

This repository is an academic research and learning resource. It is not medical advice, a device certification report or a substitute for a standards-compliant SAR assessment.
