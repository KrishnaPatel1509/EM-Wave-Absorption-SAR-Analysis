# Data dictionary and provenance

## Input file

`data/tissue_properties_report_inputs.csv`

| Field | Unit | Meaning |
|---|---:|---|
| tissue | — | Tissue label used in source report |
| frequency_hz | Hz | Frequency at which properties are listed |
| conductivity_S_per_m | S/m | Electrical conductivity |
| relative_permittivity_real | dimensionless | Real relative permittivity |
| density_kg_per_m3 | kg/m³ | Representative mass density |
| source_status | — | Provenance warning for every row |

## Provenance status

Every row is transcribed from the user's 29-page report:
- conductivity: Table 7
- relative permittivity: Table 8
- density: Table 2

The values have not yet been checked against a versioned IT'IS export or the original Gabriel-model tables. The report states that tissue data are based on the Gabriel model / IT'IS database, but the repository does not silently treat that statement as a verified source record.

## Density caveat

The report presents bone density as a range (approximately 1800–2000 kg/m³) and muscle density as a range (approximately 1040–1090 kg/m³). The CSV uses representative working values of 1900 kg/m³ for bone and 1040 kg/m³ for muscle to make the initial calculations executable. Replace these with a cited tissue-specific value or retain the range and perform sensitivity analysis before making quantitative claims.

## Required metadata before publication

For each tissue-property value, add:
1. source organization / paper;
2. database version or retrieval date;
3. dielectric model name (e.g., Gabriel dispersion model or a specified Cole-Cole fit);
4. exact frequency and interpolation method;
5. tissue definition and any grouping assumptions;
6. uncertainty or reported range, where available.

Do not label this CSV "IT'IS data" until it has been checked against a direct database export.
