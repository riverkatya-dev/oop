import sys
sys.path.insert(0, "./domain")
sys.path.insert(0, "./dataaccess")

from notary import notary
from datasql import datasql

# ---------- 1. Готовим данные ----------
n = notary()
c1 = n.newClient('Иванов И.И.', 'Частное лицо', 'ул. Ленина, 1', '+7-900-111-22-33')
c2 = n.newClient('ООО "Ромашка"', 'Юрлицо', 'пр. Мира, 10', '+7-495-123-45-67')
s1 = n.newService('Заверение договора', 'Заверение договора купли-продажи')
s2 = n.newService('Выдача доверенности', 'Оформление доверенности на авто')
n.newDeal(c1, s1, 50000, 1500, 'Купля-продажа квартиры')
n.newDeal(c2, s2, 10000, 500, 'Доверенность на авто')

# ---------- 2. Запись в SQLite ----------
datasql(n, '', './data/notary.db').writeFile()
print("Данные записаны в базу SQLite: ./data/notary.db")

# ---------- 3. Чтение из SQLite ----------
n_db = notary()
datasql(n_db, './data/notary.db', '').readFile()
print("\n--- Чтение из SQLite ---")

print("Клиенты:")
for c in n_db.getClientList(): print(" ", c.getInfoStr())

print("Услуги:")
for s in n_db.getServiceList(): print(" ", s.getInfoStr())

print("Сделки:")
for d in n_db.getDealList(): print(" ", d.getInfoStr())