# Failure Analysis

## ENV-SUDO-001: dependency installation blocked

- Stage: 0
- Classification: environment permission
- Evidence: `sudo -n true` failed and `sudo apt-get -s install ...` requested a password.
- Impact: the Autoconf development build path and tools requiring missing packages are blocked.
- Safety decision: do not bypass sudo or alter WSL authentication.
- Workaround: attempt the existing CMake/GCC toolchain and continue source-only evidence collection.
- Resolution: the user must perform one interactive dependency installation if the CMake path is insufficient.

