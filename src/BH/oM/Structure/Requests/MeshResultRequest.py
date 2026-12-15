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

from BH.oM.Geometry.Basis import Basis
from BH.oM.Structure.Requests.IStructuralResultRequest import IStructuralResultRequest
from BH.oM.Structure.Results.MeshResultLayer import MeshResultLayer
from BH.oM.Structure.Results.MeshResultSmoothingType import MeshResultSmoothingType
from BH.oM.Structure.Results.MeshResultType import MeshResultType
from bhom_schema._support import SchemaModel


class MeshResultRequest(SchemaModel, IStructuralResultRequest):
    """Request for extracting mesh results from an adapter."""
    ResultType: MeshResultType = Field(default=MeshResultType.Forces, description='Request for extracting bar results from an adapter.')
    Smoothing: MeshResultSmoothingType = MeshResultSmoothingType.None_
    Layer: MeshResultLayer = MeshResultLayer.AbsoluteMaximum
    LayerPosition: float = Field(default=0.0, description='Position within the element thickness that result is extracted from, normalised to 1. I.e. 0 = lower surface, 0.5 = middle, 1 = top surface.')
    Orientation: Basis | None = None
    Cases: list[Any] = Field(default_factory=list, description='Defines which cases and/or combinations that results should be extracted for. Can generally be set to either Loadcase or Loadcombination objects, or identifiers matching the software. If nothing is provided, results for all cases will be assumed.')
    Modes: list[str] = Field(default_factory=list, description='Defines for which modes results should be extracted. Only applicable for some casetypes. If nothing is provided, results for all modes will be assumed.')
    ObjectIds: list[Any] = Field(default_factory=list, description='Defines which meshes that results should be extracted for. Can generally be set to either pulled Panel/FEMesh objects, or identifiers matching the software. If nothing is provided, results for all meshes will be assumed.')
