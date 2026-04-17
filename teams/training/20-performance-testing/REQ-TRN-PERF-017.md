# Requirement: REQ-TRN-PERF-017

## Title

Failed Test Remediation and Measured Validation Requirement

## Requirement Statement

Any failed test case **SHALL** be remediated and retested before production approval, and performance acceptance **SHALL NOT** be granted solely on the basis of theoretical bandwidth calculations or vendor claims without measured validation.

## Rationale

Unresolved test failures represent known risks that are transferred to the operations team at production handoff. Without a mandatory retest cycle, failed cases may be dismissed as environmental artifacts or deferred indefinitely, allowing defects to enter production. Similarly, accepting theoretical performance claims without measured validation provides no assurance that the deployed fabric actually meets its requirements — vendor datasheets describe best-case capabilities under ideal conditions, not real-world behavior with production traffic patterns, cabling, and software. Requiring measured evidence for every acceptance decision ensures that the network is proven, not assumed, to meet its specifications.

## Category

- **Domain:** Performance Testing
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Retest requirement | 100% of failed test cases remediated and retested to a passing result before production approval |
| Retest evidence | Each retest documented with: original failure description, root cause, remediation action taken, and retest result with raw data |
| Measured validation | Every acceptance criterion supported by measured test data, not theoretical calculations |
| Prohibited evidence types | Vendor marketing materials, theoretical bandwidth calculations, and simulation results SHALL NOT be accepted as sole evidence of compliance |
| Exception process | If a failed test cannot be remediated before handoff, a formal exception with impact analysis and risk acceptance from the customer's technical authority is required per REQ-TRN-PERF-010 |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** All failed test cases are remediated and retested with documented root cause, remediation, and passing retest results; every acceptance criterion is supported by measured test data from the production-representative environment; no acceptance decision relies solely on theoretical calculations or vendor claims; any unresolved failures follow the formal exception process.
2. **Partial Compliance:** Failed test cases are remediated and retested but documentation is incomplete (missing root cause or remediation details), or some acceptance criteria rely partially on theoretical calculations supplemented by measured data.
3. **Non-Compliance:** Failed test cases are not retested before production approval, or acceptance is granted based on theoretical calculations or vendor claims without measured validation.

## Dependencies

- REQ-TRN-PERF-010
- REQ-TRN-PERF-011

## References

- IETF RFC 2544 (Benchmarking Methodology for Network Interconnect Devices)
- `research/topics/performance-testing-acceptance.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-13*
*Last Updated: 2026-04-13*
*Status: Draft*
