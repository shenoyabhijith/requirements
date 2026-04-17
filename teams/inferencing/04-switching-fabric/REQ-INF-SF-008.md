# Requirement: REQ-INF-SF-008

## Title

Line-Rate Forwarding Under Full Mesh Traffic for Inferencing Fabric

## Requirement Statement

The switching fabric **SHALL** sustain 100% line-rate forwarding with zero packet loss under a full-mesh traffic pattern where all ports transmit and receive simultaneously at maximum rate.

## Rationale

Full-mesh traffic patterns represent the worst-case bandwidth demand on a non-blocking Clos fabric, where every ingress port sends to every egress port simultaneously. This test validates that the switching ASIC forwarding pipeline, internal crossbar, and memory subsystem can sustain aggregate capacity without micro-bursts of loss or backpressure. For inferencing workloads where multiple models are served concurrently across the full GPU fleet, the fabric must handle arbitrary traffic matrices without degradation.

## Category

- **Domain:** Switching Fabric
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Traffic pattern | Full mesh (all-to-all) |
| Forwarding rate | 100% of line rate on all ports |
| Packet loss | Zero |
| Test duration | Sustained for at least 60 seconds |
| Frame size | Mixed: 64 bytes, 1518 bytes, and 9000 bytes |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates zero packet loss at 100% line rate under full-mesh traffic sustained for at least 60 seconds across all frame sizes (64B, 1518B, 9000B).
2. **Partial Compliance:** Zero packet loss at 100% line rate for jumbo frames (9000B) but measurable loss (less than 0.001%) at minimum frame size (64B) due to packet-per-second limitations.
3. **Non-Compliance:** Fabric cannot sustain line-rate forwarding under full-mesh traffic, or packet loss exceeds 0.001% at any frame size.

## Dependencies

- REQ-INF-SF-001
- REQ-INF-SF-006

## References

- IETF RFC 2544 (Benchmarking Methodology for Network Interconnect Devices)
- IETF RFC 8239 (Data Center Benchmarking Methodology)
- `research/topics/switching-fabric-performance.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-06*
*Last Updated: 2026-04-06*
*Status: Draft*
