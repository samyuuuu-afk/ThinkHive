from fastapi.responses import JSONResponse

def success(data: dict | list, message: str = "OK") -> JSONResponse:
    return JSONResponse({"success": True, "message": message, "data": data})

def error(message: str, status_code: int = 400) -> JSONResponse:
    return JSONResponse({"success": False, "message": message}, status_code=status_code)
