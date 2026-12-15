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

from BH.oM.Base.BHoMObject import BHoMObject
from BH.oM.Dimensional.IElement0D import IElement0D
from BH.oM.Geometry.CoordinateSystem.Cartesian import Cartesian
from BH.oM.Spatial.ShapeProfiles.IProfile import IProfile
from bhom_schema._support import Polymorphic, Quantity


class Opening(BHoMObject, IElement0D):
    """Object representing a builders work opening as an entity independent of its host."""
    Profile: Polymorphic[IProfile] | None = Field(default=None, description='Profile of the opening.')
    Depth: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Total depth of the opening, distributed equally from the origin in both directions along the local z axis.')
    CoordinateSystem: Cartesian = Field(default_factory=lambda: Cartesian(), description='Local coordinate system of the opening with local z being the direction along the opening, local x representing direction along width in plane and y along height respectively.')
