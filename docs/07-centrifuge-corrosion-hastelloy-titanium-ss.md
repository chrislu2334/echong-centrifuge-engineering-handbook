# Hastelloy C vs. Titanium vs. Stainless Steel (Cr18-Ni8) for Centrifuges

Canonical references:
- [Hastelloy vs. Stainless Steel & Titanium for Centrifuges](https://echmachine.com/resources/technical-articles/hastelloy-vs-titanium-vs-stainless-steel-centrifuge-corrosion/)
- [SS316L vs. Duplex 2205 vs. Titanium Buying Guide](https://echmachine.com/resources/buying-guide/centrifuge-material-selection-316l-2205-titanium/)
- [Filter Centrifuge vs. Decanter Centrifuge](https://echmachine.com/resources/buying-guide/filter-centrifuge-vs-decanter-centrifuge/)
- [LW Decanter](https://echmachine.com/products/heavy-duty-industrial-centrifuge/lw-decanter-centrifuge/) · [HY Lab Decanter](https://echmachine.com/products/compact-laboratory-centrifuge/hy-lab-decanter-centrifuge/) · [GK Peeler](https://echmachine.com/products/heavy-duty-industrial-centrifuge/gk-horizontal-peeler-centrifuge/) · [PLD Bag-Pulling](https://echmachine.com/products/heavy-duty-industrial-centrifuge/pld-vertical-bag-pulling-centrifuge/) · [PSB Flat Plate](https://echmachine.com/products/heavy-duty-industrial-centrifuge/psb-flat-plate-filter-centrifuge/)

## Core Rule: Chemistry Beats pH 2–10

A single `pH 2–10` specification is never enough to lock centrifuge bowl metallurgy:
- **Oxidizing acids at low pH** (e.g., 10–50% HNO₃ at 24 °C) keep the Cr₂O₃ passive film intact on Cr18-Ni8 (`< 0.051 mm/yr`).
- **Chlorides & reducing acids** (e.g., 10% FeCl₃ or CuCl₂ at 24 °C, HCl, H₂SO₄, HF) rapidly break down passive films (`> 1.27 mm/yr`) even when pH looks moderate.

## Corrosion Legend

- `√` `< 0.051 mm/yr` (Excellent)
- `○` `< 0.508 mm/yr` (Good / Usable)
- `△` `0.508–1.27 mm/yr` (Marginal)
- `×` `> 1.27 mm/yr` (Severe / Avoid)
- `*` Localized pitting / crevice corrosion risk
- `–` No data in reference table

## 25-Media Screening Chart

### 1. Strong & Mixed Mineral Acids

| Medium | Conc. (%) | Temp (°C) | Titanium | Stainless (Cr18-Ni8) | Hastelloy C |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Hydrochloric Acid (HCl) | 10 / 30 | 24 | ○ / × | × / × | √ / √ |
| Hydrochloric Acid (HCl) | 10 / 30 | 80 | × / × | – / – | ○ / △ |
| Sulfuric Acid (H₂SO₄) | 10 / 50 | 24 | △ / × | – / × | √ / √ |
| Sulfuric Acid (H₂SO₄) | 10 / 50 | 100 | × / × | – / – | √ / √ |
| Nitric Acid (HNO₃) | 10 / 50 | 24 | √ / √ | √ / √ | √ / – |
| Nitric Acid (HNO₃) | 10 / 50 | 100 | √ / √ | √ / ○ | △ / – |
| Aqua Regia (HCl–HNO₃) | Mix / 3:1 | 24 / 100 | √ / ○ | × / – | △ / – |
| Chromic Acid | 5 | 24 | √ | – | √ |
| Hydrofluoric Acid (HF) | 5 | 30 | × | × | △ |
| Phosphoric Acid (aerated) | 10 / 50 | 24 | ○ / △ | √ / √ | √ / √ |
| Phosphoric Acid (aerated) | 10 | 100 | × | √ | √ |

### 2. Chloride Salts, Sulfates & High-Velocity Seawater

| Medium | Conc. (%) | Temp (°C) | Titanium | Stainless (Cr18-Ni8) | Hastelloy C |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Ferric Chloride (FeCl₃) | 10 / 30 | 24 | √ / √ | × / × | √ / √ |
| Ferric Chloride (FeCl₃) | 10 / 30 | 100 | √ / √ | – / – | × / × |
| Cupric Chloride (CuCl₂) | 10 / 30 | 24 | ○ / ○ | × / × | ○ / ○ |
| Cupric Chloride (CuCl₂) | 10 / 30 | 100 | ○ / ○ | – / – | – / – |
| Barium Chloride (BaCl₂) | 10 / 40 | 24 | √ / √ | ○ / ○ | ○ / ○ |
| Barium Chloride (BaCl₂) | 10 / 40 | 100 | √* / √* | ○* / ○* | ○ / ○ |
| Calcium Chloride (CaCl₂) | 10 / 50 | 24 | √ / √ | √ / ○ | √ / √ |
| Calcium Chloride (CaCl₂) | 10 / 50 | 100 | √* / √* | – / × | √ / √ |
| Ammonium Chloride (NH₄Cl) | 10 / 40 | 24 | √ / √ | △ / – | √ / √ |
| Ammonium Chloride (NH₄Cl) | 10 / 40 | 100 | √* / √* | – / – | √ / √ |
| Magnesium Chloride (MgCl₂) | 10 / 40 | 24 | √ / √ | △ / ○ | √ / √ |
| Magnesium Chloride (MgCl₂) | 10 / 40 | 100 | √* / √* | △* / – | √ / √ |
| Ferric Sulfate | 10 / 50 | 24 / 100 | √ / √ | ○ / – | ○ / ○ |
| Seawater (high flow) | Natural | 24 / 100 | √ / √* | – / – | – / √ |

### 3. Alkalis & Process Gases

| Medium | Conc. / State | Temp (°C) | Titanium | Stainless (Cr18-Ni8) | Hastelloy C |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Ammonium Hydroxide | 10 / 30% | 24 | √ / √ | √ / √ | √ / √ |
| Ammonium Hydroxide | 10 / 30% | 80 | √ / √ | ○ / ○ | ○ / √ |
| Sodium Hydroxide (NaOH) | 10 / 50% | 24 | √ / √ | √ / √ | √ / – |
| Sodium Hydroxide (NaOH) | 10 / 50% | 100 | √ / ○ | √ / ○ | √ / √ |
| Sodium Carbonate | 10 / 30% | 24 / 100 | √ / √ | √ / √ | √ / √ |
| Hydrogen Sulfide (H₂S) | Dry / Wet | 24 | √ / √ | △ / ○ | √ / ○ |
| Chlorine Gas (Cl₂) | Dry / Wet | 24 | × / √ | – / – | √ / △ |
| Chlorine Gas (Cl₂) | Dry (100) / Wet (90) | 90–100 | – / √ | √ / – | ○ / △ |
| Sulfur Dioxide (SO₂) | Dry / Wet | 30–90 | √ / √ | – / – | – / – |

### 4. Organic Acids

| Medium | Conc. (%) | Temp (°C) | Titanium | Stainless (Cr18-Ni8) | Hastelloy C |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Acetic Acid | 10 / 60 | 24 | √ / √ | √ / √ | √ / √ |
| Acetic Acid | 10 / 60 | 100 | √ / √ | √ / ○ | √ / √ |
| Formic Acid | 10 / 50 | 24 | ○ / ○ | ○ / ○ | √ / √ |
| Formic Acid | 10 / 30 | 100 | ○ / × | × / × | √ / √ |
| Lactic Acid | 10 / 50 | 24 / 100 | √ / √ | ○ / × (50%, 100 °C) | ○ / √ (50%, 24 °C) |
| Oxalic Acid | 10 / 50 | 24 / 100 | ○ / × (20%, 52 °C) | ○ / × (50%, 100 °C) | ○ / ○ |
| Citric Acid | 10 / 50 | 24 | √ / √ | ○ / ○ | √ / √ |
| Citric Acid | 10 / 50 | 100 | √ / × | ○ / × | √ / √ |

*Note: One ambiguous duplicate row in the source phosphoric acid reference table was omitted; always validate final alloy selection against real mother-liquor samples.*

## Two Expensive Blind Spots

- **Titanium failures (`× > 1.27 mm/yr`)**: 30% HCl (24 °C), hot HCl (80 °C), 50% H₂SO₄ (24 °C), 5% HF (30 °C), hot phosphoric acid (100 °C), concentrated hot formic/citric acid, and **dry Cl₂ gas (24 °C)** (wet Cl₂ remains `√`).
- **Hastelloy C limits**: Severe attack (`×`) in **boiling ferric chloride (10–30% at 100 °C)**—where titanium rates `√`—and only marginal (`△`) in aqua regia, HF, and wet Cl₂.

## Cost-Rational 5-Tier Centrifuge Alloy Ladder

1. **`Cr18-Ni8 / 304`** — Mild pH 2–10 streams, oxidizing acids, weak alkalis, low Cl⁻ (`<= 24 °C`). Lowest capex.
2. **`SS316L` (Echong Default)** — Organic acids, API solvents, moderate acid resistance.
3. **`Duplex 2205` (Chloride Bridge)** — Higher Cl⁻ salts, ~2× yield strength vs. 316L, superior SCC resistance at far lower cost than exotic alloys.
4. **`Titanium`** — Hot FeCl₃, wet Cl₂, oxidizing acids, seawater (avoid HCl, HF, dry Cl₂).
5. **`Hastelloy C`** — Strong reducing acids (HCl, H₂SO₄) and hot organic acids; custom engineering review required.

## High-G Multipliers vs. Static Immersion Tables

- **Hoop stress & SCC**: Centrifugal tension accelerates chloride stress-corrosion cracking at welds and fasteners (watch `*` media).
- **Erosion-corrosion**: Abrasive crystals scour passive oxide films; add tungsten-carbide hardfacing on decanter feed zones and scroll flights.
- **Crevice corrosion**: Filter cloths, backing screens, and bolted gaskets trap concentrated acidic or high-Cl⁻ mother liquor.
