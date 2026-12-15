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

from BH.oM.Base.BHoMObject import BHoMObject
from BH.oM.Ground.ITestProperties import ITestProperties
from bhom_schema._support import Quantity


class TriaxialResultProperties(BHoMObject, ITestProperties):
    """Properties related to the results based on the triaxial tests."""
    InitialWaterMoistureContent: Annotated[float, Quantity('Ratio', '-')] = Field(default=0.0, description='Specimen initial water/moisture content (TRIT_IMC).')
    FinalWaterMoistureContent: Annotated[float, Quantity('Ratio', '-')] = Field(default=0.0, description='Specimen final water/moisture content (TRIT_FMC).')
    TotalCellPressure: Annotated[float, Quantity('Pressure', 'Pa')] = Field(default=0.0, description='Total cell pressure (TRIT_CELL).')
    DeviatorStress: Annotated[float, Quantity('Stress', 'Pa')] = Field(default=0.0, description='Corrected deviator stress at failure (TRIT_DEVF).')
    BulkDensity: Annotated[float, Quantity('Density', 'kg/m³')] = Field(default=0.0, description='Initial bulk density (TRIT_BDEN).')
    DryDensity: Annotated[float, Quantity('Density', 'kg/m³')] = Field(default=0.0, description='Initial dry density (TRIT_DDEN).')
    AxialStrain: Annotated[float, Quantity('Strain', '-')] = Field(default=0.0, description='Axial strain at failure (TRIT_STRN).')
    ShearRate: str | None = Field(default=None, description='Mean rate of shear (TRIT_RATE).')
    FailureZoneWaterContent: Annotated[float, Quantity('Ratio', '-')] = Field(default=0.0, description='Failure zone water content (TRIT_FZWC).')
