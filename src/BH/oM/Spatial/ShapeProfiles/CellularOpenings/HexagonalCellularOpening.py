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
from BH.oM.Spatial.ShapeProfiles.CellularOpenings.ICellularOpening import ICellularOpening
from bhom_schema._support import Quantity


class HexagonalCellularOpening(BHoMObject, IImmutable, ICellularOpening):
    Height: Annotated[float, Quantity('Length', 'm')] = Field(description='Height of the hexagonal opening, equal to the height of the cut being made in the section being castellated.\nFor case of non-zero SpacerHeight, the total height of the opening will be Height+SpacerHeight.')
    Width: Annotated[float, Quantity('Length', 'm')] = Field(description='Total width of the opening.')
    WidthWebPost: Annotated[float, Quantity('Length', 'm')] = Field(description='Clear distance between openings.')
    SpacerHeight: Annotated[float, Quantity('Length', 'm')] = Field(description='Height of any spacer plate between the two profile sides. Results in an octagonal opening for a non-zero value.')
    Spacing: Annotated[float, Quantity('Length', 'm')] = Field(description='Centre to centre distance between openings.')
