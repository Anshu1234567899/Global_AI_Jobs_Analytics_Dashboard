import pandas as pd 
df =pd.read_csv('global_ai_jobs.csv')
# print(df.head())
# print(df.isnull().sum())
# print (df.info())
# print (df.shape)
# print(df.describe())
# print(df.columns)
# top_jobs = df.groupby('job_role')['salary_usd'].mean().sort_values(ascending=False).head(10)
# print(top_jobs)
# exp_salary = df.groupby('experience_level')['salary_usd'].mean()
# print(exp_salary)
# country_salary = df.groupby('country')['salary_usd'].mean().sort_values(ascending=False).head(10)
# print(country_salary)
# work_mode = df['work_mode'].value_counts()
# print(work_mode)
# corr = df[['salary_usd', 'job_security_score', 'career_growth_score',
#            'work_life_balance_score', 'employee_satisfaction']].corr()

# print(corr)
# df['career_score'] = (
#     df['salary_usd'] * 0.4 +
#     df['job_security_score'] * 1000 +
#     df['career_growth_score'] * 1000 +
#     df['work_life_balance_score'] * 1000
# )
# top_careers = df.groupby('job_role')['career_score'].mean().sort_values(ascending=False).head(10)
# print(top_careers)

# import plotly.express as px
# fig = px.bar(
#     df.groupby('experience_level')['salary_usd'].mean().reset_index(),
#     x='experience_level',
#     y='salary_usd',
#     color='experience_level',
#     title="Average Salary vs Experience Level"
# )

# fig.show()

# top_jobs = df.groupby('job_role')['salary_usd'].mean().sort_values(ascending=False).head(10)

# fig = px.bar(
#     top_jobs,
#     x=top_jobs.values,
#     y=top_jobs.index,
#     orientation='h',
#     title="Top 10 Highest Paying Jobs"
# )

# fig.show()

# country_salary = df.groupby('country')['salary_usd'].mean().sort_values(ascending=False).head(10)

# fig = px.bar(
#     country_salary,
#     x=country_salary.values,
#     y=country_salary.index,
#     orientation='h',
#     title="Top Countries by Salary"
# )

# fig.show()
# import plotly.figure_factory as ff

# corr = df[['salary_usd', 'job_security_score', 'career_growth_score',
#            'work_life_balance_score', 'employee_satisfaction']].corr()

# fig = ff.create_annotated_heatmap(
#     z=corr.values,
#     x=list(corr.columns),
#     y=list(corr.index)
# )

# fig.show()
df.to_excel('global_ai_jobs.xlsx', index=False)