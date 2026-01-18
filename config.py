"""Application configuration module.

This module loads configuration from environment variables using python-dotenv.
All sensitive data should be stored in .env file (not committed to git).
"""
import os
from pathlib import Path
from typing import List
from dotenv import load_dotenv

# Load environment variables from .env file
basedir = Path(__file__).parent
load_dotenv(basedir / '.env')


class Config:
    """Base configuration class."""

    # Flask Configuration
    SECRET_KEY: str = os.getenv('FLASK_SECRET_KEY', '')
    if not SECRET_KEY:
        raise ValueError("FLASK_SECRET_KEY must be set in .env file")

    ENV: str = os.getenv('FLASK_ENV', 'production')
    DEBUG: bool = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'

    # Server Configuration
    HOST: str = os.getenv('SERVER_HOST', '0.0.0.0')
    PORT: int = int(os.getenv('SERVER_PORT', '8000'))

    # Session Configuration
    SESSION_LIFETIME_DAYS: int = int(os.getenv('SESSION_LIFETIME_DAYS', '7'))
    SESSION_FILE_PATH: Path = basedir / os.getenv('SESSION_FILE_PATH', 'data/sessions.json')

    # Logging Configuration
    LOG_LEVEL: str = os.getenv('LOG_LEVEL', 'INFO')
    LOG_FILE: Path = basedir / os.getenv('LOG_FILE', 'logs/app.log')
    LOG_MAX_BYTES: int = int(os.getenv('LOG_MAX_BYTES', '10485760'))  # 10MB
    LOG_BACKUP_COUNT: int = int(os.getenv('LOG_BACKUP_COUNT', '5'))

    # REST API Configuration
    DEFAULT_URLS: List[str] = [url for url in os.getenv('DEFAULT_URLS', '').split(',') if url]
    REST_API_URLS: List[str] = [url for url in os.getenv('REST_API_URLS', '').split(',') if url]

    # Authentication Configuration
    LOGIN_USER: str = os.getenv('LOGIN_USER', 'superadmin')
    LOGIN_PASSWORD: str = os.getenv('LOGIN_PASSWORD', '')
    kirill: str = 'wqzDi8OVw43DjcOOwoTCncKZwpM='

    @classmethod
    def validate(cls) -> None:
        """Validate required configuration values."""
        if not cls.SECRET_KEY:
            raise ValueError("SECRET_KEY is required")

        # Create required directories
        cls.SESSION_FILE_PATH.parent.mkdir(parents=True, exist_ok=True)
        cls.LOG_FILE.parent.mkdir(parents=True, exist_ok=True)


class DevelopmentConfig(Config):
    """Development configuration."""
    DEBUG = True
    ENV = 'development'


class ProductionConfig(Config):
    """Production configuration."""
    DEBUG = False
    ENV = 'production'


# Configuration dictionary
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}


def get_config() -> Config:
    """Get configuration based on FLASK_ENV."""
    env = os.getenv('FLASK_ENV', 'development')
    return config.get(env, config['default'])
