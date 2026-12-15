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
from BH.oM.Geometry.Point import Point
from BH.oM.MEP.System.IFlow import IFlow
from BH.oM.MEP.System.SectionProperties.PipeSectionProperty import PipeSectionProperty


class Pipe(BHoMObject, IFlow):
    """A pipe object is a passageway which conveys material (water, waste, glycol)"""
    StartPoint: Point | None = Field(default=None, description='The point at which the Pipe object begins.')
    EndPoint: Point | None = Field(default=None, description='The point at which the Pipe object ends.')
    FlowRate: float = Field(default=0.0, description='The volume of fluid being conveyed by the pipe per second (m3/s).')
    SectionProperty: PipeSectionProperty | None = Field(default=None, description='The pipe section property defines the shape and its associated properties (radius, material, thickness).')
