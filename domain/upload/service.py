# domain/upload/service.py
import uuid
from fastapi import UploadFile
from pathlib import Path
from .exceptions import InvalidFileTypeError, FileSaveError
from app.config import settings

class UploadService:
    def __init__(self, storage):
        self.storage = storage

    async def upload_zip(self, file: UploadFile) -> dict:
        if not file.filename.lower().endswith(".zip"):
            raise InvalidFileTypeError("Only ZIP files are allowed")

        # Service 只負責決定「檔名」
        file_id = f"{uuid.uuid4().hex}.zip"

        try:
            # 直接把檔名丟給 storage 存，不用在這邊管 d:/temp
            print("Saved file at 1:", file_id)
            saved_path = await self.storage.save(file, file_id)
            print("Saved file at 2:", saved_path)

            return {
                "filename": file.filename,  # 使用原始檔名回傳
                "saved_as": saved_path.name,
                "size": saved_path.stat().st_size,
                "content_type": file.content_type
            }
        except Exception as e:
            raise FileSaveError(str(e))