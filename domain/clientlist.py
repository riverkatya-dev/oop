from entitylist import entityList
from client import client

class clientList(entityList):
    def appendItem(self, value):
        if isinstance(value, client): super().appendItem(value)
    def createItem(self, code, name, activity='', address='', phone=''):
        if code in self.getCodes(): print(f'Клиент с кодом {code} уже существует')
        else:
            c = client(code, name, activity, address, phone)
            super().appendItem(c)
            return c
    def newItem(self, name, activity='', address='', phone=''):
        c = client(self.getNewCode(), name, activity, address, phone)
        super().appendItem(c)
        return c