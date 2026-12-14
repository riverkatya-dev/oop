from entitylist import entityList
from service import service

class serviceList(entityList):
    def appendItem(self, value):
        if isinstance(value, service): super().appendItem(value)
    def createItem(self, code, name, description=''):
        if code in self.getCodes(): print(f'Услуга с кодом {code} уже существует')
        else:
            s = service(code, name, description)
            super().appendItem(s)
            return s
    def newItem(self, name, description=''):
        s = service(self.getNewCode(), name, description)
        super().appendItem(s)
        return s