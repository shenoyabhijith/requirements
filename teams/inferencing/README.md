# Inferencing Team Requirements

**Focus:** Network infrastructure requirements for real-time AI inference serving
at 150,000+ GPU scale.

## Key Considerations for Inferencing Networks

- **Low latency** is critical — inference serving has strict SLA requirements
- **High throughput** for concurrent model serving across thousands of GPUs
- **Predictable performance** — tail latency matters for user-facing applications
- **Efficient load balancing** to distribute inference requests across GPU pools
- **Model parallelism** networking for large models that span multiple GPUs
- **Batch inference** may tolerate slightly higher latency but needs sustained bandwidth

## Student Assignments

| Student | Categories | Directories |
|---------|-----------|-------------|
| Student 1 | TBD | TBD |
| Student 2 | TBD | TBD |
| Student 3 | TBD | TBD |
| Student 4 | TBD | TBD |

## File Naming

All files must follow: `REQ-INF-{CAT}-{NNN}.md`

Example: `REQ-INF-SF-001.md` (Inferencing, Switching Fabric, requirement #001)
