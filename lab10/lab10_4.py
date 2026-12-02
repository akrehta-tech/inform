secrets = open("secret_anonymized.txt", 'w+', encoding='utf-8')
for line in open('secret.txt', encoding='utf-8'):
    line = line.strip('\n').split(', ')
    result = [line[0]]
    num = line[1].split()
    num = num[0] + ' ' + '********' + num[1][-2:]
    result.append(num)
    add = line[2].split()
    addt = add[1].split('@')
    add = add[0] + ' ' + addt[0][:1] + ('*' * (len(addt[0]) - 1)) + '@' + addt[1]
    result.append(add)
    to_write = ', '.join(result)
    secrets.write(f'{to_write}\n')
secrets.close()
print('Засекречивание прошло успешно!')
