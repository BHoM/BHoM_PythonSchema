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

from BH.oM.Verification.Conditions.ICondition import ICondition
from BH.oM.Verification.Reporting.IConditionReportingConfig import IConditionReportingConfig
from bhom_schema._support import Polymorphic, SchemaModel


class LogicalCollectionConditionReportingConfig(SchemaModel, IConditionReportingConfig):
    """Config object containing settings for reporting results of checks against logical conditions with a collection of nested conditions."""
    NestedConfigs: list[tuple[Polymorphic[ICondition], Polymorphic[IConditionReportingConfig]]] = Field(default_factory=list, description='Dictionary of reporting configs (values) bound to the conditions, which results they are meant to format (keys).')
