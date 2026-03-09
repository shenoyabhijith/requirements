# Topic Brief: Streaming Telemetry and Monitoring for AI Networks

## Why It Matters

At 150,000+ GPU scale with thousands of switch ports, polling-based monitoring
(SNMP) creates unsustainable collector load. Streaming telemetry provides sub-second
visibility into congestion, PFC storms, and optic degradation — signals that
directly correlate with GPU utilization drops during collective operations.

## Core Design Elements

- gNMI (gRPC Network Management Interface) over gRPC replaces SNMP polling with
  push-based streaming; devices export data continuously over long-lived connections
- OpenConfig YANG models provide vendor-neutral schemas for interface counters,
  queue statistics, BGP state, and transceiver health
- Sampling intervals vary by metric urgency:
  - Interface counters: 10–30 seconds (trend analysis)
  - Queue depth / buffer occupancy: 1–5 seconds (congestion detection)
  - PFC and ECN counters: 1–5 seconds (storm and signaling validation)
  - Transceiver optics: 30–60 seconds (degradation detection)
  - BGP session state: ON_CHANGE (immediate failure notification)
- Microburst detection requires switch-level hardware histogram features with
  event-driven telemetry export — sub-second streaming alone is insufficient
- Correlation engine links network events (PFC pauses, ECN marks, queue drops)
  with GPU metrics (DCGM) and job scheduler data (Slurm/Kubernetes)

## Requirement Angles Students Can Write

- streaming telemetry protocol (gNMI) and data model (OpenConfig YANG) support
- minimum configurable sampling interval per metric category
- per-port and per-queue congestion counters (PFC frames, ECN-marked packets,
  tail drops)
- microburst detection capability with configurable thresholds
- transceiver optical power and temperature monitoring
- telemetry data retention and dashboard requirements
- event-driven (ON_CHANGE) subscriptions for control-plane state changes

## Common Mistakes

- specifying SNMP as the sole monitoring protocol — it cannot scale to thousands
  of ports at sub-second intervals
- requiring streaming telemetry without specifying which YANG models or counters
  are needed
- ignoring the correlation between network telemetry and GPU/job metrics
- setting uniform sampling intervals instead of tiering by metric urgency

## Categories Most Affected

- `12-monitoring-telemetry`
- `08-congestion-management`
- `07-quality-of-service`
- `20-performance-testing`

## Standards and References

- OpenConfig gNMI Specification
- RFC 7950 (YANG 1.1)
- RFC 8641 (YANG notification subscriptions)
- RFC 9232 (Network Telemetry Framework)
- OpenConfig public YANG models (github.com/openconfig/public)
