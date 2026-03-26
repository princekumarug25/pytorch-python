inputs  = [0.5, 0.3, 0.9, 0.1]
labels  = [1,   0,   1,   0  ]

output = list(zip(inputs,labels))
for o in output:
    print(f"input={o[0]} | label={o[1]}")


for i, (inp, lbl) in enumerate(output):
    print(f"[{i}] input={inp} | label={lbl}")

a,b = 10,20
b,a = a,b

print(f"a={a},b={b}")