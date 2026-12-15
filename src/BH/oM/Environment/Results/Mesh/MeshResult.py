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
from BH.oM.Analytical.Results.IResultCollection_1 import IResultCollection_1
from BH.oM.Analytical.Results.ITimeStepResult import ITimeStepResult
from BH.oM.Environment.Results.Mesh.MeshElementResult import MeshElementResult
from bhom_schema._support import Polymorphic, SchemaModel


class MeshResult(SchemaModel, ICasedResult, IObjectIdResult, IResultCollection_1[MeshElementResult], ITimeStepResult):
    """Full collection of discrete results for an AnalysisGrid for a specific Analysis."""
    ObjectId: Any = Field(description='ID of the AnalysisGrid that this result collection belongs to')
    ResultCase: Any = Field(description='Identifier for the Analysis Case that the result belongs to. Is generally name or number of the analysis')
    TimeStep: float = Field(description='Time step for time history results. Typically this will be hour intervals for most Environment Analysis')
    Results: list[Polymorphic[MeshElementResult]] = Field(description='A collection of the discrete mesh element results per node')
