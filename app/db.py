"""Database access layer.

A thin abstraction over SQLite (default, zero-config) and MySQL (production).
Every query goes through parameterized statements, which closes the SQL
injection holes present in the original scripts.

The public API intentionally stays tiny:

    db = Database(url)
    db.execute("INSERT INTO patients (name) VALUES (?)", ["Asha"])
    rows = db.query("SELECT * FROM patients WHERE name = ?", ["Asha"])
    row  = db.query_one("SELECT * FROM patients WHERE id = ?", [1])

Placeholders are always written as ``?``; they are translated to ``%s`` for
MySQL automatically.
"""

from __future__ import annotations

import sqlite3
from collections.abc import Sequence
from typing import Any
from urllib.parse import unquote, urlparse


class Database:
    """Dialect-aware connection helper for SQLite and MySQL."""

    def __init__(self, url: str) -> None:
        self.url = url
        self.dialect = "mysql" if url.startswith("mysql") else "sqlite"
        self._sqlite_path = self._parse_sqlite_path(url) if self.dialect == "sqlite" else None
        # Keep a single in-memory connection alive for the lifetime of the app,
        # otherwise ``sqlite:///:memory:`` would reset between calls.
        self._memory_conn: sqlite3.Connection | None = None
        if self._sqlite_path == ":memory:":
            self._memory_conn = self._new_sqlite_connection()

    # -- connection management ----------------------------------------------
    @staticmethod
    def _parse_sqlite_path(url: str) -> str:
        # Formats: sqlite:///relative.db, sqlite:////abs/path.db, sqlite:///:memory:
        path = url.replace("sqlite:///", "", 1)
        return path or ":memory:"

    def _new_sqlite_connection(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self._sqlite_path, check_same_thread=False)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        return conn

    def _connect(self):
        if self.dialect == "sqlite":
            if self._memory_conn is not None:
                return self._memory_conn
            return self._new_sqlite_connection()

        # MySQL is an optional dependency; only imported when actually used.
        import mysql.connector  # type: ignore

        parsed = urlparse(self.url)
        return mysql.connector.connect(
            host=parsed.hostname or "localhost",
            port=parsed.port or 3306,
            user=unquote(parsed.username or "root"),
            password=unquote(parsed.password or ""),
            database=(parsed.path or "/").lstrip("/") or "hospital",
        )

    def _translate(self, sql: str) -> str:
        return sql.replace("?", "%s") if self.dialect == "mysql" else sql

    def _is_persistent(self, conn) -> bool:
        return conn is self._memory_conn

    # -- query helpers -------------------------------------------------------
    def execute(self, sql: str, params: Sequence[Any] | None = None) -> int:
        """Run a write statement; returns lastrowid (or affected row id)."""
        conn = self._connect()
        try:
            cur = conn.cursor()
            cur.execute(self._translate(sql), tuple(params or ()))
            conn.commit()
            return cur.lastrowid
        finally:
            if not self._is_persistent(conn):
                conn.close()

    def query(self, sql: str, params: Sequence[Any] | None = None) -> list[dict[str, Any]]:
        """Run a read statement; returns a list of plain dicts."""
        conn = self._connect()
        try:
            cur = conn.cursor(dictionary=True) if self.dialect == "mysql" else conn.cursor()
            cur.execute(self._translate(sql), tuple(params or ()))
            rows = cur.fetchall()
            if self.dialect == "sqlite":
                return [dict(r) for r in rows]
            return [dict(r) for r in rows]
        finally:
            if not self._is_persistent(conn):
                conn.close()

    def query_one(self, sql: str, params: Sequence[Any] | None = None) -> dict[str, Any] | None:
        rows = self.query(sql, params)
        return rows[0] if rows else None

    # -- schema --------------------------------------------------------------
    def init_schema(self) -> None:
        """Create tables if they do not already exist (idempotent)."""
        autoinc = "INTEGER PRIMARY KEY AUTOINCREMENT" if self.dialect == "sqlite" else "INT AUTO_INCREMENT PRIMARY KEY"
        ts = "TEXT DEFAULT (datetime('now'))" if self.dialect == "sqlite" else "DATETIME DEFAULT CURRENT_TIMESTAMP"

        statements = [
            f"""CREATE TABLE IF NOT EXISTS users (
                    id {autoinc},
                    username VARCHAR(50) UNIQUE NOT NULL,
                    password_hash VARCHAR(255) NOT NULL,
                    role VARCHAR(20) NOT NULL DEFAULT 'admin',
                    created_at {ts}
                )""",
            f"""CREATE TABLE IF NOT EXISTS patients (
                    id {autoinc},
                    name VARCHAR(100) NOT NULL,
                    age INT NOT NULL,
                    problem VARCHAR(200) NOT NULL,
                    phone VARCHAR(20) NOT NULL,
                    created_at {ts}
                )""",
            f"""CREATE TABLE IF NOT EXISTS doctors (
                    id {autoinc},
                    name VARCHAR(100) NOT NULL,
                    age INT NOT NULL,
                    department VARCHAR(100) NOT NULL,
                    phone VARCHAR(20) NOT NULL,
                    created_at {ts}
                )""",
            f"""CREATE TABLE IF NOT EXISTS workers (
                    id {autoinc},
                    name VARCHAR(100) NOT NULL,
                    age INT NOT NULL,
                    work_type VARCHAR(100) NOT NULL,
                    phone VARCHAR(20) NOT NULL,
                    created_at {ts}
                )""",
        ]
        for stmt in statements:
            self.execute(stmt)
