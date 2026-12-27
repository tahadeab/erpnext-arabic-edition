# Security Policy

## Supported Versions

Security fixes are applied to the latest code on the `main` branch.

## Reporting a Vulnerability

Please **do not** report security vulnerabilities through public GitHub issues.

Instead, use GitHub's private vulnerability reporting for this repository:

- https://github.com/tahadeab/erpnext-arabic-edition/security/advisories/new

Please include a description of the issue, steps to reproduce it, how it affects an ERPNext deployment, and any relevant logs or screenshots. You can expect an initial response within a few days.

## Scope and notes

- This repository is an **overlay kit** applied on top of [frappe/erpnext](https://github.com/frappe/erpnext). Vulnerabilities in ERPNext/Frappe itself should be reported to the upstream project according to its security policy.
- Payment gateway credentials (Moyasar / Tap API keys) must be stored in ERPNext site configuration or environment variables — never committed to this repository or written into installer scripts.
- The Windows installer and Docker setup files are development/documentation helpers; review the configuration before exposing an instance to the public internet.
