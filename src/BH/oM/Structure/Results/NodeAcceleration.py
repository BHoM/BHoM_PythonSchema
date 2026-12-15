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

from BH.oM.Analytical.Results.IResultItem import IResultItem
from BH.oM.Structure.Results.NodeResult import NodeResult
from bhom_schema._support import Quantity


class NodeAcceleration(NodeResult, IResultItem):
    """Resulting acceleration and angular acceleration for a Node."""
    UX: Annotated[float, Quantity('Acceleration', 'm/s²')] = Field(description='Acceleration in the X-direction as defined by orientation basis.')
    UY: Annotated[float, Quantity('Acceleration', 'm/s²')] = Field(description='Acceleration in the Y-direction as defined by orientation basis.')
    UZ: Annotated[float, Quantity('Acceleration', 'm/s²')] = Field(description='Acceleration in the Z-direction as defined by orientation basis.')
    RX: Annotated[float, Quantity('AngularAcceleration', 'rad/s²')] = Field(description='Rotational acceleration about the X-axis as defined by orientation basis.')
    RY: Annotated[float, Quantity('AngularAcceleration', 'rad/s²')] = Field(description='Rotational acceleration about the Y-axis as defined by orientation basis.')
    RZ: Annotated[float, Quantity('AngularAcceleration', 'rad/s²')] = Field(description='Rotational acceleration about the Z-axis as defined by orientation basis.')
