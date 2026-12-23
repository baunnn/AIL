import numpy as np
import pandas as pd

data = {
    'birds': ['Cranes', 'Cranes', 'plovers', 'spoonbills', 'spoonbills',
              'Cranes', 'plovers', 'Cranes', 'spoonbills', 'spoonbills'],
    'age': [3.5, 4, 1.5, np.nan, 6, 3, 5.5, np.nan, 8, 4],
    'visits': [2, 4, 3, 4, 3, 4, 2, 2, 3, 2],
    'priority': ['yes', 'yes', 'no', 'yes', 'no', 'no', 'no', 'yes', 'no', 'no']
}
labels = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j']

print("\nQ1")
birds = pd.DataFrame(data, index=labels)
print(birds)

print("\nQ2")
birds.info()
print(birds.describe())

print("\nQ3")
print(birds.head(2))

print("\nQ4")
print(birds[['birds', 'age']])

print("\nQ5")
print(birds.iloc[[2, 3, 7]][['birds', 'age', 'visits']])

print("\nQ6")
print(birds[birds['visits'] < 4])

print("\nQ7")
print(birds[birds['age'].isna()][['birds', 'visits']])

print("\nQ8")
print(birds[(birds['birds'] == 'Cranes') & (birds['age'] < 4)])

print("\nQ9")
print(birds[birds['age'].between(2, 4)])

print("\nQ10")
print(birds[birds['birds'] == 'Cranes']['visits'].sum())

print("\nQ11")
print(birds.groupby('birds')['age'].mean())

print("\nQ12")
birds.loc['k'] = ['plovers', 2.5, 3, 'yes']
print(birds)
birds = birds.drop('k')
print(birds)

print("\nQ13")
print(birds['birds'].value_counts())

print("\nQ14")
print(birds.sort_values(by=['age', 'visits'], ascending=[False, True]))

print("\nQ15")
birds['priority'] = birds['priority'].map({'yes': 1, 'no': 0})
print(birds)

print("\nQ16")
birds['birds'] = birds['birds'].replace('Cranes', 'trumpeters')
print(birds)