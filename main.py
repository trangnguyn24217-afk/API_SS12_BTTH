from typing import List

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

import models
import schemas
import document_service
from database import engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Learning Document Management API",
    description="API quản lý tài liệu học tập bằng FastAPI + MySQL",
    version="1.0.0",
)


@app.get("/", tags=["Root"])
def read_root():
    return {"message": "Learning Document Management API đang hoạt động"}


@app.get("/documents", response_model=List[schemas.DocumentResponse], tags=["Documents"])
def read_documents(db: Session = Depends(get_db)):
    documents = document_service.get_documents(db)
    return documents


@app.post("/documents", response_model=schemas.DocumentResponse, status_code=201, tags=["Documents"])
def create_document(document: schemas.DocumentCreate, db: Session = Depends(get_db)):
    new_document = document_service.create_document(db, document)
    return new_document


@app.delete("/documents/{document_id}", tags=["Documents"])
def delete_document(document_id: int, db: Session = Depends(get_db)):
    deleted_document = document_service.delete_document(db, document_id)
    if deleted_document is None:
        raise HTTPException(
            status_code=404,
            detail=f"Không tìm thấy tài liệu với id = {document_id}",
        )
    return {
        "message": f"Đã xóa tài liệu id = {document_id} thành công",
        "deleted_document": {
            "id": deleted_document.id,
            "title": deleted_document.title,
        },
    }