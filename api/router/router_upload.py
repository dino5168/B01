# api/v1/upload.py
from fastapi import APIRouter, UploadFile, File, HTTPException, status
from domain.upload.service import UploadService
from domain.upload.exceptions import InvalidFileTypeError, FileSaveError
from infra.storage.local import LocalStorage
from core.protocal.ApiResponse import ApiResponse
from app.config import settings

router = APIRouter(tags=["資料上傳"])
storage = LocalStorage(settings.UPLOAD_PATH)
service = UploadService(storage)

@router.post("/zip", summary="ZIP 上傳")
async def upload_zip(file: UploadFile = File(...)):
    try:
        result = await service.upload_zip(file)
        return ApiResponse(
            success=True,
            message="檔案上傳成功",
            code="SUCCESS",
            data=result
        )

    except InvalidFileTypeError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=ApiResponse(
                success=False,
                message=str(e),
                code="INVALID_FILE_TYPE"
            ).model_dump()
        )

    except FileSaveError:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=ApiResponse(
                success=False,
                message="檔案儲存失敗",
                code="UPLOAD_FAILED"
            ).model_dump()
        )

    finally:
        await file.close()
