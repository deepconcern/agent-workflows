# Stack: Cloud Agent Sessions

Tips for agents running in a sandboxed cloud container (such as Claude Code on the web) rather than on the maintainer's machine.

- **Preserve authorized work before stopping, transferring or discarding context.** Cloud containers may be reclaimed; commit and push authorized task changes to the working branch and verify that the remote state is recoverable. Never commit unrelated user changes, expose secrets, push to the default branch or rewrite reviewed history. Follow the context lifecycle in [feature delivery](../workflows/feature-delivery.md) for decisions, progress, blockers and validation that need to survive. If safe preservation fails, identify what remains at risk and do not recommend discarding the session.
- **Docker may need starting.** If integration tests need Docker and it isn't running, start the daemon (`dockerd &`) first.
- **Tools may be missing.** Install pinned versions that match the repository (for example a code generator whose version appears in the generated file headers) rather than the latest.
- **Prefer environment variables to `.env` files** for local services in the sandbox, and never commit either.
- **Preinstalled browsers may not match the project's Playwright pin.** Point a temporary config at the preinstalled browser's `executablePath` instead of downloading another, and delete the temporary config before committing.
- **Corporate or sandbox proxies can break builds inside containers** (for example TLS errors in `docker build`). Work around them in the sandbox, never by changing the project's Dockerfiles or disabling TLS verification.
- **Say what you couldn't run.** If a check can't run in the sandbox, say so in the PR rather than claiming it passed.
- **PRs may open under the maintainer's account.** GitHub then rejects a review request to them; assign them instead.
