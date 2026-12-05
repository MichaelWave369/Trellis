# PhiOS Convergence — initial App Center profile

The initial owner-selected fleet is presented as nine ordered collections and an **All Φ Convergence selections** filter in App Center. This is a packaging intake queue, not an install plan.

- 77 current public, non-archived repositories classified on 2026-12-05.
- 30 selected public repositories supplement the older bundled snapshot. This is not a new complete public-account crawl.
- Nonpublic selections are intentionally not named here; a separately authorized local/private workspace must handle them.
- All selected entries remain `phi_repo / review_required`; refresh retains the editorial categories for returned public names, removes absent public entries, and preserves archived-review status. No new source types or installer routes are added.
- PhiOS is the system substrate, not a package installed onto itself. Trellis wraps staged application payloads; pacman and the existing PhiOS image/update boundary retain OS ownership.

## Intake order

1. Boot the existing qualified PhiOS development candidate on a disposable UEFI VM. Verify the exact artifact and guest lifecycle. Do not attach host disks.
2. Build Trellis from a reviewed source revision; seed a fresh profile, install a real bundled fixture, verify receipts, remove, and test repair. Build or package only the pinned source/payload approved for this VM.
3. Bring up a single local model access path and test it with explicit user prompts. Prefer a restricted authenticated host inference bridge initially; cloud providers are optional.
4. Package PhiMadaPrime, ThinkTank, PhiBot and Agentora separately, then verify interfaces, approvals, cold restart and one bounded non-destructive task.
5. Qualify the remaining reviewed collections incrementally. A public repo link, green CI, or curated category does not authorize package installation.

Per application, bind source revision, license, runtime dependencies, local payload digest, launch and shutdown procedure, data paths and permissions, verification and uninstall evidence before admission. Verify package behavior in the disposable VM. Never promote private or unqualified entries into the public native registry.

Current source candidate: PhiOS main `883a97a1797ab05ccfda866a2872a9a548a5eca6`, qualification run [47195561380](https://github.com/MichaelWave369/PhiOS/actions/runs/47195561380), historical observation as of 2026-12-05. The fixture-free artifact expires on December 10; it is unsigned experimental media, not a supported OS release. No WaveLab installation is asserted.

## Scope

This change is categorization and review only. It does not modify CLI install eligibility, platform detection, bridge authorization, native registry specs, OS updates or physical boot configuration. The next increment is an exact-payload Trellis package pilot in the installed VM.
