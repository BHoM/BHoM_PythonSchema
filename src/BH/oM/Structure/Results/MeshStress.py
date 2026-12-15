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
from BH.oM.Structure.Results.MeshElementResult import MeshElementResult
from bhom_schema._support import Quantity


class MeshStress(MeshElementResult, IResultItem):
    """Shell and membrane stresses at a discrete location in the Panel/FEMesh."""
    SXX: Annotated[float, Quantity('Stress', 'Pa')] = Field(description='Normal stress in x-direction.')
    SYY: Annotated[float, Quantity('Stress', 'Pa')] = Field(description='Normal stress in y-direction.')
    SXY: Annotated[float, Quantity('Stress', 'Pa')] = Field(description='Normal stress in xy-direction.')
    TXX: Annotated[float, Quantity('Stress', 'Pa')] = Field(description='Shear stress in x-direction.')
    TYY: Annotated[float, Quantity('Stress', 'Pa')] = Field(description='Shear stress in y-direction.')
    Principal_1: Annotated[float, Quantity('Stress', 'Pa')] = Field(description='Principal stress in first principal direction.')
    Principal_2: Annotated[float, Quantity('Stress', 'Pa')] = Field(description='Principal stress in second principal direction.')
    Principal_1_2: Annotated[float, Quantity('Stress', 'Pa')] = Field(description='Principal stress in middle principal direction.')
