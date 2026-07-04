import pandas as pd # type: ignore

pd.set_option('display.max_rows', None)  # Show all rows
pd.set_option('display.max_columns', None)  # Show all columns
pd.set_option('display.width', None)  # No line wrapping
pd.set_option('display.max_colwidth',15)  # Show full column content

y26 = pd.read_csv(r"G:\ANJAZ\anjaz\Codes\JoSAA\2026_R2.csv")
yMe = pd.read_csv(r"G:\ANJAZ\anjaz\Codes\JoSAA\Locked_Choices.csv")

yMe['key'] = yMe['Institute'].astype(str) + '_' + yMe['Academic Program'].astype(str)

Rank1 = 6700
Rank2 = 14000
buffer = 1000

print(y26['type'].unique())

fill26 = y26[
    (y26['gender'] == 'Gender-Neutral') &
    (y26['quota'].isin(['AI', 'OS'])) &
    (
        (
            (y26['type'] == 'IIT') &
            (y26['crank'] >= Rank1 - buffer)
        ) |
        (
            (y26['type'] != 'IIT') &
            (y26['crank'] >= Rank2 - buffer)
        )
    )
].copy()

fill26['key'] = fill26['Institute'].astype(str) + '_' + fill26['Academic Program'].astype(str)

k = fill26['Institute']
rnk = dict(zip(yMe['key'], yMe['Choice No']))

def get_multiplier(value, mapping):
    text = str(value).lower()
    for key, mult in mapping.items():
        if key.lower() in text:
            return mult
    return 0

def filter(data, value):
    for i in range(len(k)):
        data.iloc[i,value] = data.iloc[i,value].replace('Indian Institute of Technology', 'IIT') 
        data.iloc[i,value] = data.iloc[i,value].replace('National Institute of Technology', 'NIT') 
        data.iloc[i,value] = data.iloc[i,value].replace('Indian Institute of Information Technology', 'IIIT')   
    return 0

filter(fill26, 3)

fill26['College_Mult'] = fill26['key'].apply(lambda x: get_multiplier(x, rnk))

fill26 = fill26.dropna(subset=['College_Mult'])
fill26.sort_values(by=['College_Mult'], ascending=[True], inplace=True)
filter(fill26, 10)
fill26 = fill26.reset_index(drop=True)
fill26 = fill26.drop_duplicates(subset=['College_Mult'], keep='first')
fill26 = fill26.drop(columns=[fill26.columns[0], fill26.columns[1], fill26.columns[2]])
print(fill26)

#fill26.to_csv(r"C:\Users\anjaz\Downloads\fill26.csv")