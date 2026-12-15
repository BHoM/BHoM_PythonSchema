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
from BH.oM.Dimensional.IElementM import IElementM
from BH.oM.Structure.Elements.PadFoundation import PadFoundation
from BH.oM.Structure.Elements.Stem import Stem as Structure_oM_Stem
from bhom_schema._support import Quantity


class RetainingWall(BHoMObject, IElementM):
    Stem: Structure_oM_Stem | None = Field(default=None, description='Stem of the retaining wall.')
    Footing: PadFoundation | None = Field(default=None, description='Footing of the retaining wall.')
    RetainedHeight: float = Field(default=0.0, description='The retained height of soil measured from the bottom of the wall Footing.')
    CoverDepth: float = Field(default=0.0, description='The distance from top of Footing to finished floor level on the exposed face.')
    RetentionAngle: Annotated[float, Quantity('Angle', 'rad')] = Field(default=0.0, description='A property of the material being retained measured from the horizontal plane.')
    GroundWaterDepth: float = Field(default=0.0, description='The distance from the base of the Footing to ground water level.')
