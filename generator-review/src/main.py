from slowapi.middleware import SlowAPIASGIMiddleware
import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.infrastructure.api.routers import all_routers
from src.infrastructure.api.api_features import limiter

app = FastAPI(
    title="Генератор отзывов"
)

# Список разрешенных источников. Можно указать конкретные домены или использовать '*' для всех.
origins = [
    "*", # Не рекомендуется для продакшена
]

# Добавление CORSMiddleware к приложению
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],  # Разрешить все методы (GET, POST, PUT и т.д.)
    allow_headers=["*"],  # Разрешить все заголовки
)

# Добавление промежуточного слоя для обработки лимитирования
# app.add_middleware(SlowAPIASGIMiddleware)

for router in all_routers:
    app.include_router(router)


if __name__ == "__main__":
    uvicorn.run(app="main:app", reload=True)