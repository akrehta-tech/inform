import json

with open("playlist.json", "r", encoding="utf-8") as f:
    loaded_data = json.load(f)
print('Список всех жанров:')
for janre in loaded_data.keys():
    print(f'--{janre}')
print('Ваш выбор?')
selected = input()
if selected in loaded_data.keys():
    for song in loaded_data[selected]:
        print(song)
else:
    print('Такой жанр не найден')

print('Желаете добавить новую песню?')
ans = input().lower()
if ans == 'да' or ans == 'yes':
    print('Введите название новой песни и её исполнителя, жанр[формат: исполнитель - песня, жанр]:')
    new_song = input().split(', ')
    n_janre = new_song[1]
    new_song = new_song[0]
    loaded_data.setdefault(n_janre, []).append(new_song)
    with open(r"D:\ege\inform\playlist.json", "w", encoding="utf-8") as f:
        json.dump(loaded_data, f, ensure_ascii=False, indent=4)
    print('Песня добавлена!')
else:
    print('До свидания!')
