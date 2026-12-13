<!-- Optional CASD block for projects that operate servers or other infrastructure. Copy it below the CASD section of AGENTS.md. -->

### Infrastructure guardrails

- Pin every dependency, image and tool to an exact version. Linters are the exception: they only report and never change behavior, so they may follow their latest release, and a newer one can find real defects. When an upgrade reports new findings, fix them, or record why not, in the change that meets them.
- Run the project's infrastructure gate before every commit that touches infrastructure.
- Preview every production change with a check-and-diff run before applying it.
- Ask the developer before any command that touches a real server, even a read-only one.
- Ask before adding a tool, image, paid service or open port, or relaxing any hardening.
- Never create accounts or buy services; the developer does that.
- Never commit secrets or their passwords in plain text, and never print them.

<!-- End of CASD infrastructure guardrails. -->
