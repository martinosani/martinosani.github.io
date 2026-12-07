---
# Copy to _advisories/<vendor>-<product>-<short-name>.md   (the file name becomes the URL)
# e.g. _advisories/mailenable-rce-webmail.md  ->  https://martinosani.it/advisories/mailenable-rce-webmail/
# Delete any field you don't need; empty fields are simply not shown.
title: "Product X: Remote Code Execution via ..."
description: "One sentence shown in the advisories list and in search/social previews."
date: 2026-12-07
advisory_id: MS-2026-001            # your own ID, optional
cve: [CVE-2026-00000]               # list; may contain several IDs, or remove if none assigned
vendor: Vendor Name
product: Product Name
affected: "<= 1.2.3"
fixed: "1.2.4"
vuln_type: Remote Code Execution
cwe: CWE-94
severity: Critical                  # Critical | High | Medium | Low
cvss: 9.8
cvss_vector: "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H"
---

## Summary

Two or three sentences: what the bug is, who can trigger it, what they get.

## Details

Root cause, with the relevant function names and addresses / file paths.

```c
// code, decompilation or disassembly
```

## Proof of concept

Steps to reproduce, or a link to the PoC repository.

## Impact

## Remediation

Upgrade to version X. Workarounds, if any.

## Disclosure timeline

| Date       | Event                                   |
|------------|-----------------------------------------|
| 2026-01-01 | Reported to vendor                      |
| 2026-01-05 | Vendor acknowledged                     |
| 2026-03-01 | Fix released in version X               |
| 2026-03-15 | Advisory published                      |

## References

- Vendor advisory: <https://example.com>
