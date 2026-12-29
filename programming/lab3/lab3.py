d = {"A": "Newfoundland",
    "B": "Nova Scotia",
    "C": "Prince Edward Island",
    "E": "New Brunswick",
    "G": "Quebec",
    "H": "Quebec",
    "J": "Quebec",
    "K": "Ontario",
    "L": "Ontario",
    "M": "Ontario",
    "N": "Ontario",
    "P": "Ontario",
    "R": "Manitoba",
    "S": "Saskatchewan",
    "T": "Alberta",
    "V": "British Columbia",
    "X": "Nunavut или Northwest Territories",
    "Y": "Yukon"}

s = input("введите почтовый код: ").upper()

a = s[0]
b = s[1]

if a not in d:
    print("ошибка! недопустимый первый символ.")
else:
    if b == "0":
        res = "сельский"
    else:
        res = "городской"
        
    print("провинция:", d[a])
    print("адрес:", res)
