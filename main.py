import pandas as pd

#series
lista = [1, 2, 3, 4, 5]
serie = pd.Series(lista)
#data frame
data = {
    "Nombre": ["Sam", "Beto", "Juan"],
    "Edad": [21, 21, 21],
    "Ciudad": ["Tonala", "GDL", "Juanacatlan"]
}

df = pd.DataFrame(data=data)
print(df)