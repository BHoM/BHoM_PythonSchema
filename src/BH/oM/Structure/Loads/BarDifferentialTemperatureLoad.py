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

from BH.oM.Base.BHoMGroup_1 import BHoMGroup_1
from BH.oM.Base.BHoMObject import BHoMObject
from BH.oM.Structure.Elements.Bar import Bar
from BH.oM.Structure.Loads.DifferentialTemperatureLoadDirection import DifferentialTemperatureLoadDirection
from BH.oM.Structure.Loads.IElementLoad_1 import IElementLoad_1
from BH.oM.Structure.Loads.LoadAxis import LoadAxis
from BH.oM.Structure.Loads.Loadcase import Loadcase as Structure_oM_Loadcase
from bhom_schema._support import Quantity


class BarDifferentialTemperatureLoad(BHoMObject, IElementLoad_1[Bar]):
    """Differential temperature load for Bars."""
    TemperatureProfile: Annotated[dict[float, float] | None, Quantity('Temperature', 'K')] = Field(default=None, description='Differential temperature profile of the Bar expressed as a Dictionary of the parametric position from the bottom (local z) or left (local y) face of the profile and the temperature at each increment.')
    LoadDirection: DifferentialTemperatureLoadDirection = Field(default=DifferentialTemperatureLoadDirection.LocalY, description='The direction of the temperature variation, relative to the local axis of the profile.')
    Loadcase: Structure_oM_Loadcase | None = Field(default=None, description='The Loadcase in which the load is applied.')
    Objects: BHoMGroup_1[Bar] = Field(default_factory=lambda: BHoMGroup_1(), description='The group of Bars that the load should be applied to. For most analysis packages the objects added here need to be pulled from the analysis package before being assigned to the load.')
    Axis: LoadAxis = Field(default=LoadAxis.Local, description='Defines whether the load is applied in local or global coordinates.')
    Projected: bool = Field(default=False, description='If true the load is projected to the element. This means that the load will be reduced when its direction is at an angle to the element.')
