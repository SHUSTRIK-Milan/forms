from dotenv import load_dotenv
import os

load_dotenv() # Загрузка данных из .env

database_hostname = os.getenv("HOSTNAME")
database_user = os.getenv("POSTGRES_USER")
database_password = os.getenv("POSTGRES_PASSWORD")
database_db = os.getenv("POSTGRES_DB")
database_url = f"postgresql+psycopg2://{database_user}:{database_password}@{database_hostname}:5432/{database_db}"

secret_key = os.getenv("SECRET_KEY")
algorithm = os.getenv("ALGORITHM")
access_token_expire_minutes = os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES")