# Topic Brief: Switching Fabric Performance

## Why It Matters

The switching fabric determines per-hop latency, maximum throughput, and burst
absorption capacity. Undersized buffers or high per-hop latency directly degrade
distributed training throughput by triggering PFC pauses and DCQCN rate throttling
during collective operations. For inferencing, switching latency accumulates across
fabric hops and directly impacts tail latency and time-to-first-token.

## Core Design Elements

### Bisection Bandwidth

A non-blocking Clos provides full bisection bandwidth, meaning any permutation traffic
pattern can be sustained at line rate. At 20,000 GPUs with 400G per GPU (8 NICs per
node), aggregate bisection demand is approximately 4 Pbps; at 800G, approximately
8 Pbps. Non-blocking 1:1 oversubscription at the leaf-to-spine tier is the consensus
baseline for training fabrics.

### Cut-Through vs. Store-and-Forward Latency

Cut-through forwarding reads only the first ~20 bytes (destination MAC) before
beginning to forward, achieving low per-hop latency regardless of frame size.
Store-and-forward receives the entire frame, checks FCS, then forwards.

**Cut-through latency by ASIC generation:**

| Switch ASIC | Aggregate Capacity | Cut-Through Latency | Notes |
|-------------|-------------------|--------------------|----|
| Broadcom Tomahawk Ultra | 51.2 Tbps | ~250 ns | Lowest latency, optimized for AI/HPC scale-up |
| Broadcom Tomahawk 5 | 51.2 Tbps | ~500 ns | Volume production, scale-out optimized |
| Broadcom Tomahawk 6 | 102.4 Tbps | ~800 ns | Higher radix = more pipeline stages |
| NVIDIA Spectrum-4 | 51.2 Tbps | Sub-microsecond | Exact figure not published |

**Store-and-forward serialization delay** depends on frame size and port speed:

| Frame Size | At 100 Gbps | At 400 Gbps | At 800 Gbps |
|-----------|------------|------------|------------|
| 64 bytes | 5.1 ns | 1.3 ns | 0.6 ns |
| 1518 bytes | 121.4 ns | 30.4 ns | 15.2 ns |
| 9000 bytes | 720 ns | 180 ns | 90 ns |

Total store-and-forward latency = serialization delay + switch pipeline processing
(typically 1-4 µs). At 400G+ speeds with jumbo frames, total store-and-forward
latency is approximately 2-5 µs per hop — an order of magnitude higher than
cut-through, but much lower than often cited at older port speeds.

**Across a 3-4 hop fabric path:**
- Cut-through: 0.75-3.2 µs total (3-4 hops x 250-800 ns)
- Store-and-forward: 6-20 µs total (3-4 hops x 2-5 ��s)

### Buffer Depth

Buffer depth is the most critical switch characteristic for AI workloads. All-reduce
barriers cause periodic incast where many flows converge on one egress port
simultaneously.

**Current-generation switch buffer capacities:**

| Switch Platform | Aggregate Capacity | Shared Buffer | Buffer Architecture |
|----------------|-------------------|--------------|-------------------|
| Broadcom Tomahawk 5 | 51.2 Tbps | Not publicly disclosed | Shared memory, scale-out |
| Broadcom Tomahawk Ultra | 51.2 Tbps | Not publicly disclosed | Deterministic low-latency |
| NVIDIA Spectrum-4 (SN5000 series) | 51.2 Tbps | 128-160 MB (varies by SKU) | Fully shared across all ports |
| Cisco Silicon One G300 | 102.4 Tbps | 252 MB unified shared | Claims 2.5x burst absorption vs. alternatives |
| Broadcom Jericho3-AI | Variable | Multi-GB HBM3 | Deep-buffer/scheduled fabric for severe incast |

**Minimum buffer recommendations for AI workloads:**

| Switch Tier | Inferencing Minimum | Training Minimum | Recommended |
|------------|--------------------|--------------------|------------|
| Leaf | 64 MB shared | 128 MB shared | 160 MB+ |
| Spine | 256 MB shared | 256 MB shared | 500 MB+ |

Note: Broadcom does not publicly disclose exact buffer sizes for Tomahawk ASICs.
Spectrum-4 buffer varies across SN5400 (128 MB) and SN5600 (160 MB) SKUs per
different datasheet revisions. Always verify buffer specifications against the
vendor's current datasheet for the specific SKU being evaluated.

### Packet Loss Sensitivity

RDMA transport is extremely sensitive to packet loss. Research demonstrates a
strong relationship between loss rate and throughput degradation, though the exact
impact depends on message size, congestion control algorithm, and transport protocol:

- At 0.1% loss, RDMA throughput can collapse to near-zero (Microsoft SIGCOMM 2016)
- Even very low loss rates cause retransmission amplification across distributed
  collectives, where one stalled GPU stalls the entire job
- The relationship is nonlinear — small increases in loss rate produce
  disproportionately large throughput reductions

For RFP purposes, a packet loss target of ≤ 0.001% under 128:1 incast with PFC
and ECN enabled is a reasonable threshold that balances achievability with workload
protection.

### Forward Error Correction (FEC)

At 400G and 800G line rates using PAM4 signaling, raw bit error rates are
significantly higher than previous generations, requiring robust FEC.

| Parameter | IEEE 802.3df Specification |
|-----------|--------------------------|
| FEC scheme | Reed-Solomon RS(544,514,15) |
| Codeword interleaving | 4-way (improved from 2-way in 802.3bs) |
| Post-FEC BER floor (standard) | 1 x 10^-12 |
| Pre-FEC BER operating point | ~5 x 10^-3 (for 200G/lane PMD) |
| FEC overhead | ~5.8% for RS(544,514) |
| FEC latency | 50-100 ns per hop |

Note: The IEEE standard floor is 1 x 10^-12. RFP requirements may specify a more
stringent target (e.g., 1 x 10^-13) to reduce uncorrected frame corruption that
triggers RDMA retransmissions. When citing 1 x 10^-13, note that this exceeds the
standard floor.

### Switch Radix and Next-Generation ASICs

Switch radix determines fabric tier count and maximum endpoint scale. At 20,000
GPUs with 8 NICs per node (160,000 backend endpoints), a three-tier Clos may be
required depending on radix.

| Generation | Aggregate | Port Configurations | Timeline |
|-----------|-----------|--------------------|----|
| Current (51.2T) | 51.2 Tbps | 64 x 800G, 128 x 400G | Volume production |
| Next-gen (102.4T) | 102.4 Tbps | 64 x 1.6T, 128 x 800G, 256 x 400G, 512 x 200G | Shipping (TH6, G300) |

Higher radix reduces fabric tiers and latency. Cisco G300 at 512 x 200G enables
massive flat fabrics. Broadcom TH6 and NVIDIA Spectrum-6 offer similar scale at
102.4 Tbps.

### ECMP and Adaptive Routing

| Method | Mechanism | Strength | Weakness |
|--------|-----------|----------|----------|
| Static ECMP | 5-tuple hash | Simple, well-understood | Hash polarization with low-entropy RDMA |
| Flowlet switching | Gap-based re-hashing | Better distribution | Requires tuning idle intervals |
| Adaptive routing | Queue-depth-based path selection | Best for AI traffic | More complex, may reorder |
| Packet spraying | Per-packet round-robin | Maximum balance | Requires receiver reordering |

For AI workloads, 64-way or 128-way ECMP is the minimum. Training workloads
benefit significantly from adaptive routing or packet spraying due to elephant
flows with low header entropy. Research suggests adaptive routing improves fabric
utilization by up to 33% and reduces job completion time by up to 28% vs. static
ECMP for all-reduce traffic.

### Line-Rate Forwarding

- Current ASICs sustain 100% line rate under full-mesh (all-to-all) traffic with
  zero packet loss — this is the non-blocking baseline test
- Under incast (128:1), performance depends on buffer depth and flow control:
  shallow-buffer switches may trigger PFC cascades; deep-buffer or scheduled
  fabrics (VOQ + credit-based) achieve near-zero loss
- Packet rates: TH5 = 38 Bpps, TH6 = 76 Bpps, TH Ultra = 77 Bpps

## Training vs. Inferencing Considerations

| Aspect | Training | Inferencing |
|--------|----------|------------|
| Primary metric | Throughput, JCT | Tail latency (p99), TTFT |
| Cut-through target | ≤ 800 ns at 80% sustained load | ≤ 800 ns at 50% load |
| Buffer depth (leaf) | 128 MB minimum | 64 MB minimum |
| Incast pattern | Deterministic, synchronized | Variable, batch-driven |
| ECMP | 64-way + adaptive routing | 64-way static ECMP |
| Next-gen urgency | High (800G NIC → 1.6T fabric) | Moderate |

## Requirement Angles Students Can Write

- Minimum per-switch bisection bandwidth at each tier
- Maximum port-to-port switching latency (cut-through and store-and-forward)
- Minimum shared packet buffer depth for leaf and spine switches
- Packet loss under specified incast ratios (e.g., 128:1) with PFC/ECN enabled
- Minimum per-port line rate (400G baseline, 800G target)
- FEC requirement and post-FEC BER threshold
- Switch radix and aggregate capacity targets
- ECMP path diversity and adaptive routing support
- Line-rate forwarding under full-mesh and incast traffic patterns
- Next-generation 1.6 Tbps readiness (IEEE 802.3dj)

## Common Mistakes

- Specifying aggregate switch capacity without per-port line-rate requirements
- Ignoring buffer depth — insufficient buffers significantly degrade cluster
  training throughput under incast
- Setting latency targets without specifying measurement conditions (load level,
  frame size, cut-through vs. store-and-forward)
- Failing to distinguish leaf-tier and spine-tier switch requirements
- Citing incorrect store-and-forward latency at modern speeds (at 400G+, total S&F
  latency with jumbo frames is ~2-5 µs per hop, not 10-18 µs)
- Specifying post-FEC BER of 1e-13 without noting that the IEEE 802.3df standard
  floor is 1e-12 (1e-13 is a valid RFP target but exceeds the standard)
- Citing specific buffer sizes for ASICs where the vendor has not publicly
  disclosed the value

## Categories Most Affected

- `04-switching-fabric`
- `03-spine-leaf-architecture`
- `08-congestion-management`
- `20-performance-testing`

## Standards and References

- IEEE 802.3bs (400GbE)
- IEEE 802.3df-2024 (800GbE PHY, RS(544,514) FEC, 8 lanes x 106.25G PAM4)
- IEEE 802.3dj (1.6TbE, expected ratification September 2026)
- IEEE 802.1Qbb (PFC)
- IEEE 802.1Qaz (Enhanced Transmission Selection)
- IETF RFC 2544 (Benchmarking Methodology for Network Interconnect Devices)
- IETF RFC 2992 (Analysis of an ECMP Algorithm)
- IETF RFC 3168 (ECN)
- IETF RFC 8239 (Data Center Benchmarking Methodology)
- DCQCN (Data Center QCN for RoCEv2 congestion control)
- Microsoft "RDMA over Commodity Ethernet at Scale" (SIGCOMM 2016) — packet loss
  impact on RDMA throughput
