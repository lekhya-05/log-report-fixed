# Log Report Task

Analyze an Apache-style access log and produce a JSON summary report.

## Task

Read `/app/access.log` and write `/app/report.json` containing:

- `total_requests`: total log entries (`6` for the supplied input)
- `unique_ips`: distinct client IP addresses (`3` for the supplied input)
- `top_path`: most-requested path (`"/index.html"` for the supplied input)

## Layout

- `task.toml` — Harbor task configuration
- `instruction.md` — agent-facing task instructions
- `environment/` — Docker image and input access log
- `solution/` — reference solution
- `tests/` — pytest verifier

## Verification

The environment image includes pytest. Run:

```bash
pytest /tests/test_outputs.py
```

The verifier checks that the report exists and that its request count, distinct-IP count, and most-requested path match the supplied log.

## Evidence

The reference solution passes all four verifier tests and receives reward `1`. A no-op solution and a solution that reports `total_requests` as `0` both receive reward `0`.
