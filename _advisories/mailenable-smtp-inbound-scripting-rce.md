---
title: "MailEnable: unauthenticated remote code execution in SMTP inbound scripting"
description: "An unauthenticated remote code execution vulnerability in MailEnable's SMTP inbound scripting, fixed in MailEnable 10.63."
date: 2026-12-07
cve_status: Pending
vendor: MailEnable
product: MailEnable Standard (SMTP inbound scripting)
affected: "Versions before 10.63"
fixed: "10.63 (December 3, 2026)"
vuln_type: Unauthenticated remote code execution
disclosure: Coordinated
---

## Summary

I found and reported an unauthenticated remote code execution (RCE) vulnerability in the SMTP
inbound scripting feature of MailEnable. MailEnable fixed it in version 10.63, released on
December 3, 2026, and credited the report in its release notes.

A CVE ID has been requested and is pending.

## Remediation

Upgrade MailEnable to version 10.63 or later.

## Technical details

The full technical write-up, covering root cause, exploitation and affected configurations, is in the blog post
[One byte before the quote: unauthenticated RCE in MailEnable's SMTP inbound scripting](/blog/mailenable-one-byte-before-the-quote/).

## Disclosure timeline

| Date       | Event                                                        |
|------------|--------------------------------------------------------------|
| 2026-11-07 | Vendor notification                                          |
| 2026-12-03 | MailEnable 10.63 released with the fix, crediting the report |
| 2026-12-07 | Advisory published                                           |
| 2026-12-15 | Technical details published                                  |

## References

- [MailEnable Standard release notes](https://www.mailenable.com/Standard-ReleaseNotes.txt), version 10.63:
  "Thanks to Martino Sani for discovering and responsibly reporting an unauthenticated remote
  code execution (RCE) vulnerability in SMTP inbound scripting".
