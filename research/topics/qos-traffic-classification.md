# Topic Brief: Quality of Service and Traffic Classification for AI Fabrics

## Why It Matters

AI clusters carry multiple traffic types (RDMA collectives, storage I/O, management,
frontend) that compete for shared fabric bandwidth. Without explicit QoS, collective
operations suffer latency spikes from uncontrolled traffic mixing, and PFC storms
can cascade across the fabric.

## Core Design Elements

- Traffic classes mapped to hardware queues (switches support up to 8 classes):
  - RDMA/GPU traffic (lossless): DSCP 26 (AF31), PFC-enabled priority
  - CNP (Congestion Notification Packets): DSCP 48 (CS6), strict priority queue
  - Storage traffic: separate DSCP class, may be lossless or lossy
  - Management/frontend: DSCP 0 (Best Effort), lossy queue
- PFC is enabled on a single priority for RDMA only — never globally
- ECN marking thresholds tuned per deployment (typical KMIN 150–500 KB,
  KMAX 500 KB–1 MB)
- DSCP marking is offloaded to server NICs/DPUs; the network trusts and preserves
  these markings
- Scheduling: strict priority for CNP queue, DWRR for remaining queues with
  typical weights of 80% RDMA, 15% storage, 5% management
- PFC watchdog timers on every switch to detect and break pause storms

## Requirement Angles Students Can Write

- number of distinct traffic classes and their DSCP/PCP mappings
- which traffic classes require lossless (PFC-enabled) treatment
- minimum bandwidth reservation per traffic class
- scheduling discipline (SP + DWRR) and weight allocation
- PFC watchdog timer configuration and storm mitigation behavior
- ECN marking threshold configurability and observability
- QoS policy uniformity across the entire Clos fabric
- DSCP propagation through VXLAN encapsulation (inner-to-outer header copy)

## Common Mistakes

- enabling PFC globally instead of on a single RDMA priority
- omitting CNP from the strict-priority queue, causing congestion signals to be
  delayed
- specifying QoS without defining DSCP-to-queue mapping — any mismatch between
  switches causes misclassification
- ignoring PFC watchdog — without it, a single misbehaving host can pause an
  entire fabric tier

## Categories Most Affected

- `07-quality-of-service`
- `08-congestion-management`
- `09-rdma-transport`
- `18-storage-networking`

## Standards and References

- IEEE 802.1Qbb (Priority-based Flow Control)
- IEEE 802.1Qaz (Enhanced Transmission Selection)
- IEEE 802.1Q (VLAN tagging, CoS/PCP)
- RFC 2474 / RFC 2597 / RFC 3246 (DiffServ, AF PHBs, EF PHB)
- RFC 3168 (ECN)
- DCQCN (Data Center QCN for RoCEv2)
