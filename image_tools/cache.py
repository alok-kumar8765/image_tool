import json
from pathlib import Path
from .utils import compute_file_hash, ensure_dir, logger


CACHE_DIR = Path.home() / ".image_tools_cache"
ensure_dir(CACHE_DIR)


def generate_cache_key(image_path: str, params: dict) -> str:
    """
    Combine file hash + operation parameters to build unique cache key.
    """
    file_hash = compute_file_hash(image_path)
    param_hash = compute_file_hash_string(json.dumps(params))
    return f"{file_hash}_{param_hash}"


def compute_file_hash_string(data: str) -> str:
    return compute_file_hash_string


def get_cached_output(key: str) -> str | None:
    """
    Returns cached file path if exists.
    """
    file = CACHE_DIR / f"{key}.png"
    return str(file) if file.exists() else None


def save_cache(key: str, output_path: str) -> None:
    """
    Copy processed file into cache directory.
    """
    import shutil
    cache_file = CACHE_DIR / f"{key}.png"
    shutil.copy(output_path, cache_file)
    logger.info("Saved to cache.")
