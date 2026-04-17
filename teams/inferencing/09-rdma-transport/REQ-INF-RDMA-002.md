# Requirement: REQ-INF-RDMA-002

## Title

KV-Cache Transfer Latency for Inference Disaggregation

## Requirement Statement

Where inference disaggregation is deployed, RDMA transfers of KV-cache data between prefill and decode GPU compute nodes **SHALL** complete within 50 microseconds for transfers up to 1 MB in size.

## Rationale

Disaggregated inference architectures separate the prefill phase (prompt processing) from the decode phase (token generation) onto different GPU compute nodes to improve hardware utilization and scheduling flexibility. After prefill completes, the KV-cache must be transferred via RDMA to the decode node before token generation can begin. This transfer is on the critical path of every inference request. If KV-cache transfers exceed 50 microseconds, the latency overhead erodes the efficiency gains of disaggregation and pushes time-to-first-token beyond acceptable SLA thresholds for real-time serving.

## Category

- **Domain:** RDMA Transport
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Transport protocol | RDMA over Converged Ethernet v2 (RoCEv2) or equivalent |
| Maximum transfer completion time | 50 microseconds for transfers up to 1 MB |
| KV-cache transfer size range | 256 KB to 1 MB typical per request |
| Measurement point | Application-visible RDMA completion, including any queuing delay |
| Measurement percentile | P99 under production-representative load |
| Packet loss rate | 0% during KV-cache transfers |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates P99 RDMA transfer completion of 50 microseconds or less for 1 MB KV-cache transfers between prefill and decode GPU compute nodes under concurrent inference load.
2. **Partial Compliance:** Vendor achieves P99 completion between 50 and 100 microseconds for 1 MB transfers, or meets the 50-microsecond target for transfers up to 512 KB but not 1 MB.
3. **Non-Compliance:** P99 RDMA transfer completion exceeds 100 microseconds for 1 MB transfers, or vendor does not support the RDMA transfer patterns required for inference disaggregation.

## Dependencies

- REQ-TRN-RDMA-001
- REQ-INF-RDMA-001

## References

- InfiniBand Trade Association — RoCEv2 Specification
- IEEE 802.1Qbb (Priority-based Flow Control)
- IETF RFC 3168 (Explicit Congestion Notification)
- `research/topics/lossless-ethernet.md`
- `research/topics/nic-hardware-offload.md`

---

*Author: Claude Code Draft*  
*Team: Inferencing*  
*Date Created: 2026-04-13*  
*Last Updated: 2026-04-13*  
*Status: Draft*
