import pandas as pd
import sqlalchemy as sa

df = pd.read_csv('BI/pr2_data.xlsx')
df['FullName'] = df['FirstName'] + df['LastName']
# connection_url = sa.engine.URL.create(
#     "mssql+pyodbc",
#     host="localhost",
#     database="TYCS",
#     query={
#         "driver": "ODBC Driver 18 for SQL Server",
#         "trusted_connection": "yes",
#         "TrustServerCertificate": "yes"
#     }
# )
# engine = sa.create_engine(connection_url)`
engine = sa.create_engine('mssql+pyodbc://./TYCS?driver=ODBC+Driver+17+for+SQL+Server')
df.to_sql(name='Students',con=engine,index=False,if_exists='fail')
print("Data inserted successfully!")
