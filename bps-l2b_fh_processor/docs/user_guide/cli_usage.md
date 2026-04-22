# CLI Usage

<!-- SPDX-License-Identifier: MIT -->

## Synopsis

```
bps_l2b_fh_processor --job-order <PATH> --working-dir <PATH>
```

## Options

| Option | Type | Required | Description |
|--------|------|----------|-------------|
| `--job-order` | Path | Yes | Absolute path to the job order XML file |
| `--working-dir` | Path | Yes | Absolute path to the working directory |
| `--help` | — | No | Show help and exit |

Both `--job-order` and `--working-dir` must be **absolute paths**.

## Exit codes

| Code | Meaning |
|------|---------|
| 0 | Processing completed successfully |
| 128 | Abnormal termination — check the processor log for details |

## Minimal example

```bash
bps_l2b_fh_processor \
  --job-order /data/job_orders/L2B_FH_job_order.xml \
  --working-dir /tmp/fh_work
```

## Logging

Log output is written to stdout/stderr.  The log level is controlled by the
`<Stdout_Log_Level>` and `<Stderr_Log_Level>` elements in the processor
configuration section of the job order.

Supported levels (case-insensitive): `DEBUG`, `INFO`, `WARNING`, `ERROR`.
