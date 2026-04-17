# Requirement: REQ-TRN-SEC-001

## Title

MACsec Line-Rate Encryption for Training Backend Fabric

## Requirement Statement

The network infrastructure **SHALL** support IEEE 802.1AE MACsec encryption using the GCM-AES-256 cipher suite at line rate on all 400 GbE and 800 GbE backend fabric links, with no more than 200 nanoseconds of added latency per hop.

## Rationale

Training workloads transmit model gradients, weights, and checkpoint data across backend fabric links during collective operations. Unencrypted gradient traffic exposes proprietary model architectures and training data to interception. MACsec provides hop-by-hop Layer 2 encryption with minimal latency overhead, protecting long-running training jobs without degrading all-reduce throughput or extending job completion time.

## Category

- **Domain:** Network Security
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Cipher suite | GCM-AES-256 per IEEE 802.1AEcg-2017 |
| Link speeds supported | 400 GbE and 800 GbE |
| Maximum added latency | 200 nanoseconds per hop (ingress + egress) |
| Frame overhead | 32 bytes per frame (16-byte SecTAG + 16-byte ICV) |
| Port coverage | 100% of backend fabric leaf-to-spine and spine-to-spine links |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates MACsec GCM-AES-256 encryption at line rate on all 400 GbE and 800 GbE backend fabric ports, with measured latency overhead at or below 200 nanoseconds per hop and zero packet loss under full-bisection load.
2. **Partial Compliance:** Vendor supports MACsec at line rate on 400 GbE but not 800 GbE, or uses GCM-AES-128 instead of GCM-AES-256, or exceeds the 200-nanosecond latency threshold on some link speeds.
3. **Non-Compliance:** Vendor does not support hardware-accelerated MACsec on backend fabric links, or MACsec operation causes measurable throughput degradation or packet loss during collective operations.

## Dependencies

- None

## References

- IEEE 802.1AE-2018 (Media Access Control (MAC) Security)
- IEEE 802.1AEcg-2017 (MACsec Extended Packet Numbering and GCM-AES-256)
- IEEE 802.1X-2020 (Port-Based Network Access Control)
- `research/topics/network-security-zero-trust.md`

---

*Author: Jesus*  
*Team: Training*  
*Date Created: 2026-04-06*  
*Last Updated: 2026-04-06*  
*Status: Draft*
