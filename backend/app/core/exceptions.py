"""
Atlas exception hierarchy.
"""

from http import HTTPStatus


class AtlasError(Exception):
    """Base exception for Atlas."""

    def __init__(
        self,
        message: str,
        *,
        error_code: str = "atlas_error",
        status_code: int = HTTPStatus.INTERNAL_SERVER_ERROR,
        details: dict | None = None,
    ) -> None:
        self.message = message
        self.error_code = error_code
        self.status_code = int(status_code)
        self.details = details or {}
        super().__init__(message)


class ValidationError(AtlasError):
    def __init__(self, message: str, details: dict | None = None):
        super().__init__(
            message,
            error_code="validation_error",
            status_code=HTTPStatus.BAD_REQUEST,
            details=details,
        )


class PermissionDenied(AtlasError):
    def __init__(self, message: str = "Permission denied"):
        super().__init__(
            message,
            error_code="permission_denied",
            status_code=HTTPStatus.FORBIDDEN,
        )


class ResourceNotFound(AtlasError):
    def __init__(self, message: str = "Resource not found"):
        super().__init__(
            message,
            error_code="resource_not_found",
            status_code=HTTPStatus.NOT_FOUND,
        )


class ConflictError(AtlasError):
    def __init__(self, message: str):
        super().__init__(
            message,
            error_code="conflict",
            status_code=HTTPStatus.CONFLICT,
        )


class StorageError(AtlasError):
    def __init__(self, message: str):
        super().__init__(
            message,
            error_code="storage_error",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


class DatabaseError(AtlasError):
    def __init__(self, message: str):
        super().__init__(
            message,
            error_code="database_error",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


class ExternalServiceError(AtlasError):
    def __init__(self, message: str):
        super().__init__(
            message,
            error_code="external_service_error",
            status_code=HTTPStatus.BAD_GATEWAY,
        )
        