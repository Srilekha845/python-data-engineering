import csv
import json

class DataPiepeline:
    def __init__(self, config_path):
        with open(config_path) as f:
            config = json.load(f)

        self.source = config['source']
        self.destination = config['destination']
    
    def extract_data(self):
        print(f'Extracting data from {self.source}')
        data = []

        with open(self.source,newline="", encoding="utf-8") as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                data.append(row)
            return data
        
    def transform_data(self, data):
        print('Transforming data')
        cleaned_data = []

        for row in data:
            if row['amount'] not in [None, '', 'NULL']:
                row['amount'] = float(row['amount'])
                cleaned_data.append(row)
        return cleaned_data

    def load_data(self, data):
        print(f'loading{len(data)} records to {self.destination}')

        if not data:
            print('No data to write')
            return

        with open(self.destination, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames = data[0].keys())
            writer.writeheader()
            writer.writerows(data)

    def run(self):
        data = self.extract_data()
        data = self.transform_data(data)
        self.load_data(data)   

pipeline = DataPiepeline('config.json')
pipeline.run()          