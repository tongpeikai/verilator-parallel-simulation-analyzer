# Verilator-PGCPS Project State

Updated: 2026-12-09 (Asia/Shanghai)

## Current status

- Active stage: final validation and local release preparation.
- Final project name: Verilator Parallel Simulation Analyzer.
- Upstream baseline: `9cc4d2c195ce26dbb23060875766aa371846ea10`.
- Baseline selection evidence: source snapshot timestamp matches the commit and a whole-tree comparison found one differing generated golden file; all other files matched.
- Development branch: `pgcps-development`.
- Upstream fetch remote: `https://github.com/verilator/verilator.git`.
- Upstream push URL: disabled.
- Core implementation: dependency-aware MTask wait provenance and analyzer complete.
- Baseline build: PASS (`--enable-ccwarn`, `make -j4`).
- Development build: PASS.
- Focused analyzer, profiler, PGO, and nondeterminism regressions: PASS.

## Known environment limitations

- A user-space Autoconf/Flex/Bison toolchain was used because sudo needs
  interactive authentication; no system package was replaced.
- Official wavetools `v0.1.3` download was attempted but GitHub transfer stalled;
  `wavediff` remains absent. `t_gantt_two.py --vltmt` completes compilation,
  simulation, dependency-event validation, and Gantt generation, then fails its
  final VCD self-comparison because the external command is missing.
- Ubuntu's available clang-format 20.1.2 was installed in user space and exposed
  as a local compatibility command; the repository's full format target still
  stops at missing `gersemi`. Targeted C++ dry-run formatting is clean.

