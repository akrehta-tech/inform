import json

with open("movies.json", "r", encoding="utf-8") as f:
    data = json.load(f)

print(data['database_name'])
print(f'Всего фильмов в списке: {len(data['movies'])}')
print(f'Название: {data['movies'][0]['title']}, год выпуска: {data['movies'][0]['year']}\n')

movies_list = data['movies']
movies_list = sorted(movies_list, key=lambda x: x['rating'], reverse=True)

print('Топ-5 фильмов по рейтингу:')
for movie in movies_list[:5]:
    print(f'{movie['title']} ({movie['year']}) - Рейтинг: {movie['rating']}')
