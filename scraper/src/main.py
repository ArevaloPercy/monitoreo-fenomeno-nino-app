import pandas as pd

print(pd.__version__)

df = pd.read_csv(
    "scraper/data/raw/emergencias_indeci.csv",
    sep=";",
    encoding="cp1252",
    dtype={"COD. DISTRITO": str}
)
print(df.head())
print(df.shape) #returns the dimensions of the dataframe
print(df.columns) #displays the names of all the columns that Panda has detected
df.info() #Show columns, show how many no nulls have each one, show date type, reports   approximate memory usage
print(df["COD. DISTRITO"].head())
print(df["COD. DISTRITO"].dtype)
print(df.isnull().sum())
print(df["CENTROS EDUCATIVOS DESTRUIDOS"].value_counts(dropna=False))

print(
    df.groupby("AÑO")["CENTROS EDUCATIVOS DESTRUIDOS"]
    .apply(lambda columna: columna.isnull().sum())
)

print(
    df.groupby("AÑO")[
        ["CENTROS EDUCATIVOS DESTRUIDOS", "CENTROS EDUCATIVOS AFECTADOS"]
    ].apply(lambda grupo: grupo.isnull().sum())
)
#personas damnificadas y afectadas
print(
    df[[
        "FALLECIDOS", "DESAPARECIDOS", "LESIONADOS", 
        "DAMNIFICADOS", "AFECTADOS"]].isnull().sum()
)
#Distinguir ceros y valores faltantes
print(df["VIVIENDAS DESTRUIDAS"].value_counts(dropna=False))
print(df["VIVIENDAS DESTRUIDAS"].sum())
print((df["VIVIENDAS DESTRUIDAS"] > 0).sum())
print(df.groupby("DPTO.")["VIVIENDAS DESTRUIDAS"].sum().sort_values(ascending=False))
