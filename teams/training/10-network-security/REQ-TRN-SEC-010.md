# Requirement: REQ-TRN-SEC-010

## Title

Checkpoint and Model Data Integrity Protection

## Requirement Statement

The network infrastructure **SHOULD** provide cryptographic integrity verification for checkpoint and model data traffic traversing the frontend network, using DPU-offloaded IPsec or PSP encryption at 400 Gbps per GPU compute node to protect data in transit between training nodes and storage systems.

## Rationale

Training checkpoints represent hours or days of GPU computation and are the primary recovery mechanism when training jobs fail. If checkpoint data is corrupted or tampered with during transit between GPU compute nodes and storage systems, the training job may resume from a compromised state, producing invalid model weights and wasting GPU hours. Cryptographic integrity verification via IPsec or PSP ensures that checkpoint data arrives at storage unmodified, and DPU offload avoids consuming host CPU cycles that would reduce training throughput and extend job completion time.

## Category

- **Domain:** Network Security
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Encryption protocol | IPsec (RFC 4301/4303) or PSP Security Protocol |
| Offload | DPU or SmartNIC hardware offload — no host CPU involvement |
| Throughput | 400 Gbps per GPU compute node with encryption enabled |
| Cipher suite | AES-GCM-128 or AES-GCM-256 |
| Scope | Checkpoint and model data traffic between training nodes and storage systems |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates IPsec or PSP encryption on checkpoint and model data traffic at 400 Gbps per node with DPU hardware offload, zero host CPU utilization for encryption, and verified data integrity between training nodes and storage systems.
2. **Partial Compliance:** Vendor supports encryption but throughput falls below 400 Gbps with encryption enabled, or host CPU is partially consumed, or integrity verification covers only some storage paths.
3. **Non-Compliance:** Vendor does not support hardware-offloaded encryption for checkpoint traffic, or checkpoint data traverses the network without cryptographic integrity verification.

## Dependencies

- REQ-TRN-SEC-001
- REQ-TRN-SEC-002

## References

- RFC 4301 — Security Architecture for the Internet Protocol (IPsec)
- RFC 4303 — IP Encapsulating Security Payload (ESP)
- PSP Security Protocol — Google Open Source (2022)
- `research/topics/network-security-zero-trust.md`

---

*Author: Jesus*  
*Team: Training*  
*Date Created: 2026-04-06*  
*Last Updated: 2026-04-06*  
*Status: Draft*
