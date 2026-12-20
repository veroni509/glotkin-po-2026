const form = document.getElementById("convert-form");
const result = document.getElementById("result");
function showError(message) { document.getElementById("error").textContent = message; }
function validate(raw, source, target) {
    if (!raw) return "Введите значение";
    const value = Number(raw);
    if (!Number.isFinite(value)) return "Введите конечное число";
    if (Math.abs(value) > 1000000) return "Допустимый диапазон: от -1000000 до 1000000";
    if (!["c,f", "f,c", "km,mi", "kg,lb", "lb,kg"].includes(source + "," + target)) return "Выберите направление перевода";
    if ((source === "c" && value < -273.15) || (source === "f" && value < -459.67)) return "Температура ниже абсолютного нуля";
    if (["km", "kg", "lb"].includes(source) && value < 0) return "Длина и масса не могут быть отрицательными";
    return "";
}
async function calculate() {
    const value = document.getElementById("value").value.trim();
    const [source, target] = document.getElementById("pair").value.split(",");
    result.textContent = "";
    showError("");
    const error = validate(value, source, target);
    if (error) { showError(error); return; }
    try {
        const params = new URLSearchParams({value, from: source, to: target});
        const response = await fetch("/api/convert?" + params.toString());
        const data = await response.json();
        if (!response.ok) {
            showError("Сервер отклонил запрос: " + data.error);
            result.textContent = "";
            return;
        }
        result.textContent = "Результат: " + data.result;
    } catch (error) { showError("Не удалось получить ответ сервера"); }
}
form.addEventListener("submit", event => { event.preventDefault(); calculate(); });
