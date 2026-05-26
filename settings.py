import os
from dataclasses import dataclass
from functools import lru_cache
from setuptools._distutils.util import strtobool

# The Settings class is a dataclass that holds configuration settings for the Playwright tests. It retrieves values from environment variables, providing default values if the environment variables are not set. The get_settings function is decorated with lru_cache to ensure that the settings are only loaded once and cached for subsequent calls, improving performance when accessing settings throughout the test suite.
@dataclass
class Settings:
    # Playwright settings
    BASE_URL: str = os.environ.get("BASE_URL", "https://example.com")
    BROWSER: str = "chromium"
    HEADLESS: bool = bool(strtobool(os.environ.get("HEADLESS", "true")))
    TIMEOUT: int = int(os.environ.get("TIMEOUT", "50000"))
    SLOWMO: int = int(os.environ.get("SLOWMO", "0"))

    # Viewport settings
    VIEWPORT_WIDTH: int = int(os.environ.get("VIEWPORT_WIDTH", "1920"))
    VIEWPORT_HEIGHT: int = int(os.environ.get("VIEWPORT_HEIGHT", "1080"))

   

@lru_cache
def get_settings() -> Settings:
    return Settings()