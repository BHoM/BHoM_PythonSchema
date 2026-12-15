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

from BH.oM.Geometry.ICurve import ICurve
from BH.oM.Geometry.Point import Point
from BH.oM.Geometry.Vector import Vector
from BH.oM.Graphics.Fragments.IRepresentationFragment import IRepresentationFragment
from bhom_schema._support import Color, Polymorphic, SchemaModel


class EntityRepresentation(SchemaModel, IRepresentationFragment):
    """Fragment for entity representation."""
    Boundary: Polymorphic[ICurve] | None = None
    Text: str = ''
    TextPosition: Point = Field(default_factory=lambda: Point())
    TextDirection: Vector = Field(default_factory=lambda: Vector())
    IncomingRelationPoint: Point = Field(default_factory=lambda: Point())
    OutgoingRelationPoint: Point = Field(default_factory=lambda: Point())
    Colour: Color = Field(default_factory=Color)
