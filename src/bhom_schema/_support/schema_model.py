"""Base class of every generated model: it reads and writes the JSON that BHoM_JSONSchema describes."""

from __future__ import annotations

from typing import Any, cast

from pydantic import BaseModel, ConfigDict, Field, SerializerFunctionWrapHandler, ValidationInfo, field_validator, model_serializer, model_validator

from bhom_schema._support.key_value_pairs import describe_key_values, read_key_values, write_key_values
from bhom_schema._support.type_info import clr_name, integer_check

FRAGMENT_SET = "BH.oM.Base.FragmentSet"

def type_name(model: type[BaseModel]) -> str:
    """Returns the C# full name of a generated class (see `type_info.clr_name`), or the Python class name when nothing records one."""
    return clr_name(model)

def add_type_property(schema: dict[str, Any], model: type[BaseModel]) -> None:
    """Adds the optional `_t` property to the JSON Schema of a class, fixed to its C# name, as every schema of BHoM_JSONSchema has it.

    A dictionary with a key that is not a string is described the way BHoM writes it, as an array of `k`/`v` objects.
    """
    properties = cast(dict[str, Any], schema.setdefault("properties", {}))
    properties["_t"] = {"type": ["string", "null"], "description": "Optional type disciminator.", "const": type_name(model)}
    describe_key_values(model, properties)

class SchemaModel(BaseModel):
    """Pydantic base of the generated classes.

    JSON follows BHoM_JSONSchema: every object is written with `_t`, its C# class name, and may carry `_bhomVersion`. A `_t` that is read
    must name this class. Interfaces are plain ABC classes, so fields typed with them need an isinstance check.
    """

    model_config = ConfigDict(
        arbitrary_types_allowed=True, validate_by_name=True, validate_by_alias=True, serialize_by_alias=True, validate_assignment=True, json_schema_extra=add_type_property)

    bhom_version: str | None = Field(default=None, alias="_bhomVersion", description="Optional version of BHoM used as part of automatic versioning and schema upgrades.")

    @field_validator("*", mode="after")
    @classmethod
    def check_integer_range(cls, value: Any, info: ValidationInfo) -> Any:
        """Refuses an integer that does not fit the C# type of its field: a C# `int` unless the field is recorded as `long`, `byte` and so on.

        Runs on construction and on assignment, so a value that C# could not read never gets into the object. Lists, sets and dictionaries of integers are checked item by item.
        """
        check = integer_check(cls, info.field_name) if info.field_name else None
        if check is not None and value is not None:
            check(value, info.field_name or "")

        return value

    @model_validator(mode="before")
    @classmethod
    def read_type_tag(cls, data: Any) -> Any:
        """Checks and removes `_t` before a mapping is validated, and unwraps a FragmentSet written as an object.

        `_t` is optional, but when it is there it must be this class (the base name, for a generic class). BHoM writes a FragmentSet as
        `{"_t": "BH.oM.Base.FragmentSet", "_v": [...]}` or as a plain array; the fields hold a list, so both end up as one. A dictionary with a key that is not a string
        is written as an array of `{"k": ..., "v": ...}`; it is read into the dictionary here.
        """
        if not isinstance(data, dict):
            return data

        values = {str(key): value for key, value in cast(dict[Any, Any], data).items()}
        tag = values.pop("_t", None)
        if tag is not None:
            expected = type_name(cls)
            if str(tag).split("`")[0] != expected.split("`")[0]:
                raise ValueError(f"_t is {tag}, but this class is {expected}")

        for key, value in list(values.items()):
            if isinstance(value, dict) and cast(dict[str, Any], value).get("_t") == FRAGMENT_SET:
                values[key] = cast(dict[str, Any], value).get("_v") or []

        read_key_values(cls, values)
        return values

    @model_serializer(mode="wrap")
    def write_type_tag(self, handler: SerializerFunctionWrapHandler) -> dict[str, Any]:
        """Writes `_t` first, leaves out `_bhomVersion` when it is not set, and writes a dictionary with a key that is not a string as an array of `k`/`v` objects, so the JSON matches what BHoM writes."""
        data = cast(dict[str, Any], handler(self))
        if data.get("_bhomVersion", 0) is None:
            del data["_bhomVersion"]

        write_key_values(type(self), data)

        return {"_t": type_name(type(self)), **data}
