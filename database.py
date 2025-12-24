

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-e5cfdc228f094a86b3ac7e02a0399738-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY2MDA4ODIsInAiOnsicm9hIjp7Im5zIjpbIjQ2NTdhMTE2LTA5NzAtNGE5NC04ZWIxLThjMTUxZTJmOGQyMiJdfSwicnciOnsibnMiOlsiNDY1N2ExMTYtMDk3MC00YTk0LThlYjEtOGMxNTFlMmY4ZDIyIl19fSwicmlkIjoiOGUwODgxNzQtNjAyOS00ZmExLTliMDktMDJhMzkyNmQ3ZmFjIn0.njAlLoyalyyCdnsgpj8wAUWerkrvXBhLFDKXYhuoySFX9qX-Adri3zcetYPNqPXN1souaEoU-F6yfkE5wlG3Bw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

