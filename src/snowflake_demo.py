import snowflake.connector

#configure connection

conn = snowflake.connector.connect(
    user = 'Lekha',
    password = 'Sri@9160461121',
    account = 'pf39983.ap-southeast-1',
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