#1
firms = {
    'Apple': 1976,
    'Microsoft': 1975,
    'Google': 1998,
    'Amazon': 1994,
    'Acer': 1976,
    'Sony': 1946,
    'Samsung': 1938
}
#2
keys = list(firms)
print('Список ключей:', keys)

print('Пары ключ-значение:')
for key in firms:
    print(key, '-', firms[key])

query = input('Введите название фирмы: ')
print('Год основания:', firms.get(query, 'Такой фирмы нет в словаре.'))
#3
inverted = {}
for key in firms:
    val = firms[key]
    inverted[val] = inverted.get(val, []) + [key]

print('Инвертированный словарь:', inverted)
