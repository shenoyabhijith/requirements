# Requirement: REQ-INF-PERF-008

## Title

Post-FEC Bit Error Rate Acceptance Test

## Requirement Statement

Each fabric link operating at 400 Gbps or higher SHALL demonstrate a post-Forward Error Correction (FEC) bit error rate (BER) not exceeding 1×10⁻¹³, verified per IEEE 802.3df measurement methodology during the acceptance test period.

## Rationale

At 400 Gbps and 800 Gbps using PAM4 signaling, raw bit error rates are substantially higher than previous link generations, making robust FEC mandatory. Even with FEC, uncorrected bit errors that escape the correction window cause corrupted frames; at the RDMA layer, a single corrupted frame triggers a retransmission that increases tail latency and degrades time to first token for active inference requests. A post-FEC BER target of 1×10⁻¹³ — one order of magnitude below the IEEE 802.3df standard floor of 1×10⁻¹² — provides an additional margin to reduce the probability of uncorrected errors reaching the RDMA transport layer during inference serving.

## Category

- **Domain:** Performance Testing
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum post-FEC BER | 1×10⁻¹³ |
| Applicable link speeds | 400 Gbps and higher |
| FEC scheme | RS(544,514) per IEEE 802.3df |
| IEEE standard BER floor (reference) | 1×10⁻¹² (RFP target is more stringent) |
| Link coverage | 100% of fabric links at qualifying speeds |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor provides post-FEC BER measurements per IEEE 802.3df methodology for 100% of fabric links at 400 Gbps or higher, demonstrating BER ≤ 1×10⁻¹³ across the acceptance test period.
2. **Partial Compliance:** Vendor provides post-FEC BER measurements for a representative sample of links (not all links) showing BER ≤ 1×10⁻¹³; or all links meet the IEEE 802.3df standard floor of ≤ 1×10⁻¹² but not the more stringent 1×10⁻¹³ RFP target.
3. **Non-Compliance:** Vendor cannot provide post-FEC BER measurements, or measured BER exceeds 1×10⁻¹² on any fabric link at 400 Gbps or higher.

## Dependencies

- REQ-INF-PERF-001

## References

- IEEE 802.3df-2024 — 800GbE PHY, RS(544,514) FEC, post-FEC BER requirements
- IEEE 802.3bs — 400GbE Ethernet standard
- `research/topics/switching-fabric-performance.md`
- `research/topics/performance-testing-acceptance.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-07*
*Last Updated: 2026-04-07*
*Status: Draft*
