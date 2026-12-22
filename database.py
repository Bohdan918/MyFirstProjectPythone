import server as sr
import json
import os

class Database:
    def __init__(self):
        self.servers = []


    def add_server(self, name, ip, os):
        result = self.search_server(name)
        if result is None:
            data = sr.Server(name, ip, os)
            self.servers.append(data)
        else:
            print('Такий сервер вже існує')


    def show_servers(self):
        if not self.servers:
            print('Серверів немає')
        else:
            for server in self.servers:
                print(f'Назва серверу: {server.name}\nАйпі серверу: {server.ip}\nОС Серверу: {server.os}\n')


    def save_server(self):
        saveserverinfo = {}
        for server in self.servers:
            oneserverinfo = {}
            oneserverinfo['name'] = server.name
            oneserverinfo['ip'] = server.ip
            oneserverinfo['os'] = server.os
            saveserverinfo[server.name] = oneserverinfo
        return saveserverinfo


    def dump_server_info(self):
        info = self.save_server()
        a = os.path.exists('data')
        if not a:
            os.makedirs('data')
        with open('data/servers.json', 'w') as f:
            json.dump(info, f, indent=4)


    def load_server_info(self):
        self.servers = []
        a = os.path.exists('data/servers.json')
        if not a:
            return
        with open('data/servers.json', 'r') as f:
            info = json.load(f)
        for key, value in info.items():
            name = value['name']
            ip = value['ip']
            os_server = value['os']
            self.add_server(name, ip, os_server)


    def search_server(self, name):
        for server in self.servers:
            if server.name == name:
                return server
        return None


    def delete_server(self, name):
        self.servers.remove(name)


    def stat_servers(self):
        print(f'Кількість серверів: {len(self.servers)}')
        w = 0
        u = 0
        d = 0
        for server in self.servers:
            if server.os == 'Windows':
                w += 1
            elif server.os == 'Ubuntu':
                u += 1
            elif server.os == 'Debian':
                d += 1
        print(f'Кількість серверів з Windows: {w}\nКількість серверів з Ubuntu: {u}\nКількість серверів з Debian: {d}')


database = Database()