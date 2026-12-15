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

from BH.oM.Geometry.Vector import Vector
from BH.oM.Structure.Results.StructuralGlobalResult import StructuralGlobalResult
from bhom_schema._support import Quantity


class StoreyDrift(StructuralGlobalResult):
    """The relative lateral displacement between consecutive floors."""
    Storey: str = Field(description='Storey name.')
    Direction: Vector = Field(description='Direction of the storey lateral displacement.')
    Ratio: Annotated[float, Quantity('Ratio', '-')] = Field(description='Ratio between the storey drift and the storey height.')
