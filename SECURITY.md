# Security Policy

## Supported versions

| Version | Supported |
| --- | --- |
| 1.x | Yes |

## Reporting a vulnerability

Do not open a public issue for security problems.

Email **anuj@ciagotech.com** with:

- what you found and where (file, command, generated output),
- steps to reproduce,
- impact you believe it has.

You will get an acknowledgement within 72 hours. Fixes are released
as a patch version with a changelog entry crediting the reporter
unless you ask not to be named.

## Scope notes

This harness is local tooling: the composer and verifier use only the
Python standard library, make no network calls, and generate
self-contained SVG with no scripts, raster embeds, or external
references (enforced by the verify gates). Reports about generated
SVG containing active content, path traversal in the CLIs, or
credential leakage in scripts are in scope.
