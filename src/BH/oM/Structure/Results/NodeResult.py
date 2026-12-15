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

from BH.oM.Analytical.Results.IObjectResult import IObjectResult
from BH.oM.Geometry.Basis import Basis
from BH.oM.Structure.Results.IStructuralResult import IStructuralResult
from bhom_schema._support import SchemaModel


class NodeResult(SchemaModel, IObjectResult, IStructuralResult):
    """Base class for all Node result classes. Stores all identifier information and how to sort the results in a collection."""
    ObjectId: Any = Field(description='Id of the node that this result belongs to. When extracted from an analysis package, the object id will match the format and value used in that particular package.')
    ResultCase: Any = Field(description='Identifier for the Loadcase or LoadCombination that the result belongs to. Is generally name or number of the loadcase, depending on the analysis package.')
    ModeNumber: int = Field(description='Positive index, starting at one. Only set for cases with modal outputs such as dynamic cases.')
    TimeStep: float = Field(description='Time step for time history results.')
    Orientation: Basis = Field(description='Defines the directionality of the results. Defaults to global XYZ.')
