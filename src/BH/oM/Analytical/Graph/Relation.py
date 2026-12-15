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

from uuid import UUID

from pydantic import Field

from BH.oM.Analytical.Graph.Graph import Graph
from BH.oM.Analytical.Graph.IRelation import IRelation
from BH.oM.Base.BHoMObject import BHoMObject
from BH.oM.Geometry.ICurve import ICurve
from bhom_schema._support import Polymorphic


class Relation(BHoMObject, IRelation):
    """Base class for all Relation classes."""
    Source: UUID = Field(default=UUID(int=0), description='Reference Guid to source entity.')
    Target: UUID = Field(default=UUID(int=0), description='Reference Guid to target entity.')
    Subgraph: Graph = Field(default_factory=lambda: Graph(), description="This Relation's sub Graph.")
    Weight: float = Field(default=1.0, description='Weight of the Relation.')
    Curve: Polymorphic[ICurve] | None = Field(default=None, description='Curve that represents the link between the source and target entities.')
