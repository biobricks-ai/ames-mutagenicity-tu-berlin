import requests
import os

url = "https://doc.ml.tu-berlin.de/toxbenchmark/Mutagenicity_N6512.csv"
output_path = "download/Mutagenicity_N6512.csv"

def download_file(url, path):
    response = requests.get(url)
    response.raise_for_status()
    with open(path, 'wb') as f:
        f.write(response.content)
    print(f"Downloaded {url} to {path}")

if __name__ == "__main__":
    download_file(url, output_path)
