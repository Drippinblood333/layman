# Installable release preparation · 2026-12-29

**Recommendation for the owner** — Start with a GitHub prerelease of
`v1.0.0-rc.1` for 5–10 invited testers. Approval is pending. The existing
[CI workflow](../.github/workflows/ci.yml) publishes to GitHub only after
`release-assets` succeeds on a `v1.0.0-rc.*` or `v1.0.0` tag. Use the
[exact candidate version](INSTALL.md) for testing because `latest` skips prereleases.

## Evidence so far

On 2026-12-29 the PM built the `layman-codex` 1.0.0 wheel and sdist locally,
installed into a clean virtual environment and verified `layman --help` and
`layman doctor`. Doctor exited 0 with the expected missing API key and offline
status. This covers local packaging and CLI startup only.

## Open gates

- [ ] Before tagging, complete the [release procedure](RELEASE.md) checks for
  model IDs and pricing, tests and routing matrix, lint and security, Plus
  calibration, clean platform installs and recovery, plugin and archive audits,
  licenses, SBOM, checksums and privacy scans. Review the Dependabot alert for
  the Pillow dev dependency and test any proposed fix before changing the pin.
- [ ] Obtain explicit owner approval for the GitHub candidate. Record its commit,
  artifact hashes and versions for the trial.
- [ ] Run [user acceptance](USER_ACCEPTANCE.md) on that exact build with 5–10
  invited users. First-use observation, paired tasks and blinded human quality
  scoring (0–5) have **not been conducted**. Report failures, withdrawals,
  missing data and safety incidents alongside successes.
- [ ] Resolve and retest every P0/P1, rerun all gates after fixes and obtain
  separate owner approval for stable `v1.0.0`. Acceptance does not replace
  the benchmark gates for quality or savings claims.

## Optional second step · PyPI

The PM's 2026-12-29 lookup returned HTTP 404 for `layman-codex`. It appears
available, with no reservation or guarantee. The name `layman` is taken.

- [ ] Owner decides whether to distribute on PyPI and whether to publish an RC.
  The package version remains `1.0.0`. For a PyPI RC, approve a change to
  PEP 440 `1.0.0rc1` and rebuild and retest before uploading. A GitHub tag
  alone leaves the package version unchanged.
- [ ] Owner sets up a PyPI account and Trusted Publishing for the repository
  and a dedicated publishing workflow. There is currently no PyPI publish job.
- [ ] After the chosen version is live, verify a clean install and both CLI
  entry points. Then switch the README install block to a tested pipx or uvx
  one-liner using `layman-codex`, pinning the exact version for an RC.
