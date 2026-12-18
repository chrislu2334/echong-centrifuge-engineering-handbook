"""Open-access industrial & laboratory centrifuge sizing equations (CC BY 4.0).

Compiled by Chris Lu — Process & Application Engineering, Echong Machine.
Author profile: https://echmachine.com/about-echong/chris-lu/
Canonical sizing references:
  - Dry Solids Feed Rate: https://echmachine.com/resources/buying-guide/dry-solids-feed-rate-centrifuge-sizing/
  - Cake Moisture Basis:  https://echmachine.com/resources/buying-guide/centrifuge-cake-moisture/
  - Solids Recovery:      https://echmachine.com/resources/buying-guide/centrifuge-solids-recovery/
  - Decanter Scale-Up:    https://echmachine.com/resources/buying-guide/decanter-centrifuge-scale-up-lab-to-industrial/
"""

from __future__ import annotations

import math
from typing import Dict


GRAVITY_M_S2 = 9.80665


def calc_rcf(diameter_mm: float, rpm: float, pond_depth_mm: float = 0.0) -> Dict[str, float]:
    """Compute bowl-wall RCF (g), optional inner pond-surface RCF, and tip speed."""
    if diameter_mm <= 0 or rpm <= 0:
        raise ValueError("diameter_mm and rpm must be positive.")
    radius_cm = diameter_mm / 20.0
    rcf_wall = 1.118e-5 * radius_cm * (rpm ** 2)
    omega_rad_s = 2.0 * math.pi * rpm / 60.0
    tip_speed_m_s = math.pi * (diameter_mm / 1000.0) * rpm / 60.0

    rcf_pond = rcf_wall
    if pond_depth_mm > 0:
        r_pond_cm = (diameter_mm / 2.0 - pond_depth_mm) / 10.0
        if r_pond_cm <= 0:
            raise ValueError("pond_depth_mm must be less than bowl radius (diameter_mm / 2).")
        rcf_pond = 1.118e-5 * r_pond_cm * (rpm ** 2)

    return {
        "rcf_wall_g": rcf_wall,
        "rcf_pond_g": rcf_pond,
        "tip_speed_m_s": tip_speed_m_s,
        "omega_rad_s": omega_rad_s,
    }


def calc_rpm(diameter_mm: float, target_rcf_g: float) -> float:
    """Solve rotational speed (RPM) from inner bowl diameter (mm) and target RCF (g)."""
    if diameter_mm <= 0 or target_rcf_g <= 0:
        raise ValueError("diameter_mm and target_rcf_g must be positive.")
    radius_cm = diameter_mm / 20.0
    return math.sqrt(target_rcf_g / (1.118e-5 * radius_cm))


def calc_dry_solids_balance(
    flow_m3_h: float,
    slurry_density_kg_m3: float,
    feed_solids_wt_pct: float,
    cake_moisture_wet_pct: float,
    recovery_pct: float = 96.0,
) -> Dict[str, float]:
    """Convert volumetric slurry feed to dry solids rate, wet cake discharge, and filtrate flow."""
    if flow_m3_h <= 0 or slurry_density_kg_m3 <= 0:
        raise ValueError("flow_m3_h and slurry_density_kg_m3 must be positive.")
    if not (0 < feed_solids_wt_pct <= 100):
        raise ValueError("feed_solids_wt_pct must be in (0, 100].")
    if not (0 <= cake_moisture_wet_pct < 99):
        raise ValueError("cake_moisture_wet_pct must be in [0, 99).")
    if not (0 < recovery_pct <= 100):
        raise ValueError("recovery_pct must be in (0, 100].")

    slurry_mass_kg_h = flow_m3_h * slurry_density_kg_m3
    inlet_dry_solids_kg_h = slurry_mass_kg_h * (feed_solids_wt_pct / 100.0)
    recovered_dry_kg_h = inlet_dry_solids_kg_h * (recovery_pct / 100.0)
    wet_frac = cake_moisture_wet_pct / 100.0
    wet_cake_kg_h = recovered_dry_kg_h / (1.0 - wet_frac)
    centrate_out_kg_h = slurry_mass_kg_h - wet_cake_kg_h
    dry_basis_moisture_pct = (wet_frac / (1.0 - wet_frac)) * 100.0

    return {
        "slurry_mass_kg_h": slurry_mass_kg_h,
        "inlet_dry_solids_kg_h": inlet_dry_solids_kg_h,
        "inlet_dry_solids_t_h": inlet_dry_solids_kg_h / 1000.0,
        "recovered_dry_solids_kg_h": recovered_dry_kg_h,
        "wet_cake_discharge_kg_h": wet_cake_kg_h,
        "centrate_out_kg_h": centrate_out_kg_h,
        "cake_moisture_dry_basis_pct": dry_basis_moisture_pct,
    }


def calc_ambler_sigma(
    diameter_mm: float,
    length_eff_mm: float,
    pond_depth_mm: float,
    rpm: float,
) -> float:
    """Compute cylindrical decanter Sigma factor (m^2) using Ambler's equation."""
    r2 = (diameter_mm / 2.0) / 1000.0
    h = pond_depth_mm / 1000.0
    l_eff = length_eff_mm / 1000.0
    if r2 <= 0 or l_eff <= 0 or rpm <= 0 or h <= 0 or h >= r2:
        raise ValueError("Invalid bowl geometry or operating speed (pond_depth_mm must be < diameter_mm/2).")
    r1 = r2 - h
    omega = 2.0 * math.pi * rpm / 60.0
    geom = (r2 ** 2 - r1 ** 2) / math.log((2.0 * r2 ** 2) / (r2 ** 2 + r1 ** 2))
    return (math.pi * (omega ** 2) * l_eff / GRAVITY_M_S2) * geom


def scale_up_flow(q1_l_h: float, sigma1_m2: float, sigma2_m2: float) -> float:
    """Estimate hydraulic clarification scale-up Q2 = Q1 * (Sigma2 / Sigma1)."""
    if q1_l_h <= 0 or sigma1_m2 <= 0 or sigma2_m2 <= 0:
        raise ValueError("q1_l_h, sigma1_m2, and sigma2_m2 must be positive.")
    return q1_l_h * (sigma2_m2 / sigma1_m2)


if __name__ == "__main__":
    print("=== 1. Geometric Bowl-Wall RCF Example (230 mm @ 4,800 rpm) ===")
    print(calc_rcf(230.0, 4800.0))

    print("\n=== 2. Dry Solids & Wet Cake Balance (10 m3/h, 1,100 kg/m3, 15 wt%, 20% wet cake, 96% recovery) ===")
    print(calc_dry_solids_balance(10.0, 1100.0, 15.0, 20.0, 96.0))

    print("\n=== 3. Ambler Sigma Hydraulic Scale-Up Example ===")
    s1 = calc_ambler_sigma(80.0, 180.0, 12.0, 8000.0)
    s2 = calc_ambler_sigma(230.0, 520.0, 32.0, 4800.0)
    print({"sigma1_m2": round(s1, 2), "sigma2_m2": round(s2, 2), "est_q2_l_h": round(scale_up_flow(60.0, s1, s2), 1)})
