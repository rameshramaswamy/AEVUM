from pydantic_settings import BaseSettings
from src.shield.vault.manager import ShieldVault
import os

class AevumSettings(BaseSettings):
    """
    Centralized configuration validated at runtime.
    Pluggable: Can switch between Local and GCP modes.
    """
    PROJECT_ID: str = os.getenv("GCP_PROJECT_ID", "aevum-dev")
    ENV: str = os.getenv("ENV", "production")
    
    # Secret-based configs (Initialized as None, populated by Vault)
    KEYCLOAK_CLIENT_SECRET: str = None
    DB_PASSWORD: str = None

    class Config:
        env_file = ".env"

def load_secure_settings():
    """Bootstraps settings by fetching secrets from GCP ShieldVault."""
    base_settings = AevumSettings()
    
    if base_settings.ENV == "production":
        vault = ShieldVault(base_settings.PROJECT_ID)
        # Injection of secrets into settings object
        base_settings.KEYCLOAK_CLIENT_SECRET = vault.get_secret("KEYCLOAK_SECRET")
        base_settings.DB_PASSWORD = vault.get_secret("DB_PASSWORD")
    
    return base_settings

# Global settings instance
settings = load_secure_settings()