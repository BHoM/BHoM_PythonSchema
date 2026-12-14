"""C# type text for fields: the default C# type of each Python type, the C# types a Python type can stand for, and the range of the C# integer types.

A field's C# type is only recorded (in the type index, or today in a `ClrType` marker) when it is not the default for its Python type. Everything here
works on C# type text as the generator writes it, such as `System.Collections.Generic.List<double>` or `long?`.

Only the standard library is used, so `py2cs` loads this file as it is, without pydantic or an installed package.
"""

from __future__ import annotations

import re

LIST = "System.Collections.Generic.List"
SET = "System.Collections.Generic.HashSet"
DICT = "System.Collections.Generic.Dictionary"
TUPLE = "System.Tuple"
DELEGATE = "System.Delegate"
OBJECT = "object"
# The C# type a Python type stands for when nothing else is recorded, by the Python type's name, as the generator's TypeMapper writes it (its DefaultClr)
DEFAULT_CLR: dict[str, str] = {
    "str": "string", "bool": "bool", "int": "int", "float": "double", "Decimal": "decimal",
    "datetime": "System.DateTime", "timedelta": "System.TimeSpan", "UUID": "System.Guid", "Color": "System.Drawing.Color",
}
# The Python types, by name, whose C# type is a value type, so an optional one is written with `?`
VALUE_TYPES: frozenset[str] = frozenset({"bool", "int", "float", "Decimal", "datetime", "timedelta", "UUID", "Color"})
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
# The C# collections that the generator writes as a Python list, set or dict (its TypeMapper), and `[]` for an array
LIST_TYPES: frozenset[str] = frozenset({
    LIST, "System.Collections.Generic.IList", "System.Collections.Generic.IReadOnlyList", "System.Collections.Generic.IEnumerable",
    "System.Collections.Generic.ICollection", "System.Collections.Generic.IReadOnlyCollection", "System.Collections.ObjectModel.ReadOnlyCollection",
    "System.Collections.ObjectModel.Collection", "System.Collections.ObjectModel.ObservableCollection", "System.Collections.Generic.Queue",
    "System.Collections.Generic.Stack", "System.Collections.Generic.LinkedList", "[]",
})
SET_TYPES: frozenset[str] = frozenset({SET, "System.Collections.Generic.ISet", "System.Collections.Generic.IReadOnlySet", "System.Collections.Generic.SortedSet"})
DICT_TYPES: frozenset[str] = frozenset({
    DICT, "System.Collections.Generic.IDictionary", "System.Collections.Generic.IReadOnlyDictionary", "System.Collections.ObjectModel.ReadOnlyDictionary",
    "System.Collections.Generic.SortedDictionary", "System.Collections.Generic.SortedList", "System.Collections.Concurrent.ConcurrentDictionary",
})
# oM classes that are collections, which the generator writes as a list of their items (BHoMObject.Fragments is a list of IFragment)
COLLECTION_CLASSES: frozenset[str] = frozenset({"BH.oM.Base.FragmentSet"})
# For each default C# type, the C# types that the same Python type can stand for. A type not listed here fits only itself. A Python list also stands for
# a set of items that cannot be hashed, as the generator writes one.
FAMILIES: dict[str, frozenset[str]] = {
    LIST: LIST_TYPES | SET_TYPES | COLLECTION_CLASSES,
    DICT: DICT_TYPES,
    SET: SET_TYPES,
    TUPLE: frozenset({TUPLE, "System.ValueTuple", "System.Collections.Generic.KeyValuePair"}),
    "int": frozenset(INTEGER_RANGES),
    "double": frozenset({"double", "float"}),
    "string": frozenset({"string", "char"}),
    "System.DateTime": frozenset({"System.DateTime", "System.DateTimeOffset"}),
    OBJECT: frozenset({
        OBJECT, "System.IComparable", "System.Type", "System.Enum", "System.Data.DataTable", "System.Reflection.MethodInfo", "System.Reflection.MethodBase",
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
        # The comma of a two-dimensional array, `double[,]`, does not separate arguments
        if clr[index] in "<[":
            depth += 1
        elif clr[index] in ">]":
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

    `List<int>` fits `IReadOnlyList<long>`, since both are a Python `list[int]`; it does not fit `Dictionary<int, int>`. Optional types fit only optional ones.
    A Python list of (key, value) pairs also fits a dictionary, since that is how a dictionary keyed by a class is held. A Python `str | None` reads as
    `string`, so it also fits a `char?`. `py2cs` uses it to keep a C# type that a Python change still allows.
    """
    if default.endswith("?") != existing.endswith("?") and not (default == "string" and existing == "char?"):
        return False

    default_head, default_arguments = split_generic(default.removesuffix("?"))
    existing_head, existing_arguments = split_generic(existing.removesuffix("?"))
    if default_head == LIST and len(default_arguments) == 1 and existing_head in FAMILIES[DICT]:
        pair_head, pair = split_generic(default_arguments[0])
        return pair_head == TUPLE and len(pair) == 2 == len(existing_arguments) and all(fits(d, e) for d, e in zip(pair, existing_arguments))

    if existing_head not in FAMILIES.get(default_head, frozenset({default_head})):
        return False

    if existing_head in OPAQUE | COLLECTION_CLASSES or default_head == OBJECT:
        return True

    if existing_head == "[]" and len(default_arguments) == 1:
        return fits(default_arguments[0], existing_arguments[0])

    if len(default_arguments) != len(existing_arguments):
        return False

    return all(fits(d, e) for d, e in zip(default_arguments, existing_arguments))

def best_match(default: str, existing: str | None) -> str:
    """Picks the C# type of a field whose Python type gives `default`, its default C# type, when the field had the C# type `existing` (None for a new field).

    The existing type stays when it still fits. Otherwise a collection keeps its own kind and only what is inside it is matched again, and an integer or
    a number keeps its size: `IReadOnlyList<int>` becomes `IReadOnlyList<double>` for a `list[float]`, and `long` becomes `long?` for an `int | None`.
    Anything else takes the default: `IReadOnlyList<int>` gives way to `HashSet<int>` for a `set[int]`. `py2cs` uses it for every field it reads.
    """
    if not existing or fits(default, existing):
        return existing or default

    optional = "?" if default.endswith("?") else ""
    default_head, default_arguments = split_generic(default.removesuffix("?"))
    existing_head, existing_arguments = split_generic(existing.removesuffix("?"))
    if default_head == LIST and len(default_arguments) == 1 and existing_head in FAMILIES[DICT] and len(existing_arguments) == 2:
        pair_head, pair = split_generic(default_arguments[0])
        if pair_head == TUPLE and len(pair) == 2:
            return f"{existing_head}<{best_match(pair[0], existing_arguments[0])}, {best_match(pair[1], existing_arguments[1])}>"

    if existing_head not in FAMILIES.get(default_head, frozenset({default_head})) or existing_head in OPAQUE | COLLECTION_CLASSES or default_head == OBJECT:
        return default

    if existing.endswith("[,]") and len(default_arguments) == 1:
        rows_head, rows = split_generic(default_arguments[0])
        if rows_head == LIST and len(rows) == 1:
            return best_match(rows[0], existing[:-3]) + "[,]"

        return default

    if existing_head == "[]" and len(default_arguments) == 1:
        return best_match(default_arguments[0], existing_arguments[0]) + "[]"

    if len(default_arguments) != len(existing_arguments):
        return default

    if not default_arguments:
        return existing_head + optional

    return f"{existing_head}<{', '.join(best_match(d, e) for d, e in zip(default_arguments, existing_arguments))}>{optional}"

def same_collections(text: str) -> str:
    """Rewrites every collection type in C# type text to the default of its kind: `IReadOnlyList<Point>` to `List<Point>`, `ISet<int>` to `HashSet<int>`.

    A Python base class only says list, dict or set, so `py2cs` compares base classes this way.
    """
    for default, members in ((LIST, LIST_TYPES), (DICT, DICT_TYPES), (SET, SET_TYPES)):
        for member in sorted(members - {default, "[]"}):
            text = re.sub(rf"(?<![\w.]){re.escape(member)}<", default + "<", text)

    return text
