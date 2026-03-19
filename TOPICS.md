# Student Topic Assignments

Each student owns the same set of categories for **both** the inferencing and training
teams. Write requirements in `teams/inferencing/<category>/` and
`teams/training/<category>/` for each assigned category.

## Assignments

### Student 1: Fabric Architecture & Availability

| # | Category | Code |
|---|----------|------|
| 01 | Network Topology | TOPO |
| 03 | Spine-Leaf Architecture | SL |
| 15 | High Availability | HA |

Topology choices define failure domains and redundancy boundaries, making HA a
natural companion. Start with topology decisions since they constrain everything else.

---

### Student 2: Switching & GPU Interconnect

| # | Category | Code |
|---|----------|------|
| 02 | GPU Interconnect | GPU |
| 04 | Switching Fabric | SF |

The switching fabric serves the GPU interconnect — port speeds, radix, and buffering
directly determine GPU-to-GPU bandwidth and latency.

---

### Student 3: RDMA & Storage Transport

| # | Category | Code |
|---|----------|------|
| 09 | RDMA Transport | RDMA |
| 18 | Storage Networking | STOR |

Both categories deal with specialized transport protocols — lossless RDMA for
collective operations and storage I/O paths. PFC, ECN, and MTU settings affect both.

---

### Student 4: Routing & Load Balancing

| # | Category | Code |
|---|----------|------|
| 05 | Routing Protocols | RT |
| 06 | Load Balancing | LB |
| 17 | IP Addressing | IP |

BGP underlay design, ECMP and adaptive routing, and address planning are tightly
integrated. Routing decisions directly determine load balancing behavior.

---

### Student 5: Traffic Engineering

| # | Category | Code |
|---|----------|------|
| 07 | Quality of Service | QOS |
| 08 | Congestion Management | CG |

QoS and congestion management are tightly coupled — PFC, ECN, DCQCN, traffic
classes, and buffer management all interact. Only two categories but both are deep
and have many requirements to write.

---

### Student 6: Security & Management

| # | Category | Code |
|---|----------|------|
| 10 | Network Security | SEC |
| 11 | Out-of-Band Management | OOB |

Securing the fabric and managing it out-of-band — access control, authentication,
encryption, and management plane isolation share common concerns.

---

### Student 7: Automation, Monitoring & Testing

| # | Category | Code |
|---|----------|------|
| 12 | Monitoring and Telemetry | MON |
| 16 | Network Automation | AUTO |
| 20 | Performance Testing | PERF |

The operations lifecycle — automation deploys and configures, telemetry provides
visibility, and performance testing validates the result. These categories
cross-reference each other heavily.

---

### Student 8: Physical Infrastructure & External Connectivity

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

| Student | Focus Area | Categories | Count |
|---------|-----------|-----------|-------|
| Student 1 | Fabric Architecture & Availability | 01, 03, 15 | 3 |
| Student 2 | Switching & GPU Interconnect | 02, 04 | 2 |
| Student 3 | RDMA & Storage Transport | 09, 18 | 2 |
| Student 4 | Routing & Load Balancing | 05, 06, 17 | 3 |
| Student 5 | Traffic Engineering | 07, 08 | 2 |
| Student 6 | Security & Management | 10, 11 | 2 |
| Student 7 | Automation, Monitoring & Testing | 12, 16, 20 | 3 |
| Student 8 | Physical Infrastructure & External | 13, 14, 19 | 3 |
| **Total** | | **All 20 categories** | **20** |

Each student writes requirements for their categories in both `teams/inferencing/`
and `teams/training/`, covering all 40 category directories across the project.
