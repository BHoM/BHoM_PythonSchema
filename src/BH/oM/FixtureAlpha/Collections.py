# This file is part of the Buildings and Habitats object Model (BHoM)
# Copyright (c) the respective contributors. All rights reserved.
#
# Each contributor holds copyright over their respective contributions.
# The project versioning (Git) records all such contribution source information.
#
#
# The BHoM is free software: you can redistribute it and/or modify
# it under the terms of the GNU Lesser General Public License as published by
# the Free Software Foundation, either version 3.0 of the License, or
# (at your option) any later version.
#
# The BHoM is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU Lesser General Public License for more details.
#
# You should have received a copy of the GNU Lesser General Public License
# along with this code. If not, see <https://www.gnu.org/licenses/lgpl-3.0.html>.
# pyright: reportUnknownVariableType=false, reportIncompatibleVariableOverride=false

from __future__ import annotations

from typing import Any

from pydantic import Field

from BH.oM.Base.BHoMObject import BHoMObject
from BH.oM.FixtureAlpha.PointLike import PointLike


class Collections(BHoMObject):
    Names: set[str] = Field(default_factory=set)
    Points: list[PointLike] = Field(default_factory=list)
    Lookup: dict[str, float] = Field(default_factory=dict)
    ByPoint: list[tuple[PointLike, str]] = Field(default_factory=list)
    Values: list[float] = Field(default_factory=list)
    Matrix: list[list[int]] = Field(default_factory=list)
    Words: list[str] = Field(default_factory=lambda: ['a', 'b'])
    OptionalCount: int | None = None
    Pair: tuple[int, str] | None = None
    Anything: Any | None = None
