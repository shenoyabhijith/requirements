# Writing Style Guide for AI Datacenter Network Requirements

This guide exists so 8 authors can produce one coherent, professional RFP package.

Use it with:

- [requirement-template.md](./requirement-template.md)
- [glossary.md](./glossary.md)
- [../guides/REQUIREMENT-EXAMPLES.md](../guides/REQUIREMENT-EXAMPLES.md)

## Core Rules

- Write in a professional, objective tone
- Use active voice and present tense
- Put one requirement in one statement
- Use consistent terminology from [glossary.md](./glossary.md)
- Prefer measurable thresholds over adjectives
- Keep the requirement statement vendor-neutral

## RFC 2119 Language

Use RFC 2119 terms deliberately.

| Keyword | Meaning | Use |
|---------|---------|-----|
| **SHALL** | mandatory | required capability or limit |
| **SHALL NOT** | prohibited | forbidden design choice or outcome |
| **SHOULD** | strongly recommended | preferred capability with possible exceptions |
| **SHOULD NOT** | discouraged | avoid unless justified |
| **MAY** | optional | allowed but not required |

Examples:

- Good: `The switching fabric SHALL sustain a minimum aggregate bisection bandwidth of 400 Tbps.`
- Bad: `The network should probably be very fast.`
- Bad: `The Arista platform should support 400 Tbps.`

## Vendor-Neutral Writing

Requirement statements must describe capabilities, not products.

- Do not name vendors, product families, models, operating systems, or branded features in the requirement statement
- NVIDIA GPU references are acceptable when they define the workload scope
- Prefer open standards references when they help define the capability

Translate vendor language into capability language:

| Avoid | Prefer |
|-------|--------|
| `Cisco Nexus 9000` | `spine switch platform` |
| `Arista EOS` | `network operating system` |
| `Juniper Apstra` | `intent-based fabric management platform` |
| `Spectrum-X` | `Ethernet fabric optimized for AI workloads` |

## Atomic and Measurable Requirements

A good requirement is:

- atomic: one compliance result, one main idea, one category
- measurable: includes thresholds, units, and operating conditions
- testable: a vendor can show whether it passes

Split a requirement if one sentence tries to cover unrelated capabilities.

Prefer phrases like:

- `minimum of`
- `at least`
- `shall not exceed`
- `under full load`
- `during steady-state operation`
- `with one link failure`

Avoid vague terms unless you define them with numbers:

- high performance
- scalable
- resilient
- low latency
- sufficient bandwidth

## Rationale

The rationale should explain:

1. Why this matters for inferencing, training, or both
2. What workload behavior or operational risk it addresses
3. What gets worse if the requirement is not met

Weak rationale:

`This is important for performance.`

Stronger rationale:

`Distributed training jobs stall when collective-operation traffic experiences loss or excessive congestion. This requirement protects job completion time and GPU utilization by making the expectation explicit and testable.`

## Preferred Terminology

Use these terms consistently:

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

## File and Source Reminders

- Start from [requirement-template.md](./requirement-template.md)
- Follow the team-specific filename pattern in [../teams/inferencing](../teams/inferencing) or [../teams/training](../teams/training)
- Prefer sources in this order:
  1. IEEE, IETF, OCP, DMTF, SNIA, and similar standards bodies
  2. Official vendor reference architectures and validated designs
  3. Repository research briefs
  4. Third-party articles only for background

## Example Requirements

- [../guides/REQUIREMENT-EXAMPLES.md](../guides/REQUIREMENT-EXAMPLES.md)
- [../teams/inferencing/04-switching-fabric/REQ-INF-SF-001.md](../teams/inferencing/04-switching-fabric/REQ-INF-SF-001.md)
- [../teams/training/09-rdma-transport/REQ-TRN-RDMA-001.md](../teams/training/09-rdma-transport/REQ-TRN-RDMA-001.md)

## Final Self-Check

Before committing, confirm that the requirement:

- uses RFC 2119 language correctly
- is atomic
- is vendor-neutral in the statement
- has explicit thresholds, units, and conditions
- uses glossary terminology
- includes rationale, dependencies, and references
- has no placeholder text remaining
