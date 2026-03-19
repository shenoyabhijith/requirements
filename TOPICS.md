# Student Topic Assignments

Each student owns the same set of categories for **both** the inferencing and training
teams. Write requirements in `teams/inferencing/<category>/` and
`teams/training/<category>/` for each assigned category.

## Assignments

### Student 1: Fabric Architecture

| # | Category | Code |
|---|----------|------|
| 01 | Network Topology | TOPO |
| 03 | Spine-Leaf Architecture | SL |
| 04 | Switching Fabric | SF |

These three define the physical fabric shape — topology choices, Clos tiers, and
switching capacity. Start with topology decisions since they constrain everything else.

---

### Student 2: GPU Data Transport

| # | Category | Code |
|---|----------|------|
| 02 | GPU Interconnect | GPU |
| 09 | RDMA Transport | RDMA |
| 18 | Storage Networking | STOR |

All three deal with specialized data paths — GPU-to-GPU collective traffic, RDMA
protocol configuration, and storage I/O. Backend vs. frontend network separation is
a recurring theme.

---

### Student 3: Routing & Load Balancing

| # | Category | Code |
|---|----------|------|
| 05 | Routing Protocols | RT |
| 06 | Load Balancing | LB |
| 17 | IP Addressing | IP |

BGP underlay design, ECMP and adaptive routing, and address planning are tightly
integrated. Routing decisions directly determine load balancing behavior.

---

### Student 4: Traffic Engineering

| # | Category | Code |
|---|----------|------|
| 07 | Quality of Service | QOS |
| 08 | Congestion Management | CG |

QoS and congestion management are tightly coupled — PFC, ECN, DCQCN, traffic
classes, and buffer management all interact. Only two categories but both are deep
and have many requirements to write.

---

### Student 5: Security, Management & Automation

| # | Category | Code |
|---|----------|------|
| 10 | Network Security | SEC |
| 11 | Out-of-Band Management | OOB |
| 16 | Network Automation | AUTO |

The operations pillar — securing the fabric, managing it out-of-band, and automating
configuration and lifecycle. OOB management and automation share concerns around
access control and change management.

---

### Student 6: Monitoring, Availability & Testing

| # | Category | Code |
|---|----------|------|
| 12 | Monitoring and Telemetry | MON |
| 15 | High Availability | HA |
| 20 | Performance Testing | PERF |

Observability, resilience, and validation — telemetry detects problems, HA defines
how the fabric survives them, and performance testing proves it all works. These
categories cross-reference each other heavily.

---

### Student 7: Physical Infrastructure & External Connectivity

| # | Category | Code |
|---|----------|------|
| 13 | Cabling and Optics | CAB |
| 14 | Power and Cooling | PWR |
| 19 | External Connectivity | EXT |

The physical layer and the boundary to the outside world — cabling runs, optics
budgets, power/cooling constraints, and WAN/peering connectivity. These categories
share concerns around physical space, distance limits, and facility integration.

---

## Category Coverage Summary

| Student | Categories | Count |
|---------|-----------|-------|
| Student 1 | 01, 03, 04 | 3 |
| Student 2 | 02, 09, 18 | 3 |
| Student 3 | 05, 06, 17 | 3 |
| Student 4 | 07, 08 | 2 |
| Student 5 | 10, 11, 16 | 3 |
| Student 6 | 12, 15, 20 | 3 |
| Student 7 | 13, 14, 19 | 3 |
| **Total** | **All 20 categories** | **20** |

Each student writes requirements for their categories in both `teams/inferencing/`
and `teams/training/`, covering all 40 category directories across the project.
