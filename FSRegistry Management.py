import argparse
import os
import shutil
import winreg

# C:\Users\Admin\Desktop\N.txt
# C:\Users\Admin\Desktop\Kuda

parser = argparse.ArgumentParser()
parser.add_argument("-a", "--action", type=int, help='1 - Создание файла; '
                                                     '2 - Удаление файла (укажите только -p path); '
                                                     '3 - Запись в файл (укажите -t текст и -p path); '
                                                     '4 - Чтение из файла (укажите только -p path); '
                                                     '5 - Копирование файла из 1-й директории в другую (укажите -d '
                                                     'куда переместить и -p path);'
                                                     '6 - Переименование файла (укажите -d путь с новым именем и -p '
                                                     'path); '
                                                     '7 - Создание ключа (укажите -p path имя ключа); 8 - Удаление '
                                                     'ключа (укажите -p path имя ключа); 9 - Запись значения в ключ ('
                                                     'укажите -t текст значение ключа и -p path имя ключа); ',
                    required=True)
parser.add_argument("-p", "--path", type=str, help='Введите путь к файлу', required=False)
parser.add_argument("-d", "--destination", type=str, help='Новый путь к файлу (для -а 6 замените имя)', required=False)
parser.add_argument("-t", "--text", type=str, help='Введите строку для ввода', required=False)

args = parser.parse_args()

vvod = args.action
if vvod == 1:
    file = open("New_file.txt", "w+")
    print("Файл New_file.txt успешно создан в папке с проектом!")
    file.close()
elif vvod == 2:
    path = args.path
    if os.path.isfile(path):
        os.remove(path)
        print("Успешно удалено!")
    else:
        print("Такого файла не существует!")
elif vvod == 3:
    path = args.path
    if os.path.isfile(path):
        file = open(path, "w")
        string = args.text
        file.write(string)
        print("Успешно записано!")
        file.close()
    else:
        print("Такого файла не существует!")
elif vvod == 4:
    path = args.path
    if os.path.isfile(path):
        file = open(path, "r")
        line = file.readline()
        while line:
            print(line)
            line = file.readline()
        file.close()
    else:
        print("Такого файла не существует!")
elif vvod == 5:
    path = args.path
    if os.path.isfile(path):
        string = args.destination
        shutil.move(path, string)
        print("Файл перемещен!")
    else:
        print("Такого файла не существует!")
elif vvod == 6:
    path = args.path
    if os.path.isfile(path):
        string = args.destination
        os.rename(path, string)
        print("Файл переименован!")
    else:
        print("Такого файла не существует!")
elif vvod == 7:
    key = args.path
    winreg.CreateKey(winreg.HKEY_CURRENT_USER, key)
    print("Ключ", key, "создан!")
elif vvod == 8:
    key = args.path
    winreg.DeleteKey(winreg.HKEY_CURRENT_USER, key)
    print("Ключ", key, "удален!")
elif vvod == 9:
    key = args.path
    text = args.text
    winreg.SetValue(winreg.HKEY_CURRENT_USER, key, winreg.REG_SZ, text)
    print("Ключ", key, "был перезаписан!", text)
