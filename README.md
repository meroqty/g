# ДЗ 7. gRPC и асинхронность

Учебный сервис каталога товаров. GetProduct — unary, ListProducts — server streaming.

## Запуск

Установить Python 3 и зависимости:

```bash
python -m pip install grpcio protobuf
```

Запустить сервер:

```bash
python server.py
```

В другом терминале:

```bash
python client.py
python client_async.py
```

Асинхронный клиент проверяет стриминг, измеряет время пяти последовательных и пяти параллельных запросов, проверяет ошибки INVALID_ARGUMENT, NOT_FOUND и DEADLINE_EXCEEDED. Для сравнения сервер имитирует задержку 120 мс на запрос GetProduct.

Остановка сервера: Ctrl+C.

Файл catalog_pb2.py содержит классы сообщений, построенные из дескриптора, полученного компилятором protoc. Методы gRPC зарегистрированы через стандартный API grpcio без отдельного файла со stub-классами.
