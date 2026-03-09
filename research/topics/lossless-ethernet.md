# Topic Brief: Lossless Ethernet for AI Fabrics

## Why It Matters

Large-scale distributed training traffic is sensitive to packet loss because collective
operations amplify retransmission cost across many GPU compute nodes. Inferencing can
also benefit from low-loss behavior, but training is the primary driver for explicit
lossless transport requirements.

## Core Design Elements

- Priority-based Flow Control (PFC) limits loss for selected traffic classes
- Explicit Congestion Notification (ECN) signals congestion before drops occur
- Congestion-control mechanisms such as DCQCN coordinate sender behavior with ECN
- Queue isolation keeps RDMA-sensitive traffic from being mixed indiscriminately with other classes

## Requirement Angles Students Can Write

- where PFC is required and where it must be tightly scoped
- how ECN thresholds must be configurable and observable
- what packet-loss expectation applies under defined test conditions
- what telemetry must exist to prove the fabric is operating as intended

## Common Mistakes

- writing `lossless` without defining the conditions
- treating PFC as a complete answer without ECN, queue design, or telemetry
- putting all congestion-related content in the RDMA category instead of coordinating with QoS and congestion management

## Categories Most Affected

- `07-quality-of-service`
- `08-congestion-management`
- `09-rdma-transport`
- `12-monitoring-telemetry`
- `20-performance-testing`

## Standards and References to Consider

- IEEE 802.1Qbb
- IEEE 802.1Qaz
- IETF RFC 3168
- repository vendor blueprint summaries for cross-vendor implementation patterns
