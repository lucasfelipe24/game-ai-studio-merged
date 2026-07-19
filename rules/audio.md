# Audio Rule

Audio must fail gracefully, expose volume/mute control and avoid clipping or unbounded overlapping playback.

## Review checklist
- Identify violations before declaring the relevant phase complete.
- Prefer the smallest fix that restores the rule without destabilizing working gameplay.
- Record intentional exceptions in an ADR.
