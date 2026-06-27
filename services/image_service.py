"""
image_service.py

Responsible for obtaining images
for slides.
"""

import hashlib
import os
import requests
import struct
import zlib

from config.settings import Settings


class ImageService:

    UNSPLASH_SEARCH_URL = "https://api.unsplash.com/search/photos"

    CACHE_DIR = (
        Settings.TEMP_IMAGES_DIR / "cache" / "images"
    )

    def __init__(self):

        os.makedirs(
            self.CACHE_DIR,
            exist_ok=True
        )

    def get_placeholder_image(
        self,
        query: str = "presentation"
    ) -> str:

        placeholder = (
            Settings.ASSET_DIR /
            "placeholders" /
            "default_image.jpg"
        )

        if placeholder.exists():

            return str(placeholder)

        return self.generate_placeholder_image(query)

    def generate_placeholder_image(
        self,
        query: str
    ) -> str:

        save_path = self.get_cached_path(
            f"placeholder:{query}"
        ).replace(
            ".jpg",
            ".png"
        )

        if os.path.exists(save_path):

            return save_path

        digest = hashlib.md5(
            query.encode()
        ).digest()

        base = (
            digest[0],
            digest[1],
            digest[2]
        )

        accent = (
            255,
            176,
            0
        )

        width = 960
        height = 540
        rows = []

        for y in range(height):

            row = bytearray()

            for x in range(width):

                blend = (x + y) / (width + height)

                r = int(base[0] * (1 - blend) + accent[0] * blend)
                g = int(base[1] * (1 - blend) + accent[1] * blend)
                b = int(base[2] * (1 - blend) + accent[2] * blend)

                if (
                    70 < x < 890
                    and 70 < y < 470
                    and (
                        x < 80
                        or x > 880
                        or y < 80
                        or y > 460
                    )
                ):

                    r, g, b = 245, 245, 245

                row.extend((r, g, b))

            rows.append(b"\x00" + bytes(row))

        raw = b"".join(rows)

        def chunk(
            chunk_type,
            data
        ):

            return (
                struct.pack(">I", len(data)) +
                chunk_type +
                data +
                struct.pack(
                    ">I",
                    zlib.crc32(chunk_type + data) & 0xFFFFFFFF
                )
            )

        png = (
            b"\x89PNG\r\n\x1a\n" +
            chunk(
                b"IHDR",
                struct.pack(
                    ">IIBBBBB",
                    width,
                    height,
                    8,
                    2,
                    0,
                    0,
                    0
                )
            ) +
            chunk(
                b"IDAT",
                zlib.compress(raw, 6)
            ) +
            chunk(b"IEND", b"")
        )

        with open(save_path, "wb") as file:

            file.write(png)

        return save_path

    def get_cached_path(self, query: str) -> str:

        filename = (
            hashlib.md5(
                query.encode()
            ).hexdigest()
            + ".jpg"
        )

        return os.path.join(
            str(self.CACHE_DIR),
            filename
        )

    def image_exists(self, query: str) -> bool:

        path = (
            self.get_cached_path(query)
        )

        return os.path.exists(path)

    def download_image(self, image_url: str, query: str) -> str:

        save_path = (
            self.get_cached_path(query)
        )

        response = requests.get(
            image_url,
            timeout=20,
            headers={
                "User-Agent": "PPT-Generation/1.0"
            }
        )

        response.raise_for_status()

        with open(
            save_path,
            "wb"
        ) as file:

            file.write(
                response.content
            )

        return save_path

    def search_unsplash_image(
        self,
        query: str
    ):

        if not Settings.UNSPLASH_ACCESS_KEY:

            return None

        response = requests.get(
            self.UNSPLASH_SEARCH_URL,
            params={
                "query": query,
                "per_page": 1,
                "orientation": "landscape",
                "content_filter": "high"
            },
            headers={
                "Authorization": (
                    "Client-ID "
                    f"{Settings.UNSPLASH_ACCESS_KEY}"
                ),
                "Accept-Version": "v1",
                "User-Agent": "PPT-Generation/1.0"
            },
            timeout=15
        )

        response.raise_for_status()

        results = response.json().get(
            "results",
            []
        )

        if not results:

            return None

        urls = results[0].get(
            "urls",
            {}
        )

        return (
            urls.get("regular")
            or urls.get("small")
            or urls.get("raw")
        )

    def get_image(
        self,
        query: str
    ) -> str:

        if self.image_exists(query):

            return (
                self.get_cached_path(
                    query
                )
            )

        try:

            image_url = self.search_unsplash_image(
                query
            )

            if image_url:

                return self.download_image(
                    image_url,
                    query
                )

        except requests.RequestException:

            pass

        return (
            self.get_placeholder_image(query)
        )
