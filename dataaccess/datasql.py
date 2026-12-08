import sqlite3 as db
from data import data

class datasql(data):
    def getCurs(self): return self.__curs

    def read(self):
        self.__conn = db.connect(self.getInp())
        self.__curs = self.__conn.cursor()
        self.readTables()
        self.__conn.close()

    def write(self):
        self.__conn = db.connect(self.getOut())
        self.__curs = self.__conn.cursor()
        self.createTables()
        self.writeTables()
        self.__conn.commit()
        self.__conn.close()

    def createTables(self):
        self.__curs.execute("""CREATE TABLE IF NOT EXISTS clients (
            code INTEGER PRIMARY KEY, name TEXT, activity TEXT, address TEXT, phone TEXT)""")
        self.__curs.execute("""CREATE TABLE IF NOT EXISTS services (
            code INTEGER PRIMARY KEY, name TEXT, description TEXT)""")
        self.__curs.execute("""CREATE TABLE IF NOT EXISTS deals (
            code INTEGER PRIMARY KEY, client INTEGER, service INTEGER,
            amount REAL, commission REAL, description TEXT,
            FOREIGN KEY(client) REFERENCES clients(code),
            FOREIGN KEY(service) REFERENCES services(code))""")

    def readTables(self):
        # Чтение клиентов
        self.__curs.execute("SELECT code, name, activity, address, phone FROM clients")
        for row in self.__curs.fetchall():
            self.getLib().createClient(row[0], row[1], row[2], row[3], row[4])
        # Чтение услуг
        self.__curs.execute("SELECT code, name, description FROM services")
        for row in self.__curs.fetchall():
            self.getLib().createService(row[0], row[1], row[2])
        # Чтение сделок
        self.__curs.execute("SELECT code, client, service, amount, commission, description FROM deals")
        for row in self.__curs.fetchall():
            client = self.getLib().getClient(row[1]) if row[1] else None
            service = self.getLib().getService(row[2]) if row[2] else None
            self.getLib().createDeal(row[0], client, service, row[3], row[4], row[5])

    def writeTables(self):
        # Очистка таблиц перед записью, чтобы избежать дублей при повторном запуске
        self.__curs.execute("DELETE FROM deals")
        self.__curs.execute("DELETE FROM services")
        self.__curs.execute("DELETE FROM clients")
        
        # Запись клиентов
        for c in self.getLib().getClientList():
            self.__curs.execute("INSERT INTO clients VALUES (?,?,?,?,?)",
                (c.getCode(), c.getName(), c.getActivity(), c.getAddress(), c.getPhone()))
        # Запись услуг
        for s in self.getLib().getServiceList():
            self.__curs.execute("INSERT INTO services VALUES (?,?,?)",
                (s.getCode(), s.getName(), s.getDescription()))
        # Запись сделок
        for d in self.getLib().getDealList():
            cid = d.getClient().getCode() if d.getClient() else None
            sid = d.getService().getCode() if d.getService() else None
            self.__curs.execute("INSERT INTO deals VALUES (?,?,?,?,?,?)",
                (d.getCode(), cid, sid, d.getAmount(), d.getCommission(), d.getDescription()))