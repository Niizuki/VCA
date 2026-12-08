# Project agent instructions (structured VCA example)

Illustrative entry point for a hypothetical .NET project adopting VCA `0.1.0-draft` (`software-engineering` profile).

## Project conventions and boundaries

- Follow existing architecture and preserve unrelated user changes.
- Build: `dotnet build`
- Test: `dotnet test`
- Format check: `dotnet format --verify-no-changes`
- **Protected paths / side effects:** Never connect tests to production databases, external payment/email endpoints, or real credentials. Use local disposable test fixtures only.

## Verification (VCA 0.1.0-draft)

- Apply VCA `0.1.0-draft` with the `software-engineering` profile by default on authorized construction tasks, subject to explicit user opt-outs and higher-priority instructions.
- **Required reading before modifying code or tests:** Read [vca-core.md](agent-instructions/vca-core.md) and [vca-software-engineering.md](agent-instructions/vca-software-engineering.md) in full before starting construction (links alone may not auto-load in every agent runtime).
- Report actual commands, observed outputs, negative controls/challenges, and any skipped checks or limitations before completion.
