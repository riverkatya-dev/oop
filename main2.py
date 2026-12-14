import sys
sys.path.insert(0, "./domain")
sys.path.insert(0, "./dataaccess")

from notary import notary
from dataxml import dataxml
from datajson import datajson

# ---------- 1. Готовим данные (Задание 1) ----------
n = notary()
c1 = n.newClient('Иванов И.И.', 'Частное лицо', 'ул. Ленина, 1', '+7-900-111-22-33')
c2 = n.newClient('ООО "Ромашка"', 'Юрлицо', 'пр. Мира, 10', '+7-495-123-45-67')
s1 = n.newService('Заверение договора', 'Заверение договора купли-продажи')
s2 = n.newService('Выдача доверенности', 'Оформление доверенности на авто')
n.newDeal(c1, s1, 50000, 1500, 'Купля-продажа квартиры')  
n.newDeal(c2, s2, 10000, 500, 'Доверенность на авто')   
print("ПРОВЕРКА:", n.getDealList()[0].getService())

# ---------- 2. XML ----------
dataxml(n, '', './data/notary.xml').writeFile()
print("XML записан: ./data/notary.xml")

n_xml = notary()
dataxml(n_xml, './data/notary.xml', '').readFile()
print("--- Чтение из XML ---")
for c in n_xml.getClientList(): print(" ", c.getInfoStr())
for s in n_xml.getServiceList(): print(" ", s.getInfoStr())
for d in n_xml.getDealList():    print(" ", d.getInfoStr())

# ---------- 3. JSON ----------
datajson(n, '', './data/notary.json').writeFile()
print("JSON записан: ./data/notary.json")

n_json = notary()
datajson(n_json, './data/notary.json', '').readFile()
print("--- Чтение из JSON ---")
for c in n_json.getClientList(): print(" ", c.getInfoStr())
for s in n_json.getServiceList(): print(" ", s.getInfoStr())
for d in n_json.getDealList():    print(" ", d.getInfoStr())