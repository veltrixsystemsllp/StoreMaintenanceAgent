class AppError(Exception):
    """Base application error."""


class NotFoundError(AppError):
    """Requested entity was not found."""


class ValidationAppError(AppError):
    """Domain/application validation failure."""
