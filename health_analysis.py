import pandas as pd

data = {
    'Patient Name': ['Amina Bello', 'Chidi Okafor', 'Fatima Yusuf',
                     'David Eze', 'Grace Adamu', 'Ibrahim Musa',
                     'Ngozi Obi', 'Samuel Dada', 'Aisha Garba', 'Emeka Nwosu'],
    'Age': [45, 52, 38, 61, 29, 55, 43, 67, 35, 48],
    'Blood Pressure': [130, 145, 120, 160, 115, 155, 128, 172, 122, 138],
    'Cholesterol': [200, 240, 185, 270, 175, 260, 195, 290, 180, 210],
    'Blood Sugar': [95, 110, 88, 130, 82, 125, 91, 145, 85, 105]
}

df = pd.DataFrame(data)

print("=== Full Statistical Summary ===")
print(df.describe())

print("\n=== Highest risk patient ===")
print(df[df['Cholesterol'] == df['Cholesterol'].max()])

print("\n=== Patients with high Blood Pressure (above 150) ===")
print(df[df['Blood Pressure'] > 150])
print("\n=== Patients with ALL high risk indicators ===")
high_risk = df[(df['Blood Pressure'] > 150) & 
               (df['Cholesterol'] > 250) & 
               (df['Blood Sugar'] > 120)]
print(high_risk)
print("\n=== Patients younger than 40 ===")
print(df[df['Age']<40])

