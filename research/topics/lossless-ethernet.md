# Topic Brief: Lossless Ethernet for AI Fabrics

## Why It Matters

Large-scale distributed training traffic is sensitive to packet loss because collective
operations amplify retransmission cost across many GPU compute nodes. Inferencing can
also benefit from low-loss behavior, but training is the primary driver for explicit
lossless transport requirements. The lossless Ethernet stack (PFC + ECN + DCQCN) must
be deployed as an integrated system — deploying any single mechanism in isolation
creates worse outcomes than deploying none at all.

## Core Design Elements

### The Three-Mechanism Lossless Stack

All three mechanisms must operate together end-to-end on every switch and NIC in the
backend fabric:

**1. PFC (Priority-based Flow Control — IEEE 802.1Qbb)**

PFC is the last-resort backstop that prevents buffer overflow by pausing specific
traffic priorities. It does not prevent congestion — it converts potential packet loss
into latency.

- RoCEv2 traffic is assigned a dedicated PFC-enabled priority class (typically
  Priority 3 or Priority 4)
- PFC headroom per priority per port must account for: cable propagation delay,
  MTU, switch pipeline delay, and response time
- Simple headroom estimate (propagation only): 400 Gbps x 100 ns / 8 = 5 KB,
  but real-world headroom is significantly larger (tens to hundreds of KB per
  priority per port at 400G) because it must also cover MTU, pipeline latency,
  and response time
- PFC must be enabled end-to-end on all devices (NICs and switches) in the
  backend fabric — a single device without PFC creates a loss point

**2. ECN (Explicit Congestion Notification — IETF RFC 3168)**

ECN is the primary congestion signal that acts proactively before queues fill. Switches
mark packets with CE (Congestion Experienced) bits when queue depth exceeds a
configurable threshold, signaling the receiver to generate a Congestion Notification
Packet (CNP) back to the sender.

- ECN marking thresholds (WRED): Kmin and Kmax define the marking probability ramp
- Threshold relationship rule: xON < WRED Kmin < WRED Kmax < xOFF (PFC threshold)
- For training workloads (large gradient payloads), higher Kmin thresholds
  (500 KB - 1 MB) are recommended to avoid premature rate reduction during
  normal all-reduce bursts
- For inferencing workloads, standard thresholds work well since traffic is more
  variable and less bursty

**3. DCQCN (Data Center Quantized Congestion Notification)**

DCQCN is the end-to-end congestion control algorithm for RoCEv2 that coordinates
sender rate adjustment with ECN and PFC signals.

- Implemented in NIC hardware/firmware (e.g., ConnectX firmware)
- Uses ECN marks for early, proportional rate reduction
- Falls back on PFC as a safety net when ECN-based rate control is insufficient
- Rate recovery is gradual to avoid oscillation

### Why All Three Are Required Together

| Deployed Alone | Failure Mode |
|---------------|-------------|
| PFC only | Pause storms propagate across fabric; head-of-line blocking |
| ECN only | Drops occur before sender adjusts; RDMA retransmissions |
| DCQCN only | No switch-level signals to drive rate adjustment |
| PFC + ECN (no DCQCN) | Switches signal but senders don't adjust; PFC does all the work |

### QoS / DSCP Configuration for RoCEv2

| Traffic Type | DSCP Value | Queue | Bandwidth Allocation |
|-------------|-----------|-------|---------------------|
| RoCEv2 data | DSCP 24 | Queue 3 (qos-group 3) | ~50% |
| CNP (Congestion Notification Packets) | DSCP 48 | Queue 7 (qos-group 7) | Strict priority |
| Default traffic | DSCP 0 | Queue 0 | Remaining |

CNP packets must be in a strict-priority queue to ensure congestion signals are never
delayed by the congestion they are trying to resolve.

### Buffer Interaction with Lossless Transport

Deep buffers reduce PFC triggering frequency by absorbing incast bursts before the
pause threshold is reached. However, deep buffers alone do not eliminate the need for
PFC/ECN/DCQCN — they provide headroom but congestion control is still required.

The interaction between buffer depth and PFC behavior:
- Shallow buffers (< 64 MB shared): frequent PFC pauses under AI incast, potential
  pause storm propagation, significant throughput degradation
- Medium buffers (64-256 MB shared): adequate for inferencing, may need careful
  threshold tuning for training
- Deep buffers (256 MB+ shared or multi-GB HBM): absorb most incast bursts, PFC
  triggers rarely, best for training workloads

### Packet Loss Impact on RDMA Workloads

RDMA transport (RoCEv2) is extremely sensitive to packet loss compared to TCP. The
relationship between loss rate and throughput degradation is nonlinear and depends on
message size, congestion control algorithm, and transport protocol:

- At 0.1% loss, RDMA throughput can collapse to near-zero (Microsoft SIGCOMM 2016)
- Even very low loss rates cause retransmission amplification in distributed
  collectives where one stalled GPU stalls the entire training job
- Target for AI fabrics: ≤ 0.001% packet loss under 128:1 incast with PFC and ECN
  enabled

## Training vs. Inferencing Considerations

| Aspect | Training | Inferencing |
|--------|----------|------------|
| ECN Kmin threshold | Higher (500 KB - 1 MB) for gradient payloads | Standard thresholds |
| PFC trigger frequency | High (synchronized all-reduce incast) | Moderate (batched responses) |
| Buffer depth need | 128 MB+ leaf, 256-500 MB+ spine | 64 MB+ leaf, 256 MB+ spine |
| Loss tolerance | Near-zero (stalls entire job) | Very low (degrades tail latency) |
| DCQCN tuning | Aggressive rate recovery for throughput | Conservative for latency stability |

## Requirement Angles Students Can Write

- Where PFC is required and where it must be tightly scoped (backend only)
- How ECN thresholds must be configurable and observable
- What packet-loss expectation applies under defined test conditions
- What telemetry must exist to prove the fabric is operating as intended
- DSCP mapping and queue assignment for RoCEv2 and CNP traffic
- End-to-end lossless verification across all backend devices
- Buffer depth minimums at leaf and spine tiers

## Common Mistakes

- Writing `lossless` without defining the conditions (load, incast ratio, duration)
- Treating PFC as a complete answer without ECN, queue design, or telemetry
- Putting all congestion-related content in the RDMA category instead of
  coordinating with QoS and congestion management categories
- Citing the simple PFC headroom formula (bandwidth x delay / 8) without noting
  that real headroom must also account for MTU, pipeline delay, and response time
- Specifying "zero packet loss" without defining the test conditions — use
  ≤ 0.001% under 128:1 incast as a measurable threshold
- Conflating buffer depth with lossless behavior — deep buffers help but do not
  replace PFC/ECN/DCQCN

## Categories Most Affected

- `07-quality-of-service`
- `08-congestion-management`
- `09-rdma-transport`
- `04-switching-fabric`
- `02-gpu-interconnect`
- `12-monitoring-telemetry`
- `20-performance-testing`

## Standards and References

- IEEE 802.1Qbb (Priority-based Flow Control)
- IEEE 802.1Qaz (Enhanced Transmission Selection)
- IETF RFC 3168 (Explicit Congestion Notification)
- IBTA RoCEv2 Specification (RDMA over Converged Ethernet v2)
- DCQCN — Y. Zhu et al., "Congestion Control for Large-Scale RDMA Deployments"
  (SIGCOMM 2015)
- Microsoft "RDMA over Commodity Ethernet at Scale" (SIGCOMM 2016) — packet loss
  impact analysis
- Ultra Ethernet Consortium (UEC) 1.0 — emerging standard with native congestion
  signaling (CSIG) and programmable congestion management (PCM)
- Repository vendor blueprint summaries for cross-vendor PFC/ECN configuration
  patterns
