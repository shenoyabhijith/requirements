# Requirement: REQ-TRN-PERF-008

## Title

Post-FEC Bit Error Rate Acceptance Test for Backend Fabric Links

## Requirement Statement

Each backend fabric link operating at 400 Gbps or higher SHALL demonstrate a post-Forward Error Correction (FEC) bit error rate (BER) not exceeding 1×10⁻¹³, verified per IEEE 802.3df measurement methodology during the acceptance test period.

## Rationale

Backend fabric links carry RDMA traffic for gradient synchronization during distributed training; uncorrected bit errors that escape FEC correction cause corrupted RDMA frames that trigger retransmissions. In collective operations, a single retransmission event stalls all GPU compute nodes at the synchronization barrier, amplifying the impact of a single link error across the entire training job. A post-FEC BER target of 1×10⁻¹³ — one order of magnitude below the IEEE 802.3df standard floor of 1×10⁻¹² — reduces the probability of uncorrected errors reaching the RDMA transport layer during the multi-day duration of large-scale training runs, where even rare link errors accumulate into measurable job completion time overhead.

## Category

- **Domain:** Performance Testing
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)


## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum post-FEC BER | 1×10⁻¹³ |
| Applicable link speeds | 400 Gbps and higher |
| FEC scheme | RS(544,514) per IEEE 802.3df |
| IEEE standard BER floor (reference) | 1×10⁻¹² (RFP target is more stringent) |
| Link coverage | 100% of backend fabric links at qualifying speeds |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor provides post-FEC BER measurements per IEEE 802.3df methodology for 100% of backend fabric links at 400 Gbps or higher, demonstrating BER ≤ 1×10⁻¹³ across the acceptance test period.
2. **Partial Compliance:** Vendor provides post-FEC BER measurements for a representative sample of links (not all links) showing BER ≤ 1×10⁻¹³; or all links meet the IEEE 802.3df standard floor of ≤ 1×10⁻¹² but not the more stringent 1×10⁻¹³ RFP target.
3. **Non-Compliance:** Vendor cannot provide post-FEC BER measurements, or measured BER exceeds 1×10⁻¹² on any backend fabric link at 400 Gbps or higher.

## Dependencies

- REQ-TRN-PERF-001

## References

- IEEE 802.3df-2024 (800GbE PHY, RS(544,514) FEC, post-FEC BER requirements)
- IEEE 802.3bs (400GbE Ethernet standard)
- `research/topics/switching-fabric-performance.md`
- `research/topics/performance-testing-acceptance.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-07*
*Last Updated: 2026-04-07*
*Status: Draft*
