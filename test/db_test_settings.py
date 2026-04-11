from pydantic_settings import BaseSettings, SettingsConfigDict


class TestDBSettings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".tenv", extra="ignore")

    TEST_DB_DRIVER: str
    TEST_DB_USER: str
    TEST_DB_PASSWORD: str
    TEST_DB_HOST: str
    TEST_DB_NAME: str

    @property
    def url(self) -> str:
        return (
            f"{self.TEST_DB_DRIVER}://"
            f"{self.TEST_DB_USER}:{self.TEST_DB_PASSWORD}@"
            f"{self.TEST_DB_HOST}/{self.TEST_DB_NAME}"
        )


test_db = TestDBSettings()  # ty:ignore[missing-argument]
