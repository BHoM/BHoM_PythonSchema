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

from BH.oM.Verification.Conditions.IValueCondition import IValueCondition
from BH.oM.Verification.Conditions.IValueSource import IValueSource
from BH.oM.Verification.ValueComparisonType import ValueComparisonType
from bhom_schema._support import Polymorphic, SchemaModel


class ValueCondition(SchemaModel, IValueCondition):
    ValueSource: Polymorphic[IValueSource] | None = Field(default=None, description='Object defining the source of a value to evaluate.')
    ReferenceValue: Any | None = Field(default=None, description='Reference value to compare the extracted value against.')
    ComparisonType: ValueComparisonType = Field(default=ValueComparisonType.EqualTo, description='Specifies whether the extracted value should be smaller, greater, etc. than the reference value.')
    Tolerance: Any | None = Field(default=None, description='If applicable, tolerance to be considered in the comparison.')
