import os

class Settings:
    stun_url: str = os.getenv("STUN_URL", "http://stun_server:8000")
    username: str = os.getenv("USERNAME", "peer1")
    peer_port: int = int(os.getenv("PEER_PORT", "5001"))

settings = Settings()
