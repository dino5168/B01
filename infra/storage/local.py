import shutil
from pathlib import Path
from fastapi import UploadFile
from anyio import to_thread

class LocalStorage:
    def __init__(self, base_path: str | Path):
        self.base_path = Path(base_path)
        self.base_path.mkdir(parents=True, exist_ok=True)
        
    async def save(self, file: UploadFile, filename: str) -> Path:
        print(f"Base path is: {self.base_path}")
        print(f"LocalStorage.save called with filename: {filename}")
        
        path = self.base_path / filename
        print(f"Full path to save file: {path}")
        
        try:
            await to_thread.run_sync(self._save_file, file, path)
            print(f"Successfully saved file to: {path}")
            return path
        except Exception as e:
            print(f"Error saving file: {e}")
            if path.exists():
                path.unlink(missing_ok=True)
            raise

    def _save_file(self, file: UploadFile, path: Path):
        with path.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
