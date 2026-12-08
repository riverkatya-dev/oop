import xml.dom.minidom
from data import data

class dataxml(data):
    def getCurrentNode(self): return self.__currentNode
    def getDom(self): return self.__dom
    def getRoot(self): return self.__root

    def read(self):
        dom = xml.dom.minidom.parse(self.getInp())
        dom.normalize()
        for node in dom.childNodes[0].childNodes:
            self.__currentNode = node
            self.readTags()

    def write(self):
        self.__dom = xml.dom.minidom.Document()
        self.__root = self.__dom.createElement("notary")
        self.__dom.appendChild(self.__root)
        self.writeTags()
        f = open(self.getOut(), "w", encoding='utf-8')
        f.write(self.getDom().toprettyxml())
        f.close()

    def readTagClient(self):
        if (self.getCurrentNode().nodeType == self.getCurrentNode().ELEMENT_NODE) and (self.getCurrentNode().nodeName == 'client'):
            code, name, activity, address, phone = 0, "", "", "", ""
            for t in self.getCurrentNode().attributes.items():
                if t[0] == 'code': code = int(t[1])
                if t[0] == 'name': name = t[1]
                if t[0] == 'activity': activity = t[1]
                if t[0] == 'address': address = t[1]
                if t[0] == 'phone': phone = t[1]
            self.getLib().createClient(code, name, activity, address, phone)

    def readTagService(self):
        if (self.getCurrentNode().nodeType == self.getCurrentNode().ELEMENT_NODE) and (self.getCurrentNode().nodeName == 'service'):
            code, name, description = 0, "", ""
            for t in self.getCurrentNode().attributes.items():
                if t[0] == 'code': code = int(t[1])
                if t[0] == 'name': name = t[1]
                if t[0] == 'description': description = t[1]
            self.getLib().createService(code, name, description)

    def readTagDeal(self):
        if (self.getCurrentNode().nodeType == self.getCurrentNode().ELEMENT_NODE) and (self.getCurrentNode().nodeName == 'deal'):
            code, client, service, amount, commission, description = 0, None, None, 0.0, 0.0, ""
            for t in self.getCurrentNode().attributes.items():
                if t[0] == 'code': code = int(t[1])
                if t[0] == 'amount': amount = float(t[1])
                if t[0] == 'commission': commission = float(t[1])
                if t[0] == 'description': description = t[1]
                if t[0] == 'client': client = self.getLib().getClient(int(t[1]))
                if t[0] == 'service': service = self.getLib().getService(int(t[1]))
            self.getLib().createDeal(code, client, service, amount, commission, description)

    def readTags(self):
        self.readTagClient()
        self.readTagService()
        self.readTagDeal()

    def writeTagClient(self):
        for c in self.getLib().getClientList():
            el = self.getDom().createElement("client")
            el.setAttribute('code', str(c.getCode()))
            el.setAttribute('name', c.getName())
            el.setAttribute('activity', c.getActivity())
            el.setAttribute('address', c.getAddress())
            el.setAttribute('phone', c.getPhone())
            self.getRoot().appendChild(el)

    def writeTagService(self):
        for s in self.getLib().getServiceList():
            el = self.getDom().createElement("service")
            el.setAttribute('code', str(s.getCode()))
            el.setAttribute('name', s.getName())
            el.setAttribute('description', s.getDescription())
            self.getRoot().appendChild(el)

    def writeTagDeal(self):
        for d in self.getLib().getDealList():
            el = self.getDom().createElement("deal")
            el.setAttribute('code', str(d.getCode()))
            el.setAttribute('amount', str(d.getAmount()))
            el.setAttribute('commission', str(d.getCommission()))
            el.setAttribute('description', d.getDescription())
            if d.getClient(): el.setAttribute('client', str(d.getClient().getCode()))
            if d.getService(): el.setAttribute('service', str(d.getService().getCode()))
            self.getRoot().appendChild(el)

    def writeTags(self):
        self.writeTagClient()
        self.writeTagService()
        self.writeTagDeal()