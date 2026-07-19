# Quality Gates

## Gate A — Runnable
- Dependencies install.
- Build succeeds.
- App starts without uncaught fatal errors.

## Gate B — Playable
- Player input changes game state.
- Objective/scoring/progression responds correctly.
- Win/lose/end state is reachable.
- Restart returns to a valid clean state.

## Gate C — Presentable
- No obvious final placeholder art.
- Core actions have visual feedback.
- UI is legible at common desktop and mobile-ish viewport sizes when applicable.
- Audio exists or the spec explicitly disables it.

## Gate D — Maintainable
- Core state has a clear owner.
- Cross-system communication is explicit.
- Tunable values are centralized/data-driven where practical.
- No credentials or secrets are committed.

## Gate E — Verified
- Build/runtime/gameplay checks were actually run.
- Failures and fixes are recorded.
- Remaining issues are honestly reported.
