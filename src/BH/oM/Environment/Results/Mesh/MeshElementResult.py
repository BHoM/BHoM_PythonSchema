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


class MeshElementResult(SchemaModel, ICasedResult, IObjectIdResult, ITimeStepResult):
    """Base class for all discrete mesh element results, that is a result for an individual node. Stores all identifier information and how to sort the results in a collection"""
    ObjectId: Any = Field(description='ID of the AnalysisGrid that this result belongs to')
    NodeID: Any = Field(description='ID of the Node in the Analysis Grid that this result belongs to')
    ResultCase: Any = Field(description='Identifier for the Analysis Case that the result belongs to. Is generally name or number of the analysis')
    TimeStep: float = Field(description='Time step for time history results. Typically this will be hour intervals for most Environment Analysis')
