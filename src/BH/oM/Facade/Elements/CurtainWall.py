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

from BH.oM.Analytical.Elements.IPanel_2 import IPanel_2
from BH.oM.Base.BHoMObject import BHoMObject
from BH.oM.Dimensional.IElementM import IElementM
from BH.oM.Facade.Elements.FrameEdge import FrameEdge
from BH.oM.Facade.Elements.Opening import Opening
from BH.oM.Facade.IFacadeObject import IFacadeObject


class CurtainWall(BHoMObject, IPanel_2[FrameEdge, Opening], IElementM, IFacadeObject):
    """A facade object used to define a curtain wall made up of multiple openings."""
    ExternalEdges: list[FrameEdge] = Field(default_factory=list, description='A collection of FrameEdge objects which defines the external boundary of the CurtainWall')
    Openings: list[Opening] = Field(default_factory=list, description='A collection of all openings that make up the curtain wall')
