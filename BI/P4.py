import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# import plotly.express as px


data = pd.read_csv('BI/titanic.csv')

# 1. Gender Ratio
# gender = data['Sex'].value_counts()
# print("Gender Count : \n", gender)
# print("Gender Ratio (Male/Female):", gender['male'] / gender['female'])

# # 2. Class Ratio
# classes = data['Pclass'].value_counts().sort_index()
# print("\nClass Count:\n", classes)
# print("Class Ratio (1st : 2nd : 3rd):", list(classes))

# 3. Survivors between age 10 and 30
# age_survivors = data[(data['Age'] >= 10) & (data['Age'] <= 30) & (data['Survived'] == 1)]
# print("\nSurvivors between age 10-30 : ", len(age_survivors))

# 4. Class-wise Survival Count
# sns.countplot(data=data, x='Pclass', hue='Survived')
# plt.title("Class-wise Survival")
# plt.xlabel("Passenger Class")
# plt.ylabel("Count")
# plt.show()
print("\nClass-wise Survival:\n", data.groupby(['Pclass', 'Survived']).size())

# 5. Gender-wise Survival Count
# sns.countplot(data=data, x='Sex', hue='Survived')
# plt.title("Gender-wise Survival")
# plt.xlabel("Gender")
# plt.ylabel("Count")
# plt.show()
print("\nGender-wise Survival:\n", data.groupby(['Sex', 'Survived']).size())

# 6. Survival Rate Comparison
male_first = data[(data['Sex'] == 'male') & (data['Pclass'] == 1)]
female_second = data[(data['Sex'] == 'female') & (data['Pclass'] == 2)]
rate1 = male_first['Survived'].mean() * 100
rate2 = female_second['Survived'].mean() * 100
print("\nMale 1st Class Survival Rate:", round(rate1, 2), "%")
print("Female 2nd Class Survival Rate:", round(rate2, 2), "%")
if rate1 > rate2:
    print("Male 1st Class passengers had a higher survival rate.")
else:
    print("Female 2nd Class passengers had a higher survival rate.")

# 7. Class-wise Survival Status
# sns.histplot(data=data, x='Pclass', hue='Survived')
# plt.title("Class-wise Survival")
# plt.xlabel("Passenger Class")
# plt.ylabel("Count")
# plt.show()

# 7. Class-wise survival status
sns.histplot(data=data, x="Pclass", hue="Survived", discrete=True, multiple="dodge")
plt.show()

# 8. Gender-wise survival status
sns.histplot(data=data, x="Sex", hue="Survived", discrete=True, multiple="dodge")
plt.show()


# survival_count = data['Pclass'].value_counts()
# survided_above_20 = data[data['Age'] > 20]['Survived'].value_counts()

# sns.histplot(data=survival_count, color='aqua')
# plt.title('Distribution of Age Counts')
# plt.xlabel('Age')
# plt.ylabel('Count')
# plt.show()