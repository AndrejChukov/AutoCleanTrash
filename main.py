import winshell
import pythoncom
import datetime


def clean_trash():
    try:
        pythoncom.CoInitialize()
        if not list(winshell.recycle_bin()):
            return "Ваша корзина уже пуста"
        else:
            counter_files =  len(list(winshell.recycle_bin()))
            winshell.recycle_bin().empty(confirm=False, show_progress=False, sound=False)
            return f"Корзина успешно очищена. Удалено {counter_files} файлов"

    except Exception as e:
        return f"Произошла ошибка при очистке корзины: {e}"

    finally:
        pythoncom.CoUninitialize()

if __name__ == "__main__":
    log_file_path = r"C:\Users\Андрей\Desktop\python\CleanTrash\logs\log.txt"
    with open(log_file_path, "a", encoding="utf-8") as f:
        f.write(f"\n ---Запуск скрипта в {datetime.datetime.now()} ---\n")
        f.write(clean_trash())
