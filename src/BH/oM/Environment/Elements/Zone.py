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
from BH.oM.Geometry.ICurve import ICurve
from BH.oM.Geometry.Polyline import Polyline
from bhom_schema._support import Polymorphic


class Zone(BHoMObject, IRegion):
    """A self-contained unit of accommodation, that could contain smaller spaces"""
    Reference: str = Field(default='', description='An ID string used for reference')
    Perimeter: Polymorphic[ICurve] = Field(default_factory=lambda: Polyline(), description='A 2D curve defining the external boundaries of the floor of the region.')
