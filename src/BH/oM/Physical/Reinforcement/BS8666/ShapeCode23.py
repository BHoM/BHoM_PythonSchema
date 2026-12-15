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

from BH.oM.Base.BHoMObject import BHoMObject
from BH.oM.Base.IImmutable import IImmutable
from BH.oM.Physical.Reinforcement.IShapeCode import IShapeCode
from bhom_schema._support import Quantity


class ShapeCode23(BHoMObject, IImmutable, IShapeCode):
    """A reinforcement bar with shape code 23 to BS 8666:2020 with the free end of the A segment at the Origin aligned with the Y axis, the C parameter aligned with the Y axis and the B parameter aligned with the X axis. When ZBar is toggled true, the bar will be rotated90 degrees to form a Z bar."""
    A: Annotated[float, Quantity('Length', 'm')]
    B: Annotated[float, Quantity('Length', 'm')]
    C: Annotated[float, Quantity('Length', 'm')]
    ZBar: bool = Field(description='When toggled true, the bar will be rotated 90 degrees to form a Z bar.')
    Diameter: Annotated[float, Quantity('Length', 'm')] = Field(description='The diameter of the reinforcement bar.')
    BendRadius: Annotated[float, Quantity('Length', 'm')] = Field(description='Bend radius used for any discontinuities in the CentreCurve.')
