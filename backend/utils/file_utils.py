import os, shutil

def ensure_dir(path: str):
    os.makedirs(path, exist_ok=True)

def delete_file(path: str):
    if os.path.exists(path):
        os.remove(path)

def get_extension(filename: str) -> str:
    return os.path.splitext(filename)[-1].lower()

def safe_filename(filename: str) -> str:
    return "".join(c for c in filename if c.isalnum() or c in (".", "_", "-")).strip()
