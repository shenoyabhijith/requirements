# Datacenter RFP Requirements Best Practices

## Overview

This document summarizes best practices for writing vendor-neutral, professional-grade
RFP requirements for datacenter network infrastructure. These practices are integrated
into our templates and style guide.

## Key Principles

### 1. Requirement Language Precision

Use RFC 2119 keywords consistently:

- **SHALL** — absolute requirement the vendor must meet
- **SHOULD** — strong recommendation; exceptions must be justified
- **MAY** — truly optional capability
- **SHALL NOT / SHOULD NOT** — prohibitions at corresponding levels

This language is universally understood in government and enterprise procurement and
removes ambiguity about what is mandatory vs. optional.

### 2. Vendor Neutrality

Professional RFPs describe capabilities, not products:

- **Describe outcomes:** "The switching fabric shall support 400 Tbps bisection bandwidth"
- **Avoid naming vendors:** Let vendors explain how they meet the requirement
- **Reference standards:** Use IEEE, IETF, and OCP specifications as the common language
- **Enable fair competition:** Vendor-neutral requirements allow broader vendor participation
  and more competitive pricing

### 3. Measurability and Testability

Every requirement should be objectively verifiable:

- Include **quantitative thresholds** with units (Gbps, microseconds, watts)
- Specify **measurement conditions** (under full load, at steady state, with N failures)
- Define **compliance criteria** (full, partial, non-compliance)
- Describe **acceptance testing procedures** where applicable

### 4. Atomicity

Each requirement should stand alone:

- **One requirement per statement** — don't combine multiple needs
- **Independently evaluable** — vendors can respond to each requirement individually
- **Clear dependencies** — explicitly list related requirements by ID
- **Separate files** — our approach of one requirement per file enforces atomicity

## RFP Document Structure Best Practices

### Essential Sections

| Section | Purpose |
|---------|---------|
| **Executive Summary** | Project overview, scope, and objectives |
| **Introduction & Instructions** | How vendors should respond, timeline, contacts |
| **Scope of Work** | What the network must support (GPU count, workload types) |
| **Technical Requirements** | Detailed, numbered requirements by category |
| **Compliance Matrix** | Table for vendors to indicate compliance status |
| **Evaluation Criteria** | How responses will be scored and weighted |
| **Commercial Terms** | Pricing structure, SLAs, warranty, support |
| **Appendices** | Reference architecture diagrams, glossary, acronyms |

### Requirement Categories for AI Datacenter Networking

Based on industry best practices and vendor blueprint analysis, a comprehensive
AI datacenter network RFP should cover:

1. **Network Topology & Architecture** — overall design, tier counts, scalability
2. **GPU Interconnect Fabric** — backend network for GPU collective operations
3. **Spine-Leaf Architecture** — switch tier design, radix, fan-out
4. **Switching Fabric** — forwarding performance, buffer depth, port density
5. **Routing Protocols** — underlay routing, convergence, stability
6. **Load Balancing** — ECMP, adaptive routing, flow distribution
7. **Quality of Service** — traffic classification, prioritization, scheduling
8. **Congestion Management** — PFC, ECN, DCQCN, buffer management
9. **RDMA Transport** — RoCEv2 support, lossless guarantees
10. **Network Security** — segmentation, ACLs, encryption, zero-trust
11. **Out-of-Band Management** — management network, BMC, console
12. **Monitoring & Telemetry** — streaming telemetry, alerting, dashboards
13. **Cabling & Optics** — fiber types, transceiver specifications
14. **Power & Cooling** — switch power budgets, cooling requirements
15. **High Availability** — redundancy, failover, graceful restart
16. **Network Automation** — provisioning, configuration management, IaC
17. **IP Addressing** — address planning, subnetting, IPAM
18. **Storage Networking** — storage fabric requirements
19. **External Connectivity** — WAN, internet, peering, inter-DC
20. **Performance Testing** — acceptance criteria, benchmarks, SLAs

## Multi-Author Consistency

### The Challenge

With 8 students writing requirements, the risk of inconsistency is high:
- Different writing styles and tone
- Inconsistent terminology
- Varying levels of detail
- Contradictory specifications

### Solutions

1. **Strict template enforcement** — every requirement follows the same structure
2. **Glossary of standard terms** — use exact terminology from the glossary
3. **Style guide compliance** — review writing against the style guide
4. **Automated validation** — script catches structural issues
5. **LLM-assisted normalization** — use the "Normalize Writing Style" prompt
6. **Cross-requirement review** — periodic consistency checks across categories
7. **Quality gate prompts** — structured review before every commit

## Evaluation and Scoring

### Compliance Matrix

Vendors typically respond to each requirement with:

| Response | Meaning |
|----------|---------|
| **Compliant** | Fully meets the requirement as stated |
| **Partially Compliant** | Meets with deviations (must explain) |
| **Non-Compliant** | Cannot meet the requirement |
| **Not Applicable** | Requirement does not apply to their solution |

### Weighted Scoring

Best practice is to weight requirement categories by importance:

- **Critical requirements:** Must be fully compliant (pass/fail gate)
- **High priority:** Heavily weighted in scoring
- **Medium priority:** Moderately weighted
- **Low priority:** Nice-to-have, lightly weighted

## Common Pitfalls to Avoid

1. **Specifying products instead of capabilities** — leads to sole-source justifications
2. **Vague requirements** — "low latency" instead of "< 5 microseconds"
3. **Compound requirements** — combining multiple needs in one statement
4. **Missing compliance criteria** — how do you evaluate the response?
5. **Inconsistent priority levels** — if everything is "Critical," nothing is
6. **Ignoring operational requirements** — focusing only on Day 0 specs
7. **Omitting scalability** — requirements should address future growth
8. **No acceptance testing criteria** — how do you verify delivery?

## Sources

- [Uptime Institute: Considerations for Data Center Design & Engineering RFPs](https://uptimeinstitute.com/top-ten-considerations-for-data-center-design-engineering-rfps)
- [CoreSite Data Center RFP Template](https://www.coresite.com/guides-checklists-templates/data-center-rfp-template)
- [LOGIX Data Center RFP Template](https://logix.com/data-center-rfp-template/)
- [Solutions Review: Data Center RFP Template](https://solutionsreview.com/data-management/data-center-rfp/)
- [PhoenixNAP: Data Center RFP Template](https://phoenixnap.com/company/it-resources/data-center-rfp-template)
- [DataCenters.com RFP Templates](https://www.datacenters.com/resources/rfp-templates)
- [Lossless Ethernet Design Guide for AI Fabrics](https://intelligentvisibility.com/ai-networking-solutions/lossless-networking-ai)
- [WWT: Using PFC and ECN for Lossless AI/ML Fabrics](https://www.wwt.com/article/using-pfc-and-ecn-queuing-methods-to-create-lossless-fabrics-for-aiml)
