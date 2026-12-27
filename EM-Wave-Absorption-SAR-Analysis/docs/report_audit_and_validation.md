# Source-report audit and validation register

This register records issues identified while converting the supplied 29-page report into a reproducible computational project. It is a technical audit, not a claim that every item has already been resolved.

## 1. Penetration-depth consistency

The source report's Table 3 gives 28 GHz penetration depths of approximately:
- skin: 0.11 cm;
- fat: 0.3–0.4 cm;
- muscle: 0.2 cm;
- bone: 0.4 cm.

Using the conductivity and real relative permittivity values in the report's Tables 7 and 8, the homogeneous plane-wave formula gives approximately:
- skin: 1.05 mm;
- fat: 5.83 mm;
- muscle: 1.14 mm;
- bone: 3.84 mm.

The skin and bone values are broadly close to the Table 3 values after unit conversion; fat and muscle are materially different. In addition, another part of the report describes 28 GHz penetration as 0.1–0.2 mm, which is not supported by the above calculation. The table and narrative therefore require reconciliation before being treated as final findings.

## 2. SAR example and regulatory comparison

The source report's worked example uses muscle conductivity 0.94 S/m, density 1040 kg/m³ and internal RMS electric field 60 V/m:

\[
SAR=\frac{0.94\times60^2}{1040}\approx3.25\ \mathrm{W/kg}
\]

The arithmetic is correct as a local point calculation. It is not directly comparable with an ICNIRP 10-g spatial-average local SAR basic restriction. The report's text should not imply that this point value establishes regulatory exceedance. A spatial field solution and the prescribed mass averaging are required.

## 3. Frequency / metric transition

The report describes the transition from SAR to absorbed power density around 6 GHz. That broad distinction is useful, but the final standards discussion must preserve the actual exposure conditions, averaging area/mass and time-averaging rules in the selected standard. Do not reduce the standard to a single oversimplified sentence.

## 4. Complex permittivity notation

The report uses both relative permittivity and complex permittivity terminology. In the final version, distinguish absolute permittivity \(\epsilon\) from relative permittivity \(\epsilon_r\), and make the conductive-loss term dimensionally consistent:

\[
\epsilon_r^*=\epsilon_r'-j\left(\epsilon_{r,d}''+\frac{\sigma}{\omega\epsilon_0}\right)
\]

under the stated \(e^{+j\omega t}\) convention.

## 5. References

The report's body cites references up to [45]/[46], while its visible final reference list contains only a small subset. All in-text citations must be reconciled with a complete bibliography. Do not invent missing bibliographic records; retrieve and verify each source.

## 6. Simulation claims

The source report discusses FDTD and FEM workflows, but the material supplied does not establish that a validated 3-D FDTD/FEM simulation, anatomical phantom, antenna model, mesh-convergence study or experimental measurement has been completed. The repository therefore labels its current work as an analytical/computational starter model, not a full-wave SAR simulation.

## 7. Validation status

| Item | Status |
|---|---|
| SAR worked-example arithmetic | Reproduced |
| Homogeneous plane-wave penetration calculation | Implemented |
| Source tissue values independently verified | Pending |
| Table 3 vs. Tables 7–8 reconciliation | Open |
| 10-g SAR averaging | Not implemented |
| 3-D anatomical model / FDTD / FEM | Not implemented |
| Standards compliance assessment | Not implemented |
| Full reference-list reconciliation | Pending |

## 8. Next validation tasks

1. Obtain a traceable tissue dielectric-property export for the exact tissue definitions and frequencies.
2. Record the data version, model and retrieval date.
3. Recompute all penetration depths from the verified inputs.
4. Compare every calculated value against published/reference outputs.
5. Add uncertainty and sensitivity analysis.
6. Only then develop a multilayer or full-wave model.
