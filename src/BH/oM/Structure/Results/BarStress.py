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
from BH.oM.Structure.Results.BarResult import BarResult
from bhom_schema._support import Quantity


class BarStress(BarResult, IResultItem):
    """Resulting stresses in local coordinates along the bar."""
    Axial: Annotated[float, Quantity('Stress', 'Pa')] = Field(description='Axial stress induced by an axial force along the Bar axis. Positive for tension, negative for compression.')
    ShearY: Annotated[float, Quantity('Stress', 'Pa')] = Field(description='Shear stress along the local y-axis. Generally minor axis shear stress.')
    ShearZ: Annotated[float, Quantity('Stress', 'Pa')] = Field(description='Shear stress along the local z-axis. Generally major axis shear stress.')
    BendingY_Top: Annotated[float, Quantity('Stress', 'Pa')] = Field(description="Stress induced by bending about the local y-axis at the 'uppermost' extreme fiber. Generally the major axis bending stresses in one of the extreme fibers.")
    BendingY_Bot: Annotated[float, Quantity('Stress', 'Pa')] = Field(description="Stress induced by bending about the local y-axis at the 'lowermost' extreme fiber. Generally the major axis bending stresses in one of the extreme fibers.")
    BendingZ_Top: Annotated[float, Quantity('Stress', 'Pa')] = Field(description="Stress induced by bending about the local z-axis at the 'uppermost' extreme fiber. Generally the minor axis bending stresses in one of the extreme fibers.")
    BendingZ_Bot: Annotated[float, Quantity('Stress', 'Pa')] = Field(description="Stress induced by bending about the local z-axis at the 'lowermost' extreme fiber. Generally the minor axis bending stresses in one of the extreme fibers.")
    CombAxialBendingPos: Annotated[float, Quantity('Stress', 'Pa')] = Field(description='Worst case tensile normal stress from combined axial and bending in two directions.')
    CombAxialBendingNeg: Annotated[float, Quantity('Stress', 'Pa')] = Field(description='Worst case compressive normal stress from combined axial and bending in two directions.')
