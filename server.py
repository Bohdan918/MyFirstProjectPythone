class Server:
    name = None
    ip = None
    os = None


    def __init__(self, name, ip, os):
        self.name = name
        self.ip = ip
        self.os = os


    def changeIP(self, newIP):
        self.ip = newIP


    def changeOS(self, newOS):
        self.os = newOS