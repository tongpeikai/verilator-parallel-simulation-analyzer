# Verilator Parallel Simulation Analyzer

An engineering extension of [Verilator](https://github.com/verilator/verilator)
for diagnosing multithreaded cycle-accurate simulation.

## What this project adds

Verilator already performs dependency analysis, MTask scheduling, critical-path
estimation, PGO cost collection, and aggregate execution profiling. This project
adds the missing measured link between those systems: when a generated worker
waits for another worker, the runtime profile records the consumer and producer
MTask IDs.

The contribution consists of:

- C++ compiler change in `src/V3ExecGraph.cpp` that preserves the selected
  predecessor while emitting the existing progress-counter wait.
- C++ runtime changes in `include/verilated_profiler.h/.cpp` that serialize
  `DEPENDENCY_WAIT_BEGIN/END` records only under `--prof-exec`.
- `bin/verilator_pgcps`, a deterministic offline analyzer that ranks observed
  dependency waits and reports CPU/MTask imbalance as text or JSON.
- Focused regression coverage in `test_regress/t/t_pgcps_analyzer.py` and an
  extension of `t_gantt_two.py`.

This is an observability and diagnosis contribution, not a claim to replace
Verilator's existing scheduler or to provide a general speedup.

## Quick start

```sh
./configure --enable-ccwarn
make -j4
test_regress/t/t_gantt_two.py --vltmt
bin/verilator_pgcps test_regress/obj_vltmt/t_gantt_two/profile_exec.dat --json
test_regress/t/t_pgcps_analyzer.py
```

Example diagnosis from a real two-thread profile:

```text
PGCPS diagnosis: LOAD_IMBALANCE
Top dependency waits:
  2 -> 3: 15234 ticks (2 samples)
  1 -> 6: 3008 ticks (2 samples)
```

The same run measured 54,144,278 execution ticks on one CPU and 1,256 on the
other. This is a representative diagnostic observation, not a benchmark claim.

## Documentation

- [Architecture and implementation](VERILATOR_PGCPS.md)
- [Technical learning and interview guide](TECHNICAL_LEARNING_GUIDE.md)
- [Validation report](reports/VALIDATION_REPORT.md)
- [Release checklist](reports/RELEASE_CHECKLIST.md)

## Provenance and license

The repository retains the upstream Verilator history and LGPL-3.0-only OR
Artistic-2.0 licensing. New files carry SPDX headers where applicable. The
development baseline is upstream commit
`9cc4d2c195ce26dbb23060875766aa371846ea10`.

