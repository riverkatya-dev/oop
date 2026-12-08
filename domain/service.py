from namedentity import namedentity

class service(namedentity):
    def __init__(self, code=0, name='', description=''):
        super().__init__(code, name)
        self.setDescription(description)
    def setDescription(self, value): self.__description = value
    def getDescription(self): return self.__description
    def getInfoStr(self):
        return f"{self.getName()}: {self.getDescription()}"