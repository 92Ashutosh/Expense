"""
asset_manager.py

Centralized asset management.

Never directly access assets
from renderer code.

Always use AssetManager.
"""

from pathlib import Path


class AssetManager:

    ROOT = Path("assets")

    ICONS_DIR = ROOT / "icons"

    BACKGROUND_DIR = ROOT / "backgrounds"

    LOGO_DIR = ROOT / "logos"

    CACHE_DIR = ROOT / "cache"

    IMAGE_CACHE = CACHE_DIR / "images"

    ICON_CACHE = CACHE_DIR / "icons"

    @classmethod
    def initialize(cls):
        """
        Create folders if missing.
        """

        folders = [

            cls.ICONS_DIR,

            cls.BACKGROUND_DIR,

            cls.LOGO_DIR,

            cls.IMAGE_CACHE,

            cls.ICON_CACHE
        ]

        for folder in folders:

            folder.mkdir(
                parents=True,
                exist_ok=True
            )