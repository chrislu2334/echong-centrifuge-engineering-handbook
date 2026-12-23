# Echong Centrifuge Engineering Handbook (2026 Edition, v2.0+)

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![DOI](https://img.shields.io/badge/Zenodo%20DOI-10.5281%2Fzenodo.25332416-blue.svg)](https://zenodo.org/records/25332416)

Open-access industrial and laboratory solid-liquid separation reference compiled by **[Chris Lu](https://echmachine.com/about-echong/chris-lu/)** (Process & Application Engineering, [Echong Machine](https://echmachine.com/)). Covers separation architecture selection, dry-solids sizing, cake moisture basis, 96% recovery mass balance, corrosion-resistant metallurgy, continuous `~5 L` to industrial decanter scale-up, crystal pusher cases, and shop-floor troubleshooting.

## Repository Contents

| Path | Topic | Canonical Online Guide |
| :--- | :--- | :--- |
| [pdf/Echong_Centrifuge_Engineering_Handbook_2026_v2.0.pdf](pdf/Echong_Centrifuge_Engineering_Handbook_2026_v2.0.pdf) | Full 10-Page Engineering Whitepaper (v2.0) | [PDF Catalogs & Whitepaper](https://echmachine.com/resources/downloads/) |
| [pdf/Echong_Centrifuge_Corrosion_Resistance_Material_Note_2026.pdf](pdf/Echong_Centrifuge_Corrosion_Resistance_Material_Note_2026.pdf) | 2-Page Corrosion Resistance Material Note (PDF) | [Corrosion Selection Guide](https://echmachine.com/resources/technical-articles/hastelloy-vs-titanium-vs-stainless-steel-centrifuge-corrosion/) |
| [docs/01-centrifuge-selection-and-sizing.md](docs/01-centrifuge-selection-and-sizing.md) | Selection Matrix, Dry Solids Sizing, Moisture & Metallurgy | [Buying Guides Hub](https://echmachine.com/resources/buying-guide/) |
| [docs/02-decanter-scale-up-lab-to-industrial.md](docs/02-decanter-scale-up-lab-to-industrial.md) | Decanter Scale-Up (`~5 L` Lab to `LW720`) | [Decanter Scale-Up Guide](https://echmachine.com/resources/buying-guide/decanter-centrifuge-scale-up-lab-to-industrial/) |
| [docs/03-decanter-centrifuge-troubleshooting.md](docs/03-decanter-centrifuge-troubleshooting.md) | Decanter Troubleshooting (Wet Cake, Torque, Vibration) | [Decanter Troubleshooting Guide](https://echmachine.com/resources/technical-articles/decanter-centrifuge-troubleshooting-wet-cake-torque/) |
| [docs/04-peeler-basket-filter-centrifuge-troubleshooting.md](docs/04-peeler-basket-filter-centrifuge-troubleshooting.md) | Peeler & Basket Filter Troubleshooting (Blinding, Heel Cake) | [Filter Troubleshooting Guide](https://echmachine.com/resources/technical-articles/peeler-bag-pulling-filter-centrifuge-troubleshooting/) |
| [docs/05-5l-laboratory-decanter-trials-hy80-hy120.md](docs/05-5l-laboratory-decanter-trials-hy80-hy120.md) | 5 L Lab Decanter Feasibility Trials (`HY80` & `HY120`) | [5 L Lab Decanter Guide](https://echmachine.com/resources/buying-guide/5l-laboratory-decanter-centrifuge-trial-hy80-hy120/) |
| [docs/06-nacl-salt-dewatering-hr400-case-study.md](docs/06-nacl-salt-dewatering-hr400-case-study.md) | `3 t/h` NaCl Salt Dewatering Case (`HR400` Pusher) | [NaCl HR400 Case Study](https://echmachine.com/applications-solutions/applications/nacl-salt-dewatering-hr400-pusher-centrifuge/) |
| [docs/07-centrifuge-corrosion-hastelloy-titanium-ss.md](docs/07-centrifuge-corrosion-hastelloy-titanium-ss.md) | Hastelloy C vs. Titanium vs. Stainless Steel (25-Media Chart) | [Corrosion Selection Guide](https://echmachine.com/resources/technical-articles/hastelloy-vs-titanium-vs-stainless-steel-centrifuge-corrosion/) |
| [tools/centrifuge_sizing_formulas.py](tools/centrifuge_sizing_formulas.py) | Reference Python Sizing Script (RCF, Dry Solids, Ambler Sigma) | [Buying Guides Hub](https://echmachine.com/resources/buying-guide/) |

## Verified Equipment Specifications Covered

- **Continuous Decanter Centrifuges (`LW`)**: `>= 0.005 mm` particle size, `2–40%` feed solids, `10–60 r/min` differential speed. Includes compact dual-motor **`LW230*860`** (`230 × 860 mm`, `200–1,000 L/h`, `4,800 rpm`, `2,840 g`, `11 kW` main + `5.5 kW` aux, `1,000 kg`) through **`LW720*2880`** (`2,100 rpm`, `1,778 g`, `132 kW`, `9,200 kg`). [LW Product Page](https://echmachine.com/products/heavy-duty-industrial-centrifuge/lw-decanter-centrifuge/)
- **Continuous Crystal Filter Centrifuges (`HR / LWL`)**:
  - **`HR` Two-Stage Horizontal Pusher**: `400–1,000 mm` drum, `1–15 t/h` dry solids, `>= 0.08 mm` particle size, `>= 35 wt%` steady feed ([Specs](https://echmachine.com/products/heavy-duty-industrial-centrifuge/hr-horizontal-pusher-centrifuge/))
  - **`LWL` Horizontal Screen Scroll**: `250–1,000 mm` drum, `0.5–30 m³/h` capacity ([Specs](https://echmachine.com/products/heavy-duty-industrial-centrifuge/lwl-screen-scroll-centrifuge/))
- **Lab & Pilot Decanters (`HY80 / HY120`)**: `~5 L` sample testing; `HY80` (`80 mm`, `5–100 L/h`, `3,000 g`) and `HY120` (`120 mm`, `50–500 L/h`, `2,800 g`). [HY Product Page](https://echmachine.com/products/compact-laboratory-centrifuge/hy-lab-decanter-centrifuge/)
- **Batch Filtering Centrifuges (`GK / PLD / PSB / YGD-YGT`)**:
  - **`GK` Peeler**: `600–1,350 mm`, `60–600 kg` ([Specs](https://echmachine.com/products/heavy-duty-industrial-centrifuge/gk-horizontal-peeler-centrifuge/))
  - **`PLD` Bag-Pulling**: `800–1,800 mm`, `135–1,500 kg` ([Specs](https://echmachine.com/products/heavy-duty-industrial-centrifuge/pld-vertical-bag-pulling-centrifuge/))
  - **`PSB` Flat Plate**: `200–1,250 mm`, `2.5–480 kg` ([Specs](https://echmachine.com/products/heavy-duty-industrial-centrifuge/psb-flat-plate-filter-centrifuge/))
  - **`YGD/YGT` Lab Basket**: `200–450 mm`, `3–30 kg` ([Specs](https://echmachine.com/products/compact-laboratory-centrifuge/ygd-ygt-lab-filter-centrifuge/))

## Core Engineering Equations

```text
RCF (g)               = 1.118e-5 * r_cm * RPM^2
Wet-Basis Moisture    = m_water / (m_dry_solids + m_water)
Dry-Basis Moisture    = m_water / m_dry_solids
Solids Recovery (%)   = [ m_solids_cake / (m_solids_cake + m_solids_centrate) ] * 100
Differential Speed    = |n_bowl - n_scroll|   (Typical LW range: 10–60 r/min)
Sigma Scale-Up        = Q_plant / Sigma_plant = Q_pilot / Sigma_pilot
```

## Citation

```bibtex
@book{lu_2026_echong_handbook_v2,
  author       = {Lu, Chris},
  title        = {{Industrial & Laboratory Centrifuge Engineering Handbook (2026 Edition, v2.0)}},
  publisher    = {Echong Machine / Zenodo},
  year         = {2026},
  version      = {2.0},
  doi          = {10.5281/zenodo.25332416},
  url          = {https://zenodo.org/records/25332416}
}
```

## Technical Contact

- **Engineer**: [Chris Lu](https://echmachine.com/about-echong/chris-lu/) (`chris@echmachine.com` · `+86 186 2513 6551` · [LinkedIn](https://www.linkedin.com/in/chris-lu-935320437/))
- **Sizing & Lab Trial Form**: [echmachine.com/contact/#fluentform_3](https://echmachine.com/contact/#fluentform_3)
- **License**: Creative Commons Attribution 4.0 International ([CC BY 4.0](LICENSE))
