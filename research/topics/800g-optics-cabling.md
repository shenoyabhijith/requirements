# Topic Brief: 800G Optics and Cabling for AI Datacenters

## Why It Matters

The physical layer determines maximum reach, port density, power budget, and
future upgrade path. At 150,000+ GPU scale, fiber count reaches hundreds of
thousands of strands, and transceiver power dominates network energy consumption
(~70% of total network power).

## Core Design Elements

- IEEE 802.3df-2024 defines 800GbE using PAM4 modulation at 100G per lane across
  8 electrical lanes
- Transceiver form factors: OSFP (dominant for 800G, better thermal headroom) and
  QSFP-DD800 (backward compatible with 400G QSFP-DD cages)
- Reach classes:
  - 800GBASE-SR8: OM4 multimode, 100 m (intra-rack)
  - 800GBASE-DR8: OS2 single-mode, 500 m (intra-pod leaf-spine)
  - 800GBASE-FR8: OS2 single-mode, 2 km (inter-pod)
  - 800GBASE-LR8: OS2 single-mode, 10 km (inter-building)
- Short-reach interconnects: passive DAC (~2 m), AEC (3–7 m, fills the DAC-to-
  optics gap), AOC (30–100 m)
- Single-mode dominates the cabling plant at scale; multimode is confined to
  intra-rack or same-row
- MPO-16 connectors (8 fiber pairs) required for SR8/DR8; structured cabling
  with MTP/MPO trunks and cassette-based patch panels
- 800G transceivers consume 14–18 W per module; plan for this in switch power
  budgets

## Requirement Angles Students Can Write

- minimum per-port line rate and supported reach classes per tier
- transceiver form factor and interoperability requirements
- structured cabling standard (TIA-568) and connector types
- fiber endface cleanliness grade (IEC 61300-3-35 Grade B or better)
- DAC/AEC/AOC specifications for short-reach connections
- per-transceiver power budget and thermal requirements
- cable plant labeling and traceability for maintenance
- future upgrade path to 1.6TbE (IEEE 802.3dj)

## Common Mistakes

- specifying optics without defining reach class per fabric tier
- ignoring the 3–7 m dead zone between passive DAC and cost-effective optics
- underestimating fiber density: 800G SR8/DR8 requires 16 fibers per link
- omitting transceiver power from rack power and cooling calculations

## Categories Most Affected

- `13-cabling-optics`
- `14-power-cooling`
- `03-spine-leaf-architecture`
- `01-network-topology`

## Standards and References

- IEEE 802.3df-2024 (800GbE PHY)
- IEEE 802.3dj (1.6TbE, expected July 2026)
- IEEE 802.3ck (100G/lane chip-to-module signaling)
- TIA-568 (structured cabling)
- IEC 61300-3-35 (fiber endface cleanliness)
- OCP transceiver specifications
