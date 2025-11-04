import logging
from prune_media.utils import get_unreferenced_media_paths
from django.core.files.storage import default_storage
from django.core.files.storage import Storage

logger = logging.getLogger(__name__)


def prune_media(storage_backend: Storage = default_storage):
    file_paths = get_unreferenced_media_paths(storage_backend)
    media_len = len(file_paths)
    if media_len == 0:
        logger.info("no unreferenced media files found")
        return
    logger.info(f"will delete {media_len} files")
    total_deleted = 0
    for i, file_path in enumerate(file_paths):
        try:
            logger.info(f"Deleting {file_path} ({i}/{media_len})")
            storage_backend.delete(file_path)
            total_deleted += 1
        except Exception as err:
            logger.error(f"could not delete {file_path}. Exception details: {err}")
            pass
        pass
    logger.info(f"deleted {total_deleted}/{media_len} files")
    pass
