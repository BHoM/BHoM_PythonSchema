"""C# type text for fields: the default C# type of each Python type, the C# types a Python type can stand for, and the range of the C# integer types.

A field's C# type is only recorded (in the type index, or today in a `ClrType` marker) when it is not the default for its Python type. Everything here
works on C# type text as the generator writes it, such as `System.Collections.Generic.List<double>` or `long?`.
"""

from __future__ import annotations

from datetime import datetime, timedelta
from decimal import Decimal
from uuid import UUID

from bhom_schema._support.color import Color

LIST = "System.Collections.Generic.List"
SET = "System.Collections.Generic.HashSet"
DICT = "System.Collections.Generic.Dictionary"
TUPLE = "System.Tuple"
DELEGATE = "System.Delegate"
OBJECT = "object"
# The C# type a Python type stands for when nothing else is recorded, as the generator's TypeMapper writes it (its DefaultClr)
DEFAULT_CLR: dict[type, str] = {
    str: "string", bool: "bool", int: "int", float: "double", Decimal: "decimal",
    datetime: "System.DateTime", timedelta: "System.TimeSpan", UUID: "System.Guid", Color: "System.Drawing.Color",
}
# Python types whose C# type is a value type, so an optional one is written with `?`
VALUE_TYPES: frozenset[type] = frozenset({bool, int, float, Decimal, datetime, timedelta, UUID, Color})
INTEGER_RANGES: dict[str, tuple[int, int]] = {
    "sbyte": (-2 ** 7, 2 ** 7 - 1), "byte": (0, 2 ** 8 - 1),
    "short": (-2 ** 15, 2 ** 15 - 1), "ushort": (0, 2 ** 16 - 1),
    "int": (-2 ** 31, 2 ** 31 - 1), "uint": (0, 2 ** 32 - 1),
    "long": (-2 ** 63, 2 ** 63 - 1), "ulong": (0, 2 ** 64 - 1),
}
# The same integer types by their System names
INTEGER_NAMES = {
    "System.SByte": "sbyte", "System.Byte": "byte", "System.Int16": "short", "System.UInt16": "ushort",
    "System.Int32": "int", "System.UInt32": "uint", "System.Int64": "long", "System.UInt64": "ulong",
}
# For each default C# type, the C# types that the same Python type can stand for. A type not listed here fits only itself.
FAMILIES: dict[str, frozenset[str]] = {
    LIST: frozenset({
        LIST, "System.Collections.Generic.IList", "System.Collections.Generic.IReadOnlyList", "System.Collections.Generic.IEnumerable",
        "System.Collections.Generic.ICollection", "System.Collections.Generic.IReadOnlyCollection", "System.Collections.ObjectModel.ReadOnlyCollection",
        "System.Collections.ObjectModel.Collection", "System.Collections.ObjectModel.ObservableCollection", "System.Collections.Generic.Queue",
        "System.Collections.Generic.Stack", "System.Collections.Generic.LinkedList", "[]",
    }),
    DICT: frozenset({
        DICT, "System.Collections.Generic.IDictionary", "System.Collections.Generic.IReadOnlyDictionary", "System.Collections.ObjectModel.ReadOnlyDictionary",
        "System.Collections.Generic.SortedDictionary", "System.Collections.Generic.SortedList",
    }),
    SET: frozenset({SET, "System.Collections.Generic.ISet", "System.Collections.Generic.SortedSet"}),
    "int": frozenset(INTEGER_RANGES),
    "double": frozenset({"double", "float"}),
    "string": frozenset({"string", "char"}),
    "System.DateTime": frozenset({"System.DateTime", "System.DateTimeOffset"}),
    OBJECT: frozenset({
        OBJECT, "System.IComparable", "System.Type", "System.Data.DataTable", "System.Reflection.MethodInfo", "System.Reflection.MethodBase",
        "System.Reflection.ConstructorInfo",
    }),
    DELEGATE: frozenset({DELEGATE, "System.Func", "System.Action"}),
}
# C# types whose type arguments are not compared, because Python keeps nothing of them (a Func<int, double> is a Callable)
OPAQUE: frozenset[str] = frozenset({"System.Func", "System.Action"})

def split_generic(clr: str) -> tuple[str, list[str]]:
    """Splits C# type text into its head and its type arguments: `Dictionary<string, List<int>>` gives the Dictionary and [`string`, `List<int>`].

    An array `long[]` gives `[]` and [`long`]; a two-dimensional `double[,]` gives `[]` and [`double[]`], an array of rows. Other text has no arguments.
    """
    if clr.endswith("[,]"):
        return "[]", [clr[:-3] + "[]"]

    if clr.endswith("[]"):
        return "[]", [clr[:-2]]

    start = clr.find("<")
    if start < 0 or not clr.endswith(">"):
        return clr, []

    arguments: list[str] = []
    depth = 0
    last = start + 1
    for index in range(start + 1, len(clr) - 1):
        if clr[index] == "<":
            depth += 1
        elif clr[index] == ">":
            depth -= 1
        elif clr[index] == "," and depth == 0:
            arguments.append(clr[last:index].strip())
            last = index + 1

    arguments.append(clr[last:len(clr) - 1].strip())
    return clr[:start], arguments

def clr_elements(clr: str | None) -> str | None:
    """Returns the C# type of the elements of a collection type: `long` for `long[]` and `List<long>`, the value type for a `Dictionary<string, long>`.

    A two-dimensional array has no element type here, so its rows keep the default; the tables have always read `double[,]` that way.
    """
    if clr is None or clr.endswith("[,]"):
        return None

    head, arguments = split_generic(clr)
    return arguments[-1] if arguments and head != clr else None

def integer_range(clr: str | None) -> tuple[int, int] | None:
    """Returns the smallest and largest value of a C# integer type (`long`, `System.Int64`, `byte?`), or None for any other type."""
    if clr is None:
        return None

    name = clr.removesuffix("?")
    return INTEGER_RANGES.get(INTEGER_NAMES.get(name, name))

def fits(default: str, existing: str) -> bool:
    """Tells whether an existing C# type can stay as the C# type of a field whose Python type gives `default`, its default C# type.

    `List<int>` fits `IReadOnlyList<long>`, since both are a Python `list[int]`; it does not fit `HashSet<int>`. Optional types fit only optional ones.
    A Python list of (key, value) pairs also fits a dictionary, since that is how a dictionary keyed by a class is held. `py2cs` uses it to keep a
    C# type that a Python change still allows.
    """
    if default.endswith("?") != existing.endswith("?"):
        return False

    default_head, default_arguments = split_generic(default.removesuffix("?"))
    existing_head, existing_arguments = split_generic(existing.removesuffix("?"))
    if default_head == LIST and len(default_arguments) == 1 and existing_head in FAMILIES[DICT]:
        pair_head, pair = split_generic(default_arguments[0])
        return pair_head == TUPLE and len(pair) == 2 == len(existing_arguments) and all(fits(d, e) for d, e in zip(pair, existing_arguments))

    if existing_head not in FAMILIES.get(default_head, frozenset({default_head})):
        return False

    if existing_head in OPAQUE or default_head == OBJECT:
        return True

    if existing_head == "[]" and len(default_arguments) == 1:
        return fits(default_arguments[0], existing_arguments[0])

    if len(default_arguments) != len(existing_arguments):
        return False

    return all(fits(d, e) for d, e in zip(default_arguments, existing_arguments))
