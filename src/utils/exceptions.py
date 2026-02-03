class BaseToolException(Exception):
    """Base exception for the tool"""
    pass

class InputValidationError(BaseToolException):
    """Raised when input format is wrong"""
    pass

class DetectorError(BaseToolException):
    """Raised when a specific detector fails"""
    pass

class ParsingError(BaseToolException):
    """Raised when text parsing fails"""
    pass
