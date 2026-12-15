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

from typing import Any

from pydantic import Field

from BH.oM.Base.BHoMObject import BHoMObject
from BH.oM.Test.UnitTests.TestData import TestData


class UnitTest(BHoMObject):
    """Defines a data-driven unit test for a specific method. Class defines inputs, method to be run and expected output."""
    Method: Any | None = Field(default=None, description='The method to be tested. For BHoM methods this can be extracted from the BHoMMethodList method in the Reflection_Engine.')
    Data: list[TestData] = Field(default_factory=list, description='List of input/output pairs to test the method for. Each TestData item corresponds to one run of the method.')
