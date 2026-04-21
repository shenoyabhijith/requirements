# Requirement: REQ-INF-STOR-003

## Title

Model Artifact Distribution Time Bound for Rolling Deployment

## Requirement Statement

The network infrastructure **SHALL** sustain the aggregate storage read bandwidth required to distribute a 500 GB model artifact to 100 GPU inference nodes concurrently within 60 seconds or less, corresponding to an aggregate storage read throughput of at least 6.7 Tb/s on the fabric during the distribution window.

## Rationale

Bounded artifact distribution time is what enables safe blue/green and canary model deployments in an inference service; if distribution takes minutes per wave, rollout windows stretch long enough that rollback becomes its own outage rather than a fast recovery. 500 GB and 100 nodes are representative of a medium-to-large model rollout wave, and a 60-second ceiling leaves enough bandwidth headroom under normal production load that distribution does not monopolize the storage fabric. This requirement complements REQ-INF-STOR-001 which sets the per-node floor but does not bound aggregate rollout time.

## Category

- **Domain:** Storage Networking
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Artifact size | 500 GB |
| Concurrent receivers | 100 GPU compute nodes |
| Maximum distribution time | 60 seconds or less |
| Aggregate read throughput | 6.7 Tb/s or greater, sustained for the distribution window |
| Measurement condition | Fabric under normal production load, not dedicated to the test |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates, via benchmark, concurrent distribution of a 500 GB artifact to 100 GPU compute nodes completing within 60 seconds while other normal production inference traffic is present on the fabric.
2. **Partial Compliance:** Vendor meets the distribution time only when the fabric is dedicated to the test, or the distribution completes only on a subset of the 100 target nodes within the 60-second window.
3. **Non-Compliance:** Distribution of a 500 GB artifact to 100 concurrent nodes exceeds 60 seconds under normal fabric load.

## Dependencies

- REQ-INF-STOR-001

## References

- IEEE 802.3 (Ethernet, for aggregate 6.7 Tb/s fabric throughput)
- IEEE 802.1Qbb (Priority-based Flow Control for lossless storage transport)
- SNIA NVMe-oF Transport Binding Specifications
- NVMe-oF Specification (NVM Express over Fabrics)
- `research/topics/storage-networking-checkpoints.md`

---

*Author: Dave Perez*
*Team: Inferencing*
*Date Created: 2026-04-20*
*Last Updated: 2026-04-20*
*Status: Draft*
