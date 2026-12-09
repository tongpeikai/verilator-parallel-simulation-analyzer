# Development Log

## 2026-12-09

- Read all nine pre-development audit reports and the formal development directive.
- Verified WSL user and resource limits.
- Cloned the official repository with filtered blobs and preserved Git history.
- Disabled pushes to the upstream remote.
- Located the exact source-snapshot baseline at `9cc4d2c195ce26dbb23060875766aa371846ea10`.
- Created isolated baseline and development worktrees.
- Detected an interactive-sudo dependency blocker; no privilege bypass was attempted.
- Extracted a minimal user-space build toolchain (about 6.7 MB) without changing
  system packages.
- Built and exercised the exact upstream baseline and the development branch.
- Added dependency-aware wait records in the generated MTask synchronization path.
- Preserved aggregate profiler events for `verilator_gantt` compatibility.
- Added `verilator_pgcps` and a deterministic analyzer regression.
- Passed profiler, PGO-thread, and thread-nondeterminism regressions.
- Recorded missing `wavediff` and `clang-format-21` as environment limitations.

