from data_access import InMemoryRepository
from business_logic import SecurityService
from presentation import ConsoleUI


def main():
    repository = InMemoryRepository()
    service = SecurityService(repository)
    ui = ConsoleUI(service)
    ui.show_menu()


if __name__ == "__main__":
    main()