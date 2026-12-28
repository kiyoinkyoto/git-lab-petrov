def f1(a, n=2):
    d = {'H': 1.008,
        'C': 12.011,
        'N': 14.007,
        'O': 15.999,
        'Na': 22.99,
        'Cl': 35.45,
        'S': 32.06}
    s = 0
    for i in a:
        x = i[0]
        y = i[1]
        if x in d:
            s = s + d[x] * y
    return round(s, n)

k = [('H', 2), ('S', 1), ('O', 4)]
print(f1(k))
print(f1(k, 1))



def f2(a, **kwargs):
    b = list(a)
    
    if kwargs.get('unique') == True:
        c = []
        for i in b:
            if i not in c:
                c.append(i)
        b = c
        
    if kwargs.get('reverse') == True:
        e = []
        for i in range(len(b) - 1, -1, -1):
            e.append(b[i])
        b = e
        
    return b

m = [1, 2, 2, 3, 4, 4, 5]
print(f2(m))
print(f2(m, unique=True))
print(f2(m, unique=True, reverse=True))



def f3(a, b):
    return [i for i in a if i in b]

x = [1, 2, 3, 4, 5]
y = [4, 5, 6, 7, 8]
print(f3(x, y))
