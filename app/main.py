from fastapi import Depends , FastAPI
from pyrate_limiter import Duration, Limiter, Rate
from fastapi_limiter.depends import RateLimiter





app = FastAPI()

# uv run fastapi dev app/main.py
# uv run fastapi dev
# 