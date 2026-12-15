import pandas as pd

url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/titanic.csv"
titanic = pd.read_csv(url)
pd.set_option('display.max_columns', None)

if __name__ == '__main__':
    print(f'There are {titanic.shape[0]} passengers and {titanic.shape[1]} columns')
    print(titanic.isna().sum().loc[lambda n: n > 0])
    print(f'Survival rate is {titanic['survived'].mean():.1%}')
    print(f'Survival rate for group by {(titanic.groupby(['sex'])['survived'].mean()).round(2)}')
    print(f'Survival rate for class First {(titanic.loc[titanic['class'] == 'First',['survived']].mean()).round(2)} and Third {(titanic.loc[titanic['class'] == 'Third',['survived']].mean()).round(2)}')
    print('Woman in 1st class', len(titanic.loc[(titanic['class'] == 'First') & (titanic['sex'] == 'female')]))
    print(f"Oldest: {titanic['age'].max()}, youngest: {titanic['age'].min()}, median fare: {titanic['fare'].median():.2f}")


