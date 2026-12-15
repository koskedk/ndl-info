"""Loads connection details from .env and the list of sources from sources.toml."""

from __future__ import annotations

import os
import re
import tomllib
from dataclasses import dataclass, field
from pathlib import Path

from dotenv import dotenv_values, find_dotenv

PROJECT_DIR = Path(__file__).resolve().parents[2]  # the explorer/ folder
DEFAULT_CONFIG = PROJECT_DIR / "sources.toml"
CACHE_DIR = PROJECT_DIR / ".cache"
SNAPSHOT_DIR = PROJECT_DIR / "snapshots"
OUT_DIR = PROJECT_DIR / "out"


class ConfigError(Exception):
    """A problem the user can fix in .env or sources.toml."""


@dataclass(frozen=True)
class Store:
    name: str
    endpoint: str
    access_key: str
    secret_key: str
    region: str
    bucket: str

    @property
    def scheme(self) -> str:
        return "https" if self.endpoint.startswith("https") else "http"

    @property
    def host(self) -> str:
        return re.sub(r"^https?://", "", self.endpoint).rstrip("/")


@dataclass(frozen=True)
class TrinoServer:
    """A Trino the explorer may query. Its settings are checked when it is first used, not when the
    sources are loaded, so the lake's own sources work on a machine with no Trino settings."""
    name: str
    env_prefix: str
    host: str
    port: int
    user: str
    password: str
    catalog: str

    def check(self) -> None:
        missing = [f"{self.env_prefix}_{k}" for k, v in (("HOST", self.host), ("USER", self.user), ("PASSWORD", self.password)) if not v]
        if missing:
            raise ConfigError(f"Trino '{self.name}' is missing settings in .env: {', '.join(missing)}")


@dataclass(frozen=True)
class Source:
    name: str
    store: Store | None  # None for a trino source
    kind: str  # "iceberg", "parquet" or "trino"
    path: str
    description: str = ""
    notes: str = ""
    tables: dict[str, str] = field(default_factory=dict)  # parquet kind only: name -> glob
    trino: TrinoServer | None = None  # trino kind only
    schema: str = ""  # trino kind only: the schema the tables are in
    needs_filter: dict[str, str] = field(default_factory=dict)  # trino kind only: table -> column a query must filter on

    @property
    def root(self) -> str:
        """Bucket-qualified folder, without a scheme: bucket/path."""
        return f"{self.store.bucket}/{self.path}".rstrip("/")

    @property
    def location(self) -> str:
        """Where the source is, for people to read."""
        if self.kind == "trino":
            return f"{self.trino.catalog}.{self.schema} on {self.trino.name}"
        return f"{self.store.bucket}/{self.path}"

    @property
    def place(self) -> str:
        """Name of the store or Trino the source is on, as `--on` takes it."""
        return self.trino.name if self.kind == "trino" else self.store.name


@dataclass(frozen=True)
class Config:
    stores: dict[str, Store]
    sources: dict[str, Source]
    trinos: dict[str, TrinoServer] = field(default_factory=dict)

    def on(self, place: str) -> list[str]:
        """Names of the sources on one store or Trino."""
        if place not in self.stores and place not in self.trinos:
            known = ", ".join([*self.stores, *self.trinos])
            raise ConfigError(f"There is no store or Trino called '{place}' in sources.toml. Known: {known}")
        return [name for name, source in self.sources.items() if source.place == place]

    def source(self, name: str) -> Source:
        if name not in self.sources:
            known = ", ".join(self.sources)
            raise ConfigError(f"Unknown source '{name}'. Known sources: {known}")
        return self.sources[name]


def _load_env() -> dict[str, str]:
    """Values from the nearest .env above the working directory, overridden by real env vars."""
    values: dict[str, str] = {}
    env_file = find_dotenv(usecwd=True) or str(PROJECT_DIR.parent / ".env")
    if Path(env_file).is_file():
        values.update({k: v for k, v in dotenv_values(env_file).items() if v is not None})
    values.update(os.environ)
    return values


def load_config(path: Path | None = None) -> Config:
    path = Path(os.environ.get("LAKE_EXPLORER_CONFIG", path or DEFAULT_CONFIG))
    if not path.is_file():
        raise ConfigError(f"Sources file not found: {path}")
    raw = tomllib.loads(path.read_text())
    env = _load_env()

    stores: dict[str, Store] = {}
    for name, spec in raw.get("store", {}).items():
        prefix = spec.get("env_prefix", "").rstrip("_")
        missing = [k for k in ("ENDPOINT", "ACCESS_KEY", "SECRET_KEY") if not env.get(f"{prefix}_{k}")]
        if missing:
            wanted = ", ".join(f"{prefix}_{k}" for k in missing)
            raise ConfigError(f"Store '{name}' is missing settings in .env: {wanted}")
        bucket = spec.get("bucket") or env.get(f"{prefix}_BUCKETS", "").split(",")[0].strip()
        if not bucket:
            raise ConfigError(f"Store '{name}' has no bucket: set {prefix}_BUCKETS in .env")
        stores[name] = Store(
            name=name,
            endpoint=env[f"{prefix}_ENDPOINT"],
            access_key=env[f"{prefix}_ACCESS_KEY"],
            secret_key=env[f"{prefix}_SECRET_KEY"],
            region=env.get(f"{prefix}_REGION") or "us-east-1",
            bucket=bucket,
        )

    trinos: dict[str, TrinoServer] = {}
    for name, spec in raw.get("trino", {}).items():
        if name in stores:
            raise ConfigError(f"'{name}' is the name of both a store and a Trino in sources.toml; rename one")
        prefix = spec.get("env_prefix", "").rstrip("_")
        if not prefix or not spec.get("catalog"):
            raise ConfigError(f"Trino '{name}' needs env_prefix and catalog in sources.toml")
        port = env.get(f"{prefix}_PORT") or "443"
        if not port.isdigit():
            raise ConfigError(f"{prefix}_PORT in .env must be a number. It is '{port}'.")
        trinos[name] = TrinoServer(
            name=name,
            env_prefix=prefix,
            host=re.sub(r"^https?://", "", env.get(f"{prefix}_HOST", "")).rstrip("/"),
            port=int(port),
            user=env.get(f"{prefix}_USER", ""),
            password=env.get(f"{prefix}_PASSWORD", ""),
            catalog=spec["catalog"],
        )

    sources: dict[str, Source] = {}
    for spec in raw.get("source", []):
        name = spec["name"]
        if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", name):
            raise ConfigError(f"Source name '{name}' must be letters, digits and underscores")
        if name in sources:
            raise ConfigError(f"Two sources are called '{name}' in sources.toml")
        kind = spec.get("kind", "iceberg")
        if kind == "trino":
            if spec.get("trino") not in trinos:
                raise ConfigError(f"Source '{name}' refers to unknown Trino '{spec.get('trino')}'")
            sources[name] = Source(
                name=name,
                store=None,
                kind=kind,
                path="",
                description=spec.get("description", ""),
                notes=spec.get("notes", ""),
                trino=trinos[spec["trino"]],
                schema=spec.get("schema") or name,
                needs_filter=dict(spec.get("needs_filter", {})),
            )
            continue
        if spec.get("store") not in stores:
            raise ConfigError(f"Source '{name}' refers to unknown store '{spec.get('store')}'")
        if kind not in ("iceberg", "parquet"):
            raise ConfigError(f"Source '{name}' has kind '{kind}'; use 'iceberg', 'parquet' or 'trino'")
        sources[name] = Source(
            name=name,
            store=stores[spec["store"]],
            kind=kind,
            path=spec["path"].strip("/"),
            description=spec.get("description", ""),
            notes=spec.get("notes", ""),
            tables=dict(spec.get("tables", {})),
        )
    return Config(stores=stores, sources=sources, trinos=trinos)
