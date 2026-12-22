from enum import StrEnum, auto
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

QueryParamsType: TypeAlias = None | dict[str, Any]  # noqa: UP040 – Python 3.11 compatibility

PersonalisationType: TypeAlias = None | dict[str, StrictJsonType]  # noqa: UP040 – Python 3.11 compatibility


class TemplateType(StrEnum):
    email = auto()
    sms = auto()
    letter = auto()


TemplateTypeLiteral: TypeAlias = Literal[  # noqa: UP040 – Python 3.11 compatibility
    TemplateType.email,
    TemplateType.sms,
    TemplateType.letter,
]


class PostageType(StrEnum):
    first = auto()
    second = auto()
    economy = auto()


PostageTypeLiteral: TypeAlias = Literal[  # noqa: UP040 – Python 3.11 compatibility
    PostageType.first,
    PostageType.second,
    PostageType.economy,
]
