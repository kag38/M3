class ValidationError(Exception):
    pass

class CatalogError(Exception):
    pass


class InvalidMetadataError(ValidationError):
    pass

class InvalidFormatError(ValidationError):
    pass

class ObjectNotFoundError(CatalogError):
    pass
