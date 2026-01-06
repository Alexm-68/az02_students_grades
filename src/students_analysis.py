import pandas as pd

data = {
    'Ученик': ['Аня', 'Борис', 'Вика', 'Гена', 'Дима',
               'Елена', 'Женя', 'Зоя', 'Игорь', 'Кира'],
    'Математика': [5, 4, 3, 5, 4, 3, 5, 4, 3, 5],
    'Русский':    [4, 5, 4, 3, 4, 5, 3, 4, 5, 3],
    'Информатика':[5, 5, 4, 4, 3, 5, 4, 3, 4, 5],
    'История':    [3, 4, 5, 3, 4, 5, 3, 4, 5, 4],
    'Английский': [4, 3, 5, 4, 5, 3, 4, 5, 3, 4],
}

df = pd.DataFrame(data)

print("Первые строки таблицы:")
print(df.head())

subjects = ['Математика', 'Русский', 'Информатика', 'История', 'Английский']

mean_scores = df[subjects].mean()
print("\nСредняя оценка по каждому предмету:")
print(mean_scores)

median_scores = df[subjects].median()
print("\nМедианная оценка по каждому предмету:")
print(median_scores)

Q1_math = df['Математика'].quantile(0.25)
Q3_math = df['Математика'].quantile(0.75)
iqr_math = Q3_math - Q1_math

print("\nКвартиль Q1 по математике:", Q1_math)
print("Квартиль Q3 по математике:", Q3_math)
print("IQR по математике:", iqr_math)

std_scores = df[subjects].std()
print("\nСтандартное отклонение по каждому предмету:")
print(std_scores)
