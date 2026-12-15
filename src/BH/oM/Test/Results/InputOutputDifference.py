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

from BH.oM.Analytical.Results.ICasedResult import ICasedResult
from BH.oM.Analytical.Results.IObjectIdResult import IObjectIdResult
from BH.oM.Analytical.Results.ITimeStepResult import ITimeStepResult
from bhom_schema._support import SchemaModel


class InputOutputDifference(SchemaModel, ICasedResult, IObjectIdResult, ITimeStepResult):
    ObjectId: Any = Field(description='The hash of the item being evaluated')
    ResultCase: Any = Field(description='The set the result belongs to.')
    ObjectType: Any = Field(description='The type of the object being evaluated.')
    PropertyId: str = Field(description='The name of the evaluated property. Empty if result type is Equal or Exception.')
    InputItem: str = Field(description='The value of the property on input as a string. Empty if result type is Equal or Exception.')
    ReturnedItem: str = Field(description='The returned value of the property as a string. Empty if result type is Equal or Exception.')
    TimeStep: float = Field(description='Time of the results creation as OADate')
