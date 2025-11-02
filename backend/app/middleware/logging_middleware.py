"""
Request logging middleware for QA Team Portal
Logs all HTTP requests with timing and status information
"""

import logging
import time
from typing import Callable

from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware

logger = logging.getLogger(__name__)


class RequestLoggingMiddleware(BaseHTTPMiddleware):
    """
    Middleware to log all HTTP requests with timing information.
    """

    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        """
        Process the request and log details.

        Args:
            request: The incoming HTTP request
            call_next: The next middleware or route handler

        Returns:
            Response from the route handler
        """
        # Start timer
        start_time = time.time()

        # Get request details
        method = request.method
        url = str(request.url)
        client_host = request.client.host if request.client else "unknown"

        # Process request
        try:
            response = await call_next(request)

            # Calculate duration
            duration = time.time() - start_time

            # Log request
            logger.info(
                f"{method} {url} - Status: {response.status_code} - "
                f"Duration: {duration:.3f}s - Client: {client_host}"
            )

            # Add timing header
            response.headers["X-Process-Time"] = str(duration)

            return response

        except Exception as e:
            # Calculate duration
            duration = time.time() - start_time

            # Log error
            logger.error(
                f"{method} {url} - Error: {str(e)} - "
                f"Duration: {duration:.3f}s - Client: {client_host}",
                exc_info=True
            )

            raise
