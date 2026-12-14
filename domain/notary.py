from clientlist import clientList
from servicelist import serviceList
from deallist import dealList

class notary:
    def __init__(self):
        self.__clientList = clientList()
        self.__serviceList = serviceList()
        self.__dealList = dealList()
        
    def clear(self):
        self.__dealList.clear()
        self.__clientList.clear()
        self.__serviceList.clear()
        
    def createClient(self, code, name, activity='', address='', phone=''):
        return self.__clientList.createItem(code, name, activity, address, phone)
    def newClient(self, name, activity='', address='', phone=''):
        return self.__clientList.newItem(name, activity, address, phone)
    def removeClient(self, code):
        self.__clientList.removeItem(code)
        for d in self.__dealList.getItems():
            if d.getClient() and d.getClient().getCode() == code:
                d.setClient(None)
    def getClient(self, code): return self.__clientList.findByCode(code)
    def getClientList(self): return self.__clientList.getItems()
    def getClientCodes(self): return self.__clientList.getCodes()
    def getClientNewCode(self): return self.__clientList.getNewCode()
    
    def createService(self, code, name, description=''):
        return self.__serviceList.createItem(code, name, description)
    def newService(self, name, description=''):
        return self.__serviceList.newItem(name, description)
    def removeService(self, code):
        self.__serviceList.removeItem(code)
        for d in self.__dealList.getItems():
            if d.getService() and d.getService().getCode() == code:
                d.setService(None)
    def getService(self, code): return self.__serviceList.findByCode(code)
    def getServiceList(self): return self.__serviceList.getItems()
    def getServiceCodes(self): return self.__serviceList.getCodes()
    def getServiceNewCode(self): return self.__serviceList.getNewCode()
    
    def createDeal(self, code, client, service, amount, commission, description=''):
        return self.__dealList.createItem(code, client, service, amount, commission, description)
    def newDeal(self, client, service, amount, commission, description=''):
        return self.__dealList.newItem(client, service, amount, commission, description)
    def removeDeal(self, code): self.__dealList.removeItem(code)
    def getDeal(self, code): return self.__dealList.findByCode(code)
    def getDealList(self): return self.__dealList.getItems()
    def getDealCodes(self): return self.__dealList.getCodes()
    def getDealNewCode(self): return self.__dealList.getNewCode()