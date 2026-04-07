import snowflake.connector
import os
from dotenv import load_dotenv
#configure connection

#load_dotenv(dotenv_path="src/.env")
load_dotenv()

conn = snowflake.connector.connect(
    user = os.getenv('user'),
    password = os.getenv('password'),
    account = os.getenv('account'),
    warehouse = 'COMPUTE_WH',
    database = 'DEMO_DB',
    schema = 'PUBLIC'
)

cursor = conn.cursor()

cursor.execute(
    '''
    CREATE table if not exists orders (
    order_id INTEGER,
    amount INTEGER, 
    country STRING
    )
    '''
)

try:
    cursor.execute(
        '''
        INSERT INTO ORDERS(order_id, amount, country)
        VALUES (%s, %s, %s)
        ''',
        (2,200,'IN')
    )
    print('inserted succesfully')
except Exception as e:
    print('insert failed ', e)


cursor.execute(
    'SELECT order_id, amount, country from orders'
)
rows = cursor.fetchall()
print(rows)
#for i in rows:
#    print(i)

cursor.close()
conn.close()