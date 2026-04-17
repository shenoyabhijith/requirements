# Requirement: REQ-INF-QOS-008

## Title

Standardized QoS Policy Across the Inference Path

## Requirement Statement

QoS classification and marking policies **SHALL** be standardized across the inference path, including front-end ingress, service mesh or gateways where applicable, and the network fabric, with identical DSCP-to-queue mappings on 100% of devices in the inference traffic path.

## Rationale

The inference traffic path spans multiple device types — external gateways, load balancers, service mesh proxies, leaf switches, spine switches, and host NICs. If QoS policies differ at any point — a gateway that strips DSCP, a service mesh that reclassifies traffic, or a switch with different queue mappings — the end-to-end QoS treatment is broken. Standardized policies ensure that traffic classified as real-time inference at the front-end ingress receives real-time treatment at every hop through the fabric to the GPU compute node.

## Category

- **Domain:** Quality of Service
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Policy scope | Front-end ingress, gateways, service mesh (if present), leaf switches, spine switches, host NICs |
| DSCP-to-queue consistency | Identical mapping on 100% of devices in the inference path |
| Gateway/service mesh handling | DSCP preserved or explicitly translated with documented mapping |
| Verification | Automated policy audit or traffic-based verification confirming consistent treatment |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** DSCP-to-queue mappings are identical on 100% of inference path devices; gateways and service mesh preserve or translate DSCP with documentation; automated verification confirms consistency.
2. **Partial Compliance:** Policies are standardized on network devices but gateways or service mesh are not verified, or verification is manual.
3. **Non-Compliance:** QoS policies differ across device types in the inference path, or no standardization effort exists.

## Dependencies

- REQ-INF-QOS-001
- REQ-INF-QOS-002

## References

- IETF RFC 2474 — Definition of the Differentiated Services Field (DS Field)
- IETF RFC 2475 — An Architecture for Differentiated Services
- `research/topics/qos-traffic-classification.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
