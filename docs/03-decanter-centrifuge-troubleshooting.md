# Decanter Centrifuge Troubleshooting: Wet Cake, High Torque, Centrate & Vibration

Canonical references:
- [Decanter Centrifuge Troubleshooting: Cake, Torque, Vibration](https://echmachine.com/resources/technical-articles/decanter-centrifuge-troubleshooting-wet-cake-torque/)
- [LW Horizontal Decanter Centrifuge](https://echmachine.com/products/heavy-duty-industrial-centrifuge/lw-decanter-centrifuge/)
- [Filter Centrifuge vs. Decanter Centrifuge](https://echmachine.com/resources/buying-guide/filter-centrifuge-vs-decanter-centrifuge/)

## Quick Diagnostic Matrix

| Symptom | Primary Root Cause | First Shop-Floor Action | Watch-Out Limit |
| :--- | :--- | :--- | :--- |
| **Wet Cake** | High `Δn`, deep pond, or worn scroll | Drop `Δn` by `2–3 r/min` (inside `10–60 r/min`); lower weir plates | Monitor auxiliary drive amps |
| **High Torque / Plug** | Feed solids spike (`> 40%`) or low `Δn` | Cut feed immediately, ramp `Δn` up, flush bowl clean | Never jog main motor against locked scroll |
| **Cloudy Centrate** | Shallow pond or sheared polymer floc | Raise pond depth one notch; reduce inline polymer shear | Deep ponds can re-wet cake at beach |
| **High Vibration** | Hardened heel from un-flushed shutdown | Flush bowl clean; inspect mounts, V-belts & bearing heat | Trip immediately on sharp spikes |

## Differential Speed Formula & LW230*860 Example

```text
Δn = |n_bowl − n_scroll|    (Typical LW operating band: 10–60 r/min)
```

| `LW230*860` Mode | Bowl (`n_bowl`) | Scroll (`n_scroll`) | `Δn` | Process Trade-Off |
| :--- | :---: | :---: | :---: | :--- |
| Dry-Cake Tuning | 4,800 rpm | 4,788 rpm | 12 r/min | Longer beach dwell, drier cake, higher torque |
| Baseline Run | 4,800 rpm | 4,782 rpm | 18 r/min | Balanced moisture & stable amperage |
| Torque Surge Purge | 4,800 rpm | 4,770 rpm | 30 r/min | Rapid solids purge during feed surges |
