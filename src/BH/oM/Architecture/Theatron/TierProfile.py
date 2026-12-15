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

from BH.oM.Architecture.Theatron.ProfileOrigin import ProfileOrigin
from BH.oM.Base.BHoMObject import BHoMObject
from BH.oM.Geometry.Line import Line
from BH.oM.Geometry.Point import Point
from BH.oM.Geometry.Polyline import Polyline


class TierProfile(BHoMObject):
    TotalPoints: int = 0
    FloorPoints: list[Point] = Field(default_factory=list)
    EyePoints: list[Point] = Field(default_factory=list)
    FocalPoint: Point = Field(default_factory=lambda: Point())
    Sightlines: list[Line] = Field(default_factory=list)
    Profile: Polyline = Field(default_factory=lambda: Polyline())
    SectionOrigin: ProfileOrigin = Field(default_factory=lambda: ProfileOrigin())
    MappingAngle: float = 0.0
