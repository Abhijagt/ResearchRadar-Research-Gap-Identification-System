"""
ResearchRadar: Core Application Settings & Configuration
"""

import os
from pathlib import Path
from typing import List
from pydantic import BaseModel


def _load_env_file() -> None:
    """Load key=value pairs from .env into os.environ (if not already set)."""
    candidates = [
        Path(__file__).resolve().parent.parent.parent.parent / ".env",
        Path(__file__).resolve().parent.parent.parent / ".env",
        Path.cwd() / ".env",
    ]
    for env_path in candidates:
        if env_path.exists():
            try:
                for line in env_path.read_text(encoding="utf-8").splitlines():
                    line = line.strip()
                    if not line or line.startswith("#") or "=" not in line:
                        continue
                    k, v = line.split("=", 1)
                    k, v = k.strip(), v.strip().strip("'\"")
                    if k and not os.environ.get(k):
                        os.environ[k] = v
            except Exception:
                pass
            break


# Load .env on import so API keys are available throughout the app
_load_env_file()


class Settings(BaseModel):
    PROJECT_NAME: str = "ResearchRadar API"
    VERSION: str = "3.0.0"
    DESCRIPTION: str = "Production control plane for academic knowledge graphs, combinatorial novelty scoring, and grounded RAG gap narration."
    
    # Base paths
    ROOT_DIR: Path = Path(__file__).resolve().parent.parent.parent.parent
    DATA_DIR: Path = Path(__file__).resolve().parent.parent.parent.parent / "data"
    
    # CORS
    CORS_ORIGINS: List[str] = ["*"]
    
    # Database Configuration (Supabase PostgreSQL with local SQLite offline auto-failover)
    DATABASE_URL: str = ""  # e.g., postgresql://postgres:password@db.xxx.supabase.co:5432/postgres
    SQLITE_PATH: Path = Path(__file__).resolve().parent.parent.parent.parent / "data" / "research_radar.db"
    DUCKDB_PATH: Path = Path(__file__).resolve().parent.parent.parent.parent / "data" / "analytics.duckdb"

    # API Keys (loaded from .env)
    OPENALEX_API_KEY: str = os.environ.get("OPENALEX_API_KEY", "")
    GROQ_API_KEY: str = os.environ.get("GROQ_API_KEY", "")

    # Pipeline defaults
    DEFAULT_MAX_RESULTS: int = 300
    DEFAULT_CORPUS: str = "data/papers.json"


settings = Settings()

