# Suggested Category Assignments

This guide shows one practical way to divide 20 categories across 4 students per team.
The goal is not perfect equality by file count. The goal is coherent ownership and low
merge-conflict risk.

## Recommended Grouping Model

Each student owns 5 categories that are technically related.

### Inferencing Team

| Student | Categories | Why This Grouping Works |
|---------|-----------|-------------------------|
| Student 1: Fabric & Topology | 01, 02, 03, 04, 13 | Core physical and logical fabric design |
| Student 2: Transport & Performance | 05, 06, 09, 17, 20 | Pathing, protocol, and evaluation logic |
| Student 3: Traffic & Reliability | 07, 08, 14, 15, 18 | Traffic behavior, resilience, and operational limits |
| Student 4: Operations & Security | 10, 11, 12, 16, 19 | Day-2 operations, control, and security posture |

### Training Team

| Student | Categories | Why This Grouping Works |
|---------|-----------|-------------------------|
| Student 1: Fabric & Topology | 01, 02, 03, 04, 13 | Core physical and logical fabric design |
| Student 2: Transport & Performance | 05, 06, 09, 17, 20 | Pathing, protocol, and evaluation logic |
| Student 3: Traffic & Reliability | 07, 08, 14, 15, 18 | Traffic behavior, resilience, and operational limits |
| Student 4: Operations & Security | 10, 11, 12, 16, 19 | Day-2 operations, control, and security posture |

## Expected Output Per Student

- 3-5 requirements per category
- 15-25 total requirements per student
- 60-100 requirements per team
- 120-200 requirements for the full package

## Why 20 Categories Still Works

Twenty categories is a reasonable decomposition for this project because it:

- breaks the work into owner-sized units
- prevents 8 students from editing the same files
- forces coverage of operations and validation, not just forwarding specs
- mirrors how real RFP packages separate topics for vendor response matrices

The main risk is overlap, especially across topology, switching, QoS, congestion, and
performance testing. That risk is managed by dependencies and cross-team review.

## Categories That Need the Most Coordination

| Category | Why |
|----------|-----|
| 01 Network Topology | Sets assumptions for many later requirements |
| 03 Spine-Leaf Architecture | Determines scaling and tiering decisions |
| 07 Quality of Service | Easy to under-specify or duplicate with congestion management |
| 08 Congestion Management | Closely tied to RDMA and switching behavior |
| 18 Storage Networking | Inferencing and training needs diverge more than students often expect |
| 20 Performance Testing | Acceptance criteria must line up with the rest of the package |

## When to Rebalance Categories

Rebalance only if one student clearly has a heavier burden after the first draft wave.
If you rebalance:

1. move whole categories, not individual files
2. update the ownership list in the relevant team README
3. notify the paired student on the other team if the category is cross-team sensitive

## Cross-Team Coordination Pairs

Use these pairs for structured check-ins:

| Pair | Shared Topics |
|------|---------------|
| Fabric & Topology | topology, rails, cabling, switching assumptions |
| Transport & Performance | routing, ECMP, RDMA, acceptance testing |
| Traffic & Reliability | QoS, congestion, HA, storage impact |
| Operations & Security | automation, telemetry, OOB, security, external access |

Use `guides/CROSS-TEAM-COORDINATION.md` to document and resolve shared assumptions.
