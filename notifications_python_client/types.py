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

HTTPRequestMethod: TypeAlias = Literal[  # noqa: UP040 – Python 3.11 compatibility
    "GET",
    "QUERY",
    "HEAD",
    "OPTIONS",
    "TRACE",
    "PUT",
    "DELETE",
    "POST",
    "PATCH",
    "CONNECT",
]

ParamsType: TypeAlias = None | dict[str, Any]  # noqa: UP040 – Python 3.11 compatibility

PersonalisationType: TypeAlias = None | dict[str, StrictJsonType]  # noqa: UP040 – Python 3.11 compatibility

TemplateType: TypeAlias = Literal["email", "sms", "letter"]  # noqa: UP040 – Python 3.11 compatibility

PostageType: TypeAlias = Literal[  # noqa: UP040 – Python 3.11 compatibility
    "united-kingdom",
    "first",
    "second",
    "economy",
    "europe",
    "rest-of-world",
]
