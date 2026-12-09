# Resource Report

- CPU exposed to WSL: 24 logical processors.
- WSL memory: about 11 GiB.
- WSL swap: 3 GiB.
- WSL filesystem free space: about 952 GiB logical.
- Windows D: free space at Stage 0 start: 129,201,319,936 bytes.
- Required D: reserve: 60 GB; satisfied.
- Initial build concurrency: `-j4` as required.
- Official filtered clone plus worktrees: approximately hundreds of MiB, well within the 5 GB download budget.

The WSL virtual disk is hosted by the Ubuntu 24.04 app installation on the Windows system drive. Its exact sparse VHD file was not returned by the package scan; host D: reserve was checked independently because project results and release artifacts will be written there.

