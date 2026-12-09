# Validation Report

Baseline and development were built from upstream commit
`9cc4d2c195ce26dbb23060875766aa371846ea10` with `--enable-ccwarn`.

| Check | Result | Evidence |
|---|---|---|
| Baseline build | PASS | 3:14.79 wall time, exit 0 |
| `make_hello_c` | PASS | generated model printed `Hello World` |
| PGCPS analyzer regression | PASS | producer/consumer and 50-tick wait verified |
| `t_prof.py` | PASS | compiler/runtime profiling regression |
| `t_pgo_threads.py --vltmt` | PASS | multithread PGO generation/reuse |
| `t_threads_nondeterminism.py --vltmt` | PASS | parallel result determinism |
| `t_gantt_two.py --vltmt` | ENVIRONMENT FAIL | all functional stages pass; `wavediff` missing |
| `git diff --check` | PASS | no whitespace errors |
| Python byte compilation | PASS | analyzer and test compile |
| targeted C++ clang-format check | PASS | clang-format 20.1.2 compatibility binary, no violations |
| full `make format` | PARTIAL | C++ formatting ran; `gersemi` is absent for CMake formatting |

The representative `t_gantt_two` profile produced dependency waits `2 -> 3`
and `1 -> 6`. The analyzer found CPU execution ticks of 54,144,278 versus
1,256 and classified the sample as `LOAD_IMBALANCE`. This is diagnostic evidence
from one workload, not a general performance claim.

No scheduler behavior or simulation-value path is changed. Additional trace
records exist only with `--prof-exec`.
