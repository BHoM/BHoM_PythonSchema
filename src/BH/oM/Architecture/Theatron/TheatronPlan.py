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

from BH.oM.Architecture.Theatron.ActivityArea import ActivityArea as Architecture_oM_ActivityArea
from BH.oM.Architecture.Theatron.BayType import BayType
from BH.oM.Architecture.Theatron.ProfileOrigin import ProfileOrigin
from BH.oM.Architecture.Theatron.SeatingBlockType import SeatingBlockType as Architecture_oM_SeatingBlockType
from BH.oM.Base.BHoMObject import BHoMObject
from BH.oM.Geometry.ICurve import ICurve
from BH.oM.Geometry.Point import Point
from BH.oM.Geometry.Polyline import Polyline
from bhom_schema._support import Polymorphic


class TheatronPlan(BHoMObject):
    SectionOrigins: list[ProfileOrigin] = Field(default_factory=list)
    ActivityArea: Architecture_oM_ActivityArea = Field(default_factory=lambda: Architecture_oM_ActivityArea(), description='Activity area is used for evaluating Avalue and Evalues')
    FocalCurve: Polyline = Field(default_factory=lambda: Polyline(), description='Focal curve is used for defining Cvalue focal points')
    VomitoryOrigins: list[ProfileOrigin] = Field(default_factory=list)
    CombinedOrigins: list[ProfileOrigin] = Field(default_factory=list)
    StructBayType: list[BayType] = Field(default_factory=list)
    SectionClosestToFocalCurve: ProfileOrigin = Field(default_factory=lambda: ProfileOrigin())
    MinDistToFocalCurve: float = 0.0
    CValueFocalPoint: Point = Field(default_factory=lambda: Point())
    TheatronFront: Polymorphic[ICurve] = Field(default_factory=lambda: Polyline())
    SeatingBlockType: Architecture_oM_SeatingBlockType = Architecture_oM_SeatingBlockType.Side
