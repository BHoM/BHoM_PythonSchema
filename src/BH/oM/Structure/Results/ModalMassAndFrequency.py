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

from BH.oM.Structure.Results.StructuralGlobalResult import StructuralGlobalResult
from bhom_schema._support import Quantity


class ModalMassAndFrequency(StructuralGlobalResult):
    """General modal dynamics result of the structure."""
    Frequency: Annotated[float, Quantity('Frequency', 'Hz')]
    MassX: Annotated[float, Quantity('Mass', 'kg')] = Field(description='Total modal mass in the X-direction for eigenvector normalisation.')
    MassY: Annotated[float, Quantity('Mass', 'kg')] = Field(description='Total modal mass in the Y-direction for eigenvector normalisation.')
    MassZ: Annotated[float, Quantity('Mass', 'kg')] = Field(description='Total modal mass in the Z-direction for eigenvector normalisation.')
    RotationalMassX: Annotated[float, Quantity('Mass', 'kg')] = Field(description='Total modal mass for rotation about the X-axis for eigenvector normalisation.')
    RotationalMassY: Annotated[float, Quantity('Mass', 'kg')] = Field(description='Total modal mass for rotation about the X-axis for eigenvector normalisation.')
    RotationalMassZ: Annotated[float, Quantity('Mass', 'kg')] = Field(description='Total modal mass for rotation about the X-axis for eigenvector normalisation.')
