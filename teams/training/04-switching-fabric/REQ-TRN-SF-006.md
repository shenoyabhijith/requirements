# Requirement: REQ-TRN-SF-006

## Title

Forward Error Correction and Post-FEC Bit Error Rate for Training Fabric

## Requirement Statement

The switching fabric **SHALL** implement Reed-Solomon RS(544,514) forward error correction with 4-way codeword interleaving on all ports operating at 400 Gbps or above, achieving a post-FEC bit error rate not exceeding 1 x 10^-13.

## Rationale

Training collective operations are extremely sensitive to data corruption because a single corrupted frame during an all-reduce can propagate incorrect gradient values across the entire GPU fleet, potentially corrupting model weights or triggering retransmissions that stall thousands of GPUs. At 800 Gbps line rates with PAM4 signaling, raw bit error rates require robust FEC to maintain data integrity. The RS(544,514) FEC scheme with 4-way codeword interleaving is specified by IEEE 802.3df and provides the correction capability to achieve the 1 x 10^-13 post-FEC BER target from pre-FEC BER operating points up to 5 x 10^-3.

## Category

- **Domain:** Switching Fabric
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| FEC scheme | Reed-Solomon RS(544,514) |
| Codeword interleaving | 4-way |
| Post-FEC BER target | 1 x 10^-13 or better |
| Pre-FEC BER operating point | Up to 5 x 10^-3 |
| FEC latency per hop | 50-100 nanoseconds |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates RS(544,514) FEC with 4-way codeword interleaving on all 400G+ ports, with measured post-FEC BER not exceeding 1 x 10^-13 under sustained all-reduce traffic load.
2. **Partial Compliance:** FEC is implemented on all 400G+ ports and achieves the post-FEC BER target, but uses a different FEC scheme with equivalent or better correction capability.
3. **Non-Compliance:** Post-FEC BER exceeds 1 x 10^-13 on any 400G+ fabric port, or FEC is not implemented on all high-speed ports.

## Dependencies

- REQ-TRN-SF-001

## References

- IEEE 802.3df-2024 (800 Gigabit Ethernet, FEC requirements)
- IEEE 802.3bs (400 Gigabit Ethernet)
- `research/topics/switching-fabric-performance.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-06*
*Last Updated: 2026-04-06*
*Status: Draft*
