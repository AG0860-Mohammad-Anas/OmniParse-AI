import hashlib
from pathlib import Path
from typing import BinaryIO

class StorageLocalService:
    """Save upload file locally and compute their SHA-256 Hex Digits."""

    def __init__(self, base_dir: str = "storage/uploads") -> None:
        self.base_dir = Path(base_dir)
        self.base_dir.mkdir(parents=True, exist_ok=True)

    def save_stream(self, file_obj: BinaryIO, filename: str) -> tuple[str,int,str]:
        """Streams a binary file-like obj to disk.
        Returns:
            (storage_path, file_size_byte, sha256_hex)
        """
        hasher = hashlib.sha256()
        total_bytes = 0
        temp_path = self.base_dir / f"tmp_{filename}"

        with temp_path.open("wb") as out_file:
            while chunk := file_obj.read(1024*1024):
                hasher.update(chunk)
                out_file.write(chunk)
                total_bytes += len(chunk)

        sha256_hex = hasher.hexdigest()
        safe_name = Path(filename).name
        final_path = self.base_dir / f"{sha256_hex}_{safe_name}"

        if final_path.exists():
            temp_path.unlink(missing_ok=True)
        else:
            temp_path.replace(final_path)

        return str(final_path), total_bytes, sha256_hex