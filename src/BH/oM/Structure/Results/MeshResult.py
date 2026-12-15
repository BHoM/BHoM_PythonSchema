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

from BH.oM.Analytical.Results.IMeshResult_1 import IMeshResult_1
from BH.oM.Structure.Results.IStructuralResult import IStructuralResult
from BH.oM.Structure.Results.MeshElementResult import MeshElementResult
from BH.oM.Structure.Results.MeshResultLayer import MeshResultLayer
from BH.oM.Structure.Results.MeshResultSmoothingType import MeshResultSmoothingType
from bhom_schema._support import Polymorphic, SchemaModel


class MeshResult(SchemaModel, IMeshResult_1[MeshElementResult], IStructuralResult):
    """Full collection of discrete results for a Panel/FEMesh for a specific Loadcase or LoadCombination."""
    ObjectId: Any = Field(description='Id of the mesh that this result collection belongs to. When extracted from an analysis package, the object id will match the format and value used in that particular package.')
    ResultCase: Any = Field(description='Identifier for the Loadcase or LoadCombination that the result belongs to. Is generally name or number of the loadcase, depending on the analysis package.')
    ModeNumber: int = Field(description='Positive index, starting at one. Only set for cases with modal outputs such as dynamic cases.')
    TimeStep: float = Field(description='Time step for time history results.')
    Layer: MeshResultLayer
    LayerPosition: float = Field(description='Position within the element thickness that result is extracted from, normalised to 1. I.e. 0 = lower surface, 0.5 = middle, 1 = top surface.')
    Smoothing: MeshResultSmoothingType
    Results: list[Polymorphic[MeshElementResult]] = Field(description='A collection of the discrete mesh element results per node and/or face.')
