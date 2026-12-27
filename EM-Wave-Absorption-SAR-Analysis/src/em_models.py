"""Core plane-wave and SAR calculations.

Convention: exp(+j omega t) time dependence; fields vary spatially as exp(-gamma z).
Relative complex permittivity is epsilon_r* = epsilon_r' - j epsilon_r''eff,
where epsilon_r''eff = sigma/(omega*epsilon_0) if dielectric loss is not separately supplied.
The attenuation calculation below uses sigma explicitly and real epsilon_r'.
"""
from __future__ import annotations
import numpy as np

EPSILON_0 = 8.8541878128e-12
MU_0 = 4.0e-7 * np.pi

def attenuation_constant(frequency_hz, epsilon_r_real, conductivity_S_per_m, mu_r=1.0):
    """Return alpha [Np/m] for a homogeneous, isotropic lossy dielectric."""
    f = np.asarray(frequency_hz, dtype=float)
    er = np.asarray(epsilon_r_real, dtype=float)
    sigma = np.asarray(conductivity_S_per_m, dtype=float)
    if np.any(f <= 0) or np.any(er <= 0) or np.any(sigma < 0) or mu_r <= 0:
        raise ValueError("Frequency, epsilon_r and mu_r must be positive; conductivity non-negative.")
    omega = 2.0 * np.pi * f
    mu = MU_0 * mu_r
    epsilon = EPSILON_0 * er
    ratio = sigma / (omega * epsilon)
    alpha = omega * np.sqrt(mu * epsilon / 2.0) * np.sqrt(np.sqrt(1.0 + ratio**2) - 1.0)
    return alpha

def phase_constant(frequency_hz, epsilon_r_real, conductivity_S_per_m, mu_r=1.0):
    """Return beta [rad/m] for the same homogeneous-medium model."""
    f = np.asarray(frequency_hz, dtype=float)
    er = np.asarray(epsilon_r_real, dtype=float)
    sigma = np.asarray(conductivity_S_per_m, dtype=float)
    if np.any(f <= 0) or np.any(er <= 0) or np.any(sigma < 0) or mu_r <= 0:
        raise ValueError("Frequency, epsilon_r and mu_r must be positive; conductivity non-negative.")
    omega = 2.0 * np.pi * f
    mu = MU_0 * mu_r
    epsilon = EPSILON_0 * er
    ratio = sigma / (omega * epsilon)
    beta = omega * np.sqrt(mu * epsilon / 2.0) * np.sqrt(np.sqrt(1.0 + ratio**2) + 1.0)
    return beta

def penetration_depth_m(frequency_hz, epsilon_r_real, conductivity_S_per_m, mu_r=1.0):
    """1/e field-amplitude penetration depth, delta = 1/alpha [m]."""
    alpha = attenuation_constant(frequency_hz, epsilon_r_real, conductivity_S_per_m, mu_r)
    return 1.0 / alpha

def field_amplitude_vs_depth(E0_rms_V_per_m, alpha_Np_per_m, depth_m):
    """RMS field magnitude for a plane wave: E(z)=E0*exp(-alpha*z)."""
    if E0_rms_V_per_m < 0 or alpha_Np_per_m < 0:
        raise ValueError("Field amplitude and attenuation must be non-negative.")
    z = np.asarray(depth_m, dtype=float)
    if np.any(z < 0):
        raise ValueError("Depth must be non-negative.")
    return E0_rms_V_per_m * np.exp(-alpha_Np_per_m * z)

def local_sar_W_per_kg(conductivity_S_per_m, E_rms_V_per_m, density_kg_per_m3):
    """Local SAR [W/kg] using RMS internal electric-field magnitude."""
    sigma = np.asarray(conductivity_S_per_m, dtype=float)
    E = np.asarray(E_rms_V_per_m, dtype=float)
    rho = np.asarray(density_kg_per_m3, dtype=float)
    if np.any(sigma < 0) or np.any(E < 0) or np.any(rho <= 0):
        raise ValueError("Conductivity and RMS field must be non-negative; density positive.")
    return sigma * E**2 / rho

def local_sar_from_peak_field_W_per_kg(conductivity_S_per_m, E_peak_V_per_m, density_kg_per_m3):
    """Local SAR for sinusoidal peak field; includes the 1/2 time-average factor."""
    return 0.5 * local_sar_W_per_kg(conductivity_S_per_m, E_peak_V_per_m, density_kg_per_m3)
