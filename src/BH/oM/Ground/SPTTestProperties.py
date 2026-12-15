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


class SPTTestProperties(BHoMObject, ITestProperties):
    """Properties related to the standard penetration test."""
    HammerNumber: str | None = Field(default=None, description='Hammer number (ISPT_HAM).')
    Type: str | None = Field(default=None, description='Type of test (SPT_TYPE).')
    WaterDepth: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Depth to water at time of test, set to NaN if dry (ISPT_WAT).')
    CasingDepth: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Casing depth at time of test (ISPT_CAS).')
    SoftRock: bool = Field(default=False, description='True if the standard penetration test was carried out in soft rock. (ISPT_ROCK).')
    WeatherConditions: str | None = Field(default=None, description='Weather conditons during test (ISPT_ENV).')
    Method: str | None = Field(default=None, description='Test method (ISPT_METH).')
    AccreditingBody: str | None = Field(default=None, description='Accrediting body (ISPT_CRED).')
    Status: str | None = Field(default=None, description='Test Status (TEST_STAT)')
