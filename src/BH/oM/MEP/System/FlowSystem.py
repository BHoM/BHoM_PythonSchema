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

from pydantic import Field

from BH.oM.Base.BHoMObject import BHoMObject
from BH.oM.Dimensional.IElement1D import IElement1D
from BH.oM.Dimensional.IElementM import IElementM
from BH.oM.MEP.System.IFlow import IFlow
from BH.oM.MEP.System.ISystemType import ISystemType
from bhom_schema._support import Polymorphic


class FlowSystem(BHoMObject, IElement1D, IElementM):
    """A collection of IFlow Objects to be utilised throughout a defined system."""
    FlowObjects: list[Polymorphic[IFlow]] = Field(default_factory=list, description='A collection of FlowObjects to compile within a specified systemType.')
    SystemType: Polymorphic[ISystemType] | None = Field(default=None, description='A specific system type to be applied to the flow objects. The system type describes the material conveyed by the system (supply air, cold water), therefore determining the behaviours of the system')
