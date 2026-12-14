from namedentity import namedentity

class client(namedentity):
    def __init__(self, code=0, name='', activity='', address='', phone=''):
        super().__init__(code, name)
        self.setActivity(activity)
        self.setAddress(address)
        self.setPhone(phone)
    def setActivity(self, value): self.__activity = value
    def setAddress(self, value): self.__address = value
    def setPhone(self, value): self.__phone = value
    def getActivity(self): return self.__activity
    def getAddress(self): return self.__address
    def getPhone(self): return self.__phone
    def getInfoStr(self):
        return f"{self.getName()} ({self.getActivity()}), {self.getAddress()}, тел: {self.getPhone()}"