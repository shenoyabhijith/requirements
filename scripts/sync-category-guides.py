#!/usr/bin/env python3
"""
Generate category README guidance files for each team directory.
"""

from __future__ import annotations

from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parent.parent
TEAMS = {
    "inferencing": "Inferencing",
    "training": "Training",
}

CATEGORY_GUIDANCE = {
    "01-network-topology": {
        "title": "Network Topology",
        "belongs": "Overall fabric shape, pods, rails, scale units, and the major topology decisions that define the rest of the package.",
        "topics": [
            "Pod or scale-unit size and expansion model",
            "Rail-optimized versus fat-tree or Clos topology criteria",
            "Maximum supported cluster growth without redesign",
        ],
        "inferencing": "Emphasize predictable latency, service access patterns, and shared-infrastructure fit.",
        "training": "Emphasize scale-out collective efficiency, rail alignment, and large-fabric growth.",
        "related": ["03-spine-leaf-architecture", "15-high-availability", "20-performance-testing"],
    },
    "02-gpu-interconnect": {
        "title": "GPU Interconnect",
        "belongs": "The backend network that carries GPU-to-GPU traffic across compute nodes.",
        "topics": [
            "Minimum backend bandwidth per GPU compute node",
            "Separation of backend and frontend traffic domains",
            "Support for collective-operation traffic patterns",
        ],
        "inferencing": "Focus on model-serving and model-parallel traffic between GPU compute nodes.",
        "training": "Focus on all-reduce, all-gather, and reduce-scatter behavior at scale.",
        "related": ["01-network-topology", "04-switching-fabric", "09-rdma-transport"],
    },
    "03-spine-leaf-architecture": {
        "title": "Spine-Leaf Architecture",
        "belongs": "Tier design, fan-out, radix, and when extra hierarchy such as a super-spine is required.",
        "topics": [
            "Maximum oversubscription by tier",
            "Minimum uplink diversity per leaf switch",
            "Threshold for introducing a super-spine tier",
        ],
        "inferencing": "Keep service-facing requirements predictable and resilient.",
        "training": "Bias toward flatter, non-blocking designs where large collective flows dominate.",
        "related": ["01-network-topology", "04-switching-fabric", "05-routing-protocols"],
    },
    "04-switching-fabric": {
        "title": "Switching Fabric",
        "belongs": "Port density, forwarding performance, latency, and aggregate bisection capability of the switching layer.",
        "topics": [
            "Minimum bisection bandwidth",
            "Minimum per-port line rate",
            "Maximum port-to-port latency under load",
        ],
        "inferencing": "Emphasize tail-latency stability and predictable forwarding behavior.",
        "training": "Emphasize throughput, burst absorption, and collective-traffic efficiency.",
        "related": ["02-gpu-interconnect", "03-spine-leaf-architecture", "08-congestion-management"],
    },
    "05-routing-protocols": {
        "title": "Routing Protocols",
        "belongs": "Underlay and overlay control-plane requirements for reachability, convergence, and stability.",
        "topics": [
            "BGP-based fabric routing requirements",
            "Convergence targets after link or node failure",
            "EVPN-VXLAN applicability and boundaries",
        ],
        "inferencing": "Prioritize fast failover with limited service disruption.",
        "training": "Prioritize deterministic behavior during long-running jobs.",
        "related": ["03-spine-leaf-architecture", "06-load-balancing", "17-ip-addressing"],
    },
    "06-load-balancing": {
        "title": "Load Balancing",
        "belongs": "Path selection, ECMP behavior, and adaptive or congestion-aware traffic distribution.",
        "topics": [
            "Minimum path diversity for multipath forwarding",
            "Fair traffic distribution across equal-cost paths",
            "Adaptive-routing support and observability",
        ],
        "inferencing": "Protect tail latency and per-flow predictability.",
        "training": "Keep large elephant flows balanced across the fabric.",
        "related": ["05-routing-protocols", "08-congestion-management", "20-performance-testing"],
    },
    "07-quality-of-service": {
        "title": "Quality of Service",
        "belongs": "Traffic classes, scheduling, bandwidth reservation, and isolation between workload types.",
        "topics": [
            "Backend versus frontend traffic classification",
            "Minimum bandwidth reservation or priority treatment",
            "Queue and scheduling treatment for management and storage traffic",
        ],
        "inferencing": "Be explicit about latency-sensitive request paths and time-to-first-token impact.",
        "training": "Be explicit about collective traffic and checkpoint windows so storage is not under-specified.",
        "related": ["08-congestion-management", "09-rdma-transport", "18-storage-networking"],
    },
    "08-congestion-management": {
        "title": "Congestion Management",
        "belongs": "Mechanisms that detect, signal, and mitigate congestion in AI fabric traffic patterns.",
        "topics": [
            "ECN behavior and threshold tuning",
            "PFC scope, safeguards, and limitations",
            "Buffer-management expectations under microbursts",
        ],
        "inferencing": "Limit head-of-line blocking and latency spikes during bursty service traffic.",
        "training": "Sustain stable loss-sensitive transport for large collective operations.",
        "related": ["06-load-balancing", "07-quality-of-service", "09-rdma-transport"],
    },
    "09-rdma-transport": {
        "title": "RDMA Transport",
        "belongs": "Requirements for RDMA-capable transport across the GPU fabric.",
        "topics": [
            "RoCEv2 or equivalent transport support",
            "Maximum RDMA latency within a pod or rail",
            "Packet-loss expectations under defined load conditions",
        ],
        "inferencing": "Use this category only where RDMA behavior is actually part of the workload model.",
        "training": "Treat this as a core category because distributed training performance is highly sensitive to it.",
        "related": ["07-quality-of-service", "08-congestion-management", "20-performance-testing"],
    },
    "10-network-security": {
        "title": "Network Security",
        "belongs": "Segmentation, access control, encryption, and zero-trust requirements for the network.",
        "topics": [
            "East-west isolation policy",
            "Management-plane access control and logging",
            "Encryption or integrity expectations for sensitive flows",
        ],
        "inferencing": "Consider tenant isolation and service-facing exposure.",
        "training": "Consider researcher isolation, job-domain boundaries, and data-path integrity.",
        "related": ["11-out-of-band-management", "12-monitoring-telemetry", "19-external-connectivity"],
    },
    "11-out-of-band-management": {
        "title": "Out-of-Band Management",
        "belongs": "Dedicated management-network requirements that stay separate from production traffic.",
        "topics": [
            "Physical and logical separation from the production fabric",
            "Console and BMC reachability requirements",
            "Redundancy and recovery expectations for management access",
        ],
        "inferencing": "Protect always-on service operations from dependence on the data plane.",
        "training": "Support lifecycle control at large cluster scale.",
        "related": ["10-network-security", "12-monitoring-telemetry", "16-network-automation"],
    },
    "12-monitoring-telemetry": {
        "title": "Monitoring and Telemetry",
        "belongs": "Observability, streaming telemetry, alerting, and health visibility across the fabric.",
        "topics": [
            "Streaming telemetry export intervals and coverage",
            "Per-port or per-queue congestion visibility",
            "Retention and dashboard requirements for operations teams",
        ],
        "inferencing": "Measure service-impact indicators such as latency and tail behavior.",
        "training": "Measure job completion time signals, GPU utilization impact, and collective-operation health.",
        "related": ["08-congestion-management", "11-out-of-band-management", "20-performance-testing"],
    },
    "13-cabling-optics": {
        "title": "Cabling and Optics",
        "belongs": "Media, optics, reach, labeling, and physical plant standards for the network.",
        "topics": [
            "Supported optic speeds and reach classes",
            "Structured labeling and traceability requirements",
            "Cable plant design for pod expansion and maintenance",
        ],
        "inferencing": "Expect more mixed frontend and service connectivity patterns.",
        "training": "Expect denser and more uniform high-speed backend cabling patterns.",
        "related": ["01-network-topology", "03-spine-leaf-architecture", "14-power-cooling"],
    },
    "14-power-cooling": {
        "title": "Power and Cooling",
        "belongs": "Power density, thermal constraints, and environmental assumptions for network equipment.",
        "topics": [
            "Maximum rack power for network tiers",
            "Air-cooled or liquid-cooled accommodation requirements",
            "Thermal monitoring thresholds for switches and optics",
        ],
        "inferencing": "Account for mixed-use racks and service-side equipment diversity.",
        "training": "Expect denser switching and more severe thermal concentration.",
        "related": ["13-cabling-optics", "15-high-availability", "04-switching-fabric"],
    },
    "15-high-availability": {
        "title": "High Availability",
        "belongs": "Redundancy, maintenance, failure-domain containment, and failover expectations.",
        "topics": [
            "N+1 or equivalent redundancy targets",
            "Planned-maintenance impact limits",
            "Failure-domain containment across pods or rails",
        ],
        "inferencing": "Emphasize service continuity and limited tail-latency disruption.",
        "training": "Emphasize keeping long-running jobs from being reset or severely degraded.",
        "related": ["01-network-topology", "03-spine-leaf-architecture", "20-performance-testing"],
    },
    "16-network-automation": {
        "title": "Network Automation",
        "belongs": "Provisioning, change control, intent validation, and infrastructure-as-code practices.",
        "topics": [
            "Version-controlled network configuration requirements",
            "Pre-change validation and rollback expectations",
            "Automated pod or rack expansion workflows",
        ],
        "inferencing": "Support frequent service changes with controlled risk.",
        "training": "Support repeatable cluster scale-out and drift control.",
        "related": ["11-out-of-band-management", "12-monitoring-telemetry", "17-ip-addressing"],
    },
    "17-ip-addressing": {
        "title": "IP Addressing",
        "belongs": "Address planning, subnet hierarchy, and IPAM expectations across the environment.",
        "topics": [
            "Address hierarchy by pod, rail, rack, or function",
            "Reserved address space for management and services",
            "IPAM integration and update requirements",
        ],
        "inferencing": "Plan for more frontend and service-adjacent address complexity.",
        "training": "Plan for large, clean backend addressing with predictable structure.",
        "related": ["05-routing-protocols", "16-network-automation", "19-external-connectivity"],
    },
    "18-storage-networking": {
        "title": "Storage Networking",
        "belongs": "Network requirements that support checkpoints, model artifacts, and data movement to storage systems.",
        "topics": [
            "Bandwidth to storage systems",
            "Isolation between storage and backend traffic",
            "Checkpoint or restore performance targets",
        ],
        "inferencing": "Cover model artifact distribution, cache refill, and service-side storage access.",
        "training": "Cover checkpoint throughput and restart windows explicitly; this category is easy to under-specify.",
        "related": ["07-quality-of-service", "12-monitoring-telemetry", "20-performance-testing"],
    },
    "19-external-connectivity": {
        "title": "External Connectivity",
        "belongs": "WAN, internet, inter-datacenter, and other north-south connectivity requirements.",
        "topics": [
            "DCI bandwidth and resilience",
            "External ingress and egress policy controls",
            "Routing and segmentation for outside connectivity",
        ],
        "inferencing": "Expect stronger service exposure and user-facing traffic considerations.",
        "training": "Expect stronger dataset ingress, replication, and inter-site movement concerns.",
        "related": ["10-network-security", "17-ip-addressing", "20-performance-testing"],
    },
    "20-performance-testing": {
        "title": "Performance Testing",
        "belongs": "Acceptance tests, benchmarks, and evidence needed to prove the network meets the RFP.",
        "topics": [
            "Latency, loss, and throughput acceptance tests",
            "Failure-and-recovery benchmark criteria",
            "Category-specific validation tied to workload outcomes",
        ],
        "inferencing": "Test latency, tail behavior, throughput, and time to first token where relevant.",
        "training": "Test job completion time impact, GPU utilization, and collective-operation stability.",
        "related": ["04-switching-fabric", "09-rdma-transport", "15-high-availability"],
    },
}


def render_category_readme(team_key: str, category_dir: str) -> str:
    team_label = TEAMS[team_key]
    guidance = CATEGORY_GUIDANCE[category_dir]
    focus = guidance["inferencing"] if team_key == "inferencing" else guidance["training"]

    lines = [
        f"# {guidance['title']} — {team_label} Team",
        "",
        "<!-- Generated by scripts/sync-category-guides.py -->",
        "",
        "## What Belongs Here",
        "",
        guidance["belongs"],
        "",
        "## Team-Specific Focus",
        "",
        focus,
        "",
        "## Suggested Requirement Topics",
        "",
    ]
    for topic in guidance["topics"]:
        lines.append(f"- {topic}")

    lines.extend(
        [
            "",
            "## Related Categories",
            "",
        ]
    )
    for related in guidance["related"]:
        lines.append(f"- `{related}`")

    lines.extend(
        [
            "",
            "## Writing Reminder",
            "",
            "Write requirements here only when this category is the primary evaluation lens. If a requirement overlaps another category, keep it here only if a vendor would naturally answer it in this section of the RFP and add the related REQ-ID under `Dependencies`.",
            "",
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> None:
    for team_dir in TEAMS:
        for category_dir in CATEGORY_GUIDANCE:
            readme_path = REPO_ROOT / "teams" / team_dir / category_dir / "README.md"
            readme_path.write_text(render_category_readme(team_dir, category_dir), encoding="utf-8")
            print(f"Wrote {readme_path.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
