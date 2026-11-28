# Define a Pydantic response schema

from datetime import datetime
from uuid import UUID
from pydantic import BaseModel, ConfigDict
from src.models.document import DocumentStatus

class DocumentUploadResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    file_name: str
    content_type: str
    file_size_bytes: int
    file_hash: str
    status: DocumentStatus
    created_at: datetime