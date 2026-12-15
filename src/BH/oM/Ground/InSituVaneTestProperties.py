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

from pydantic import Field

from BH.oM.Base.BHoMObject import BHoMObject
from BH.oM.Ground.ITestProperties import ITestProperties


class InSituVaneTestProperties(BHoMObject, ITestProperties):
    """Properties related to the in-Situ Hand Vane Test."""
    Reference: str | None = Field(default=None, description='Test reference (IVAN_TESN).')
    Type: str | None = Field(default=None, description='Vane Type (IVAN_TYPE).')
    Method: str | None = Field(default=None, description='Test Method (IVAN_METH).')
    Tester: str | None = Field(default=None, description='Name of testing organisation (IVAN_CONT).')
    AccreditingBody: str | None = Field(default=None, description='Accrediting body and reference number (IVAN_CRED).')
    Status: str | None = Field(default=None, description='Test Status (TEST_STAT).')
