dct1 = dict()
dct2 = {}

dct = {
    1 : "one",
    2 : "two",
    3 : "three",
    4 : "four",
}
print(dct)


dct.update({5: 'five'})
print(dct)

dct[6] = 'six'
print(dct)

print(dct[2])


print(dct.keys())
print(dct.values())

print(dct)

dct.setdefault(7, 'seven')

print(dct.setdefault(6, 'шесть'))

print(dct)

dct.update({1: 'один'})
print(dct)
