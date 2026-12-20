from http.server import HTTPServer, SimpleHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
from pathlib import Path
import json
import math

PORT = 8001
STATIC_DIR = Path(__file__).resolve().parent / "static"

# Пары единиц соответствуют функциям учебного проекта «Конвертер величин».
# Названия единиц: c, f, km, mi, kg, lb.
COEFFICIENTS = {("km", "mi"): 1 / 1.609344,
                ("kg", "lb"): 2.2046226218,
                ("lb", "kg"): 1 / 2.2046226218}
PAIRS = set(COEFFICIENTS) | {("c", "f"), ("f", "c")}
UNITS = {"c", "f", "km", "mi", "kg", "lb"}


def validate(value_raw, source, target):
    if not value_raw.strip() or not source or not target:
        return None, "Параметры value, from и to обязательны"
    try:
        value = float(value_raw)
    except ValueError:
        return None, "Параметр value должен быть числом"
    if not math.isfinite(value):
        return None, "Число должно быть конечным (nan и inf недопустимы)"
    if abs(value) > 1000000:
        return None, "Число должно быть в диапазоне от -1000000 до 1000000"
    if source not in UNITS or target not in UNITS:
        return None, "Неизвестная единица измерения"
    if (source, target) not in PAIRS:
        return None, "Недопустимое направление преобразования"
    if source == "c" and value < -273.15:
        return None, "Температура не может быть ниже -273,15 °C"
    if source == "f" and value < -459.67:
        return None, "Температура не может быть ниже -459,67 °F"
    if source in {"km", "kg", "lb"} and value < 0:
        return None, "Длина и масса не могут быть отрицательными"
    return value, None


def convert(value, source, target):
    if (source, target) == ("c", "f"):
        return round(value * 9 / 5 + 32, 2)
    if (source, target) == ("f", "c"):
        return (value - 32) * 5 / 9
    return value * COEFFICIENTS[(source, target)]


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(STATIC_DIR), **kwargs)

    def do_GET(self):
        if urlparse(self.path).path == "/api/convert":
            self.handle_convert()
        else:
            super().do_GET()

    def handle_convert(self):
        query = parse_qs(urlparse(self.path).query, keep_blank_values=True)
        raw = query.get("value", [""])[0]
        source = query.get("from", [""])[0]
        target = query.get("to", [""])[0]
        value, error = validate(raw, source, target)
        if error is not None:
            self.send_json({"error": error}, status=400)
            return
        self.send_json({"result": convert(value, source, target)})

    def send_json(self, data, status=200):
        body = json.dumps(data, ensure_ascii=False, allow_nan=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        print(format % args, flush=True)


if __name__ == "__main__":
    print(f"Сервер запущен: http://localhost:{PORT}", flush=True)
    print("Остановка: Ctrl+C", flush=True)
    try:
        HTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
    except KeyboardInterrupt:
        print("Сервер остановлен")
