# Requirement: REQ-INF-PERF-012

## Title

Inference Baseline Functional Verification

## Requirement Statement

Baseline testing **SHALL** verify link speed, routing correctness, MTU consistency, and end-to-end connectivity including frontend-to-GPU paths across the entire inference network fabric before any performance testing begins.

## Rationale

Performance test results are meaningless if the underlying fabric has misconfigured links, incorrect routing, or MTU mismatches. Baseline functional verification catches configuration errors early and establishes a known-good foundation. Inference networks must validate not only GPU-to-GPU paths but also frontend-to-GPU paths used for request ingress and response egress, which are unique to inference deployments and absent from training-only validation.

## Category

- **Domain:** Performance Testing
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Link speed verification | 100% of fabric links confirmed at rated speed (e.g., 400 Gbps) |
| Routing verification | All expected forwarding paths reachable with correct next-hops; no black holes |
| MTU consistency | Jumbo frame MTU (minimum 9000 bytes) confirmed end-to-end on all RDMA paths |
| Frontend path verification | HTTP/gRPC ingress to GPU compute node connectivity confirmed for all frontend-facing leaf switches |
| Error counters | All interface error counters (CRC, FCS, alignment) shall be zero at baseline |
| Verification scope | 100% of leaf, spine, and super-spine links |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates baseline verification of all fabric links at rated speed, correct routing on all paths including frontend-to-GPU, consistent MTU on RDMA paths, and zero interface errors, with documented evidence for each check.
2. **Partial Compliance:** Vendor verifies link speed and routing but omits frontend path verification or MTU consistency checks, or verifies a sample rather than 100% of links.
3. **Non-Compliance:** Vendor cannot demonstrate baseline functional verification, or proceeds to performance testing without completing baseline checks.

## Dependencies

- REQ-INF-PERF-011
- REQ-INF-PERF-001

## References

- IETF RFC 2544 (Benchmarking Methodology for Network Interconnect Devices)
- IEEE 802.3 (Ethernet link speed standards)
- `research/topics/performance-testing-acceptance.md`

---

*Author: Claude Code Draft*  
*Team: Inferencing*  
*Date Created: 2026-04-13*  
*Last Updated: 2026-04-13*  
*Status: Draft*
