# Requirement: REQ-TRN-CAB-023

## Title

Optical Plant Sized for Peak Scale-Out Utilization

## Requirement Statement

The optical cabling plant **SHALL** be designed and provisioned to support peak aggregate traffic capacity across all fabric tiers simultaneously, and **SHALL NOT** be sized based on average or expected utilization. The plant **SHALL** sustain at least 100% of the theoretical maximum bisection bandwidth of the spine-leaf topology under full subscription.

## Rationale

Distributed training workloads generate bursty, synchronized collective operations that drive all links to peak utilization simultaneously during all-reduce and all-gather phases. Sizing the optical plant for average utilization leaves insufficient capacity during these peak bursts, causing congestion, packet loss, and degraded GPU utilization. The physical infrastructure must support worst-case concurrent demand without bottleneck.

## Category

- **Domain:** Cabling and Optics
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Plant capacity target | 100% of theoretical maximum bisection bandwidth |
| Design basis | Peak simultaneous utilization across all tiers |
| Minimum per-link headroom at peak | 0% oversubscription (1:1 subscription) |
| Fiber strand provisioning margin | Minimum 30% spare strands above peak active count |
| Optical loss budget margin | Minimum 1 dB margin above calculated worst-case path loss |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates an optical plant design sized for 100% bisection bandwidth at peak utilization with at least 30% spare fiber strands and 1 dB optical loss margin on every path.
2. **Partial Compliance:** Vendor sizes the plant for peak utilization but spare fiber strand count is between 15% and 30%, or optical loss margin is between 0.5 dB and 1 dB.
3. **Non-Compliance:** Vendor sizes the optical plant based on average utilization, provides less than 15% spare fiber strands, or cannot demonstrate sufficient optical loss budget for all paths.

## Dependencies

- REQ-TRN-CAB-021
- REQ-TRN-CAB-004

## References

- IEEE 802.3df (Physical Layer Specifications for 400 Gbps and 800 Gbps Ethernet)
- TIA-568 Structured Cabling Standard
- TIA-606 Administration Standard for Telecommunications Infrastructure

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
