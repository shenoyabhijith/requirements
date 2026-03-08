# Suggested Category Assignments

This guide suggests how to divide 20 requirement categories across 4 students
per team. Each student "owns" 5 categories and is responsible for all requirements
within them.

---

## Suggested Groupings

Categories are grouped by technical affinity so each student works on related topics.

### Inferencing Team

| Student | Categories | Rationale |
|---------|-----------|-----------|
| **Student 1: Fabric & Topology** | 01-network-topology, 02-gpu-interconnect, 03-spine-leaf-architecture, 04-switching-fabric, 13-cabling-optics | Core physical network architecture |
| **Student 2: Transport & Performance** | 05-routing-protocols, 06-load-balancing, 09-rdma-transport, 17-ip-addressing, 20-performance-testing | L3 forwarding and transport |
| **Student 3: Traffic & Reliability** | 07-quality-of-service, 08-congestion-management, 14-power-cooling, 15-high-availability, 18-storage-networking | Traffic engineering and resilience |
| **Student 4: Operations & Security** | 10-network-security, 11-out-of-band-management, 12-monitoring-telemetry, 16-network-automation, 19-external-connectivity | Day-2 operations and security |

### Training Team

| Student | Categories | Rationale |
|---------|-----------|-----------|
| **Student 1: Fabric & Topology** | 01-network-topology, 02-gpu-interconnect, 03-spine-leaf-architecture, 04-switching-fabric, 13-cabling-optics | Core physical network architecture |
| **Student 2: Transport & Performance** | 05-routing-protocols, 06-load-balancing, 09-rdma-transport, 17-ip-addressing, 20-performance-testing | L3 forwarding and transport |
| **Student 3: Traffic & Reliability** | 07-quality-of-service, 08-congestion-management, 14-power-cooling, 15-high-availability, 18-storage-networking | Traffic engineering and resilience |
| **Student 4: Operations & Security** | 10-network-security, 11-out-of-band-management, 12-monitoring-telemetry, 16-network-automation, 19-external-connectivity | Day-2 operations and security |

---

## Expected Requirements Per Category

Each category should have approximately **3-5 requirements**, giving each student
**15-25 requirements** to write. With 8 students, the final package should contain
approximately **120-200 total requirements**.

## Cross-Team Coordination

Some categories benefit from alignment between Inferencing and Training teams:

- **01-network-topology** — Both teams may share physical infrastructure
- **13-cabling-optics** — Same physical plant, different traffic patterns
- **15-high-availability** — Shared redundancy approach
- **19-external-connectivity** — Common WAN/internet egress

Students owning these categories on different teams should compare their requirements
periodically using the Stage 5 cross-check process.
