# Verilator-PGCPS Technical Learning Guide

## 1. How Verilator works

Verilator is a source-to-source compiler. `src/V3Parse.cpp`, `verilog.l`, and
`verilog.y` create the AST; link and width passes resolve names, hierarchy, data
types, and widths; transformation passes such as `V3Const` and `V3Dfg` optimize
it; `V3Order` derives evaluation dependencies; `V3Sched` builds simulation
regions; and `V3EmitC*` emits a C++ model linked with `include/verilated*`.

Most compiler passes use visitors over a shared `AstNetlist`. Nodes are owned by
the AST rather than ordinary smart pointers, so unlink/delete ordering and pass
invariants matter. Read `docs/internals.rst`, `src/AGENTS.md`, and the top comment
of a pass before changing it.

## 2. Parallel simulation path

`V3Order::order` constructs dependency graphs from generated logic. Parallel
ordering creates MTasks. `LogicMTask` in `src/V3OrderMTaskGraph.h` stores cost and
forward/reverse critical-path values. `V3OrderMTaskContraction.cpp` contracts
tasks while scoring the resulting local critical path. `PackThreads` in
`src/V3ExecGraph.cpp` assigns ready MTasks using priorities and predicted start
times. Generated functions synchronize through `VlThreadProgress::waitFor`.

This is why "add a critical-path scheduler" is not an honest independent
contribution: upstream already has one. The missing engineering evidence was a
mapping from a measured wait back to its producer and consumer MTasks.

## 3. Independent contribution

### Design reason

The existing profiler records MTask timing and aggregate thread waits. Aggregate
wait duration can show that a worker stalled, but cannot identify the dependency
responsible. Diagnosis therefore stops before the compiler's scheduling graph.

### Implementation

`addMTaskToFunction` in `src/V3ExecGraph.cpp` scans incoming MTask edges. Upstream
collapsed these into `producer thread -> latest position`. PGCPS keeps
`producer thread -> latest predecessor ExecMTask`; it still waits for exactly the
same position, but now has the stable producer ID when emitting C++.

The generated model calls `dependencyWaitBegin(consumer, producer)` immediately
before `waitFor`, and `dependencyWaitEnd()` after it. `VlExecutionRecord` stores
the IDs and CPU in its existing compact union. `VlExecutionProfiler::dump`
serializes the evidence. The original outer `THREAD_SCHEDULE_WAIT` interval is
preserved for backward compatibility.

The offline analyzer pairs events by profiler thread, not CPU. Linux may migrate
a thread between CPUs while it waits, and MTask end records intentionally omit a
CPU field. This distinction is a useful concurrency lesson: a logical thread is
the event stream identity; CPU is an observation attached to execution.

## 4. Knowledge demonstrated

- C++: tagged unions, fixed-width fields, code generation, compatibility, and
  maintaining zero default-path overhead.
- Linux: WSL build isolation, Autoconf toolchains, `/proc/cpuinfo`, process and
  CPU identity, and reproducible command-line workflows.
- Compiler engineering: AST pass pipeline, dependency IR, stable IDs, emitted
  runtime code, and preservation of compiler invariants.
- EDA: cycle-accurate SystemVerilog compilation, event regions, evaluation
  ordering, and deterministic results under parallel execution.
- Graph algorithms: DAG predecessors, transitive reduction context, critical
  paths, contraction, ready queues, and edge-level provenance.
- Concurrency: producer/consumer synchronization, progress counters, scheduling
  imbalance, tracing boundaries, and avoiding changes to happens-before order.

## 5. Problems and tradeoffs

The first implementation replaced the aggregate wait interval with per-edge
intervals. That changed data consumed by `verilator_gantt`. The corrected design
uses a new event type while retaining old records, an example of schema evolution
without silently changing existing consumers.

The analyzer intentionally makes conservative diagnoses. It reports
`INSUFFICIENT_DEPENDENCY_EVIDENCE` when no edge waits exist and does not pretend
that observed blocking edges are the complete static DAG. A future extension
could export all scheduled edges and predicted costs, but that is not necessary
to make the present contribution useful.

## 6. Interview questions

**Why use the latest predecessor per producer thread?** The progress counter is
monotonic. Waiting for the greatest required position implies completion of
earlier MTasks on that same worker, avoiding redundant synchronization.

**Does tracing change correctness?** It adds records only under `--prof-exec` and
does not alter the selected predecessor, wait position, thread assignment, or
progress counter. Determinism and PGO regressions exercise the surrounding path.

**Why pair by logical thread instead of CPU?** OS scheduling can migrate a
thread. Begin and end CPU IDs therefore need not match, while each profiler trace
is emitted as a per-thread ordered stream.

**What is the difference between predicted cost and measured time?** Predicted
cost is a compile/scheduling heuristic. Measured ticks include actual hardware,
contention, code shape, and runtime behavior. Comparing them exposes inaccurate
cost models or workload-dependent imbalance.

**What would you improve next?** Export the complete scheduled MTask DAG and
join it with measured task costs, then rank critical-path contributors. Only
after evidence shows a repeatable scheduling problem should an adaptive policy
be attempted.

## 7. Resume-ready description

> Extended Verilator's C++ multithreaded execution pipeline with dependency-aware
> profiling. Modified MTask code generation and the runtime profiler to attribute
> cross-thread stalls to producer/consumer graph nodes while preserving existing
> Gantt compatibility and zero default-path overhead. Built a deterministic
> analyzer and regression tests that rank blocking edges and diagnose load
> imbalance from real execution profiles.

Do not claim a general speedup: this phase adds observability and diagnosis, not
a new scheduler. Explain the exact files, invariants, tests, and measured example.

