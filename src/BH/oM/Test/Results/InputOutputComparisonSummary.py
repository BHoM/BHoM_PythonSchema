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
from BH.oM.Test.Results.InputOutputComparisonType import InputOutputComparisonType
from bhom_schema._support import SchemaModel


class InputOutputComparisonSummary(SchemaModel, ICasedResult, IObjectIdResult, ITimeStepResult):
    ObjectId: Any = Field(description='The hashes of the item being evaluated, comma separated')
    ResultCase: Any = Field(description='The sets the result belongs to, comma separated.')
    ObjectType: Any = Field(description='The type of the object being evaluated.')
    TimeStep: float = Field(description='Not in use')
    ResultType: InputOutputComparisonType
    Occurrences: int = Field(description='Number of times a particular difference has been registred.')
    PropertyId: str = Field(description="The name of the evaluated property. Only applicable for ResultType 'Difference'.")
    AverageDifference: float = Field(description="Average difference between the input and returned item. Only applicable for Results of type 'Difference' for numerical values.")
    MaximumDifference: float = Field(description="Maximum difference between the input and returned item. Only applicable for Results of type 'Difference' for numerical values.")
    MaximumDifferenceInputItem: float = Field(description="Value of the input item for the maximum difference. Only applicable for Results of type 'Difference' for numerical values.")
    MaximumDifferenceReturnedItem: float = Field(description="Value of the returned item for the maximum difference. Only applicable for Results of type 'Difference' for numerical values.")
