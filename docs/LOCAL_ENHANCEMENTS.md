# Local Enhancements

This document records changes maintained by the `lieli06/StemForge` personal fork. It is separate from the upstream feature guide.

## 1. Six-stem BS-Roformer compatibility

- Model registry entry: `roformer-jarredou-6stem`
- Model source used by this fork: `enerjazzer/BS-ROFO-SW-Fixed`
- Expected stems: `bass`, `drums`, `other`, `vocals`, `guitar`, `piano`
- The loader uses the vendored BS-Roformer implementation for this checkpoint because the installed PyPI implementation did not match the checkpoint architecture/state layout used during validation.
- The checkpoint and YAML are downloaded/cached locally; large model files are not committed to Git.

**License note:** the checkpoint source's redistribution and commercial-use terms have not been verified. Do not assume that the repository's Apache-2.0 license covers this model weight.

## 2. Output filename normalization

The upload service adds an internal identifier to uploaded filenames. The Roformer pipeline strips the recognized eight-character hexadecimal upload prefix before writing user-facing stem filenames.

If a result with the same base name already exists, a numeric suffix is selected to avoid overwriting existing stems.

Examples:

- `a1b2c3d4_videoplayback.wav` → `videoplayback_piano.wav`
- If that output already exists → `videoplayback_2_piano.wav`

## 3. MIDI output directory

`MIDI_DIR` is configured independently from the temporary output workspace in `utils/paths.py`.

This allows exported MIDI files to be kept outside the workspace that is cleaned automatically. Maintainers should use a platform-appropriate path and avoid hard-coding a personal home-directory path into a public contribution.

## 4. Temporary output workspace cleanup

`utils/output_cleanup.py` contains the cleanup routine.

- Startup cleanup removes stale contents of the configured StemForge output workspace.
- Shutdown cleanup waits for tracked background jobs before deleting temporary output.
- If the wait timeout is reached, shutdown cleanup is skipped.
- Model cache locations and designated external directories are protected.
- The cleanup routine validates the target workspace and refuses to operate on an unexpected root or a symlinked root.

**User-facing consequence:** files that remain only inside the temporary output workspace may be deleted on the next launch or after graceful shutdown. Copy or download anything important first.

## 5. Dependency lock

`pyproject.toml` and `uv.lock` record the dependency choices used by this fork. Update them together when dependency changes are intentional, then run the relevant smoke tests.

## Validation notes

The maintainer validated the local six-stem separation path, output filename behavior, Python syntax compilation for the cleanup changes, background-job waiting, and startup/shutdown cleanup behavior in the local WSL environment.

This is not a claim of cross-platform CI coverage. Add automated tests and update this document when broader validation is performed.
