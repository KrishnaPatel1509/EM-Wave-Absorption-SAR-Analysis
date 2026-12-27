from pathlib import Path
import sys
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from em_models import attenuation_constant, penetration_depth_m, field_amplitude_vs_depth, local_sar_W_per_kg

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "tissue_properties_report_inputs.csv"
OUT = ROOT / "results"
FIG = OUT / "figures"
OUT.mkdir(exist_ok=True)
FIG.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA)
df["attenuation_Np_per_m"] = attenuation_constant(
    df.frequency_hz, df.relative_permittivity_real, df.conductivity_S_per_m
)
df["penetration_depth_m"] = 1.0 / df["attenuation_Np_per_m"]
df["penetration_depth_mm"] = 1000.0 * df["penetration_depth_m"]
df.to_csv(OUT / "derived_penetration_depth.csv", index=False)

# Reproduce the illustrative muscle SAR arithmetic from the report.
example = pd.DataFrame([{
    "tissue": "Muscle",
    "frequency_hz": 900e6,
    "conductivity_S_per_m": 0.94,
    "density_kg_per_m3": 1040.0,
    "internal_E_rms_V_per_m": 60.0,
    "local_point_SAR_W_per_kg": float(local_sar_W_per_kg(0.94,60.0,1040.0)),
    "interpretation": "point/local calculation only; not a 10-g averaged compliance result"
}])
example.to_csv(OUT / "sar_worked_example.csv", index=False)

# Penetration depth plot
fig, ax = plt.subplots(figsize=(9,5.5))
for tissue, grp in df.groupby("tissue"):
    grp = grp.sort_values("frequency_hz")
    ax.plot(grp.frequency_hz/1e9, grp.penetration_depth_mm, marker="o", label=tissue.replace("_"," "))
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlabel("Frequency (GHz)")
ax.set_ylabel("1/e field-amplitude penetration depth (mm)")
ax.set_title("Penetration depth from report-transcribed tissue inputs")
ax.grid(True, which="both", alpha=0.3)
ax.legend()
fig.tight_layout()
fig.savefig(FIG/"penetration_depth_report_inputs.png", dpi=220)
plt.close(fig)

# Conductivity and relative permittivity plots
for col, ylabel, filename, title in [
    ("conductivity_S_per_m","Conductivity (S/m)","conductivity_report_inputs.png","Conductivity inputs"),
    ("relative_permittivity_real","Relative permittivity, real part","relative_permittivity_report_inputs.png","Relative permittivity inputs")
]:
    fig, ax = plt.subplots(figsize=(9,5.5))
    for tissue, grp in df.groupby("tissue"):
        grp = grp.sort_values("frequency_hz")
        ax.plot(grp.frequency_hz/1e9, grp[col], marker="o", label=tissue.replace("_"," "))
    ax.set_xscale("log")
    ax.set_xlabel("Frequency (GHz)")
    ax.set_ylabel(ylabel)
    ax.set_title(title + " (transcribed from report)")
    ax.grid(True, which="both", alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig(FIG/filename, dpi=220)
    plt.close(fig)

# Exponential field attenuation illustration for 28 GHz muscle.
r = df[(df.tissue=="Muscle") & (df.frequency_hz==28e9)].iloc[0]
alpha = float(r.attenuation_Np_per_m)
z_mm = np.linspace(0, 8, 400)
E_ratio = field_amplitude_vs_depth(1.0, alpha, z_mm/1000.0)
fig, ax = plt.subplots(figsize=(9,5.5))
ax.plot(z_mm, E_ratio)
ax.set_xlabel("Depth (mm)")
ax.set_ylabel("E(z) / E(0)")
ax.set_title("Illustrative plane-wave field decay: muscle, 28 GHz")
ax.grid(True, alpha=0.3)
fig.tight_layout()
fig.savefig(FIG/"field_decay_muscle_28GHz.png", dpi=220)
plt.close(fig)

print("Analysis complete. Results written to:", OUT)
print(df[["tissue","frequency_hz","penetration_depth_mm"]].to_string(index=False))
print("Worked-example local point SAR:", example.iloc[0].local_point_SAR_W_per_kg, "W/kg")
