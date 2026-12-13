from __future__ import annotations

import base64
from typing import Any, ClassVar

from javaobj import dumps, loads
from javaobj.v1.beans import JavaClass, JavaObject


class _JavaNumber(JavaObject):
    value: int | float


def _java_number(value: int | float) -> JavaObject:
    """Описания классов и serialVersionUID соответствуют ObjectOutputStream."""
    number = JavaClass()
    number.name = "java.lang.Number"
    number.serialVersionUID = -8742448824652078965
    number.flags = 2  # SC_SERIALIZABLE
    wrapper = JavaClass()
    wrapper.superclass = number
    wrapper.flags = 2
    wrapper.fields_names = ["value"]
    if isinstance(value, int):
        wrapper.name = "java.lang.Long"
        wrapper.serialVersionUID = 4290774380558885855
        wrapper.fields_types = ["J"]
    else:
        wrapper.name = "java.lang.Double"
        wrapper.serialVersionUID = -9172774392245257468
        wrapper.fields_types = ["D"]
    obj = _JavaNumber()
    obj.classdesc = wrapper
    obj.value = value
    return obj


class OperationResponse:
    # Константы кодов
    SUCCEED = 0
    ALREADY_LOGGED = 1
    NOT_LOGGED = 2
    NO_USER_INCORRECT_PASSWORD = 3
    INCORRECT_RESPONSE = 4
    UNDEFINED_ERROR = 5
    INCORRECT_SESSION = 6
    NO_MONEY = 7
    ENCODING_ERROR = 8
    ALREADY_INITIATED = 9
    NULL_ARGUMENT = 10
    CONNECTION_ERROR = 11

    NOT_LOGGED_RESPONSE: ClassVar[OperationResponse]
    INCORRECT_SESSION_RESPONSE: ClassVar[OperationResponse]
    CONNECTION_ERROR_RESPONSE: ClassVar[OperationResponse]

    def __init__(self, code: int, body: Any = None):
        self.code = code
        self.body = body

    def to_result_string(self) -> str:
        if self.body is None:
            return str(self.code)
        if isinstance(self.body, OperationResponse):
            return f"{self.code}|3|{self.body.to_result_string()}"
        if isinstance(self.body, str):
            return f"{self.code}|1|{self.body}"
        if isinstance(self.body, (int, float)):
            data = dumps(_java_number(self.body))
            return f"{self.code}|2|{base64.b64encode(data).decode('ascii')}"
        raise TypeError("Expected text, number or nested response")

    @classmethod
    def from_string(cls, string: str) -> OperationResponse:
        try:
            parts = string.split("|", 2)
            code = int(parts[0])
            if code < 0:
                raise ValueError("Negative response code")
            if len(parts) == 1:
                return cls(code)
            _, mode, payload = parts
            return cls(code, cls._decode_body(mode, payload))
        except (ValueError, RuntimeError):
            return cls(cls.UNDEFINED_ERROR, string)

    @classmethod
    def _decode_body(
        cls, mode: str, payload: str
    ) -> str | int | float | OperationResponse:
        if mode == "1":
            return payload
        if mode == "3":
            return cls.from_string(payload)
        if mode != "2":
            raise ValueError("Unknown response mode")
        try:
            value = loads(base64.b64decode(payload, validate=True)).value
        except Exception as exc:
            raise ValueError("Invalid Java response") from exc
        if not isinstance(value, (int, float)):
            raise ValueError("Expected a numeric response")
        return value

    @classmethod
    def code_to_error_message(cls, code: int) -> str:
        messages = {
            cls.SUCCEED: "SUCCEED",
            cls.ALREADY_LOGGED: "ALREADY LOGGED OR REGISTERED",
            cls.NOT_LOGGED: "NOT LOGGED",
            cls.NO_USER_INCORRECT_PASSWORD: "INCORRECT PASSWORD OR NO SUCH USER",
            cls.INCORRECT_RESPONSE: "INCORRECT RESPONCE",
            cls.UNDEFINED_ERROR: "UNDEFINED ERROR",
            cls.INCORRECT_SESSION: "INCORRECT SESSION NUMBER",
            cls.NO_MONEY: "NOT ENOUGH MONEYS ON BALANCE",
            cls.ENCODING_ERROR: "ENCODING CANNOT BE MADE",
            cls.ALREADY_INITIATED: "ACCOUNT WAS ALREADY INITIATED",
            cls.NULL_ARGUMENT: "Null argument is prohibited",
            cls.CONNECTION_ERROR: "No connection to server",
        }
        return messages.get(code, f"CODE_{code}")

    def __str__(self) -> str:
        sb = self.code_to_error_message(self.code)
        if self.body is not None:
            sb += f"[{str(self.body)}]"
        return sb


OperationResponse.NOT_LOGGED_RESPONSE = OperationResponse(OperationResponse.NOT_LOGGED)
OperationResponse.INCORRECT_SESSION_RESPONSE = OperationResponse(
    OperationResponse.INCORRECT_SESSION
)
OperationResponse.CONNECTION_ERROR_RESPONSE = OperationResponse(
    OperationResponse.CONNECTION_ERROR
)
