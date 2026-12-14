from entitylist import entityList
from deal import deal

class dealList(entityList):
    def appendItem(self, value):
        if isinstance(value, deal): super().appendItem(value)
        
    def createItem(self, code, client, service, amount, commission, description=''):
        if code in self.getCodes(): 
            print(f'Сделка с кодом {code} уже существует')
        else:
            d = deal(code, client, service, amount, commission, description)
            super().appendItem(d)
            return d
            
    def newItem(self, client, service, amount, commission, description=''):
        d = deal(self.getNewCode(), client, service, amount, commission, description)
        super().appendItem(d)
        return d