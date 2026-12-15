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

from datetime import datetime

from pydantic import Field

from BH.oM.Base.BHoMObject import BHoMObject
from BH.oM.Ground.IContaminantProperty import IContaminantProperty


class TestProperties(BHoMObject, IContaminantProperty):
    """Properties related to the tests undertaken on the contaminant."""
    LabTestName: str = Field(default='', description='Labratory test name for the contaminant sample (ERES_TNAM).')
    Reference: str = Field(default='', description='Test reference (TEST_TESN).')
    RunType: str = Field(default='', description='Run type description, i.e. initial or reanalysis (ERES_RTYP).')
    TestMatrix: str = Field(default='', description='Labratory test matrix (ERES_MATX).')
    Method: str = Field(default='', description='Test method (ERES_METH).')
    AnalysisDate: datetime = Field(default=datetime.min, description='Analysis time and date for the contaminant sample (ERES_DTIM).')
    Description: str = Field(default='', description='Description of the specimen from the contaminant sample (SPEC_DESC).')
    Remarks: str = Field(default='', description='Remarks about the test or specimen from the contaminant sample (ERES_REM).')
    TestStatus: str = Field(default='', description='The status of the test (TEST_STAT).')
