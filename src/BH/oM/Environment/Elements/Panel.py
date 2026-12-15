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
from BH.oM.Environment.Elements.Edge import Edge
from BH.oM.Environment.Elements.Opening import Opening
from BH.oM.Environment.Elements.PanelType import PanelType
from BH.oM.Environment.IEnvironmentObject import IEnvironmentObject
from BH.oM.Physical.Constructions.IConstruction import IConstruction
from bhom_schema._support import Polymorphic


class Panel(BHoMObject, IPanel_2[Edge, Opening], IElementM, IEnvironmentObject):
    """An environmental object used to define planar surfaces of a space (e.g. Wall, Floor, Roof)"""
    ExternalEdges: list[Edge] = Field(default_factory=list, description='A collection of Environment Edge objects which defines the external boundary of the panel')
    Openings: list[Opening] = Field(default_factory=list, description='A collection of cutouts or holes in a building surface/panel (e.g. Window, Door, Rooflight)')
    Construction: Polymorphic[IConstruction] | None = Field(default=None, description='A construction object providing layer and material information for the panel')
    Type: PanelType = Field(default=PanelType.Undefined, description='The type of environmental surface (e.g. Wall, Floor, Roof). Use PanelType enum)')
    ConnectedSpaces: list[str] = Field(default_factory=list, description='This is a list of space names for which the panel belongs to. For example, the same panel can be a ceiling for Room A while also being a floor for Room B')
