# Research roadmap

## Stage 1 — Data verification
- Obtain traceable dielectric data for skin, fat, muscle, bone and brain tissue.
- Decide whether the selected source uses Gabriel dispersion or an explicitly identified Cole-Cole model.
- Record data version, units, tissue definition, interpolation and uncertainty.
- Reconcile the source report's penetration-depth tables and narrative.

## Stage 2 — Analytical model validation
- Compare attenuation and phase constants with independent textbook/reference calculations.
- Add limiting-case tests (low-loss dielectric and good conductor).
- Add sensitivity sweeps over conductivity and permittivity.
- Quantify numerical and input uncertainty.

## Stage 3 — Multilayer model
- Implement normal-incidence transfer matrices for air/skin/fat/muscle layers.
- Track forward/backward fields and interface reflection.
- Clearly define layer thicknesses and material parameters.
- Compare the layered solution against the homogeneous approximation.

## Stage 4 — SAR distribution
- Compute depth-dependent local SAR from the internal field.
- Integrate absorbed power over a defined volume and divide by mass.
- Implement the required spatial averaging method only after the geometry and applicable standard are selected.
- Do not call a point value a 1-g or 10-g SAR.

## Stage 5 — Full-wave extension
- Select a suitable solver (FDTD or FEM), anatomical phantom, antenna and excitation.
- Define boundary conditions, mesh resolution and material dispersion.
- Perform mesh convergence and benchmark validation.
- Report solver version, uncertainty and limitations.

## Stage 6 — Research dissemination
- Complete the literature-reference audit.
- Document reproducible inputs and outputs.
- Produce a report with methods, validation, results, uncertainty and limitations.
- Present the repository as a research project only to the extent supported by completed work.
