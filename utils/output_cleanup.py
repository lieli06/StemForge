"""Safe cleanup of StemForge's temporary output workspace."""

from __future__ import annotations

import logging
import os
import shutil
from pathlib import Path
from collections.abc import Iterable

from utils.paths import (
    OUTPUT_BASE,
    STEMS_DIR,
    MUSICGEN_DIR,
    MIX_DIR,
    EXPORT_DIR,
    COMPOSE_DIR,
    SFX_DIR,
    VOICE_DIR,
    ENHANCE_DIR,
    LYRICS_DIR,
    MIDI_DIR,
)
from utils.platform import get_data_dir

log = logging.getLogger("stemforge.cleanup")


def _overlaps(a: Path, b: Path) -> bool:
    """True if either path contains the other."""
    return a == b or a in b.parents or b in a.parents


def clear_output_workspace(
    *,
    reason: str,
    protected_paths: Iterable[Path] = (),
) -> int:
    """Clear generated output files while protecting persistent assets.

    Never clears model caches, MIDI_DIR, or Compose training data.
    Returns the number of top-level entries removed.
    """

    root = OUTPUT_BASE
    expected_root = get_data_dir() / "output"

    # Strict path validation: only the application output directory.
    if root != expected_root or root.name != "output":
        raise RuntimeError(
            f"Unexpected output directory; refusing cleanup: {root}"
        )

    if root.is_symlink():
        raise RuntimeError(
            f"Output directory is a symlink; refusing cleanup: {root}"
        )

    resolved_root = root.resolve()

    # Protect persistent user data and model assets.
    default_training = (
        Path(__file__).resolve().parents[1]
        / "Ace-Step-Wrangler"
        / "training"
    )

    training_dir = Path(
        os.environ.get("TRAIN_DIR") or default_training
    ).expanduser().resolve()

    model_cache = Path(
        os.environ.get(
            "MODEL_LOCATION",
            str(Path.home() / ".cache" / "stemforge"),
        )
    ).expanduser().resolve()

    protected = [
        MIDI_DIR,
        training_dir,
        model_cache,
        Path.home() / ".cache" / "stemforge",
        *protected_paths,
    ]

    for item in protected:
        protected_path = Path(item).expanduser().resolve()
        if _overlaps(resolved_root, protected_path):
            raise RuntimeError(
                "Cleanup would overlap protected data: "
                f"{protected_path}"
            )

    root.mkdir(parents=True, exist_ok=True)

    removed = 0

    for child in list(root.iterdir()):
        # Unlink symbolic links rather than following them.
        if child.is_symlink() or not child.is_dir():
            child.unlink()
        else:
            shutil.rmtree(child)

        removed += 1

    # Recreate the standard output directories.
    # API modules expect these directories to exist.
    for directory in (
        OUTPUT_BASE,
        STEMS_DIR,
        MUSICGEN_DIR,
        MIX_DIR,
        EXPORT_DIR,
        COMPOSE_DIR,
        SFX_DIR,
        VOICE_DIR,
        ENHANCE_DIR,
        LYRICS_DIR,
    ):
        directory.mkdir(parents=True, exist_ok=True)

    log.info(
        "Output workspace cleanup (%s): removed %d entries",
        reason,
        removed,
    )

    return removed
