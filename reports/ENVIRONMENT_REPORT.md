# Environment Report

## Available

- WSL2 Ubuntu 24.04, 24 logical CPUs, about 11 GiB RAM, 3 GiB swap.
- GCC/G++ 13.3.0, GNU Make 4.3, Python 3.12.3.
- CMake 3.28.3, Ninja 1.11.1, Git 2.43.0, ccache 4.9.1.
- Windows D: had about 129 GB free at Stage 0 start, above the required 60 GB reserve.

## Missing

Autoconf, Flex, Bison, Help2man, libfl-dev, GDB, Clang, cppcheck, and perf were not available. Perf is optional under WSL.

## Permission blocker

The WSL account requires an interactive sudo password. The automated session did not bypass this requirement and installed no packages.

After reviewing the simulated package set interactively, the minimal recommended command is:

```bash
sudo apt-get update
sudo apt-get install autoconf flex bison help2man libfl-dev gdb clang cppcheck
```

Before confirmation, inspect `apt-get --simulate install ...` and the displayed download size. The expected package set is far below the 5 GB project limit, but the actual package manager output remains authoritative.

