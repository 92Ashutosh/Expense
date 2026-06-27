"""
icon_service.py

Maps icon names returned by GPT
to local icon files.
"""


class IconService:

    ICON_MAP = {

        "growth":
        "assets/icons/growth.png",

        "cricket":
        "assets/icons/cricket.png",

        "player":
        "assets/icons/player.png",

        "team":
        "assets/icons/team.png",

        "audience":
        "assets/icons/audience.png",

        "revenue":
        "assets/icons/revenue.png",

        "fan":
        "assets/icons/fan.png",

        "technology":
        "assets/icons/technology.png",

        "strategy":
        "assets/icons/strategy.png",

        "risk":
        "assets/icons/risk.png"
    }

    DEFAULT_ICON = (
        "assets/icons/default.png"
    )

    @classmethod
    def get_icon(
        cls,
        icon_name: str
    ) -> str:

        if not icon_name:

            return cls.DEFAULT_ICON

        return cls.ICON_MAP.get(
            icon_name.lower(),
            cls.DEFAULT_ICON
        )