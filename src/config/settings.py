import logging

from pydantic_settings import BaseSettings

from .database import DBSettings

logger = logging.getLogger(__name__)


class Settings(BaseSettings):
    database: DBSettings = DBSettings()  # type: ignore[call-arg]


try:
    settings = Settings()

except Exception as e:
    logger.error(f"🔥Settings error: {e}")
    raise

else:
    logger.info("✅Settings all green")
