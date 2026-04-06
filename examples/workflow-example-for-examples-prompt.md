# Workflow Example: Research and Plan 40 Requirements

This document captures a complete example of the research-and-plan workflow for writing
40 requirements across 4 category directories.

## Context

- **Student:** jesus@smu.edu
- **Categories owned:** 10-network-security (SEC) and 11-out-of-band-management (OOB)
- **Teams:** Inferencing and Training
- **Directories:**
  - `teams/inferencing/10-network-security/`
  - `teams/inferencing/11-out-of-band-management/`
  - `teams/training/10-network-security/`
  - `teams/training/11-out-of-band-management/`

---

## Step 1: Research All 4 Categories

Research was conducted using `/research-category` for each category, supplemented by
web searches to verify specific technical thresholds.

### Security Research Findings

| Topic | Key Threshold | Source |
|-------|---------------|--------|
| MACsec (IEEE 802.1AE) at 400G/800G | Line-rate achievable, ~100-200 ns overhead per hop, GCM-AES-256, 32-byte frame overhead | IEEE 802.1AEcg-2017 |
| Zero Trust | NIST SP 800-207: Policy Engine + Policy Administrator + Policy Enforcement Point | NIST SP 800-207 (Aug 2020) |
| TACACS+ | RFC 8907 (Sep 2020), per-command authorization; RFC 9887 (Dec 2025) adds TLS 1.3 transport | IETF |
| RADIUS | RFC 2865 (authentication), RFC 2866 (accounting) | IETF |
| TLS Certificate Rotation | Industry: 398-day max; CA/B Forum mandate: 47-day max by Mar 2029; best practice: 90 days | CA/Browser Forum, NIST SP 800-57 |
| ACL/TCAM Scale | 4K-18K entries standard; 128K-262K in high-capacity modes; IPv6 ACE = 2 TCAM entries | Switch ASIC datasheets |
| SIEM Logging at 20K Nodes | ~5 EPS steady-state per device = 100K EPS baseline; plan for 500K+ EPS peak (~4.3 TB/day) | Industry rule of thumb |
| DPU/SmartNIC Security Offload | 400 Gbps inline encryption and firewalling on current-gen DPUs | Vendor datasheets |
| Firmware Integrity | NIST SP 800-193 (May 2018): protection, detection, recovery; OCP S.A.F.E. (Oct 2023) | NIST, OCP |
| 802.1X at Scale | IEEE 802.1X-2020; primarily for OOB management ports in AI clusters | IEEE |
| PSP Security Protocol | Google open-sourced 2022; UDP-encapsulated, per-connection keying; Linux 6.18 kernel support | Google, Linux kernel |
| IPsec Offload | RFC 4301/4303; 400 Gbps line-rate offload on current DPUs | IETF, vendor datasheets |

### OOB Management Research Findings

| Topic | Key Threshold | Source |
|-------|---------------|--------|
| Redfish API | DMTF DSP0266 v1.23.1 (Dec 2025); SSE eventing preferred over polling at scale | DMTF |
| Console Server Density | 48-port (1U) standard; 96-port (1U) best-in-class; 115200 baud | ZPE, Opengear |
| OOB Bandwidth | 1 GbE per BMC port standard; 10 GbE for management spine uplinks | NVIDIA SuperPOD reference |
| Zero-Touch Provisioning | iPXE + HTTPS preferred; UEFI HTTP Boot (UEFI 2.5+) eliminates TFTP | UEFI Spec |
| BMC Firmware Update at Scale | 10-15 min per node; 50-200 concurrent via Redfish SimpleUpdate; 20K nodes in ~17-33 hours | DMTF, operational data |
| OOB Availability Target | 99.99% (52.6 min/year); requires redundant leaf-spine and dual-homed switches | Industry standard |
| DHCP/DNS Scale | ISC Kea handles 20K+ leases; hot-standby HA; ~25K DNS records is trivial | ISC Kea docs |
| OpenBMC | OCP-recommended; OCP DC-SCM 2.1 standardizes BMC module hardware | OCP, Linux Foundation |
| SOL vs SSH | SSH-based console preferred (encrypted, scriptable); SOL as fallback only | Best practice |
| Management VRF | RFC 8040 (RESTCONF); physical separation preferred over logical at this scale | IETF, OCP |

### Duplicate Check Results

75 existing requirements were reviewed. No existing requirements cover network security
or OOB management topics. Related but distinct requirements:

- REQ-TRN-GPU-002: Backend and Frontend Network Separation for Training
- REQ-TRN-IP-007: Address Space Separation Across Network Domains
- REQ-INF-RT-002: EVPN-VXLAN Overlay with MAC-VRF Support for Multi-Tenant Inference

---

## Step 2: 40-Requirement Plan

### Category 1: Inferencing — Network Security (REQ-INF-SEC-001 to 010)

*Focus: multi-tenant isolation, access control for serving endpoints, low-latency security processing*

| # | REQ-ID | Title | Key Threshold | Keyword |
|---|--------|-------|---------------|---------|
| 1 | REQ-INF-SEC-001 | MACsec Line-Rate Encryption for Inferencing Fabric Links | GCM-AES-256 at 400G/800G, ≤200 ns latency overhead per hop | SHALL |
| 2 | REQ-INF-SEC-002 | East-West Microsegmentation Policy Enforcement | DPU/SmartNIC-enforced L3/L4 filtering at 400 Gbps line rate per node | SHALL |
| 3 | REQ-INF-SEC-003 | Zero-Trust Network Architecture Compliance | NIST SP 800-207 with Policy Engine, Policy Administrator, Policy Enforcement Point | SHALL |
| 4 | REQ-INF-SEC-004 | Centralized AAA for Network Device Access | TACACS+ (RFC 8907) with per-command authorization, TLS 1.3 transport (RFC 9887) | SHALL |
| 5 | REQ-INF-SEC-005 | Multi-Tenant Data-Plane Isolation | VXLAN VNI + VRF per tenant with ACL enforcement, no cross-tenant leakage | SHALL |
| 6 | REQ-INF-SEC-006 | Automated TLS Certificate Lifecycle Management | Automated rotation ≤90 days, ACME or equivalent protocol | SHOULD |
| 7 | REQ-INF-SEC-007 | Centralized Security Event Logging and SIEM Integration | ≥500,000 EPS peak ingestion, ≤30-second log delivery latency | SHALL |
| 8 | REQ-INF-SEC-008 | Network Device Firmware Integrity Verification | NIST SP 800-193 hardware root of trust, secure boot chain, runtime integrity checks | SHALL |
| 9 | REQ-INF-SEC-009 | ACL and TCAM Scale for Tenant Policy Enforcement | ≥16,000 ACL entries per switch, IPv4 and IPv6 | SHALL |
| 10 | REQ-INF-SEC-010 | Frontend Network Data-in-Transit Encryption | IPsec or PSP with DPU hardware offload at 400 Gbps per node | SHOULD |

### Category 2: Training — Network Security (REQ-TRN-SEC-001 to 010)

*Focus: protecting long-running jobs, checkpoint integrity, researcher/job-domain isolation*

| # | REQ-ID | Title | Key Threshold | Keyword |
|---|--------|-------|---------------|---------|
| 1 | REQ-TRN-SEC-001 | MACsec Line-Rate Encryption for Training Backend Fabric | GCM-AES-256 at 400G/800G, ≤200 ns latency overhead per hop | SHALL |
| 2 | REQ-TRN-SEC-002 | Job-Domain Microsegmentation for Training Workloads | DPU-enforced per-job isolation at 400 Gbps, preventing cross-job traffic leakage | SHALL |
| 3 | REQ-TRN-SEC-003 | Zero-Trust Architecture for Training Infrastructure | NIST SP 800-207, per-session authentication for all training job network flows | SHALL |
| 4 | REQ-TRN-SEC-004 | Centralized AAA with Per-Command Authorization | TACACS+ (RFC 8907) with TLS 1.3 (RFC 9887), per-command audit trail | SHALL |
| 5 | REQ-TRN-SEC-005 | Researcher and Job Isolation Boundaries | VRF + VXLAN VNI per research group/job, no implicit inter-job trust | SHALL |
| 6 | REQ-TRN-SEC-006 | Automated TLS Certificate Lifecycle Management | ≤90-day rotation, automated renewal, certificate revocation within 4 hours | SHOULD |
| 7 | REQ-TRN-SEC-007 | Security Event Logging for Training Operations | ≥500,000 EPS peak, correlation of security events with training job IDs | SHALL |
| 8 | REQ-TRN-SEC-008 | Network Firmware Integrity and Secure Boot | NIST SP 800-193, OCP S.A.F.E. assessment, cryptographic firmware signing | SHALL |
| 9 | REQ-TRN-SEC-009 | ACL Capacity for Job-Level Policy Enforcement | ≥16,000 ACL entries per switch, dynamic per-job ACL provisioning | SHALL |
| 10 | REQ-TRN-SEC-010 | Checkpoint and Model Data Integrity Protection | Cryptographic integrity verification for checkpoint traffic, DPU-offloaded | SHOULD |

### Category 3: Inferencing — Out-of-Band Management (REQ-INF-OOB-001 to 010)

*Focus: always-on service operations, low-latency management response for production serving*

| # | REQ-ID | Title | Key Threshold | Keyword |
|---|--------|-------|---------------|---------|
| 1 | REQ-INF-OOB-001 | Physical Separation of Management Network | Dedicated management NICs, switches, and cabling with no data-plane connectivity | SHALL |
| 2 | REQ-INF-OOB-002 | Redfish API for BMC Lifecycle Management | DMTF DSP0266 v1.20+, SSE eventing, firmware update, power control, sensor telemetry | SHALL |
| 3 | REQ-INF-OOB-003 | Console Server Port Density and Serial Access | ≥48 ports per 1U, 115200 baud, coverage of 100% of network devices and GPU compute nodes | SHALL |
| 4 | REQ-INF-OOB-004 | OOB Management Network Availability | ≥99.99% uptime, redundant leaf-spine topology, dual-homed management switches | SHALL |
| 5 | REQ-INF-OOB-005 | Zero-Touch Provisioning via OOB Network | iPXE or UEFI HTTP Boot over HTTPS, DHCP-based automated onboarding | SHALL |
| 6 | REQ-INF-OOB-006 | Management Network Bandwidth per Node | 1 GbE per BMC port, 10 GbE uplinks from management ToR to management spine | SHALL |
| 7 | REQ-INF-OOB-007 | OOB Access Security Controls | MFA for all OOB access, bastion/jump host, no direct internet exposure of BMC ports | SHALL |
| 8 | REQ-INF-OOB-008 | DHCP and DNS Infrastructure Scale | Support ≥25,000 concurrent leases, redundant hot-standby DHCP, forward/reverse DNS for all endpoints | SHALL |
| 9 | REQ-INF-OOB-009 | Parallel BMC Firmware Update Capability | ≥100 concurrent Redfish SimpleUpdate operations, full cluster update ≤36 hours | SHOULD |
| 10 | REQ-INF-OOB-010 | Management Network Monitoring and Alerting | OOB-path telemetry export, alerting on management link failures within 60 seconds | SHOULD |

### Category 4: Training — Out-of-Band Management (REQ-TRN-OOB-001 to 010)

*Focus: lifecycle control at 20K-node scale, supporting long-running training jobs without disruption*

| # | REQ-ID | Title | Key Threshold | Keyword |
|---|--------|-------|---------------|---------|
| 1 | REQ-TRN-OOB-001 | Physical Separation of Management Network from Training Fabric | Dedicated management NICs, switches, cabling; management network operates during data-plane failure | SHALL |
| 2 | REQ-TRN-OOB-002 | Redfish API for BMC Lifecycle Management | DMTF DSP0266 v1.20+, SSE event subscriptions, no legacy IPMI polling for routine operations | SHALL |
| 3 | REQ-TRN-OOB-003 | Console Server Coverage for Training Infrastructure | ≥48 ports per 1U, 100% serial access to all switches and GPU compute nodes | SHALL |
| 4 | REQ-TRN-OOB-004 | OOB Management Network Availability | ≥99.99% uptime, independent of training fabric state, redundant management leaf-spine | SHALL |
| 5 | REQ-TRN-OOB-005 | Zero-Touch Provisioning for Training Nodes | iPXE or UEFI HTTP Boot, HTTPS transport, automated node commissioning ≤15 min per node | SHALL |
| 6 | REQ-TRN-OOB-006 | Management Network Bandwidth and Topology | 1 GbE per BMC, 10 GbE management spine uplinks, dedicated management leaf-spine fabric | SHALL |
| 7 | REQ-TRN-OOB-007 | OOB Access Authentication and Authorization | MFA required, SSH public-key auth, bastion host, management VRF isolation, full audit logging | SHALL |
| 8 | REQ-TRN-OOB-008 | DHCP and DNS Scale for Training Cluster | ≥25,000 concurrent DHCP leases, hot-standby HA, forward/reverse DNS for all BMC and management endpoints | SHALL |
| 9 | REQ-TRN-OOB-009 | Non-Disruptive BMC Firmware Update at Scale | Rolling updates with ≥100 concurrent operations, no impact to running training jobs | SHOULD |
| 10 | REQ-TRN-OOB-010 | Emergency Recovery via Out-of-Band Network | Full node power cycle, console access, and OS re-provisioning achievable solely via OOB during data-plane outage | SHALL |

---

## Training vs. Inferencing Differentiation Summary

| Aspect | Inferencing | Training |
|--------|------------|----------|
| **Security isolation** | Multi-tenant, per-tenant VNI/VRF | Per-job/per-researcher domains |
| **Encryption focus** | Frontend network IPsec/PSP for API traffic | Backend MACsec + checkpoint integrity |
| **Logging correlation** | Tenant ID + API request tracing | Training job ID + checkpoint events |
| **OOB priority** | Always-on serving availability | Non-disruptive to long-running jobs |
| **ZTP focus** | Fast node replacement for serving SLA | Bulk commissioning of training nodes |
| **Emergency recovery** | Rapid service restoration | Preserve job state, avoid checkpoint loss |

## No Duplicates Confirmed

75 existing requirements were reviewed. None cover network security or OOB management
topics. Related but distinct requirements exist in other categories (GPU interconnect,
IP addressing, routing) that may be cross-referenced as dependencies.
