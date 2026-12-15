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

from BH.oM.Geometry.Point import Point
from BH.oM.Geometry.Polyline import Polyline
from BH.oM.Humans.ViewQuality.ViewQualityResult import ViewQualityResult


class Avalue(ViewQualityResult):
    AValue: float = Field(description='Percentage of the cone of vision occupied by the clipped activity area.')
    Occulsion: float = Field(description='Percentage of the cone of vision occupied by heads occluding the activity area.')
    FullActivityArea: Polyline = Field(description="Activity area projected to the spectator's viewing plane.")
    ClippedActivityArea: Polyline = Field(description='Resulting Polyline after clipping the full activity area with the cone of vision.')
    ConeOfVision: Polyline = Field(description='Effective cone of vision orientated to the spectator.')
    ReferencePoint: Point = Field(description="Point representing the spectator's singular eye reference.")
    OccludingHeads: list[Polyline] = Field(description='Polylines of the spectator heads occluding the view of the activity area.')
