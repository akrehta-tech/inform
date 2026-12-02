with open('article.txt', encoding='utf-8') as f:
    content = f.read()
    content = content.lower().split()
    new_content = []
    counts = {}
    for word in content:
        rez = ''
        for ch in word:
            if ch not in '!,.:;?':
                rez += ch
        new_content.append(rez)
    for element in new_content:
        counts[element] = counts.get(element, 0) + 1
    counts = dict(sorted(counts.items(), key=lambda x: x[1], reverse=True))
    print('ТОП-5 самых частых слов в тексте и количество их повторений:')
    for i in range(5):
        key, item = list(counts.items())[i]
        print(f'{key}: {item}')
    
