# Writing Style Guide for AI Datacenter Network Requirements

This guide exists so 8 authors can produce one coherent RFP package.

## Core Writing Rules

1. Write in a professional, objective tone
2. Use active voice and present tense
3. Put one requirement in one statement
4. Use consistent terminology from the glossary
5. Prefer measurable thresholds over adjectives

## RFC 2119 Language

Use the modal verbs defined in RFC 2119 deliberately.

| Keyword | Meaning | Typical Use |
|---------|---------|-------------|
| **SHALL** | mandatory | required capability or limit |
| **SHALL NOT** | prohibited | forbidden design choice or outcome |
| **SHOULD** | strongly recommended | preferred capability with possible exceptions |
| **SHOULD NOT** | discouraged | avoid unless justified |
| **MAY** | optional | allowed but not required |

Examples:

- Good: `The switching fabric **SHALL** sustain a minimum aggregate bisection bandwidth of 400 Tbps.`
- Bad: `The network should probably be very fast.`
- Bad: `The Arista platform should support 400 Tbps.`

## Vendor Neutrality

Requirement statements must describe capabilities, not products.

- Do not name vendors or product families in the requirement statement
- Do not name models, operating systems, or branded features in the requirement statement
- NVIDIA GPU references are acceptable when they define the workload scope
- When useful, reference open standards instead of vendor documentation

Translate vendor-specific language into vendor-neutral capability language.

| Avoid | Prefer |
|-------|--------|
| `Cisco Nexus 9000` | `spine switch platform` |
| `Arista EOS` | `network operating system` |
| `Juniper Apstra` | `intent-based fabric management platform` |
| `Spectrum-X` | `Ethernet fabric optimized for AI workloads` |

## Atomicity Test

A requirement is probably atomic if:

- it could be answered with one compliance status
- it belongs clearly to one category
- it does not use `and` to combine unrelated capabilities
- splitting it would make vendor responses clearer

If one sentence tries to cover switching, QoS, and security at once, split it.

## Quantitative Writing

Prefer hard thresholds and conditions:

- `minimum of`
- `at least`
- `shall not exceed`
- `under full load`
- `during steady-state operation`
- `with one link failure`

Avoid vague terms:

- high performance
- scalable
- resilient
- low latency
- sufficient bandwidth

Unless you immediately define them with numbers, they do not belong in a requirement.

## Rationale Expectations

The rationale should answer:

1. Why does this matter for inferencing, training, or both?
2. What workload behavior or operational risk does it address?
3. What outcome gets worse if the requirement is not met?

Weak rationale:

`This is important for performance.`

Stronger rationale:

`Distributed training jobs stall when collective-operation traffic experiences loss or excessive congestion. This requirement protects job completion time and GPU utilization by making the performance expectation explicit and testable.`

## Preferred Terminology

Use these exact terms consistently:

| Preferred Term | Avoid When Possible |
|----------------|---------------------|
| GPU compute node | server, host |
| GPU interconnect fabric | GPU mesh, backend mesh |
| frontend network | north-south network, service network |
| backend network | training mesh |
| Top-of-rack (ToR) switch | access switch |
| spine switch | core switch |
| leaf switch | access leaf, edge switch |
| collective operation | multi-GPU communication step |
| job completion time | run time, wall-clock time |

## File Naming

Use:

```text
REQ-{INF|TRN}-{CAT}-{NNN}.md
```

Category codes:

| Code | Category |
|------|----------|
| TOPO | Network Topology |
| GPU | GPU Interconnect |
| SL | Spine-Leaf Architecture |
| SF | Switching Fabric |
| RT | Routing Protocols |
| LB | Load Balancing |
| QOS | Quality of Service |
| CG | Congestion Management |
| RDMA | RDMA Transport |
| SEC | Network Security |
| OOB | Out-of-Band Management |
| MON | Monitoring and Telemetry |
| CAB | Cabling and Optics |
| PWR | Power and Cooling |
| HA | High Availability |
| AUTO | Network Automation |
| IP | IP Addressing |
| STOR | Storage Networking |
| EXT | External Connectivity |
| PERF | Performance Testing |

## Source Hierarchy

When defending a threshold or design assumption, prefer sources in this order:

1. IEEE, IETF, OCP, DMTF, SNIA, or other open standards bodies
2. Official vendor reference architectures and validated designs
3. Repository research briefs that synthesize cross-vendor themes
4. Third-party articles only for background, never as the sole basis for a requirement

## Example Requirements

Use these examples to see what the style rules look like in complete files:

- [guides/REQUIREMENT-EXAMPLES.md](../guides/REQUIREMENT-EXAMPLES.md) — annotated good and bad examples
- [teams/inferencing/04-switching-fabric/REQ-INF-SF-001.md](../teams/inferencing/04-switching-fabric/REQ-INF-SF-001.md) — example inferencing requirement
- [teams/training/09-rdma-transport/REQ-TRN-RDMA-001.md](../teams/training/09-rdma-transport/REQ-TRN-RDMA-001.md) — example training requirement

## Final Self-Check

Before committing, confirm that the requirement:

- uses RFC 2119 language correctly
- is atomic
- is vendor-neutral in the statement
- has explicit thresholds, units, and conditions
- uses glossary terminology
- includes dependencies and references
- has no placeholder text remaining
