# Requirement: REQ-INF-SEC-010

## Title

Frontend Network Data-in-Transit Encryption

## Requirement Statement

The network infrastructure **SHOULD** support IPsec or PSP (PSP Security Protocol) encryption for data in transit on the frontend network, with DPU hardware offload achieving 400 Gbps throughput per GPU compute node and no measurable impact on inference request latency.

## Rationale

The frontend network carries inference API requests, model weights loaded from storage, and telemetry data that may contain sensitive user inputs or proprietary model information. While MACsec protects hop-by-hop within the fabric, IPsec or PSP provides end-to-end encryption across Layer 3 boundaries, including traffic to and from storage systems and external clients. DPU hardware offload ensures that encryption does not consume host CPU cycles or add latency to inference request processing, maintaining tokens-per-second throughput and time-to-first-token SLAs.

## Category

- **Domain:** Network Security
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Encryption protocol | IPsec (RFC 4301/4303) or PSP Security Protocol |
| Offload | DPU or SmartNIC hardware offload — no host CPU involvement |
| Throughput | 400 Gbps per GPU compute node with encryption enabled |
| Cipher suite | AES-GCM-128 or AES-GCM-256 |
| Scope | Frontend network traffic including storage and external API flows |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates IPsec or PSP encryption on frontend network traffic at 400 Gbps per node with DPU hardware offload, zero host CPU utilization for encryption, and no measurable increase in inference request latency under load.
2. **Partial Compliance:** Vendor supports IPsec or PSP but throughput with encryption enabled falls below 400 Gbps, or some host CPU cycles are consumed, or encryption is available only on a subset of frontend flows.
3. **Non-Compliance:** Vendor does not support hardware-offloaded encryption on the frontend network, or encryption requires software processing on the host CPU at the expense of inference throughput.

## Dependencies

- REQ-INF-SEC-001
- REQ-INF-SEC-002

## References

- RFC 4301 — Security Architecture for the Internet Protocol (IPsec)
- RFC 4303 — IP Encapsulating Security Payload (ESP)
- PSP Security Protocol — Google Open Source (2022)
- `research/topics/network-security-zero-trust.md`
- `research/topics/multi-tenant-gpu-networking.md`

---

*Author: Jesus*  
*Team: Inferencing*  
*Date Created: 2026-04-06*  
*Last Updated: 2026-04-06*  
*Status: Draft*
