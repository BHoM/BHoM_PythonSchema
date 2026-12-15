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

from BH.oM.Analytical.Elements.IEdge import IEdge
from BH.oM.Base.BHoMObject import BHoMObject
from BH.oM.Dimensional.IElementM import IElementM
from BH.oM.Facade.SectionProperties.FrameEdgeProperty import FrameEdgeProperty as Facade_oM_FrameEdgeProperty
from BH.oM.Geometry.ICurve import ICurve
from bhom_schema._support import Polymorphic


class FrameEdge(BHoMObject, IEdge, IElementM):
    """A frame edge (eg mullion, window jamb, curtain wall sill, etc)"""
    Curve: Polymorphic[ICurve] | None = Field(default=None, description='The curve representing the frame edge location')
    FrameEdgeProperty: Facade_oM_FrameEdgeProperty | None = Field(default=None, description='The property assigned to this frame edge')
