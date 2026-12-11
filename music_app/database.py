import sqlite3

import click
from flask import current_app, g
from werkzeug.security import generate_password_hash


def get_db():
    if "db" not in g:
        current_app.config["DATABASE"].parent.mkdir(parents=True, exist_ok=True)
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


def close_db(_error=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    db = get_db()
    with current_app.open_resource("schema.sql") as schema_file:
        db.executescript(schema_file.read().decode("utf-8"))
    # Keep existing internship databases working when new fields are added.
    for table, column, definition in (
        ("users", "role", "TEXT NOT NULL DEFAULT 'listener'"),
        ("users", "is_active", "INTEGER NOT NULL DEFAULT 1"),
        ("tracks", "owner_id", "INTEGER REFERENCES users(id) ON DELETE SET NULL"),
        ("tracks", "category", "TEXT NOT NULL DEFAULT 'song'"),
        ("tracks", "is_approved", "INTEGER NOT NULL DEFAULT 1"),
        ("tracks", "play_count", "INTEGER NOT NULL DEFAULT 0"),
    ):
        existing = {row["name"] for row in db.execute(f"PRAGMA table_info({table})")}
        if column not in existing:
            db.execute(f"ALTER TABLE {table} ADD COLUMN {column} {definition}")
    db.commit()


@click.command("init-db")
def init_db_command():
    init_db()
    click.echo("Initialized the music player database.")


@click.command("create-admin")
@click.option("--email", prompt=True)
@click.option("--username", prompt="Admin name", default="Admin")
@click.password_option(confirmation_prompt=True)
def create_admin_command(email, username, password):
    """Create or promote an admin account without putting its password in source code."""
    db = get_db()
    email = email.strip().lower()
    username = username.strip()
    if not email or not username or not password:
        raise click.BadParameter("Email, admin name, and password are required.")
    existing = db.execute("SELECT id FROM users WHERE email = ?", (email,)).fetchone()
    password_hash = generate_password_hash(password)
    if existing:
        db.execute(
            "UPDATE users SET username = ?, password_hash = ?, role = 'admin', is_active = 1 WHERE id = ?",
            (username, password_hash, existing["id"]),
        )
    else:
        db.execute(
            "INSERT INTO users (username, email, password_hash, role) VALUES (?, ?, ?, 'admin')",
            (username, email, password_hash),
        )
    db.commit()
    click.echo(f"Admin account ready for {email}.")


def init_app(app):
    app.teardown_appcontext(close_db)
    app.cli.add_command(init_db_command)
    app.cli.add_command(create_admin_command)
