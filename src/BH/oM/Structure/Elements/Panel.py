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

from BH.oM.Analytical.Elements.IPanel_2 import IPanel_2
from BH.oM.Base.BHoMObject import BHoMObject
from BH.oM.Structure.Elements.Edge import Edge
from BH.oM.Structure.Elements.IAreaElement import IAreaElement
from BH.oM.Structure.Elements.Opening import Opening
from BH.oM.Structure.SurfaceProperties.ISurfaceProperty import ISurfaceProperty
from bhom_schema._support import Polymorphic, Quantity


class Panel(BHoMObject, IPanel_2[Edge, Opening], IAreaElement):
    """2D element for structural analysis. 
    The Panel is a planar surface object defined by a list of planar 'Edges' (curves with properties) for both external and internal edges (openings)."""
    ExternalEdges: list[Edge] = Field(default_factory=list, description='A list of coplanar Edges defining the external contour and potential constraints of the Panel.')
    Openings: list[Opening] = Field(default_factory=list, description='A list of Openings of the panel. The edges that make up the openings must be coplanar with the external edges.')
    Property: Polymorphic[ISurfaceProperty] | None = Field(default=None, description='Defines the thickness property and material of the Panel. Orientation of non-isotropic properties are controlled by the OrientationAngle.')
    OrientationAngle: Annotated[float, Quantity('Angle', 'rad')] = Field(default=0.0, description='Defines the angle that the local x and y axes are rotated around the normal (i.e. local z) of the Panel.\nThe normal of the Panel is determined by the right hand curl rule dictated by the order of the edge list.\nLocal x is found by projecting the global X to the plane of the Panel and is then rotated with the OrientationAngle, except for the case when the Normal is parallel with the global X. For this case the local y is instead found by projecting global Y to the plane of the Panel and is then rotated with the OrientationAngle.\nThe remaining local axis is determined by the right hand rule.')
