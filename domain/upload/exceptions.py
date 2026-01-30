# domain/upload/exceptions.py
class UploadError(Exception):
    pass

class InvalidFileTypeError(UploadError):
    pass

class FileSaveError(UploadError):
    pass
