# import time
# import psycopg2
# from psycopg2.extras import RealDictCursor
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker 
from .config import settings

# Default one
#SQLALCHEMY_DATABASE_URL=  'postgresql://<username>:<password>@<ip-address/hostname>/<database_name>'

SQLALCHEMY_DATABASE_URL=  f'postgresql://{settings.database_username}:{settings.database_password}@{settings.database_hostname}:{settings.database_port}/{settings.database_name}'

engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(autoflush= False, bind= engine, autocommit = False)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



# Reference for running raw sql into Database

# MAX_RETRIES = 5
# RETRY_DELAY = 3  # seconds

# for attempt in range(1, MAX_RETRIES + 1):
#     try:
#         conn = psycopg2.connect(
#             host='localhost',
#             database='fastapi',
#             user='postgres',
#             password='6369Brutal!',
#             cursor_factory=RealDictCursor
#         )
#         cursor = conn.cursor()
#         print("Database connection was successful.")
#         break
#     except Exception as error:
#         print(f"Attempt {attempt} failed: {error}")
#         if attempt == MAX_RETRIES:
#             print("Could not connect to the database after multiple attempts. Exiting...")
#             raise  # Or use sys.exit(1) if you want to terminate the script
#         print(f"Retrying in {RETRY_DELAY} seconds...\n")
#         time.sleep(RETRY_DELAY)