from src.models.settings.metadata import metadata
from sqlalchemy import Table, Column, Integer, String

Users = Table(
    "users",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("username", String(255), nullable=True),
    Column("age", Integer),
    Column("uf", String(2)),
)
