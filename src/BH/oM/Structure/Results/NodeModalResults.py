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
from BH.oM.Structure.Results.ModalResultNormalisation import ModalResultNormalisation
from BH.oM.Structure.Results.NodeResult import NodeResult
from bhom_schema._support import Quantity


class NodeModalResults(NodeResult, INodeDisplacement):
    UX: float = Field(description='Translational X component of the mode shape in global coordinates.')
    UY: float = Field(description='Translational Y component of the mode shape in global coordinates.')
    UZ: float = Field(description='Translational Z component of the mode shape in global coordinates.')
    RX: float = Field(description='Rotational component about the X-axis of the mode shape in global coordinates.')
    RY: float = Field(description='Rotational component about the Y-axis of the mode shape in global coordinates.')
    RZ: float = Field(description='Rotational component about the Z-axis of the mode shape in global coordinates.')
    NodalMassX: Annotated[float, Quantity('Mass', 'kg')] = Field(description='Nodal modal mass in the X-direction as defined by orientation basis. Proportional amount of the total modal mass that acts in the X-direction at the specific Node.')
    NodalMassY: Annotated[float, Quantity('Mass', 'kg')] = Field(description='Nodal modal mass in the Y-direction as defined by orientation basis. Proportional amount of the total modal mass that acts in the Y-direction at the specific Node.')
    NodalMassZ: Annotated[float, Quantity('Mass', 'kg')] = Field(description='Nodal modal mass in the Z-direction as defined by orientation basis. Proportional amount of the total modal mass that acts in the Z-direction at the specific Node.')
    NodalRotationalMassX: Annotated[float, Quantity('Mass', 'kg')] = Field(description='Nodal modal mass in the X-direction as defined by orientation basis. Proportional amount of the total modal mass that acts around the X-axis at the specific Node.')
    NodalRotationalMassY: Annotated[float, Quantity('Mass', 'kg')] = Field(description='Nodal modal mass in the Y-direction as defined by orientation basis. Proportional amount of the total modal mass that acts around the X-axis at the specific Node.')
    NodalRotationalMassZ: Annotated[float, Quantity('Mass', 'kg')] = Field(description='Nodal modal mass in the Z-direction as defined by orientation basis. Proportional amount of the total modal mass that acts around the X-axis at the specific Node.')
    NormalisationProcedure: ModalResultNormalisation = Field(description='States if the result has been normalised based on the Eigenvector or on the Mass.')
