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

from BH.oM.Analytical.Elements.IRegion import IRegion
from BH.oM.Base.BHoMObject import BHoMObject
from BH.oM.Geometry.Basis import Basis
from BH.oM.Geometry.ICurve import ICurve
from bhom_schema._support import Polymorphic


class ReinforcementRegion(BHoMObject, IRegion):
    """A region defining the area of a Panel to be reinforced. The curve must exist within the 2D region outlined by ExternalEdges of the Panel."""
    Orientation: Basis | None = Field(default=None, description='Local x, y, and z axes of the region as a vector Basis. Defaults to OrientationAngle and Plane of Panel if null or empty.')
    Perimeter: Polymorphic[ICurve] | None = Field(default=None, description='A 2D curve defining the external boundaries of the region to be reinforced. The curve must exist within the ExternalEdges of the Panel. Defaultsto the Panel perimeter if null or empty.')
