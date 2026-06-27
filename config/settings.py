"""
Application settings shared by the Streamlit app and generation services.
"""

from pathlib import Path
import os

from dotenv import load_dotenv


load_dotenv()


class Settings:
    BASE_DIR = Path(__file__).resolve().parent.parent

    PAGE_TITLE = "AI Executive PPT Generator"
    PAGE_ICON = ":bar_chart:"

    ASSET_DIR = BASE_DIR / "asset"
    TEMPLATE_DIR = BASE_DIR / "template"
    GENERATED_PPT_DIR = BASE_DIR / "generated_ppt"
    TEMP_IMAGES_DIR = BASE_DIR / "temp_images"

    UNSPLASH_ACCESS_KEY = (
        os.getenv("UNSPLASH_ACCESS_KEY")
        or os.getenv("Unsplash_access_key")
        or os.getenv("unsplash_access_key")
    )


Settings.GENERATED_PPT_DIR.mkdir(parents=True, exist_ok=True)
Settings.TEMP_IMAGES_DIR.mkdir(parents=True, exist_ok=True)
