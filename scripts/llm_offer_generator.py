import json
import urllib.request

def generate_retention_offer(customer_profile: dict, ollama_url: str = "http://localhost:11434/api/generate") -> str:
    """Генерирует персональное предложение по удержанию клиента через локальную LLM или fallback-правила."""
    prob = float(customer_profile.get("PredictionProbability", 0.0))
    contract = str(customer_profile.get("Contract_std", ""))
    internet = str(customer_profile.get("InternetService", ""))
    tenure = int(customer_profile.get("tenure", 0))

    prompt = (
        f"Ты аналитик удержания телеком-компании. Сформируй краткий оффер (1 предложение) для клиента: "
        f"вероятность оттока {prob:.0%}, стаж {tenure} мес., интернет {internet}, контракт {contract}."
    )

    try:
        payload = json.dumps({"model": "llama3", "prompt": prompt, "stream": False}).encode("utf-8")
        req = urllib.request.Request(ollama_url, data=payload, headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=2.0) as resp:
            result = json.loads(resp.read().decode("utf-8"))
            if result.get("response"):
                return result["response"].strip()
    except Exception:
        pass

    if prob >= 0.50:
        if "MONTH-TO-MONTH" in contract:
            return "ВЫСОКИЙ РИСК: Годовой контракт со скидкой 15% + бесплатная техподдержка 3 мес."
        return "ВЫСОКИЙ РИСК: Персональный звонок менеджера и бонус 500 руб. на счёт."
    elif prob >= 0.25:
        return "СРЕДНИЙ РИСК: Push-оффер с кэшбэком 10% за автоплатёж."
    return "НИЗКИЙ РИСК: Стандартная программа лояльности и допродажа сервисов."