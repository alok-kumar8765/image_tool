import os
from multiprocessing import Pool
from .processor import compress_image
from .utils import logger


def _compress_task(args):
    input_path, output_path, kb = args
    compress_image(input_path, output_path, kb)


def batch_compress(input_dir: str, output_dir: str, target_kb: int, workers: int = 4):
    """
    Batch compress all images.
    """
    tasks = []
    os.makedirs(output_dir, exist_ok=True)

    for fname in os.listdir(input_dir):
        if fname.lower().endswith((".jpg", ".png", ".jpeg")):
            tasks.append((
                os.path.join(input_dir, fname),
                os.path.join(output_dir, fname),
                target_kb
            ))

    logger.info(f"Processing {len(tasks)} images...")

    with Pool(workers) as p:
        p.map(_compress_task, tasks)
