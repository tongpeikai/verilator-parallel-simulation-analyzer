#!/usr/bin/env python3
# DESCRIPTION: Verilator: Test dependency-aware profile analyzer
#
# SPDX-FileCopyrightText: 2026 The Verilator-PGCPS Authors
# SPDX-License-Identifier: LGPL-3.0-only OR Artistic-2.0

import vltest_bootstrap

test.scenarios('dist')

profile = test.obj_dir + "/profile.dat"
test.write_wholefile(
    profile, """VLPROFVERSION 2.2
VLPROF stat threads 2
VLPROFTHREAD 0
VLPROFEXEC MTASK_BEGIN 100 id 1 predictStart 0 cpu 3
VLPROFEXEC MTASK_END 150 predictCost 50
VLPROFEXEC DEPENDENCY_WAIT_BEGIN 160 cpu 3 consumer 2 producer 1
VLPROFEXEC DEPENDENCY_WAIT_END 210 cpu 3
""")
analyzer_log = test.obj_dir + "/analyzer.log"
test.run(cmd=[
    test.getenv_def("VERILATOR_ROOT") + "/bin/verilator_pgcps", profile, "--json",
    "> " + analyzer_log
],
         verilator_run=False,
         check_finished=False)
test.file_grep(analyzer_log, r'"diagnosis": "MIXED_OR_BALANCED"')
test.file_grep(analyzer_log, r'"producer": 1')
test.file_grep(analyzer_log, r'"consumer": 2')
test.file_grep(analyzer_log, r'"wait_ticks": 50')

test.passes()
