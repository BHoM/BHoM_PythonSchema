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

from BH.oM.Analytical.Graph.IRelation import IRelation
from BH.oM.Analytical.Results.ICasedResult import ICasedResult
from BH.oM.Analytical.Results.IObjectIdResult import IObjectIdResult
from BH.oM.Analytical.Results.ITimeStepResult import ITimeStepResult
from BH.oM.Base.IBHoMObject import IBHoMObject
from BH.oM.Geometry.ICurve import ICurve
from bhom_schema._support import Polymorphic, SchemaModel


class ShortestPathResult(SchemaModel, ICasedResult, IObjectIdResult, ITimeStepResult):
    """Results associated with the computation of shortest paths."""
    ObjectId: Any = Field(description='ID of the object that this result belongs to.')
    ResultCase: Any = Field(description='Identifier for the search that the result belongs to.')
    TimeStep: float = Field(description='Time step for time history results.')
    Path: list[Polymorphic[IBHoMObject]] = Field(description='Shortest path as an ordered collection of entities.')
    Curves: list[Polymorphic[ICurve]] = Field(description='Shortest path as an ordered collection of ICurves.')
    Length: float = Field(description='Total length of the shortest path. If the graph contained spatial entities and relations the distance traversed. If the graph is non spatial a count of traversed relations.')
    Cost: float = Field(description='Total cost of the shortest path. Sum of each relation weight multiplied by its the length.')
    EntitiesVisited: list[Polymorphic[IBHoMObject]] = Field(description='All entities visited in searching for the path.')
    Relations: list[Polymorphic[IRelation]] = Field(description='Shortest path as an ordered collection of IRelations.')
