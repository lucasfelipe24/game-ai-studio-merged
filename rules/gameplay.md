# Gameplay Rule

Gameplay code must be deterministic where practical, use delta time correctly, centralize tunable values, and avoid direct UI ownership.

## Review checklist
- Identify violations before declaring the relevant phase complete.
- Prefer the smallest fix that restores the rule without destabilizing working gameplay.
- Record intentional exceptions in an ADR.
