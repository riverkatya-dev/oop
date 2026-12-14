from entity import entity

class deal(entity):
    def __init__(self, code=0, client=None, service=None, amount=0.0, commission=0.0, description=''):
        super().__init__(code)
        self.__client = client
        self.__service = service
        self.__amount = float(amount)
        self.__commission = float(commission)
        self.__description = description

    def setClient(self, value): self.__client = value
    def setService(self, value): self.__service = value
    def setAmount(self, value): self.__amount = float(value)
    def setCommission(self, value): self.__commission = float(value)
    def setDescription(self, value): self.__description = value

    def getClient(self): return self.__client
    def getService(self): return self.__service
    def getAmount(self): return self.__amount
    def getCommission(self): return self.__commission
    def getDescription(self): return self.__description

    def getInfoStr(self):
        c = self.getClient().getName() if self.getClient() else '—'
        s = self.getService().getName() if self.getService() else '—'
        return f"Сделка №{self.getCode()}: {c} / {s}, сумма: {self.getAmount()}, комиссия: {self.getCommission()} ({self.getDescription()})"