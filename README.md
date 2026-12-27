<div align="center">

# ⚡ Electromagnetic Wave Absorption & SAR Analysis

<img src="https://img.shields.io/badge/DOMAIN-ELECTROMAGNETICS-2563EB?style=for-the-badge" alt="Electromagnetics"/>
<img src="https://img.shields.io/badge/FOCUS-BIOLOGICAL_TISSUES-0F766E?style=for-the-badge" alt="Biological Tissues"/>
<img src="https://img.shields.io/badge/LANGUAGE-PYTHON-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
<img src="https://img.shields.io/badge/RESEARCH-RF_%7C_MICROWAVE_%7C_MMWAVE-7C3AED?style=for-the-badge" alt="Research"/>

<br/>

<strong>A Computational Study of Electromagnetic Wave Propagation, Tissue Absorption, Penetration Depth and Specific Absorption Rate.</strong>

<em>Understanding how electromagnetic energy interacts with biological tissues across different frequencies.</em>

</div>

---

<h2>🔬 Project Overview</h2>

Electromagnetic waves are fundamental to modern wireless technologies, including mobile communications, Wi-Fi, radar, satellite systems and emerging 5G networks.

When electromagnetic energy interacts with the human body, part of the incident energy is reflected while the remaining energy enters biological tissues and is progressively attenuated.

The extent of this interaction depends on several frequency-dependent properties:

<ul>
<li>Relative permittivity</li>
<li>Electrical conductivity</li>
<li>Tissue density</li>
<li>Electromagnetic field intensity</li>
<li>Frequency of the incident wave</li>
</ul>

This project investigates these interactions through electromagnetic theory, mathematical modelling, Python-based calculations and graphical analysis.

<blockquote>
<strong>Research Goal:</strong> Understand how frequency and tissue properties influence electromagnetic attenuation, penetration depth and local Specific Absorption Rate (SAR).
</blockquote>

<h2>🎯 Research Objectives</h2>

<table>
<thead>
<tr><th>No.</th><th>Objective</th></tr>
</thead>
<tbody>
<tr><td>01</td><td>Study electromagnetic wave propagation in biological tissues.</td></tr>
<tr><td>02</td><td>Examine frequency-dependent dielectric properties.</td></tr>
<tr><td>03</td><td>Calculate attenuation and penetration depth.</td></tr>
<tr><td>04</td><td>Analyse electromagnetic energy absorption in different tissues.</td></tr>
<tr><td>05</td><td>Implement mathematical models using Python.</td></tr>
<tr><td>06</td><td>Understand SAR calculation and its relevance to RF exposure assessment.</td></tr>
</tbody>
</table>

<h2>🧠 Key Engineering Concepts</h2>

<details>
<summary><strong>01 · Electromagnetic Wave Propagation</strong></summary>
<br/>
Electromagnetic propagation in biological tissue is influenced by complex permittivity and electrical conductivity.

The attenuation constant determines how rapidly the electric-field amplitude decreases as the wave propagates through a lossy medium.
</details>

<details>
<summary><strong>02 · Penetration Depth</strong></summary>
<br/>
Penetration depth is the distance over which the electric-field amplitude decreases to 1/e of its initial value.

<p align="center"><strong>δ = 1 / α</strong></p>

Where:
<ul>
<li>δ = Penetration depth (m)</li>
<li>α = Attenuation constant (Np/m)</li>
</ul>
</details>

<details>
<summary><strong>03 · Specific Absorption Rate (SAR)</strong></summary>
<br/>
SAR quantifies the rate at which electromagnetic energy is absorbed per unit mass of biological tissue.

For an RMS electric field:

<p align="center"><strong>SAR = σ |E<sub>RMS</sub>|² / ρ</strong></p>

Where:
<ul>
<li>σ = Electrical conductivity (S/m)</li>
<li>E<sub>RMS</sub> = RMS electric-field magnitude (V/m)</li>
<li>ρ = Mass density (kg/m³)</li>
</ul>

SAR is expressed in W/kg.
</details>

<h2>📊 Computational Analysis</h2>

The Python implementation calculates electromagnetic propagation parameters using the tissue-property inputs included in this repository.

<h3>01 · Penetration Depth Analysis</h3>

<img width="1980" height="1210" alt="penetration_depth_report_inputs" src="https://github.com/user-attachments/assets/3e89d340-47e4-4c8b-b60b-784c39884885" />

<h3>02 · Electrical Conductivity vs Frequency</h3>

<img width="1980" height="1210" alt="conductivity_report_inputs" src="https://github.com/user-attachments/assets/8fd756f5-e664-44bf-bfaf-8dba1cc2b762" />
<h3>03 · Relative Permittivity vs Frequency</h3>

<img width="1980" height="1210" alt="relative_permittivity_report_inputs" src="https://github.com/user-attachments/assets/45a58309-cec1-41a0-9aa7-d061ffe6ccf9" />

<h3>04 · Electric Field Decay in Muscle at 28 GHz</h3>

<img width="1980" height="1210" alt="field_decay_muscle_28GHz" src="https://github.com/user-attachments/assets/d2573043-785b-4746-a91a-01cb38d0cac5" />

<blockquote>
<strong>Data Note:</strong> These figures use values transcribed from the accompanying research report. The dataset has not yet been independently verified against a versioned external tissue-property database. Results should therefore be treated as preliminary computational results, not validated experimental measurements.
</blockquote>

<h2>⚙️ Computational Workflow</h2>

<p align="center">
<strong>Input Dataset</strong><br/>
↓<br/>
<strong>Frequency Selection</strong><br/>
↓<br/>
<strong>Dielectric & Conductivity Parameters</strong><br/>
↓<br/>
<strong>Electromagnetic Mathematical Model</strong><br/>
↓<br/>
<strong>Attenuation Constant Calculation</strong><br/>
↓<br/>
<strong>Penetration Depth & Electric Field Decay</strong><br/>
↓<br/>
<strong>Local SAR Calculation</strong><br/>
↓<br/>
<strong>Results, Visualisation & Validation</strong>
</p>

<h2>🛠️ Technology Stack</h2>

<p>
<img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python"/>
<img src="https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white" alt="NumPy"/>
<img src="https://img.shields.io/badge/Matplotlib-11557C?style=flat-square&logo=python&logoColor=white" alt="Matplotlib"/>
<img src="https://img.shields.io/badge/Pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white" alt="Pytest"/>
<img src="https://img.shields.io/badge/Git%20%26%20GitHub-181717?style=flat-square&logo=github&logoColor=white" alt="GitHub"/>
</p>

<table>
<thead><tr><th>Technology</th><th>Purpose</th></tr></thead>
<tbody>
<tr><td>Python</td><td>Mathematical modelling and analysis</td></tr>
<tr><td>NumPy</td><td>Numerical calculations</td></tr>
<tr><td>Matplotlib</td><td>Research plots and visualisation</td></tr>
<tr><td>Pytest</td><td>Model validation tests</td></tr>
<tr><td>Git & GitHub</td><td>Version control and project documentation</td></tr>
</tbody>
</table>

<h2>📁 Repository Structure</h2>

<pre>
EM-Wave-Absorption-SAR-Analysis/
│
├── README.md
├── LICENSE
├── requirements.txt
├── .gitignore
├── PROJECT_METADATA.txt
│
├── data/
│   └── tissue_properties_report_inputs.csv
│
├── src/
│   ├── em_models.py
│   └── run_analysis.py
│
├── tests/
│   └── test_em_models.py
│
├── docs/
│   ├── scientific_methodology.md
│   ├── data_dictionary.md
│   ├── report_audit_and_validation.md
│   └── research_roadmap.md
│
└── results/
    ├── derived_penetration_depth.csv
    ├── sar_worked_example.csv
    ├── test_results.txt
    │
    └── figures/
        ├── penetration_depth_report_inputs.png
        ├── conductivity_report_inputs.png
        ├── relative_permittivity_report_inputs.png
        └── field_decay_muscle_28GHz.png
</pre>

<h2>🚀 Getting Started</h2>

<h3>1. Clone the Repository</h3>

<pre><code>git clone https://github.com/KrishnaPatel1509/EM-Wave-Absorption-SAR-Analysis.git</code></pre>

<h3>2. Navigate to the Project</h3>

<pre><code>cd EM-Wave-Absorption-SAR-Analysis</code></pre>

<h3>3. Install Dependencies</h3>

<pre><code>pip install -r requirements.txt</code></pre>

<h3>4. Run the Analysis</h3>

<pre><code>python src/run_analysis.py</code></pre>

<h3>5. Run Validation Tests</h3>

<pre><code>python -m pytest tests/</code></pre>

<h2>📚 Research Documentation</h2>

<table>
<thead><tr><th>Documentation</th><th>Description</th></tr></thead>
<tbody>
<tr><td><a href="docs/scientific_methodology.md">Scientific Methodology</a></td><td>Equations, assumptions and mathematical models</td></tr>
<tr><td><a href="docs/data_dictionary.md">Data Dictionary</a></td><td>Dataset parameters and units</td></tr>
<tr><td><a href="docs/report_audit_and_validation.md">Report Audit & Validation</a></td><td>Data consistency and calculation checks</td></tr>
<tr><td><a href="docs/research_roadmap.md">Research Roadmap</a></td><td>Planned improvements and future research</td></tr>
</tbody>
</table>

<h2>📌 Current Scope & Limitations</h2>

<strong>Current implementation includes:</strong>
<ul>
<li>Analytical electromagnetic propagation models.</li>
<li>Attenuation and penetration-depth calculations.</li>
<li>Electric-field decay analysis.</li>
<li>Local SAR calculations using specified field values.</li>
<li>Preliminary plots and automated unit tests.</li>
</ul>

<strong>Important limitations:</strong>
<ul>
<li>Tissue-property inputs are transcribed from the research report and remain unverified.</li>
<li>This implementation is not a full-wave 3D FDTD or FEM solver.</li>
<li>It does not currently include an anatomical human-body model or measured field data.</li>
<li>Local point SAR calculations do not establish compliance with spatially averaged exposure limits.</li>
<li>No RF exposure safety certification or medical conclusion is claimed.</li>
</ul>

<h2>🔭 Future Research Direction</h2>

<ul>
<li>Verification of tissue dielectric properties using authoritative databases.</li>
<li>Frequency-resolved analysis across RF, microwave and mmWave bands.</li>
<li>Layered biological tissue modelling.</li>
<li>Full-wave FDTD/FEM computational dosimetry.</li>
<li>Anatomical phantom-based electromagnetic simulations.</li>
<li>Model validation and uncertainty analysis.</li>
<li>Comparison with published research.</li>
</ul>

<h2>📖 References & Standards</h2>

<ol>
<li>Gabriel, C., Gabriel, S., and Corthout, E. — <em>The dielectric properties of biological tissues: I. Literature survey</em>, Physics in Medicine & Biology, 1996.</li>
<li>Gabriel, S., Lau, R. W., and Gabriel, C. — <em>The dielectric properties of biological tissues: II. Measurements in the frequency range 10 Hz to 20 GHz</em>, Physics in Medicine & Biology, 1996.</li>
<li>Gabriel, S., Lau, R. W., and Gabriel, C. — <em>The dielectric properties of biological tissues: III. Parametric models for the dielectric spectrum of tissues</em>, Physics in Medicine & Biology, 1996.</li>
<li>ICNIRP — <em>Guidelines for Limiting Exposure to Electromagnetic Fields (100 kHz to 300 GHz)</em>, 2020.</li>
</ol>

<p>Additional references and source-audit details are maintained in the research documentation. The bibliography should be reconciled with all in-text citations before the report is treated as a final publication.</p>

<h2>👨‍💻 Author</h2>

<div align="center">

<strong>Krishna Patel</strong><br/>
Electronics & Communication Engineering<br/>
Institute of Technology, Nirma University

<br/><br/>

<a href="https://github.com/KrishnaPatel1509">
<img src="https://img.shields.io/badge/GitHub-KrishnaPatel1509-181717?style=for-the-badge&logo=github" alt="GitHub"/>
</a>

<a href="https://www.linkedin.com/in/krishna-patel-0aa62028a/">
<img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin" alt="LinkedIn"/>
</a>

<a href="mailto:krishnabpatel1509@gmail.com">
<img src="https://img.shields.io/badge/Email-Contact-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"/>
</a>

<br/><br/>

<strong>Exploring Electromagnetics · Modelling RF Interactions · Building Engineering Knowledge</strong>

<sub>Academic research and computational modelling project. Contributions and technical feedback are welcome.</sub>

</div>

---
