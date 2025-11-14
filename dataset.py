from pathlib import Path
import os
import json
import pandas as pd

rootdir = Path.cwd()

file_path = os.path.join(rootdir, "dados", "vendas.json")

file = open(file_path)

data = json.load(file)

#print(data)
#print(len(data))

df = pd.DataFrame.from_dict(data)

# print(df)

df["Data da Compra"] = pd.to_datetime(df["Data da Compra"], format="%d/%m/%Y")

file.close()

