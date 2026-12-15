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

from BH.oM.Analytical.Elements.INode import INode
from BH.oM.Base.BHoMObject import BHoMObject
from BH.oM.Environment.Results.TimeIndexResult import TimeIndexResult
from BH.oM.Geometry.Point import Point


class Node(BHoMObject, INode):
    """0D finite element for environmental analysis. Node class contains positional information and is used to build AnalysisGrids and provide links between model geometry and analytical results."""
    Position: Point | None = Field(default=None, description='Position of the node in global Cartesian 3D space.')
    ID: int = Field(default=-1, description='An ID for this node to identify it within result lists and on an analysis grid. ID should be unique and not shared with other nodes in the same grid.')
    Results: list[TimeIndexResult] = Field(default_factory=list, description='A list of TimeIndexResults for nodes with time dependent results.')
