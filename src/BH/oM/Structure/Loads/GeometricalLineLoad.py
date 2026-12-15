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
from BH.oM.Geometry.Line import Line
from BH.oM.Geometry.Vector import Vector
from BH.oM.Structure.Elements.IAreaElement import IAreaElement
from BH.oM.Structure.Loads.IElementLoad_1 import IElementLoad_1
from BH.oM.Structure.Loads.LoadAxis import LoadAxis
from BH.oM.Structure.Loads.Loadcase import Loadcase as Structure_oM_Loadcase
from bhom_schema._support import Polymorphic, Quantity


class GeometricalLineLoad(BHoMObject, IElementLoad_1[IAreaElement]):
    """Distributed load to be applied over a line."""
    Loadcase: Structure_oM_Loadcase | None = Field(default=None, description='The Loadcase in which the load is applied.')
    Axis: LoadAxis = Field(default=LoadAxis.Global, description='Defines whether the load is applied in local or global coordinates.')
    Projected: bool = Field(default=False, description='If true the load is projected to the region.')
    ForceA: Annotated[Vector, Quantity('ForcePerUnitLength', 'N/m')] = Field(default_factory=lambda: Vector(), description='Force per unit length at the start of the line.')
    ForceB: Annotated[Vector, Quantity('ForcePerUnitLength', 'N/m')] = Field(default_factory=lambda: Vector(), description='Force per unit length at the end of the line.')
    MomentA: Annotated[Vector, Quantity('MomentPerUnitLength', 'N.m/m')] = Field(default_factory=lambda: Vector(), description='Moment per unit length at the start of the line.')
    MomentB: Annotated[Vector, Quantity('MomentPerUnitLength', 'N.m/m')] = Field(default_factory=lambda: Vector(), description='Moment per unit length at the end of the line.')
    Location: Line | None = Field(default=None, description='Line defining the location of the load.')
    Objects: BHoMGroup_1[Polymorphic[IAreaElement]] = Field(default_factory=lambda: BHoMGroup_1(), description='A collection of IAreaElements (e.g. Panels) to apply the line load to. These are not required for all adapters.')
