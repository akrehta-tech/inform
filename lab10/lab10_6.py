keyboard = {
    '0': ' ',
    '2': 'ABC',
    '3': 'DEF',
    '4': 'GHI',
    '5': 'JKL',
    '6': 'MNO',
    '7': 'PQRS',
    '8': 'TUV',
    '9': 'WXYZ'}
text = input().upper()
result = ''
for char in text:
  for key, letters in keyboard.items():
    if char in letters:
      result += key * (letters.index(char) + 1)
print(result)
