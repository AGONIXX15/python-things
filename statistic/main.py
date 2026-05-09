import pandas as pd
import matplotlib.pyplot as plt
import numpy as np


df = pd.read_excel("./base_de_datos.xlsx", sheet_name="Hoja6")

data = df.select_dtypes(include="number").values.flatten()

data = data[~pd.isnull(data)]


print(data)
n = len(data)

k = int(1 + 3.322 * np.log10(n))
print(k)

xmin = min(data)
xmax = max(data)

rang = xmax - xmin

amp = rang / k

intervals = [xmin + i*amp for i in range(k+1)]

freq, intervals = np.histogram(data, bins=intervals)

print(freq, intervals)

table = pd.DataFrame({
    "Li": intervals[:-1],
    "Li+1": intervals[1:],
    "fi": freq
})



table["Fi"] = table["fi"].cumsum()
table["hi"] = table["fi"] / table["fi"].sum()
table["Hi"] = table["hi"].cumsum()
table["fi*"] = table["hi"] / amp

table_rounded = table.round({
    "Li": 2,
    "Li+1": 2,
    "hi": 4,
    "Hi": 4,
    "fi*": 4
})


labels = [f"{round(Li,2)}–{round(Ls,2)}" 
          for Li, Ls in zip(table["Li"], table["Li+1"])]

midpoints = (table["Li"] + table["Li+1"]) / 2

plt.figure(figsize=(10,5))

plt.bar(
    x=table_rounded["Li"],           
    height=table["fi*"],
    width=amp,
    align='edge',
    edgecolor="black"
)


plt.xticks(midpoints, labels, rotation=45)
plt.xlabel("Intervalos")
plt.ylabel("Densidad fi*")
plt.title("Histograma de densidad (fi*)")

plt.show()

total_data = table_rounded["Fi"].index[0]
n2 = n/2

idx = table_rounded[table_rounded["Fi"] >= n2].index[0]

Lm = table_rounded.loc[idx, "Li"]
Fm1 = table_rounded.loc[idx-1, "Fi"] if idx > 0 else 0
fm = table_rounded.loc[idx, "fi"]
c = table_rounded.loc[idx, "Li+1"] - table_rounded.loc[idx, "Li"]


mediana = Lm + ((n2 - Fm1)/fm) * c
print(f"mediana = {mediana}")

table_rounded["mi"] = (table["Li"] + table["Li+1"])/2

media = (table_rounded["fi"] * table_rounded["mi"]).sum() / table_rounded["Fi"].index[-1]

print(f"media = {media}")

varianza = table_rounded["Fi"].var()

print(f"varianza = {varianza}")

print(f"desviacion = {round(varianza ** 0.5, 2)}")

print(table_rounded)


