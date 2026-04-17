# Requirement: REQ-INF-SF-005

## Title

Forward Error Correction and Post-FEC Bit Error Rate for Inferencing Fabric

## Requirement Statement

The switching fabric **SHALL** implement Reed-Solomon RS(544,514) forward error correction with 4-way codeword interleaving on all ports operating at 400 Gbps or above, achieving a post-FEC bit error rate not exceeding 1 x 10^-13.

## Rationale

At 400 Gbps and 800 Gbps line rates using PAM4 signaling, raw bit error rates are significantly higher than previous generations, requiring robust FEC to maintain data integrity. Uncorrected bit errors cause frame corruption that triggers RDMA transport retransmissions, degrading inference tail latency. The RS(544,514) FEC scheme with 4-way codeword interleaving is specified by IEEE 802.3df for 800GbE and provides the correction capability needed to achieve the post-FEC BER target of 1 x 10^-13 from a pre-FEC BER operating point of approximately 5 x 10^-3.

## Category

- **Domain:** Switching Fabric
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| FEC scheme | Reed-Solomon RS(544,514) |
| Codeword interleaving | 4-way |
| Post-FEC BER target | 1 x 10^-13 or better |
| Pre-FEC BER operating point | Up to 5 x 10^-3 |
| FEC overhead | Approximately 5.8% |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates RS(544,514) FEC with 4-way codeword interleaving on all 400G+ ports, with measured post-FEC BER not exceeding 1 x 10^-13 under sustained traffic load.
2. **Partial Compliance:** FEC is implemented on all 400G+ ports and achieves the post-FEC BER target, but uses a different FEC scheme than RS(544,514) with equivalent or better correction capability.
3. **Non-Compliance:** Post-FEC BER exceeds 1 x 10^-13 on any 400G+ fabric port, or FEC is not implemented on all high-speed ports.

## Dependencies

- REQ-INF-SF-001

## References

- IEEE 802.3df-2024 (800 Gigabit Ethernet, FEC requirements)
- IEEE 802.3bs (400 Gigabit Ethernet)
- `research/topics/switching-fabric-performance.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-06*
*Last Updated: 2026-04-06*
*Status: Draft*
