import chardet

def extract_txt(file_path: str) -> str:
    with open(file_path, "rb") as f:
        raw = f.read()
    encoding = chardet.detect(raw).get("encoding", "utf-8") or "utf-8"
    return raw.decode(encoding, errors="replace")
