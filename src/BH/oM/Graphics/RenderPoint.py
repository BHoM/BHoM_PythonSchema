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

from BH.oM.Dimensional.IElement0D import IElement0D
from BH.oM.Geometry.IGeometry import IGeometry
from BH.oM.Geometry.Point import Point as Geometry_oM_Point
from BH.oM.Graphics.IRender import IRender
from bhom_schema._support import Color, SchemaModel


class RenderPoint(SchemaModel, IElement0D, IGeometry, IRender):
    Point: Geometry_oM_Point = Field(default_factory=lambda: Geometry_oM_Point())
    Colour: Color = Field(default_factory=lambda: Color(A=255, R=250, G=34, B=74))
