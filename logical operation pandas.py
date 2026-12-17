import pandas as pd
var1 = pd.DataFrame({"A": [1, 2, 30, 4], "B": [50, 6, 7, 8]})
var1["C"] = var1["A"] <=20
var1["D"] = var1["B"] >=20
var1["E"] = var1["A"] ==10
print(var1)
var1.insert(3, "F", var1["A"])
print(var1)
var1["E"] = var1["A"][:2]
print(var1)
del var1["D"]
print(var1)

var1["A"]
print(var1)
