import logging

import os

from minio import Minio

class MinioService:
    def __init__(self, minio_host, access_key, secret_key, bucket):
        self.bucket = bucket

        self.minio_client = Minio(
            minio_host,
            access_key=access_key,
            secret_key=secret_key,
            secure=False
        )



    def upload_file(self, object_name, file_path):
        bucket_found = self.minio_client.bucket_exists(self.bucket)

        if not bucket_found:
            logging.error("erro: O Bucket {} não existe", self.bucket)
            return
        

        self.minio_client.fput_object(
            self.bucket,
            object_name,
            file_path,
        )


        os.remove(file_path)

        

