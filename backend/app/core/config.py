from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    SECRET_KEY: str = "change-me-in-production-use-a-long-random-string"
    DATABASE_URL: str = "sqlite+aiosqlite:///./velxio.db"
    DATA_DIR: str = "."
    GOOGLE_CLIENT_ID: str = ""
    GOOGLE_CLIENT_SECRET: str = ""
    GOOGLE_REDIRECT_URI: str = "http://localhost:8001/api/auth/google/callback"
    FRONTEND_URL: str = "http://localhost:5173"
    # Additional origins allowed by CORS, comma-separated. Lets partner
    # frontends (e.g. an embedded iframe host on a different domain)
    # authenticate against this Velxio instance.
    EXTRA_CORS_ORIGINS: str = ""
    # Set to true in production (HTTPS). Controls the Secure flag on the JWT cookie.
    COOKIE_SECURE: bool = False
    # "lax" by default. Set to "none" when Velxio is embedded as an iframe
    # in a different origin so the JWT cookie is sent on the cross-site
    # navigation. "none" REQUIRES COOKIE_SECURE=true and HTTPS.
    COOKIE_SAMESITE: str = "lax"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 10080  # 7 days

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}


settings = Settings()
