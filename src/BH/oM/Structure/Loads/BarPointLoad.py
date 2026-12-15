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
from BH.oM.Geometry.Vector import Vector
from BH.oM.Structure.Elements.Bar import Bar
from BH.oM.Structure.Loads.IElementLoad_1 import IElementLoad_1
from BH.oM.Structure.Loads.LoadAxis import LoadAxis
from BH.oM.Structure.Loads.Loadcase import Loadcase as Structure_oM_Loadcase
from bhom_schema._support import Quantity


class BarPointLoad(BHoMObject, IElementLoad_1[Bar]):
    """Point load to be applied for Bars, positioned a set distance from the StartNode."""
    DistanceFromA: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Distance along the Bar between the StartNode and the load position.')
    Force: Annotated[Vector, Quantity('Force', 'N')] = Field(default_factory=lambda: Vector(), description='Magnitude and direction of the Force. The load requires the Force and/or the Moment Vector to be non-zero to have any effect.')
    Moment: Annotated[Vector, Quantity('Force', 'N')] = Field(default_factory=lambda: Vector(), description='Magnitude and direction of the Moment. The load requires the Force and/or the Moment Vector to be non-zero to have any effect.')
    Loadcase: Structure_oM_Loadcase | None = Field(default=None, description='The Loadcase in which the load is applied.')
    Objects: BHoMGroup_1[Bar] = Field(default_factory=lambda: BHoMGroup_1(), description='The group of Bars that the load should be applied to. For most analysis packages the objects added here need to be pulled from the analysis package before being assigned to the load.')
    Axis: LoadAxis = Field(default=LoadAxis.Global, description='Defines whether the load is applied in local or global coordinates.')
    Projected: bool = Field(default=False, description='If true the load is projected to the element. This means that the load will be reduced when its direction is at an angle to the element.')
