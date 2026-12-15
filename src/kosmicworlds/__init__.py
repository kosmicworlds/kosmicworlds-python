import os

__version__ = "0.0.2"


class KosmicWorlds:
    """Client for the Kosmic Worlds API. Full release coming with Kosmic Worlds V1.5."""

    def __init__(self, api_key=None):
        self.api_key = api_key or os.environ.get("KOSMIC_WORLDS_API_KEY")
