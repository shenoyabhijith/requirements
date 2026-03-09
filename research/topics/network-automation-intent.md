# Topic Brief: Network Automation and Intent-Based Networking

## Why It Matters

Manual configuration is categorically infeasible at 150,000+ GPU scale with
thousands of switches. A single misconfiguration (e.g., wrong DSCP-to-queue
mapping on one switch) can degrade entire training jobs. Automation ensures
consistency, enables fast rollback, and supports continuous validation that the
network matches declared intent.

## Core Design Elements

- Infrastructure-as-code: network configuration defined in version-controlled
  files (YAML/JSON), reviewed via pull requests, applied idempotently
- GitOps workflow: commit → CI validation (syntax, policy compliance) → automated
  deployment → post-change verification
- Zero-touch provisioning (ZTP): switches boot, pull config from DHCP-provided
  URL, and self-configure without manual intervention
- Day 0 (provisioning) → Day 1 (deployment) → Day 2+ (operations) lifecycle
- Model-driven management protocols:
  - NETCONF (RFC 6241): XML-based transactional config with commit/rollback
  - RESTCONF (RFC 8040): RESTful HTTP interface to YANG models
  - gNMI: high-performance gRPC for streaming telemetry and configuration
- YANG data models (RFC 7950) with OpenConfig vendor-neutral abstractions
- Configuration drift detection with automated remediation or alerting
- Automated rollback: a bad push to thousands of switches must be reversible
  within minutes

## Requirement Angles Students Can Write

- version-controlled configuration management (Git-based source of truth)
- pre-change validation and post-change verification capabilities
- automated rollback mechanism with maximum rollback time
- zero-touch provisioning support for new switch deployment
- configuration drift detection interval and remediation policy
- management protocol support (NETCONF, RESTCONF, gNMI)
- OpenConfig YANG model support for vendor-neutral automation
- API-driven provisioning for integration with orchestration platforms

## Common Mistakes

- specifying "automation" without defining the management protocol or data model
- treating Day 0 provisioning and Day 2 operations as the same automation problem
- ignoring rollback capability — without it, a bad change is catastrophic at scale
- requiring vendor-specific CLI automation instead of model-driven interfaces

## Categories Most Affected

- `16-network-automation`
- `12-monitoring-telemetry`
- `11-out-of-band-management`
- `17-ip-addressing`

## Standards and References

- RFC 6241 (NETCONF)
- RFC 8040 (RESTCONF)
- RFC 7950 (YANG 1.1)
- RFC 8639/8640/8641/8650 (YANG push notification subscriptions)
- RFC 9232 (Network Telemetry Framework)
- OpenConfig gNMI Specification
- OCP SONiC (open-source network OS)
