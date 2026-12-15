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

from BH.oM.Structure.Requests.GlobalResultType import GlobalResultType
from BH.oM.Structure.Requests.IStructuralResultRequest import IStructuralResultRequest
from bhom_schema._support import SchemaModel


class GlobalResultRequest(SchemaModel, IStructuralResultRequest):
    """Request for extracting global structural results from an adapter."""
    ResultType: GlobalResultType = Field(default=GlobalResultType.Reactions, description='Defines which type of results that should be extracted.')
    Cases: list[Any] = Field(default_factory=list, description='Defines which cases and/or combinations that results should be extracted for. Can generally be set to either Loadcase or Loadcombination objects, or identifiers matching the software. If nothing is provided, results for all cases will be assumed.')
    Modes: list[str] = Field(default_factory=list, description='Defines for which modes results should be extracted. Only applicable for some casetypes. If nothing is provided, results for all modes will be assumed.')
    ObjectIds: list[Any] = Field(default_factory=list, description='Defines which objects that results should be extracted for. Not used for most global results.')
