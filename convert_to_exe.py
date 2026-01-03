import os
import sys

try:
    import PyInstaller
    from helpers.console_helpers import try_ask_option_number
    from helpers.win_helpers import rerun_as_admin
except ImportError or ModuleNotFoundError:
    from helpers.python_helpers import install_pip, install_libs, install_requirements_from_file

    install_pip()
    install_requirements_from_file()
    install_libs(["pyinstaller"])
    input("\nУстановились недостающие библиотеки. Пожалуйста, перезапустите скрипты\n")
    sys.exit()


def generate_exe(file_name: str, exe_name: str):
    os.system(f"python -m PyInstaller --noconfirm --onefile --console {file_name} --name {exe_name}")


def main():
    options = [
        "Все скрипты",
        "Сканер",
        "Ворнинги",
        "Запуск моков",
        "Все сразу",
        "Выйти"]
    while True:
        option = try_ask_option_number(options, "Из чего сделаем exe?")
        if option == -1:
            continue
        elif option == len(options):
            print("\nСпасибо, что воспользовались скриптами :)\n")
            sys.exit()
        elif option == 1:
            generate_exe("main.py", "cashbox_scripts")
        elif option == 2:
            generate_exe("scanner.py", "market_scanner")
        elif option == 3:
            generate_exe("market_warnings.py", "market_warnings")
        elif option == 4:
            generate_exe("start_cashbox_with_mocks.py", "start_cashbox_with_mocks")
        elif option == 5:
            generate_exe("start_cashbox_with_mocks.py", "start_cashbox_with_mocks")
            generate_exe("scanner.py", "market_scanner")
            generate_exe("market_warnings.py", "market_warnings")
            generate_exe("main.py", "cashbox_scripts")


if __name__ == "__main__":
    rerun_as_admin()
    main()
