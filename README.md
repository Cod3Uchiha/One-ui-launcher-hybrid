# One UI Launcher Hybrid

Target: Samsung Galaxy S10 SM-G973U, Android 12 (API 31), ARM64.

## Port strategy
- Keep One UI Home 13.5.03.27 as the Android 12 execution base.
- Treat One UI Home 18.0.07.59 only as a donor for selectively ported features.
- Do not install or bundle the donor APK.
- Do not replace the stock launcher package or require root/system partition changes.
- Never lower minSdk and assume that makes newer bytecode/API calls compatible.

## Current status
The repository contains the Android 12 base APK. The manual GitHub Actions workflow downloads the donor from the linked public GitLab project, decodes both APKs, and publishes a resource/code inventory plus decoded manifests. This analysis is the prerequisite for selecting compatible features; it is not yet a hybrid APK.

## Run analysis
Open **Actions → Inspect One UI launcher donor → Run workflow**. Download the `oneui-launcher-port-analysis` artifact.

## Compatibility requirements
A feature is only considered ported after its required code, resources, manifest declarations and dependencies are adapted and the rebuilt APK passes install/launch checks on Android 12. Samsung privileged services and framework-only APIs must be treated as unsupported unless a safe standalone fallback exists.
