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


class SPTResultProperties(BHoMObject, ITestProperties):
    """Properties related to the results of the standard penetration test."""
    ReportedResult: str | None = Field(default=None, description='Reported standard penetration test result (ISPT_REP.')
    SeatingDriveBlows: int = Field(default=0, description='Number of blows for seating drive (ISPT_SEAT).')
    MainTestDriveBlows: int = Field(default=0, description='Number of blows for main test drive (ISPT_MAIN).')
    SPTN60: float = Field(default=0.0, description='Number of blows for main test drive, with value corrected by energy ratio (ISPT_N60).')
    TotalPenetration: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Total penetration for seating drive and test drive (ISPT_NPEN).')
    SelfWeightPenetration: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Self weight penetration (ISPT_SWP).')
    SeatBlows1: int = Field(default=0, description='Number of blows for first increment seating (ISPT_INC1).')
    SeatBlows2: int = Field(default=0, description='Number of blows for second increment seating (ISPT_INC2).')
    TestBlows1: int = Field(default=0, description='Number of blows for first increment test (ISPT_INC3).')
    TestBlows2: int = Field(default=0, description='Number of blows for second increment test (ISPT_INC4).')
    TestBlows3: int = Field(default=0, description='Number of blows for third increment test (ISPT_INC5).')
    TestBlows4: int = Field(default=0, description='Number of blows for fourth increment test (ISPT_INC6).')
    SeatPenetration1: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Penetration for 1st Increment Seating (ISPT_PEN1).')
    SeatPenetration2: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Penetration for 2nd Increment Seating (ISPT_INC2).')
    PenetrationTest1: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Penetration for 1st Increment Test (ISPT_PEN3).')
    PenetrationTest2: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Penetration for 2nd Increment Test (ISPT_PEN4).')
    PenetrationTest3: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Penetration for 3rd Increment Test (ISPT_PEN5).')
    PenetrationTest4: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Penetration for 4th Increment Test (ISPT_PEN6).')
