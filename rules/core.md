# Core Rule

Core modules own stable contracts and state boundaries. Avoid circular dependencies and hidden global mutable state.

## Review checklist
- Identify violations before declaring the relevant phase complete.
- Prefer the smallest fix that restores the rule without destabilizing working gameplay.
- Record intentional exceptions in an ADR.
