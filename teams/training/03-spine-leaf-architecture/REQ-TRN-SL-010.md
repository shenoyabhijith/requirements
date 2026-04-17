# Requirement: REQ-TRN-SL-010

## Title

Structured Expansion Without Widespread Production Recabling

## Requirement Statement

The network architecture **SHALL** permit structured expansion from the initial 20,000-GPU deployment to 30,000 GPUs without widespread recabling of active production environments, limiting physical cable changes to new leaf switch uplinks and new compute node connections only, with less than 5% throughput impact to existing production traffic during expansion activities.

## Rationale

Recabling active production links carries a high risk of accidental disconnection, fiber damage, and extended outages that disrupt running training jobs. Each interrupted training job may need to restart from the last checkpoint, wasting hours of GPU compute time. Constraining cable changes to new connections only preserves the integrity of existing links and minimizes operational risk during expansion.

## Category

- **Domain:** Spine-Leaf Architecture
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Recabling scope during expansion | New connections only; no changes to existing production cables |
| Maximum production link disturbance per expansion event | Zero existing links modified or relocated |
| Pre-provisioned spare ports on spine switches | Sufficient for 30,000-GPU target |
| Cable labeling and documentation | TIA-606 compliant for all new and existing cables |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates an expansion procedure that requires zero changes to existing production cables, with all growth accommodated by activating pre-provisioned spine ports and installing new leaf uplinks and compute connections.
2. **Partial Compliance:** Vendor requires relocation of fewer than 5% of existing cables during expansion, with documented risk mitigation and maintenance window planning.
3. **Non-Compliance:** Expansion requires widespread recabling of existing production links or relocation of more than 5% of existing cables.

## Dependencies

- REQ-TRN-SL-002
- REQ-TRN-SL-009

## References

- TIA-606 — Administration Standard for Telecommunications Infrastructure
- `research/topics/spine-leaf-fabric-design.md`
- `research/topics/800g-optics-cabling.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
