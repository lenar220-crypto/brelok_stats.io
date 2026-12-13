import subprocess
import json

import shutil
import tkinter as tk
from pathlib import Path
from tkinter import filedialog

words = [
    "\n\nответ: ",
    "добавить",
    "удалить",
    "\n\n\n\n\n\n\n\n",
    "имя того что хотите"
]

categories = {
    "1": "done",
    "2": "wip",
    "3": "future",
    "4": "frozen",
    "5": "cancelled"
}


script_path = Path(__file__).resolve().parent
bg_path = Path(__file__).resolve().parent / "backgrounds"


with open("projects_info.json", "r", encoding="utf-8") as file:
    data = json.load(file)


def save_data():
    with open("projects_info.json", "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)

def photo(multiple):
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)

    filetypes = [
        ("фотки", "*.jpg *.jpeg *.png *.bmp *.webp"),
        ("все", "*.*"),
    ]

    if multiple:
        file_paths = filedialog.askopenfilenames(
            title="выбери фотки",
            filetypes=filetypes,
        )
    else:
        file_path = filedialog.askopenfilename(
            title="выбери фото",
            filetypes=filetypes,
        )

        file_paths = (file_path,) if file_path else ()

    root.destroy()

    if not file_paths:
        return [] if multiple else None

    scrpt_path = script_path
    if multiple:
        scrpt_path = bg_path

    else:
        scrpt_path /= "icons"

    scrpt_path.mkdir(parents=True, exist_ok=True)

    saved_names = []
    for path_str in file_paths:
        source_path = Path(path_str)
        destination_path = scrpt_path / source_path.name

        if source_path.resolve() != destination_path.resolve():
            shutil.copy2(source_path, destination_path)

        saved_names.append(source_path.name)

    if multiple:
        return saved_names
    else:
        return saved_names[0]


def remove_bg(name, bg_folder):
    file_path = script_path

    if bg_folder:
        file_path = bg_path
    else:
        file_path /= "icons"

    file_path /= name

    if not file_path.exists() or not file_path.is_file():
        print("нету")
        return

    file_path.unlink()
    print("удалил")

def remove_info(category, name):
    key = categories[category]

    if name in data[key]:
        remove_bg(data[key][name]["icon_name"], False)
        del data[key][name]

        save_data()
        print(f"удалён из {key}")
    else:
        print(f"{name} не найден в категории {key}")

def add(category, name, info, date, icon_name):
    key = categories[category]

    data[key][name] = {
        "info": info,
        "date": date,
        "icon_name": icon_name
    }

    save_data()
    print(f"добавлен в {key}")

def check(answer, max):
    if not answer.isdigit(): return
    if int(answer) >= max: return

    return True



def change_info():
    category = input(f"дай число категории:\n1. сделано\n2. в процессе\n3. в будущем\n4. замороженно\n5. отменено{words[0]}")
    if check(category, 6) != True: return

    print(words[3])

    action = input(f"какое действие?\n1. {words[1]} \n2. {words[2]}{words[0]}")
    if check(action, 3) != True: return

    print(words[3])

    name = input(f"{words[4]} {words[int(action)]}?{words[0]}")
    if name.isdigit(): return

    print(words[3])

    if action == "1":
        info = input(f"описание?{words[0]}")
        print(words[3])
        date = input(f"дата?{words[0]}")
        print(words[3])

        path = photo(False)
        if not path: return

        add(category, name, info, date, path)

    else:
        remove_info(category, name)

def bg():
    name = input(f"дай число действия:\n1. удалить фон\n2. добавить фон{words[0]}")
    if check(name, 3) != True: return

    if name == "1":
        path = input(f"имя иконки?{words[0]}")
        if path.isdigit(): return

        remove_bg(path, True)

    else:
        photo(True)



def dialog():
    answer = input(f"дай число действия:\n1. изменить инфу\n2. что то связанное с фоном\n3. сохранить{words[0]}")
    if check(answer, 4) != True: return

    if answer == "1":
        change_info()

    elif answer == "2":
        bg()

    else:
        subprocess.run(["saver.bat"], check=True)

while True:
    print(words[3])
    dialog()