import os
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

# load database creadentials i.e reads the .env file
load_dotenv()

# retrieves respective database connection detail
DB_USER=os.getenv("DB_USER")
DB_PASSWORD=os.getenv("DB_PASSWORD")
DB_HOST=os.getenv("DB_HOST")
DB_PORT=os.getenv("DB_PORT")
DB_NAME=os.getenv("DB_NAME")

#construct database connection URL
DATABASE_URL=(f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}"
              f"@{DB_HOST}:{DB_PORT}/{DB_NAME}")

#create SQLAlchemy engine
engine=create_engine(DATABASE_URL)

#test database connection
def test_connection():
    with engine.connect() as connection:
        result=connection.execute(text("SELECT DATABASE()"))
        print("Connected to:",result.scalar())