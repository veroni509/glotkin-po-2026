# Конвертер величин

## Как запустить сервер

Python 3, дополнительные библиотеки не нужны. В терминале из папки `glotkin_server`:

```powershell
python server.py
```

Откройте http://localhost:8001. Остановка: Ctrl+C.

Проверка API (PowerShell):

```powershell
curl.exe -i "http://localhost:8001/api/convert?value=0&from=c&to=f"
```

Сервер проверяет обязательность, тип, конечность, диапазон и предметные ограничения. Клиент отображает ошибки, сервер возвращает JSON и HTTP 400 при некорректном вводе.
