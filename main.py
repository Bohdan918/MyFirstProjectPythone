# import server as sr
import database as db


def menu():
    try:
        userinput = 0
        while userinput != 9:
            print('Вітаємо вас у програмі')
            print('Ось який функціонал доступний')
            print('1 - Додати сервер')
            print('2 - Показати сервери')
            print('3 - Зберегти')
            print('4 - Загрузити сервери')
            print('5 - Знайти певний сервер')
            print('6 - Редагувати сервер')
            print('7 - Видалити сервер')
            print('8 - Статистика')
            print("9 - Вийти")
            userinput = int(input('Виберіть число з меню: '))
            if userinput == 1:
                print('Ви вибрали додати сервер')
                print('Вкажіть дані серверу')
                nameserver = input("Введіть імя сервера: ")
                ipserver = input("Введіть айпі сервера: ")
                osserver = input("Введіть операційну систему сервера: ")
                db.database.add_server(nameserver, ipserver, osserver)
            elif userinput == 2:
                db.database.show_servers()
            elif userinput == 3:
                db.database.dump_server_info()
            elif userinput == 4:
                db.database.load_server_info()
            elif userinput == 5:
                name = input('Введіть назву сервера який хочете знайти: ')
                oneinfoserver = db.database.search_server(name)
                if oneinfoserver is not None:
                    print(f'Ви знайшли сервер: {oneinfoserver.name}\nЙого айпі адреса: {oneinfoserver.ip}\nОпераційна система сервера: {oneinfoserver.os}')
                else:
                    print('Ви ввели неправильний сервер')
            elif userinput == 6:
                name = input('Введіть назву сервера який хочете знайти: ')
                oneinfoserver = db.database.search_server(name)
                if oneinfoserver is not None:
                    print(f'Ви знайшли сервер: {oneinfoserver.name}\nЙого айпі адреса: {oneinfoserver.ip}\nОпераційна система сервера: {oneinfoserver.os}')
                    print('Що ви хочете редагувати?')
                    print('1 - Змінити айпі')
                    print('2 - Змінити OS')
                    itr = input('')
                    if itr == '1':
                        newIP = input('Введіть нову айпі адресу сервера: ')
                        oneinfoserver.changeIP(newIP)
                    elif itr == '2':
                        newOS = input('Введіть нову операційну систему сервера: ')
                        oneinfoserver.changeOS(newOS)
                else:
                    print('Ви ввели неправильний сервер')
            elif userinput == 7:
                name = input('Введіть назву сервера який хочете знайти: ')
                oneinfoserver = db.database.search_server(name)
                if oneinfoserver is not None:
                    print(f'Ви знайшли сервер: {oneinfoserver.name}\nЙого айпі адреса: {oneinfoserver.ip}\nОпераційна система сервера: {oneinfoserver.os}')
                    print('Ви дійсно хочете видалити цей сервер?')
                    print('1 - Так')
                    print('2 - Ні')
                    itr = input('')
                    if itr == '1':
                        db.database.delete_server(oneinfoserver)
                    elif itr == '2':
                        print('Ви відмінили видалення сервера')
                    else:
                        print('Ви ввели неправильний сервер')
            elif userinput == 8:
                db.database.stat_servers()
            elif userinput == 9:
                print("До зустрічі!")
            else:
                print('схоже ви ввели число якого немає в меню')
    except ValueError:
        print('Ви ввели не вірне число спробуйте ще раз')


db.database.load_server_info()


menu()
