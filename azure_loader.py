from azure.storage.blob import BlobServiceClient
from pathlib import Path
import pandas as pd
from io import StringIO

def load_to_azure(df: pd.DataFrame, connection_string: str, container_name: str, blob_name: str = 'data.csv'):
    """
    Upload DataFrame as CSV to Azure Blob Storage.
    
    Args:
        df: pandas DataFrame
        connection_string: Azure Storage connection string
        container_name: Name of the blob container
        blob_name: Name of the blob file (default: 'data.csv')
    """
    try:
        client = BlobServiceClient.from_connection_string(connection_string)
        container_client = client.get_container_client(container_name)
        
        csv_buffer = StringIO()
        df.to_csv(csv_buffer, index=False)
        csv_data = csv_buffer.getvalue().encode('utf-8')
        
        blob_client = container_client.get_blob_client(blob_name)
        blob_client.upload_blob(csv_data, overwrite=True)
        print(f'Data uploaded to Azure: {container_name}/{blob_name}')
    except Exception as e:
        print(f'Error uploading to Azure: {e}')
        raise
