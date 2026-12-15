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
from BH.oM.Geometry.Basis import Basis
from BH.oM.Geometry.Point import Point
from BH.oM.Structure.Constraints.Constraint6DOF import Constraint6DOF


class Node(BHoMObject, INode):
    """0D finite element for structural analysis. Node class contains positional information as well as orientation and support."""
    Position: Point | None = Field(default=None, description='Position of the node in global Cartesian 3D space.')
    Orientation: Basis | None = Field(default=None, description='Local x, y, and z axes of the node as a vector Basis. Defaults to null which is interpretated to defaults when pushed to software and world axes in BHoM.')
    Support: Constraint6DOF | None = Field(default=None, description='Defines the Support property of the Node. If not set, the Node will be assumed to be free to translate and rotate.')
