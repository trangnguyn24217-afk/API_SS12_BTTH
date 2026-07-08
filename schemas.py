from pydantic import BaseModel, Field

class DocumentBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=255, description="Tên tài liệu")
    subject: str = Field(..., min_length=1, max_length=100, description="Tên môn học")
    document_type: str = Field(..., min_length=1, max_length=50, description="Loại tài liệu (PDF, DOCX, PPT...)")
    file_url: str = Field(..., min_length=1, max_length=500, description="Đường dẫn tài liệu")

class DocumentCreate(DocumentBase):
    pass

class DocumentResponse(DocumentBase):
    id: int

    class Config:
        from_attributes = True  # Cho phép đọc dữ liệu trực tiếp từ SQLAlchemy model