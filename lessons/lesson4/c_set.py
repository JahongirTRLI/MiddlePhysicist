st2 = set()

lst = [1, 2, 1, 'a', 'b', 'c', 'a', 'a', 'b', 'c']

st2.add(2)
st2.add(2)
st2.add(2)
st2.add(3)
st2.add(3)
st2.add(4)
st2.add(4)
st2.add(4)
st2.add(4)
st2.add(5)
st2.add(5)
st2.add(5)
st2.add(5)

st2.update(lst)

print(st2)