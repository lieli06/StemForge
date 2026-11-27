# StemForge

**A local-first AI audio workstation — personal enhancement fork**

[English](README.md) · [简体中文](README.zh-CN.md) · [User Guide](docs/INSTRUCTIONS.md)

StemForge brings AI-powered audio workflows into one local web application: separate a recording into stems, inspect and transcribe audio as MIDI, enhance tracks, generate audio, compose, mix, and export.

This repository is a **personal improvement fork** of [tsondo/StemForge](https://github.com/tsondo/StemForge). It preserves the upstream project's foundation while maintaining practical enhancements for a local workflow.

> **Attribution:** StemForge is derived from the upstream project by Todd Green (`tsondo/StemForge`). This fork is maintained independently; it is not the upstream project and is not an official upstream release.

## What it does

| Area | Capabilities |
|---|---|
| **Separate** | Demucs and BS-Roformer source separation, including multi-stem workflows |
| **Enhance** | Vocal cleanup and pitch correction; availability depends on the selected pipeline and model |
| **MIDI** | Instrument and vocal MIDI extraction, piano-roll preview, MIDI rendering and export |
| **Synth** | Text/audio/MIDI-conditioned audio generation and the SFX Stem Builder |
| **Compose** | AceStep song generation and RVC voice conversion |
| **Mix** | Combine audio stems, MIDI-rendered tracks and generated audio |
| **Export** | Export supported outputs to common audio formats |

See the [User Guide](docs/INSTRUCTIONS.md) for detailed descriptions. Feature availability depends on installed dependencies, model access, GPU memory, and whether optional backends are enabled.

## Improvements maintained in this fork

The following changes are specific to this fork and were tested in the maintainer's local setup:

- **Six-stem BS-Roformer compatibility:** use the available `enerjazzer/BS-ROFO-SW-Fixed` model source and a compatible vendored BS-Roformer implementation for this checkpoint.
- **Readable separation filenames:** remove StemForge's internal upload identifier from output filenames and add a collision-avoidance suffix instead of overwriting earlier results.
- **MIDI output location:** configure the MIDI output directory independently in `utils/paths.py`, so exported MIDI can be stored outside the temporary output workspace.
- **Temporary output cleanup:** clean the temporary output workspace at startup and after graceful shutdown; wait for tracked background jobs first. Model caches and designated external data directories are preserved.
- **Dependency reproducibility:** keep the tested dependency resolution recorded in `uv.lock`.

These are local-workflow improvements, not claims that every model or operating system has been independently validated.

## Quick start

### 1. System dependencies

On Ubuntu / WSL2:

```bash
sudo apt update
sudo apt install -y ffmpeg libavcodec-dev libavformat-dev \\
  libfluidsynth3 libfluidsynth-dev fluid-soundfont-gm
```

Install [`uv`](https://docs.astral.sh/uv/).

A compatible NVIDIA driver is required for CUDA acceleration. CPU execution may be possible but will be substantially slower. Check the upstream README and the relevant PyTorch platform requirements for GPU-specific details.

### 2. Clone this fork

```bash
git clone --recursive https://github.com/lieli06/StemForge.git
cd StemForge
```

If you already cloned without submodules:

```bash
git submodule update --init --recursive
```

### 3. Install Python dependencies

```bash
uv sync
```

The first installation downloads Python packages and may take some time, especially for PyTorch and audio/ML dependencies.

### 4. Run

Standard launch:

```bash
uv run python run.py
```

For a session with the AceStep backend disabled:

```bash
uv run python run.py --no-acestep
```

Open <http://localhost:8765> in your browser.

## Important data and cleanup behavior

This fork includes automatic cleanup of the application's temporary output workspace:

- Temporary files under the configured StemForge output workspace are cleared at startup.
- On graceful shutdown, StemForge waits for tracked background jobs before cleaning that workspace.
- If background jobs do not finish before the shutdown timeout, cleanup is skipped rather than deleting files while jobs may still be writing.
- Model caches and explicitly protected external directories are preserved.

**Do not keep files you want to retain only inside the temporary output workspace.** Download or copy important audio results to a separate folder before closing StemForge. MIDI output can be configured to an external directory in `utils/paths.py`.

## Documentation

- [User Guide](docs/INSTRUCTIONS.md) — detailed guide to the application tabs.
- [Chinese README](README.zh-CN.md) — Chinese project overview and setup notes.
- [Local Enhancements](docs/LOCAL_ENHANCEMENTS.md) — what this fork changes and why.
- [Upstream Project](https://github.com/tsondo/StemForge) — original project and upstream history.
- [Acknowledgments](ACKNOWLEDGMENTS.md) and [Third-Party Notices](THIRD-PARTY-NOTICES.md) — upstream and third-party attributions.

## Project relationship and licensing

This repository is a fork of [tsondo/StemForge](https://github.com/tsondo/StemForge). Retain upstream attribution, copyright notices, license files, third-party notices, and submodule references.

The repository's `LICENSE` file contains the **Apache License 2.0**. That license applies to the project code covered by it; it does **not** automatically grant rights to every third-party model checkpoint, dataset, voice, or generated asset. Check the relevant model and asset terms before downloading, redistributing, or using them commercially. In particular, the six-stem BS-Roformer checkpoint source used by this fork does not currently have a verified license recorded here.

This README is documentation for this fork, not legal advice.

## Contributing

This is currently a personal improvement fork. Bug reports and focused suggestions are welcome. Before proposing changes, check the upstream project and the relevant model/dependency licenses.

## Maintainer

Maintained by [@lieli06](https://github.com/lieli06).
