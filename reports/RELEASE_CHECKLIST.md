# Release Checklist

- [x] Preserve upstream Git history and official fetch remote.
- [x] Disable accidental pushes to upstream.
- [x] Retain LGPL-3.0 / Artistic-2.0 licensing and SPDX headers.
- [x] Document contribution boundary and avoid claiming upstream scheduling work.
- [x] Build exact upstream baseline and development version.
- [x] Add focused automated regression and representative execution evidence.
- [x] Add architecture, reproduction, limitations, and learning documentation.
- [x] Confirm local Git author from the existing Resource Intelligence Framework repository.
- [x] Create local commit and annotated `v1.0.0` tag.
- [ ] Obtain exact clang-format 21 and run the full format target (clang-format 20
  compatibility check passes; full target is currently blocked by missing gersemi).
- [ ] Obtain official wavetools `v0.1.3` and rerun `t_gantt_two.py --vltmt`
  end-to-end (GitHub transfer stalled in this environment).
- [ ] Run a broader regression subset before assigning a release tag.
- [ ] Configure a user-owned GitHub remote and push manually after review.

Do not publish or tag the current tree as a final release until the three local
validation items above are resolved. No credentials or remote publication were
attempted during development.
