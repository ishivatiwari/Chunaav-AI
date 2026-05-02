import os
import logging
from typing import Optional
from google.cloud import storage, secretmanager
from google.api_core import exceptions

class GCPManager:
    """Utility class to handle Google Cloud Platform services with local fallbacks."""
    
    def __init__(self, project_id: Optional[str] = None):
        self.project_id = project_id or os.getenv("GOOGLE_CLOUD_PROJECT")
        self.storage_client = None
        self.secret_client = None
        
        try:
            self.storage_client = storage.Client(project=self.project_id)
            logging.info("GCP Storage Client initialized")
        except Exception as e:
            logging.warning(f"GCP Storage Client failed to initialize: {e}")

        try:
            self.secret_client = secretmanager.SecretManagerServiceClient()
            logging.info("GCP Secret Manager Client initialized")
        except Exception as e:
            logging.warning(f"GCP Secret Manager Client failed to initialize: {e}")

    def get_secret(self, secret_id: str, version_id: str = "latest") -> Optional[str]:
        """Retrieve a secret from Google Cloud Secret Manager."""
        if not self.secret_client:
            return os.getenv(secret_id)
            
        try:
            name = f"projects/{self.project_id}/secrets/{secret_id}/versions/{version_id}"
            response = self.secret_client.access_secret_version(request={"name": name})
            return response.payload.data.decode("UTF-8")
        except exceptions.GoogleAPICallError as e:
            logging.error(f"Error accessing secret {secret_id}: {e}")
            return os.getenv(secret_id)
        except Exception:
            return os.getenv(secret_id)

    def upload_to_bucket(self, bucket_name: str, source_file_name: str, destination_blob_name: str) -> bool:
        """Upload a file to a Google Cloud Storage bucket."""
        if not self.storage_client:
            logging.warning("Storage client not available for upload")
            return False
            
        try:
            bucket = self.storage_client.bucket(bucket_name)
            blob = bucket.blob(destination_blob_name)
            blob.upload_from_filename(source_file_name)
            logging.info(f"File {source_file_name} uploaded to {destination_blob_name}")
            return True
        except Exception as e:
            logging.error(f"Error uploading to GCS: {e}")
            return False

# Global singleton
gcp_manager = GCPManager()
