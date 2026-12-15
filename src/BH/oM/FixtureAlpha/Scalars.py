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

from collections.abc import Callable
from datetime import datetime, timedelta
from decimal import Decimal
from typing import Any
from uuid import UUID

from pydantic import Field
from pydantic.json_schema import SkipJsonSchema

from BH.oM.Base.BHoMObject import BHoMObject
from bhom_schema._support import Color


class Scalars(BHoMObject):
    Created: datetime = Field(default_factory=datetime.now)
    Fixed: datetime = datetime(2020, 1, 2, 3, 4, 5, 0)
    Key: UUID = UUID(int=0)
    Cost: Decimal = Decimal('1.5')
    Colour: Color = Field(default_factory=Color)
    Duration: timedelta = timedelta(seconds=90.0)
    Letter: str = 'x'
    Quote: str = 'it\'s "here"'
    TypeRef: Any | None = None
    Callback: SkipJsonSchema[Callable[..., Any]] | None = None
    Big: float = 1.7976931348623157e+308
