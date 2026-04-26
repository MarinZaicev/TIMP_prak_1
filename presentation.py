from business_logic import SecurityService


class ConsoleUI:
    def __init__(self, service: SecurityService):
        self.service = service

    def show_menu(self):
        while True:
            print("\n=== Система мониторинга интернет-безопасности ===")
            print("1. Проверить ссылку")
            print("2. Показать историю проверок")
            print("3. Выход")

            choice = input("Выберите пункт меню: ").strip()

            if choice == "1":
                self.check_url()
            elif choice == "2":
                self.show_history()
            elif choice == "3":
                print("Выход из программы.")
                break
            else:
                print("Некорректный ввод. Повторите попытку.")

    def check_url(self):
        url = input("Введите ссылку: ").strip()
        result = self.service.analyze_url(url)

        print("\nРезультат проверки:")
        print(f"Ссылка: {result.url}")
        print(f"Уровень риска: {result.risk_level}")
        print(f"Причина: {result.reason}")

    def show_history(self):
        history = self.service.get_history()

        if not history:
            print("История проверок пуста.")
            return

        print("\nИстория проверок:")
        for index, item in enumerate(history, start=1):
            print(f"{index}. {item.url} | {item.risk_level} | {item.reason}")