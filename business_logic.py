from models import URLCheck
from data_access import InMemoryRepository


class SecurityService:
    def __init__(self, repository: InMemoryRepository):
        self.repository = repository

    def analyze_url(self, url: str) -> URLCheck:
        url = url.strip()
        url_lower = url.lower()

        if not url:
            result = URLCheck(
                url=url,
                risk_level="Высокий",
                reason="Пустая строка вместо ссылки"
            )
        elif not (url.startswith("http://") or url.startswith("https://")):
            result = URLCheck(
                url=url,
                risk_level="Высокий",
                reason="Некорректный протокол ссылки"
            )
        elif "login" in url_lower and "secure" not in url_lower:
            result = URLCheck(
                url=url,
                risk_level="Средний",
                reason="Подозрительная страница авторизации"
            )
        elif any(word in url_lower for word in ["free-money", "bonus", "casino", "hack", "crack"]):
            result = URLCheck(
                url=url,
                risk_level="Высокий",
                reason="Обнаружены подозрительные ключевые слова"
            )
        elif len(url) > 80:
            result = URLCheck(
                url=url,
                risk_level="Средний",
                reason="Слишком длинная ссылка"
            )
        else:
            result = URLCheck(
                url=url,
                risk_level="Низкий",
                reason="Явных угроз не обнаружено"
            )

        self.repository.save_check(result)
        return result

    def get_history(self):
        return self.repository.get_all_checks()