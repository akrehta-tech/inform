import json

with open("servers.json", "r", encoding="utf-8") as f:
    loaded_data = json.load(f)
rez = {}
offlines = []
for serv, status in loaded_data.items():
    rez[status] = rez.get(status, 0) + 1
    if status == 'offline':
        offlines.append(serv)
print('Сводка по статусам:')
for i in range(len(rez)):
    key, item = list(rez.items())[i]
    print(f'{key}: {item}')
print('\nУпавшие сервера:\n', offlines)
