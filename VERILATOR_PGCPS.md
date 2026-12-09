# Verilator-PGCPS

Verilator-PGCPS adds dependency-aware evidence to Verilator's multithreaded
execution profiler. It answers a question the existing aggregate Gantt data
cannot: **which producer MTask caused a consumer MTask to wait?**

The contribution is deliberately narrow. Verilator already implements critical
path estimation, MTask contraction, PGO costs, thread packing, predicted start
times, and aggregate wait profiling. PGCPS does not rename those features. It
preserves their behavior and adds stable producer/consumer provenance at the
point where `V3ExecGraph` emits cross-thread `waitFor` calls.

## Architecture

```mermaid
flowchart LR
    A[Order/MTask dependency DAG] --> B[V3ExecGraph thread schedule]
    B --> C[Generated waitFor calls]
    C --> D[DEPENDENCY_WAIT records]
    D --> E[verilator_pgcps analyzer]
    E --> F[Ranked edges and diagnosis JSON]
```

Core implementation:

- `src/V3ExecGraph.cpp`: retains the latest predecessor MTask for every
  producing thread and emits dependency begin/end records around the exact
  runtime wait.
- `include/verilated_profiler.h` and `.cpp`: define and serialize the new
  records. Instrumentation remains behind `--prof-exec`.
- `bin/verilator_pgcps`: validates profiles, pairs per-thread events, aggregates
  MTask and CPU time, ranks dependency edges, and emits text or JSON.

Existing `THREAD_SCHEDULE_WAIT` records remain unchanged, so
`verilator_gantt` and old profile consumers retain their previous semantics.

## Reproduce

Build Verilator normally, generate a two-thread model with `--prof-exec`, and
run it with an execution-profile output file:

```sh
./configure --enable-ccwarn
make -j4
test_regress/t/t_gantt_two.py --vltmt
bin/verilator_pgcps test_regress/obj_vltmt/t_gantt_two/profile_exec.dat --json
```

The local environment used during development lacks the optional `wavediff`
program. Consequently the final self-VCD comparison in `t_gantt_two.py` reports
an environmental failure after compilation, simulation, new-event validation,
and Gantt generation have succeeded. The standalone analyzer regression is:

```sh
test_regress/t/t_pgcps_analyzer.py
```

## Observed representative result

On `t_gantt_two` the analyzer reported two observed dependency edges and
classified the run as `LOAD_IMBALANCE`. CPU 3 accumulated 54,144,278 MTask
ticks while CPU 1 accumulated 1,256 ticks; MTask 5 accounted for 54,141,198
ticks. These are raw observations from one functional workload, not a claimed
general speedup.

## Compatibility and overhead

Default builds emit no additional runtime calls. With `--prof-exec`, every
executed cross-thread dependency wait adds two fixed-size trace records. PGCPS
does not change dependency selection, thread assignment, synchronization, or
simulation values.

