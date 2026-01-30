import json
import yaml
from pathlib import Path
from functools import lru_cache
from typing import Dict


class SQLRegistryError(Exception):
    pass


class SQLKeyNotFound(SQLRegistryError):
    pass


class SQLKeyFormatError(SQLRegistryError):
    pass


def _validate_key(key: str):
    if "." not in key:
        raise SQLKeyFormatError(
            f"Invalid SQL key format: '{key}', expected 'module.action'"
        )


@lru_cache(maxsize=4)
def load_sql_registry(base_dir: str, db_type: str) -> Dict[str, str]:
    """
    依據 db_type 載入 SQL（只會讀一次）
    """
    sql_map: Dict[str, str] = {}
    root = Path(base_dir) / db_type
    print(root)
    print(f"⚡ 載入 SQL Registry，目錄: {root}")

    if not root.exists():
        raise FileNotFoundError(f"SQL directory not found: {root}")

    patterns = ["*.sql.yaml", "*.sql.yml", "*.sql.json"]

    for pattern in patterns:
        for path in root.rglob(pattern):
            with open(path, "r", encoding="utf-8") as f:
                content = (
                    json.load(f) if path.suffix == ".json" else yaml.safe_load(f)
                )

            if not isinstance(content, dict):
                raise ValueError(f"SQL file must be a dict: {path}")

            for key, sql in content.items():
                _validate_key(key)
                if key in sql_map:
                    raise KeyError(f"Duplicate SQL key detected: {key}")
                sql_map[key] = sql

    return sql_map


class SQLRegistry:

    def __init__(self, base_dir: str = "sql", db_type: str = "postgres"):
        self.base_dir = base_dir
        self.db_type = db_type
        self._sqls = load_sql_registry(base_dir, db_type)

    def get(self, key: str) -> str:
        if key not in self._sqls:
            raise SQLKeyNotFound(
                f"SQL '{key}' not found (db={self.db_type})"
            )
        return self._sqls[key]

    def keys(self) -> list[str]:
        return sorted(self._sqls.keys())

    def reload(self):
        load_sql_registry.cache_clear()
        self._sqls = load_sql_registry(self.base_dir, self.db_type)
