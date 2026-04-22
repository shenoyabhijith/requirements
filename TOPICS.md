# Student Topic Assignments

Each student owns the same set of categories for **both** the inferencing and training
teams. Write requirements in `teams/inferencing/<category>/` and
`teams/training/<category>/` for each assigned category.

## Assignments

### ahosmer: Fabric Architecture

| # | Category | Code |
|---|----------|------|
| 01 | Network Topology | TOPO |
| 03 | Spine-Leaf Architecture | SL |

Topology choices define failure domains and redundancy boundaries. Start with
topology decisions since they constrain everything else.

---

### bdunlap: Switching & GPU Interconnect

| # | Category | Code |
|---|----------|------|
| 02 | GPU Interconnect | GPU |
| 04 | Switching Fabric | SF |

The switching fabric serves the GPU interconnect — port speeds, radix, and buffering
directly determine GPU-to-GPU bandwidth and latency.

---

### daveperez: Load Balancing & High Availability

| # | Category | Code |
|---|----------|------|
| 06 | Load Balancing | LB |
| 15 | High Availability | HA |

ECMP, adaptive routing, and redundancy design are tightly coupled — load balancing
behavior depends on HA topology and failover strategy.

---

### ddauphin: Traffic Engineering

| # | Category | Code |
|---|----------|------|
| 07 | Quality of Service | QOS |
| 08 | Congestion Management | CG |

QoS and congestion management are tightly coupled — PFC, ECN, DCQCN, traffic
classes, and buffer management all interact. Only two categories but both are deep
and have many requirements to write.

---

### hsreereddi: RDMA & Storage Transport

| # | Category | Code |
|---|----------|------|
| 09 | RDMA Transport | RDMA |
| 18 | Storage Networking | STOR |

Both categories deal with specialized transport protocols — lossless RDMA for
collective operations and storage I/O paths. PFC, ECN, and MTU settings affect both.

---

### jesus: Security & Management

| # | Category | Code |
|---|----------|------|
| 10 | Network Security | SEC |
| 11 | Out-of-Band Management | OOB |

Securing the fabric and managing it out-of-band — access control, authentication,
encryption, and management plane isolation share common concerns.

---

### kvaddempudi: Monitoring & Automation

| # | Category | Code |
|---|----------|------|
| 12 | Monitoring and Telemetry | MON |
| 16 | Network Automation | AUTO |

The operations lifecycle — automation deploys and configures, telemetry provides
visibility. These categories cross-reference each other heavily.

---

### mikemartin: Physical Infrastructure

| # | Category | Code |
|---|----------|------|
| 13 | Cabling and Optics | CAB |
| 14 | Power and Cooling | PWR |

The physical layer — cabling runs, optics budgets, power/cooling constraints, and
facility integration share concerns around physical space and distance limits.

---

### bgreenlee: IP Addressing & Physical Safety

| # | Category | Code |
|---|----------|------|
| 17 | IP Addressing | IP |
| 21 | Physical Security | PSEC |
| 22 | Fire Protection | FIRE |

Address planning for the BGP underlay plus facility physical safety controls —
access control, surveillance, fire detection, and suppression systems.

---

### qcheema (Qasim Cheema): Routing & External Connectivity

| # | Category | Code |
|---|----------|------|
| 05 | Routing Protocols | RT |
| 19 | External Connectivity | EXT |

BGP underlay routing and the boundary to the outside world — WAN, peering, and
upstream connectivity cover border routing, firewall integration, and multi-site
interconnection.

---

### roberthall: Performance Testing

| # | Category | Code |
|---|----------|------|
| 20 | Performance Testing | PERF |

Validating that the network meets design targets — benchmark methodology, acceptance
criteria, and regression testing. Standalone category with significant depth covering
throughput, latency, and convergence testing.

---

## Category Coverage Summary

| Student | Focus Area | Categories | Count |
|---------|-----------|-----------|-------|
| ahosmer | Fabric Architecture | 01, 03 | 2 |
| bdunlap | Switching & GPU Interconnect | 02, 04 | 2 |
| daveperez | Load Balancing & High Availability | 06, 15 | 2 |
| ddauphin | Traffic Engineering | 07, 08 | 2 |
| hsreereddi | RDMA & Storage Transport | 09, 18 | 2 |
| jesus | Security & Management | 10, 11 | 2 |
| kvaddempudi | Monitoring & Automation | 12, 16 | 2 |
| mikemartin | Physical Infrastructure | 13, 14 | 2 |
| bgreenlee | IP Addressing & Physical Safety | 17, 21, 22 | 3 |
| qcheema (Qasim Cheema) | Routing & External Connectivity | 05, 19 | 2 |
| roberthall | Performance Testing | 20 | 1 |
| **Total** | | **All 22 categories** | **22** |

Each student writes requirements for their categories in both `teams/inferencing/`
and `teams/training/`, covering all 40 category directories across the project.
