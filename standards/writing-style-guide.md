# Writing Style Guide for AI Datacenter Network Requirements

## Purpose

This guide ensures all 8 team members produce requirements that read as a single,
cohesive, professionally authored RFP document — not a patchwork of 8 different voices.

## Requirement Language (RFC 2119)

Use precise modal verbs as defined in [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119):

| Keyword | Meaning | When to Use |
|---------|---------|-------------|
| **SHALL** | Absolute requirement | Non-negotiable — vendor must comply |
| **SHALL NOT** | Absolute prohibition | Vendor must not do this |
| **SHOULD** | Recommended but not mandatory | Strong preference; exceptions need justification |
| **SHOULD NOT** | Discouraged but not prohibited | Vendor should avoid unless justified |
| **MAY** | Truly optional | Nice-to-have; vendor can choose |

### Examples

- **Good:** "The switching fabric **SHALL** support a minimum aggregate bisection bandwidth of 400 Tbps."
- **Bad:** "We want switches that can handle at least 400 Tbps."
- **Bad:** "The Arista 7800R should provide 400 Tbps." *(vendor-specific)*

## Vendor Neutrality Rules

1. **Never name a specific vendor** in requirement statements (NVIDIA GPU references are acceptable since they define the workload, not the network solution)
2. **Never name a specific product model** — describe capabilities instead
3. **Use industry-standard terminology** — reference IEEE, IETF, or OCP standards
4. **Describe outcomes, not implementations** — say what the network must achieve, not how

### Vendor-Neutral Substitutions

| Instead of... | Write... |
|---------------|----------|
| "Cisco Nexus 9000" | "Top-of-rack switching platform" |
| "Arista EOS" | "Network operating system" |
| "Juniper Apstra" | "Intent-based networking and fabric management platform" |
| "InfiniBand HDR" | "High-speed GPU interconnect fabric supporting 200 Gbps per port" |
| "NVIDIA Spectrum" | "Ethernet switching silicon capable of..." |

## Sentence Structure

1. **Lead with the subject:** "The network infrastructure SHALL..."
2. **One requirement per statement:** Do not combine multiple requirements in one sentence
3. **Be specific and measurable:** Include quantitative thresholds wherever possible
4. **Use active voice:** "The fabric SHALL route..." not "Traffic shall be routed by..."
5. **Present tense:** "The system provides..." not "The system will provide..."

## Quantitative Requirements

Always include measurable criteria:

- **Good:** "End-to-end latency between any two GPU endpoints **SHALL NOT** exceed 5 microseconds under full load."
- **Bad:** "The network should have low latency."

When specifying ranges or thresholds:

- Use "minimum of" or "at least" for lower bounds
- Use "shall not exceed" or "maximum of" for upper bounds
- Include units (Gbps, microseconds, watts, etc.)
- Specify measurement conditions (under load, at steady state, etc.)

## Document Tone

- **Professional and objective** — no marketing language, opinions, or superlatives
- **Technical precision** — use correct networking terminology
- **Consistent terminology** — once you call it "switching fabric," don't switch to "switch mesh"
- **No jargon without definition** — define acronyms on first use per requirement file

## Common Terminology (Use Consistently)

| Term | Definition |
|------|-----------|
| GPU compute node | Server containing NVIDIA GPUs |
| GPU interconnect fabric | Network connecting GPUs for collective operations |
| Frontend network | Network connecting compute nodes to storage and external services |
| Backend network | GPU-to-GPU communication network for training/inference |
| Top-of-rack (ToR) switch | Access-layer switch at the top of each server rack |
| Spine switch | Aggregation-layer switch in a spine-leaf topology |
| Leaf switch | Access-layer switch connecting to endpoints |
| Rail | A network plane connecting the Nth GPU/NIC across all nodes |
| Collective operation | Multi-GPU communication pattern (all-reduce, all-gather, etc.) |
| Job completion time (JCT) | Total wall-clock time to complete a training or inference job |

## File Naming Convention

Each requirement file should be named:

```
REQ-{TEAM}-{CATEGORY}-{NNN}.md
```

- **TEAM:** `INF` (Inferencing) or `TRN` (Training)
- **CATEGORY:** 2-4 letter abbreviation (see category codes below)
- **NNN:** Three-digit sequential number

### Category Codes

| Code | Category |
|------|----------|
| TOPO | Network Topology |
| GPU  | GPU Interconnect |
| SL   | Spine-Leaf Architecture |
| SF   | Switching Fabric |
| RT   | Routing Protocols |
| LB   | Load Balancing |
| QOS  | Quality of Service |
| CG   | Congestion Management |
| RDMA | RDMA Transport |
| SEC  | Network Security |
| OOB  | Out-of-Band Management |
| MON  | Monitoring and Telemetry |
| CAB  | Cabling and Optics |
| PWR  | Power and Cooling |
| HA   | High Availability |
| AUTO | Network Automation |
| IP   | IP Addressing |
| STOR | Storage Networking |
| EXT  | External Connectivity |
| PERF | Performance Testing |

## Requirement Quality Checklist

Before checking in any requirement, verify:

- [ ] Uses SHALL/SHOULD/MAY language correctly
- [ ] Is vendor-neutral (no product names in requirement statement)
- [ ] Contains measurable/testable compliance criteria
- [ ] Includes a clear rationale tied to AI workload needs
- [ ] Follows the standard template format
- [ ] Has correct REQ-ID format
- [ ] Lists dependencies on other requirements
- [ ] References relevant industry standards
- [ ] Uses consistent terminology from glossary
- [ ] Has been spell-checked and proofread
