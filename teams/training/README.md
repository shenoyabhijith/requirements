# Training Team Requirements

**Focus:** Network infrastructure requirements for large-scale distributed
generative LLM training at 150,000+ GPU scale.

## Key Considerations for Training Networks

- **Lossless transport** is especially important — collective operations cannot tolerate packet loss
- **Maximum bisection bandwidth** — all-reduce operations require full fabric throughput
- **RDMA support** (RoCEv2) for GPU-direct communication
- **Congestion management** — PFC, ECN, and advanced buffer management are essential
- **Scale-out topology** — fat-tree or rail-optimized designs for 150K+ GPUs
- **Job completion time (JCT)** is the primary performance metric
- **Checkpoint/restart networking** — fast access to distributed storage for model checkpoints
- **Multi-tenancy** — supporting multiple concurrent training jobs

## Student Assignments

| Student | Categories | Directories |
|---------|-----------|-------------|
| Student 1 | TBD | TBD |
| Student 2 | TBD | TBD |
| Student 3 | TBD | TBD |
| Student 4 | TBD | TBD |

Update this table once the training team agrees on category ownership. Keep
categories grouped so students own directories instead of individual files.

## Working Rules

- Work only in your assigned category directories
- Read the local category README, such as [01-network-topology/README.md](./01-network-topology/README.md), before drafting requirements there
- Cross-check with the inferencing team on shared physical and validation topics
- Use training-specific metrics such as job completion time, GPU utilization, all-reduce behavior, and checkpoint performance when they are relevant

## File Naming

All files must follow: `REQ-TRN-{CAT}-{NNN}.md`

Example: `REQ-TRN-RDMA-001.md` (Training, RDMA Transport, requirement #001)
