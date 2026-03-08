values = [1,2,3,4,5,6,7]
for value in values[:5]:
    if value % 2 == 0:
        values.remove(value)
print(values)