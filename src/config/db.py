from langchain_community.utilities import SQLDatabase
import os
from sqlalchemy.exc import OperationalError
import dotenv

dotenv.load_dotenv()

# Database configuration with defaults
DATABASE_USERNAME = os.getenv("DATABASE_USERNAME")
DATABASE_PASSWORD = os.getenv("DATABASE_PASSWORD")
DATABASE_HOST = os.getenv("DATABASE_HOST")
DATABASE_PORT = os.getenv("DATABASE_PORT")
DATABASE_NAME = os.getenv("DATABASE_NAME")

DATABASE_URI = f"postgresql://{DATABASE_USERNAME}:{DATABASE_PASSWORD}@{DATABASE_HOST}:{DATABASE_PORT}/{DATABASE_NAME}"
print(DATABASE_URI)
# Initialize LangChain SQLDatabase
try:
    print(f"Attempting to connect to: {DATABASE_URI}")
    print(f"Environment variables:")
    print(f"  DATABASE_USERNAME: {os.getenv('DATABASE_USERNAME', 'NOT SET')}")
    print(
        f"  DATABASE_PASSWORD: {'*' * len(os.getenv('DATABASE_PASSWORD', '')) if os.getenv('DATABASE_PASSWORD') else 'NOT SET'}"
    )
    print(f"  DATABASE_HOST: {os.getenv('DATABASE_HOST', 'NOT SET')}")
    print(f"  DATABASE_PORT: {os.getenv('DATABASE_PORT', 'NOT SET')}")
    print(f"  DATABASE_NAME: {os.getenv('DATABASE_NAME', 'NOT SET')}")

    db_session = SQLDatabase.from_uri(DATABASE_URI)
    print(f"✅ Successfully connected to PostgreSQL database!")
    print(f"Database dialect: {db_session.dialect}")
    print(f"Available tables: {db_session.get_usable_table_names()}")
except OperationalError as e:
    print(f"❌ Database connection failed: {e}")
    print(f"Connection string: {DATABASE_URI}")
    print("Troubleshooting steps:")
    print(
        "1. Test direct connection: psql -h localhost -p 5432 -U prasath -d deall_api_new_development"
    )
    print(
        "2. Check if database exists: psql -h localhost -p 5432 -U prasath -d postgres -c '\\l'"
    )
    raise e
