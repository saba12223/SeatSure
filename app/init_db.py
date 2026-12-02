
from app.database import engine, Base
from app import models

# Create all database tables
Base.metadata.create_all(bind=engine)

print("SeatSure database tables created successfully!")
