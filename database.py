

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-481849e99290460ca17a929eba0232db-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3ODE2NzM2MzgsInAiOnsicm9hIjp7Im5zIjpbIjAxOWVkNDA2LTMxMDEtNzE5NC04OTgzLTM4NDYxNjlmYjFhNiJdfSwicnciOnsibnMiOlsiMDE5ZWQ0MDYtMzEwMS03MTk0LTg5ODMtMzg0NjE2OWZiMWE2Il19fSwicmlkIjoiMGE1MzMyNjMtMTdhYi00ZDQwLWJjNjUtMjIzOGFkODIyNTBjIn0.V4eR2990WdVNiqtYHQsJe538XYoih8nbJKq_49jrwdW3RsWI_3W1GSReHmKAUhLWCe63Afic1_aqfZZmw45dBg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

