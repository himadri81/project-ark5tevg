from dotenv import load_dotenv
import os

load_dotenv()

ENV_CONSTANT = os.getenv("ENV_CONSTANT")

print(ENV_CONSTANT)
