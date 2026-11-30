from logging
from uuid import uuid
from sqlalchemy import select
from src.core.celery_app import celery_app
from src.core.database import SessionLocal
from src.models.document import Document, DocumentStatus

logger = logging.getLogger(__name__)

@celery_app.task(
    bind=True,
    name="omniparse.process_document",
    autoretry_for=(Exception,),
    retry_backoff=True,
    retry_kwargs={"max_retries":3},
)
def process_document_task(self, document_id:str) -> dict[str,str]:
    """Transition a pending document to processing and preapres it for parsing."""