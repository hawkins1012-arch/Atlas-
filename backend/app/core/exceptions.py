"""
Atlas application exception types.
"""

from http import HTTPStatus


class AtlasError(Exception):
    """Base application error."""

    def __init__(
        self,
        message: str,
        *,
        error_code: str,
        status_code: HTTPStatus,
        details: dict[str, object] | None = None,
    ) -> None:
        self.message = message
        self.error_code = error_code
        self.status_code = int(status_code)
        self.details = details or {}
        super().__init__(message)


class ValidationError(AtlasError):
    """Raised when request validation fails."""

    def __init__(self, message: str, details: dict[str, object] | None = None) -> None:
        super().__init__(
            message,
            error_code="validation_error",
            status_code=HTTPStatus.BAD_REQUEST,
            details=details,
        )


class ResourceNotFound(AtlasError):
    """Raised when a requested resource does not exist."""

    def __init__(self, message: str = "Resource not found") -> None:
        super().__init__(
            message,
            error_code="resource_not_found",
            status_code=HTTPStatus.NOT_FOUND,
        )


class DatabaseError(AtlasError):
    """Raised when a database operation fails."""

    def __init__(self, message: str) -> None:
        super().__init__(
            message,
            error_code="database_error",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


class ExternalServiceError(AtlasError):
    """Raised when an external service call fails."""

    def __init__(self, message: str) -> None:
        super().__init__(
            message,
            error_code="external_service_error",
            status_code=HTTPStatus.BAD_GATEWAY,
        )