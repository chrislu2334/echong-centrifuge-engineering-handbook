# Centrifuge Selection, Sizing, Moisture Basis & Metallurgy

Canonical references:
- [Filter Centrifuge vs. Decanter Centrifuge](https://echmachine.com/resources/buying-guide/filter-centrifuge-vs-decanter-centrifuge/)
- [Dry Solids Feed Rate for Centrifuge Sizing](https://echmachine.com/resources/buying-guide/dry-solids-feed-rate-centrifuge-sizing/)
- [Centrifuge Cake Moisture: Wet vs. Dry Basis](https://echmachine.com/resources/buying-guide/centrifuge-cake-moisture/)
- [Centrifuge Solids Recovery: Formula and Worked Example](https://echmachine.com/resources/buying-guide/centrifuge-solids-recovery/)
- [Centrifuge Material Selection: SS316L vs. Duplex 2205 vs. Titanium](https://echmachine.com/resources/buying-guide/centrifuge-material-selection-316l-2205-titanium/)

## 1. Required Four Process Inputs

1. **Material Name & Liquid Chemistry** (pH, chlorides, organic solvents, operating temperature)
2. **Required Dry Solids Output Rate** (`kg/h` or `t/h`)
3. **Particle Size Distribution in Mother Liquor** (`µm` or `mm`)
4. **Feed Solids Content** (`wt%`)

## 2. Wet-Basis vs. Dry-Basis Moisture

| `m_water` | `m_dry_solids` | Wet-Basis (`M_wet`) | Dry-Basis (`M_dry`) |
| :---: | :---: | :---: | :---: |
| 10 kg | 90 kg | 10.0% | 11.1% |
| 20 kg | 80 kg | 20.0% | 25.0% |
| 50 kg | 50 kg | 50.0% | 100.0% |

Always specify the moisture calculation basis explicitly in trial logs and purchase guarantees.

## 3. Corrosion-Resistant Metallurgy Summary

- **SS316L**: Standard alloy for neutral/mildly acidic streams and low-chloride solvents (watch chloride SCC above `~60 °C`).
- **Duplex 2205**: Higher yield strength + strong resistance to chloride pitting/SCC in brines and chemical salts.
- **Titanium**: Severe hot chloride brines and oxidizing acids (verify against anhydrous methanol or fluorides).
