# Scientific methodology

## 1. Scope

The initial computational scope is limited to homogeneous, isotropic, non-magnetic tissue approximations under plane-wave excitation. It computes attenuation, phase constant, 1/e field-amplitude penetration depth and point-local SAR.

It does not solve Maxwell's equations in a spatially varying 3-D body model.

## 2. Material model

Each tissue-frequency row contains:
- \(f\): frequency in Hz
- \(\sigma\): effective electrical conductivity in S/m
- \(\epsilon_r'\): real relative permittivity
- \(\rho\): mass density in kg/m³

The complex relative permittivity convention is:

\[
\epsilon_r^*=\epsilon_r'-j\left(\epsilon_{r,d}''+\frac{\sigma}{\omega\epsilon_0}\right)
\]

for an \(e^{+j\omega t}\) convention, where \(\epsilon_{r,d}''\) is dielectric loss excluding the conductive contribution. The starter data do not include a separate dielectric-loss term; conductivity is therefore used explicitly in the propagation formula.

## 3. Plane-wave attenuation

For \(\mu_r=1\):

\[
\alpha=\omega\sqrt{\frac{\mu_0\epsilon_0\epsilon_r'}{2}
\left[
\sqrt{1+\left(\frac{\sigma}{\omega\epsilon_0\epsilon_r'}\right)^2}-1
\right]}
\]

The field amplitude decays as:

\[
|E(z)|=|E(0)|e^{-\alpha z}
\]

The penetration depth is \(\delta=1/\alpha\). At \(z=\delta\), the field amplitude is \(1/e\) of its initial value; the corresponding squared field magnitude is \(1/e^2\).

## 4. SAR

For RMS internal field magnitude:

\[
SAR=\frac{\sigma |E_{\mathrm{rms}}|^2}{\rho}
\]

For peak sinusoidal field magnitude:

\[
SAR=\frac{\sigma |E_{\mathrm{peak}}|^2}{2\rho}
\]

The calculation is local. A standards-based spatial-average SAR requires a spatial field distribution and mass-averaging procedure over the required tissue mass.

## 5. Reproducibility

Run:

```bash
python src/run_analysis.py
python -m unittest discover -s tests -v
```

The analysis reads only the committed CSV input file and writes deterministic tabular and graphical outputs.
