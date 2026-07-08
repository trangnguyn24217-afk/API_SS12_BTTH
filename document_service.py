from sqlalchemy.orm import Session
import models
import schemas

def get_documents(db: Session):
    return db.query(models.Document).all()


def get_document_by_id(db: Session, document_id: int):
    return db.query(models.Document).filter(models.Document.id == document_id).first()


def create_document(db: Session, document: schemas.DocumentCreate):
    db_document = models.Document(
        title=document.title,
        subject=document.subject,
        document_type=document.document_type,
        file_url=document.file_url,
    )
    db.add(db_document)
    db.commit()
    db.refresh(db_document)
    return db_document


def delete_document(db: Session, document_id: int):
    db_document = get_document_by_id(db, document_id)
    if db_document is None:
        return None
    db.delete(db_document)
    db.commit()
    return db_document