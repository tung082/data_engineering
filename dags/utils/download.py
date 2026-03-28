import requests
from minio import Minio

client = Minio(
    "minio:9000",
    access_key="minioadmin",
    secret_key="minioadmin",
    secure=False  # True nếu dùng HTTPS
)

def generate_url(year: int, month: int, day: int, hour: int) -> str:
    return f"https://data.gharchive.org/{year}-{month}-{day}-{hour}.json.gz"

def download_to_minio(url: str, object_name: str, minio_client, bucket_name: str = "bronze"):
    response = requests.get(url=url, stream=True)
    response.raise_for_status()
    
    size = int(response.headers.get("Content-Length", -1))
    
    response.raw.decode_content = True
    
    minio_client.put_object(
        bucket_name = bucket_name,
        object_name = object_name,
        data = response.raw,
        length = size,
        part_size = 10*1024*1024
    )