import json
from data import data

class datajson(data):
    def read(self):
        with open(self.getInp(), 'r', encoding='utf-8') as f:
            obj = json.load(f)
        for c in obj.get('clients', []):
            self.getLib().createClient(c['code'], c['name'], c.get('activity', ''), c.get('address', ''), c.get('phone', ''))
        for s in obj.get('services', []):
            self.getLib().createService(s['code'], s['name'], s.get('description', ''))
        for d in obj.get('deals', []):
            client = self.getLib().getClient(d['client']) if d.get('client') else None
            service = self.getLib().getService(d['service']) if d.get('service') else None
            self.getLib().createDeal(d['code'], client, service, d.get('amount', 0), d.get('commission', 0), d.get('description', ''))

    def write(self):
        obj = {'clients': [], 'services': [], 'deals': []}
        for c in self.getLib().getClientList():
            obj['clients'].append({
                'code': c.getCode(), 'name': c.getName(), 'activity': c.getActivity(),
                'address': c.getAddress(), 'phone': c.getPhone()
            })
        for s in self.getLib().getServiceList():
            obj['services'].append({
                'code': s.getCode(), 'name': s.getName(), 'description': s.getDescription()
            })
        for d in self.getLib().getDealList():
            obj['deals'].append({
                'code': d.getCode(),
                'client': d.getClient().getCode() if d.getClient() else None,
                'service': d.getService().getCode() if d.getService() else None,
                'amount': d.getAmount(), 'commission': d.getCommission(),
                'description': d.getDescription()
            })
        with open(self.getOut(), 'w', encoding='utf-8') as f:
            json.dump(obj, f, ensure_ascii=False, indent=2)