try:
    with open('missing_file.csv', 'r') as f:
        data = f.read()
except FileNotFoundError:
    with open('MISSING_FILE.csv', 'r') as f:
        data = f.read()
    print('File missing: pipeline failed')
finally:
    print('cleanup complete')