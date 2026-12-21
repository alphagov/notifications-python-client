from enum import StrEnum
from typing import Any, Literal, TypeAlias

StrictJsonType: TypeAlias = (  # noqa: UP040 – Python 3.11 compatibility
    None
    | bool
    | int
    | float
    | str
    | list["StrictJsonType"]
    | tuple["StrictJsonType", ...]
    | dict[str, "StrictJsonType"]
)


class HTTPRequestMethod(StrEnum):
    GET = "GET"
    QUERY = "QUERY"
    HEAD = "HEAD"
    OPTIONS = "OPTIONS"
    TRACE = "TRACE"
    PUT = "PUT"
    DELETE = "DELETE"
    POST = "POST"
    PATCH = "PATCH"
    CONNECT = "CONNECT"


HTTPRequestMethodLiteral: TypeAlias = (  # noqa: UP040 – Python 3.11 compatibility
    Literal["GET"]
    | Literal["QUERY"]
    | Literal["HEAD"]
    | Literal["OPTIONS"]
    | Literal["TRACE"]
    | Literal["PUT"]
    | Literal["DELETE"]
    | Literal["POST"]
    | Literal["PATCH"]
    | Literal["CONNECT"]
)

ParamsType: TypeAlias = None | dict[str, Any]  # noqa: UP040 – Python 3.11 compatibility

PersonalisationType: TypeAlias = None | dict[str, StrictJsonType]  # noqa: UP040 – Python 3.11 compatibility


class TemplateType(StrEnum):
    EMAIL = "email"
    SMS = "sms"
    LETTER = "letter"


TemplateTypeLiteral: TypeAlias = (  # noqa: UP040 – Python 3.11 compatibility
    Literal["email"] | Literal["sms"] | Literal["letter"]
)


class PostageType(StrEnum):
    FIRST = "first"
    SECOND = "second"
    ECONOMY = "economy"


PostageTypeLiteral: TypeAlias = (  # noqa: UP040 – Python 3.11 compatibility
    Literal["first"] | Literal["second"] | Literal["economy"]
)
