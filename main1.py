import sys
sys.path.insert(0, "./domain")
from notary import notary

n = notary()
c1 = n.newClient('Иванов И.И.', 'Частное лицо', 'ул. Ленина, 1', '+7-900-111-22-33')
c2 = n.newClient('ООО "Ромашка"', 'Юрлицо', 'пр. Мира, 10', '+7-495-123-45-67')
s1 = n.newService('Заверение договора', 'Заверение договора купли-продажи')
s2 = n.newService('Выдача доверенности', 'Оформление доверенности на авто')
n.newDeal(c1, s1, 50000, 1500, 'Купля-продажа квартиры')
n.newDeal(c2, s2, 10000, 500, 'Доверенность на авто')

print("--- Клиенты ---")
for c in n.getClientList(): print(c.getInfoStr())
print("--- Услуги ---")
for s in n.getServiceList(): print(s.getInfoStr())
print("--- Сделки ---")
for d in n.getDealList(): print(d.getInfoStr())