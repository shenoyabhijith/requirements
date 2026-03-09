# Topic Brief: External Connectivity and Data Center Interconnect

## Why It Matters

AI clusters require high-bandwidth external connectivity for dataset ingestion,
model distribution, multi-site training synchronization, and inference serving.
DCI bandwidth between buildings in an AI campus can reach 100–200 Tbps, requiring
careful coherent optics and wavelength planning.

## Core Design Elements

- DCI technologies: OIF 400ZR (400G coherent, 80–120 km), OIF 800ZR (800G
  coherent, up to 1,700 km with ZR+), OIF 800LR (800G fixed-wavelength, 2–10 km
  campus)
- DWDM wavelength planning: ITU-T G.694.1 C-band grid with 75/100/150 GHz
  spacing; multiple 800G wavelengths per fiber pair for Tbps-class aggregate
- Multi-site training: all-reduce consumes ~89% of network bandwidth; latency
  (speed of light in fiber) is the binding constraint for cross-region sync;
  gradient compression can reduce WAN traffic by 80–95%
- Inference edge: BGP Anycast distributes endpoints globally; ECMP balances load
  within a PoP; direct peering at IXPs ensures shortest user-to-inference paths
- All DCI links should support encryption (MACsec or IPsec) for data-in-transit
  security
- IEEE 802.3df-2024 defines 800G PHY for ER8 (40 km) reach class

## Requirement Angles Students Can Write

- DCI bandwidth and reach requirements per interconnect tier (campus, metro, WAN)
- coherent optics specifications (400ZR/800ZR) and DWDM channel capacity
- WAN bandwidth for dataset replication and checkpoint synchronization
- internet edge design for inference serving (anycast, peering, load balancing)
- DCI encryption requirements (MACsec or IPsec)
- DCI redundancy and failover requirements
- routing policy for external connectivity (BGP, peering, transit)

## Common Mistakes

- planning DCI bandwidth based on current model sizes without headroom for growth
- assuming multi-site synchronous training is feasible over high-latency WAN links
- ignoring encryption on DCI links carrying training data or model weights
- specifying internet edge without considering peering strategy and latency
  requirements for inference

## Categories Most Affected

- `19-external-connectivity`
- `10-network-security`
- `01-network-topology`

## Standards and References

- IEEE 802.3df-2024 (800GbE including ER8 40 km reach)
- OIF 400ZR (interoperable 400G coherent pluggable)
- OIF 800ZR / 800LR (800G coherent standards)
- ITU-T G.694.1 (DWDM frequency grid)
- RFC 7938 (BGP for data center routing)
- RFC 4786 (Anycast services)
