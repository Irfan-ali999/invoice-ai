import time
from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware
from config.logger import api_logger, logger

class LoggingMiddleware(BaseHTTPMiddleware):
    """
    HTTP Request and Response logging middleware.
    Tracks client IP, HTTP verbs, paths, response durations, and status codes.
    Directs standard logs to api.log, and exceptions/tracebacks to errors.log.
    """
    async def dispatch(self, request: Request, call_next) -> Response:
        start_time = time.time()
        client_host = request.client.host if request.client else "unknown"
        method = request.method
        url = request.url.path
        
        # Log incoming request metadata
        api_logger.info(f"Incoming: {method} {url} | Client IP: {client_host}")
        
        try:
            response = await call_next(request)
            duration_ms = (time.time() - start_time) * 1000
            
            # Log response status and request duration
            api_logger.info(
                f"Completed: {method} {url} | Status: {response.status_code} | Duration: {duration_ms:.2f}ms"
            )
            return response
            
        except Exception as e:
            duration_ms = (time.time() - start_time) * 1000
            # Unhandled errors are caught, logged with tracebacks, and re-raised
            logger.exception(
                f"Failed: {method} {url} | Duration: {duration_ms:.2f}ms | Error: {str(e)}"
            )
            raise e
