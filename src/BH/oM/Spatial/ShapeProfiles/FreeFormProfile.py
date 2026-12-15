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
from BH.oM.Base.IImmutable import IImmutable
from BH.oM.Geometry.ICurve import ICurve
from BH.oM.Spatial.ShapeProfiles.IProfile import IProfile
from BH.oM.Spatial.ShapeProfiles.ShapeType import ShapeType
from bhom_schema._support import Polymorphic


class FreeFormProfile(BHoMObject, IImmutable, IProfile):
    """Freeform profile only defined by its geometry without any dimensional data. To be used as a fallback for profiles not yet explicitly defined."""
    Shape: ShapeType
    Edges: list[Polymorphic[ICurve]] = Field(description='Edge curves defining the section. Should be curves defined in the global XY-plane.\nThis assumes that the outermost curve(s) are solid. Curves inside a solid region are assumed to be openings, and curves within openings are assumed to be solid, etc.')
