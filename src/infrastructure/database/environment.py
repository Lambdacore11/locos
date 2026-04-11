import logging

from pydantic_settings import BaseSettings, SettingsConfigDict

logger = logging.getLogger(__name__)


class DBSettings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    DB_DRIVER: str
    DB_USER: str
    DB_PASSWORD: str
    DB_HOST: str
    DB_NAME: str

    @property
    def url(self) -> str:
        return (
            f"{self.DB_DRIVER}://"
            f"{self.DB_USER}:{self.DB_PASSWORD}@"
            f"{self.DB_HOST}/{self.DB_NAME}"
        )


try:
    db_settings = DBSettings()  # ty:ignore[missing-argument]

except Exception as exc:
    logger.error(exc, exc_info=True)
    raise

else:
    logger.info("Database environment settings loaded successfully")
