"""Initialize database."""
import sys
sys.path.insert(0, "/Users/nikhilchivukula/Code/Cinelog/backend")

from app.db import create_db_and_tables

if __name__ == "__main__":
    create_db_and_tables()
    print("Database initialized successfully!")
