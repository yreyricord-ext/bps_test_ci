# Security Policy

<!-- SPDX-License-Identifier: MIT -->

## Supported versions

| Version | Supported |
|---------|-----------|
| 4.4.x | Yes |
| < 4.4.0 | No — internal pre-release only |

## Reporting a vulnerability

**Do NOT open a public GitHub issue for security vulnerabilities.**

Report security issues privately to:

**security-contact@biomass-disc.info**

Please include:

- A description of the vulnerability and its potential impact.
- Steps to reproduce.
- Affected version(s).
- Any suggested mitigations.

## Response timeline

| Step | Timeline |
|------|----------|
| Acknowledgement | Within **5 working days** |
| Initial assessment | Within **15 working days** |
| Fix or mitigation plan | Communicated confidentially to reporter |
| Public disclosure | After fix is released (coordinated with reporter) |

## Embargo policy

Vulnerabilities are kept confidential until a fix is available.  The embargo
period is typically 90 days.  Critical vulnerabilities may be disclosed sooner
if a public patch is available.

## CVE and advisories

Confirmed vulnerabilities will be reported as GitHub Security Advisories
and, where appropriate, as CVE entries via the
[GitHub Advisory Database](https://github.com/advisories).

## Security scanning in CI

The CI pipeline (`ci.yml`) runs:

- `bandit` — static analysis for common Python security issues.
- `detect-secrets` — prevents secrets and credentials from being committed.
- No `*.bak` files or large binary artefacts (checked in CI).

Security scan reports are **not** published publicly as CI artefacts
(REQ-GOV-03).

## Contact

For non-security questions, use the
[public issue tracker](https://github.com/biomass-disc/bps/issues).
