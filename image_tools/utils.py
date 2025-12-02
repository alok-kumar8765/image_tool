import hashlib
import logging
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format="[%(levelname)s] %(message)s"
)

logger = logging.getLogger("image_tools")


def compute_file_hash(path: str) -> str:
    """
    Compute SHA256 hash for caching purposes.
    """
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def ensure_dir(path: str) -> None:
    """
    Create directory if missing.
    """
    Path(path).mkdir(parents=True, exist_ok=True)
