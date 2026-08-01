# from fastapi import Request
# from fastapi.responses import JSONResponse


# async def custom_exception_handler(request: Request, exc: Exception):

#     return JSONResponse(

#         status_code=500,

#         content={

#             "success": False,

#             "message": str(exc)

#         }

#     )


# app/exceptions.py
from fastapi import Request
from fastapi.responses import JSONResponse

async def custom_exception_handler(request: Request, exc: Exception):
    """
    Custom exception handler for all exceptions
    """
    return JSONResponse(
        status_code=500,
        content={
            "error": str(exc),
            "message": "An unexpected error occurred",
            "path": request.url.path
        }
    )