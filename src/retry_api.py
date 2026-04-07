import time
#import requests

retries= 3

for attempt in range(retries):
    try:
        response = requests.get('https://jsonplaceholder.typicode.com/posts')
        response.raise_for_status()
        print('request success')
        break
    except Exception as e:
        print(f'attempt {attempt+1} failed {e}')
        time.sleep(2)

