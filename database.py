

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-c40200543c16499ba81c21a728912d34-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3ODE0NjgwMTAsInAiOnsicm9hIjp7Im5zIjpbIjAxOWVjN2M0LThlMDEtN2E0OC04YjhhLWY0NmZhMmUyZjJjYyJdfSwicnciOnsibnMiOlsiMDE5ZWM3YzQtOGUwMS03YTQ4LThiOGEtZjQ2ZmEyZTJmMmNjIl19fSwicmlkIjoiOWQ0ODY5MDMtNDQ0Yy00MzAwLTlhNTMtOGEwOGQ2NTM5MTljIn0.VuOdnjh-JHxxgiKRvS0kn0_pPKq0D3kjzEJJ0S_ropzu2w9CwPUyPOLqZ8haCA2zigrH-N-HeWA_hTSnrB7BDg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

