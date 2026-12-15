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
from BH.oM.Data.Library.Source import Source as Data_oM_Source
from BH.oM.Verification.Conditions.ICondition import ICondition
from BH.oM.Verification.FailureSeverity import FailureSeverity
from BH.oM.Verification.Reporting.IConditionReportingConfig import IConditionReportingConfig
from BH.oM.Verification.Requirements.IRequirement import IRequirement
from bhom_schema._support import Polymorphic


class Requirement(BHoMObject, IRequirement):
    """Object representing a single, condition-based requirement to run against each object in a set filtered based on Specification.ExtractionAlso contains the config required to represent the verification results in a human friendly form."""
    Clause: str | None = Field(default=None, description='Human readable identifier to reference the Requirement.')
    Source: Data_oM_Source | None = Field(default=None, description='Source material for this Requirement. E.g. Codes, best practices, guidelines, etc.')
    Comment: str | None = Field(default=None, description='Any additional notes.')
    FailureMessage: str | None = Field(default=None, description='General, human-readable message explaining what does the failure mean to the user.')
    Severity: FailureSeverity = Field(default=FailureSeverity.Error, description='Severity of Requirement failure, originating from the concept that not all conditions are necessarily errors.')
    Condition: Polymorphic[ICondition] | None = Field(default=None, description='Condition to be met for an object to pass a Requirement.')
    ReportingConfig: Polymorphic[IConditionReportingConfig] | None = Field(default=None, description='Reporting config containing settings needed to present the verification results in a human friendly form.')
