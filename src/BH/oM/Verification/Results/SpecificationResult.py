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

from BH.oM.Base.IImmutable import IImmutable
from BH.oM.Verification.Results.RequirementResult import RequirementResult
from BH.oM.Verification.Specifications.Specification import Specification as Verification_oM_Specification
from bhom_schema._support import SchemaModel


class SpecificationResult(SchemaModel, IImmutable):
    """Object representing result of verification of a Specification."""
    Specification: Verification_oM_Specification = Field(description='Specification that was verified.')
    ExtractedObjects: list[Any] = Field(description='Objects collected during the extraction stage and checked against the requirements.')
    RequirementResults: list[RequirementResult] = Field(description='Collection of verification results of each filtered object against each Requirement contained within the Specification.')
