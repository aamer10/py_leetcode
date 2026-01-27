g = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
s = input().strip().upper()
total = 0
i = 0
while i < len(s):
    if i + 1 < len(s) and g.get(s[i]) < g.get(s[i + 1]):
        total += g[s[i + 1]] - g[s[i]]
        i += 2
    else:
        total += g.get(s[i])
        i += 1
print(total)

