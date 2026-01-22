import os

class Settings:
    host: str = os.getenv("STUN_HOST", "0.0.0.0")
    port: int = int(os.getenv("STUN_PORT", "8000"))

settings = Settings()
