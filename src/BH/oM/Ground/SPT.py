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
from BH.oM.Ground.ITest import ITest
from BH.oM.Ground.ITestProperties import ITestProperties
from bhom_schema._support import Polymorphic, Quantity


class SPT(BHoMObject, ITest):
    """A set of data related to Standard Penetration Tests (SPT) carried out."""
    Id: str | None = Field(default=None, description='Location identifier relating the borehole to the strata (LOCA_ID).')
    Top: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Depth to the top of the sample, measured from the top of the borehole (ISPT_TOP).')
    NumberofBlows: int = Field(default=0, description='SPT Number of Blows during main drive (ISPT_NVAL).')
    EnergyRatio: Annotated[float, Quantity('Ratio', '-')] = Field(default=0.0, description='Energy Ratio of Hammer (ISPT_ERAT).')
    MainTestDrive: int = Field(default=0, description='Number of blows for main test drive (ISPT_MAIN).')
    TotalPenetration: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Total Penetration for seating drive and test drive (ISPT_NPEN).')
    Properties: list[Polymorphic[ITestProperties]] | None = Field(default=None, description='A list of different properties including references, tests, analysis, results and detection.')
