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

from typing import Annotated

from pydantic import Field

from BH.oM.Base.IImmutable import IImmutable
from BH.oM.Geometry.ISolid import ISolid
from BH.oM.Geometry.ISurface import ISurface
from bhom_schema._support import Polymorphic, Quantity, SchemaModel


class BoundaryRepresentation(SchemaModel, IImmutable, ISolid):
    """Solid representation defined by a collection of connected surfaces forming a closed volume"""
    Surfaces: list[Polymorphic[ISurface]] = Field(description='List of ISurfaces must form a closed volume - checks and guarantees to be performed at conversion')
    Volume: Annotated[float, Quantity('Volume', 'm³')] = Field(description='The enclosed volume created by the boundary surfaces. Property is set where available at conversion. If unavailable, or invalidated, will read NaN (not a number)')
