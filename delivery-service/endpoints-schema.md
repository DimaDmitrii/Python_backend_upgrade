/api/v1/
│
├── parcels/                 # посылки
│   ├── GET                  # список
│   ├── POST                 # создать
│   └── {id}/
│       └── GET              # детали
│
├── parcel-types/            # типы посылок
│   └── GET
│
└── tasks/
    └── calculate-delivery/  # ручной запуск задачи

URL → Router → ViewSet → Action → Serializer → Model

| HTTP   | URL              | Method ViewSet     |
| ------ | ---------------- | ------------------ |
| GET    | `/parcels/`      | `list()`           |
| POST   | `/parcels/`      | `create()`         |
| GET    | `/parcels/{id}/` | `retrieve()`       |
| PUT    | `/parcels/{id}/` | `update()`         |
| PATCH  | `/parcels/{id}/` | `partial_update()` |
| DELETE | `/parcels/{id}/` | `destroy()`        |



Ключевые исключения rest_framework.exceptions:
 - APIException: Базовый класс для всех исключений.
 - ValidationError: HTTP 400 (ошибка валидации данных).
 - PermissionDenied: HTTP 403 (доступ запрещен).
 - NotFound: HTTP 404 (объект не найден).
 - MethodNotAllowed: HTTP 405 (метод не разрешен).
Если исключение не обработано DRF, оно приведет к стандартной ошибке 500 "Server error"