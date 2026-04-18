from dotenv import load_dotenv
import os

load_dotenv()

print("APP_NAME:", os.getenv("APP_NAME"))
print("APP_ENV:", os.getenv("APP_ENV"))
print("AWS_ENDPOINT_URL:", os.getenv("AWS_ENDPOINT_URL"))
print("REPORTS_BUCKET:", os.getenv("REPORTS_BUCKET"))
print("OLLAMA_MODEL:", os.getenv("OLLAMA_MODEL"))
