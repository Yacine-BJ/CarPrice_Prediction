import pandas as pd
source_file = 'vehicles.txt'
target_file = 'vehicles2.csv'

with open(source_file, 'r') as file:
    lines = file.readlines()

data = [line.split() for line in lines]
df = pd.DataFrame(data[1:], columns=data[0])
df.to_csv(target_file, index=False)