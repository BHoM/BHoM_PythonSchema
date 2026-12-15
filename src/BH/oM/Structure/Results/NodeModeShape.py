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

from BH.oM.Structure.Results.INodeDisplacement import INodeDisplacement
from BH.oM.Structure.Results.NodeResult import NodeResult
from bhom_schema._support import Quantity


class NodeModeShape(NodeResult, INodeDisplacement):
    """Node mode shape in global coordinates, normalised to 1."""
    UX: Annotated[float, Quantity('Length', 'm')] = Field(description='Translational X component of the mode shape in global coordinates.')
    UY: Annotated[float, Quantity('Length', 'm')] = Field(description='Translational Y component of the mode shape in global coordinates.')
    UZ: Annotated[float, Quantity('Length', 'm')] = Field(description='Translational Z component of the mode shape in global coordinates.')
    RX: Annotated[float, Quantity('Angle', 'rad')] = Field(description='Rotational component about the X-axis of the mode shape in global coordinates.')
    RY: Annotated[float, Quantity('Angle', 'rad')] = Field(description='Rotational component about the Y-axis of the mode shape in global coordinates.')
    RZ: Annotated[float, Quantity('Angle', 'rad')] = Field(description='Rotational component about the Z-axis of the mode shape in global coordinates.')
