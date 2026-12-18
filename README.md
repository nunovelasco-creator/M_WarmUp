# M_WarmUp

<!-- M-PROJECT-UPDATE:BEGIN -->
<img src="apps/warmup/icon.png" alt="M_WarmUp launcher icon" width="144" />

## Latest project update — 2026-12-18

The original Warm-Up functionality is preserved. The approved HD artwork was qualified as source package 1.12.16; central version 1.12.17 uses the native-size launcher.

[Approved HD icon master](https://github.com/nunovelasco-creator/M_STORE/blob/main/branding/hd-352/M_WarmUp.png) · [Source history](https://github.com/nunovelasco-creator/M_WarmUp/commits/main) · [Releases](https://github.com/nunovelasco-creator/M_WarmUp/releases)
<!-- M-PROJECT-UPDATE:END -->


<!-- M-DISTRIBUTION:BEGIN -->
## M_STORE distribution

**Status checked on 2026-12-18:** **M_WarmUp 1.12.17** is present in the central catalog (installation ID `warmup`). Available in catalog. The central package version may differ from the source release; catalog inclusion does not itself establish physical validation.

[Current catalog](https://github.com/nunovelasco-creator/M_STORE/blob/main/catalog.json) · [Sync status](https://github.com/nunovelasco-creator/M_STORE/blob/main/status.json) · [Integration policy](https://github.com/nunovelasco-creator/M_STORE/blob/main/UPSTREAM_POLICY.md)

The live catalog takes precedence over this dated snapshot.
<!-- M-DISTRIBUTION:END -->

<!-- M-DOCS:BEGIN -->
## Current status

> Automatically generated from source, releases and catalog. This does not imply physical MGU validation. The descriptive sections below preserve project history.

- **Latest change on main:** [016fe640](https://github.com/nunovelasco-creator/M_WarmUp/commit/016fe6408dea884eb4f31e88e69aa52b6e677413) — 2026-12-18
- **Code and history:** [Commits](https://github.com/nunovelasco-creator/M_WarmUp/commits/main) · [Releases](https://github.com/nunovelasco-creator/M_WarmUp/releases) · [Tests / Actions](https://github.com/nunovelasco-creator/M_WarmUp/actions)
- **Recorded upstream baseline:** [24afb646](https://github.com/cauliflowermossgrape/idrive7-apps/commit/24afb6465027f4b4cb342251ae7ae306c8643086)

### Source versions

| Component | Version | Source |
|---|---|---|
| M&#95;WarmUp | 1.12.16 | [Manifest](https://github.com/nunovelasco-creator/M_WarmUp/blob/main/apps/warmup/app.json) |

### Recent releases

- [v1.12.16](https://github.com/nunovelasco-creator/M_WarmUp/releases/tag/v1.12.16) — 2026-12-17
- [v1.12.15](https://github.com/nunovelasco-creator/M_WarmUp/releases/tag/v1.12.15) — 2026-12-17
- [v1.12.14](https://github.com/nunovelasco-creator/M_WarmUp/releases/tag/v1.12.14) — 2026-12-17
- [Installation catalog](https://github.com/nunovelasco-creator/M_WarmUp/releases/tag/catalog)
- [See versions actually available in M_STORE](https://github.com/nunovelasco-creator/M_STORE#current-status)

### Recent changes

- [016fe640](https://github.com/nunovelasco-creator/M_WarmUp/commit/016fe6408dea884eb4f31e88e69aa52b6e677413) · 2026-12-18 — docs: refresh project status and show approved app artwork
- [e1df9e65](https://github.com/nunovelasco-creator/M_WarmUp/commit/e1df9e65568c85c0f9658189a91d567711fcb712) · 2026-12-18 — docs: mirror original application documentation
- [09df03b0](https://github.com/nunovelasco-creator/M_WarmUp/commit/09df03b0a44081581ceb916a438252aac10a7866) · 2026-12-17 — docs: mirror original application documentation
- [a142f2a9](https://github.com/nunovelasco-creator/M_WarmUp/commit/a142f2a97e6ff8f87d2ceb5ca65e7587851e76b6) · 2026-12-17 — Qualify approved HD icon as new immutable 1.12.16 package
- [899dcf32](https://github.com/nunovelasco-creator/M_WarmUp/commit/899dcf32ad29afad87c89193e382a410dac16d14) · 2026-12-17 — Preserve HD icon integrity in packaging and qualification
- [98bf1b81](https://github.com/nunovelasco-creator/M_WarmUp/commit/98bf1b815b163f26a399f570e11011f7159f6c95) · 2026-12-17 — Integrate approved M&#95;STORE HD 352px launcher icon
- [0ef57348](https://github.com/nunovelasco-creator/M_WarmUp/commit/0ef573488c6bbd65c8574a10a88ec4c6d4e9f2e8) · 2026-12-17 — docs: mirror original application documentation
- [ecef51e3](https://github.com/nunovelasco-creator/M_WarmUp/commit/ecef51e3bae16f0dce4f31e1bca29680ea9e5784) · 2026-12-17 — Apply user-approved premium M&#95;WarmUp launcher icon &#40;1.12.15&#41;

<!-- M-DOCS:END -->

<!-- M-UPSTREAM-DOCS:BEGIN -->
## M_WarmUp — adaptation of the original project

**Upstream:** [cauliflowermossgrape/idrive7-apps](https://github.com/cauliflowermossgrape/idrive7-apps) · [accepted baseline 24afb6465027](https://github.com/cauliflowermossgrape/idrive7-apps/commit/24afb6465027f4b4cb342251ae7ae306c8643086)

**M-specific changes:** Custom name, icon and distribution version. Original JavaScript remains intact.

**Installing the M edition:** [M_STORE](https://github.com/nunovelasco-creator/M_STORE#current-status). Do not install the original edition with the same ID at the same time.

### Original description and screenshots

> Original screenshots and instructions describe the upstream project; they do not establish identical M layouts or physical validation.

- **Warm-Up** — Oil and coolant gauges and a warm-up calculator: minutes and clock time until oil and coolant reach working temperature, from the measured warm-up rate (typical rates until enough is measured, "engine off" when a hybrid drives electric), projected on a temperature trend graph. A safe rev limit that rises with oil temperature (from the cold limit to the redline; both on Auto follow the *Engine* setting: diesel 3000 to 5000 rpm, petrol 3500 to 7000), and a turbo cool-down countdown after hard driving (high rpm or high power: 30 s to 3 min of gentle driving, depending on how long you drove hard).

![Original warmup screenshot](https://raw.githubusercontent.com/cauliflowermossgrape/idrive7-apps/24afb6465027f4b4cb342251ae7ae306c8643086/docs/media/warmup.gif)

[Full original documentation and instructions](docs/upstream/README.md) · [Original license](docs/upstream/LICENSE.original)
[Latest original documentation — not necessarily integrated](docs/upstream/LATEST-ORIGINAL.md)

<!-- M-UPSTREAM-DOCS:END -->

![M_WarmUp](branding/icon.png)

Adaptation of [Warm-Up](https://github.com/cauliflowermossgrape/idrive7-apps/tree/24afb6465027f4b4cb342251ae7ae306c8643086/apps/warmup), MIT license. Initial M version 1.12.14, based on original 1.12.13. Only the name, icon and distribution version were adapted; original JavaScript preserved. Installation ID: `warmup`. Do not install alongside the original app.

- Oil, coolant and gearbox temperatures; warm-up estimates, RPM recommendations, turbo cool-down, cold starts and trip comparisons.
- Original requirement: idrive7-renderd 2.1.15; M_STORE uses shared runtime 2.1.19 as a conservative baseline.
- Automatic integration checks every 12 hours: compatible snapshots, original tests, package and SHA-256 verification; conflicts block publication.
- Physical MGU validation pending; test with the vehicle stationary.

[M_STORE installation](https://github.com/nunovelasco-creator/M_STORE) · [Upstream policy](https://github.com/nunovelasco-creator/M_STORE/blob/main/UPSTREAM_POLICY.md)
