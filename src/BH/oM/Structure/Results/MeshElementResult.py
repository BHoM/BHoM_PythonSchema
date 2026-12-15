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

from BH.oM.Analytical.Results.IMeshElementResult import IMeshElementResult
from BH.oM.Geometry.Basis import Basis
from BH.oM.Structure.Results.IStructuralResult import IStructuralResult
from BH.oM.Structure.Results.MeshResultLayer import MeshResultLayer as Structure_oM_MeshResultLayer
from BH.oM.Structure.Results.MeshResultSmoothingType import MeshResultSmoothingType
from bhom_schema._support import SchemaModel


class MeshElementResult(SchemaModel, IMeshElementResult, IStructuralResult):
    """Base class for all discrete mesh element results, that is a result for an individual node and/or face. Stores all identifier information and how to sort the results in a collection."""
    ObjectId: Any = Field(description='Id of the FEMesh/Panel that this result belongs to. When extracted from an analysis package, the object id will match the format and value used in that particular package.')
    NodeId: Any = Field(description='Id of the Node in the mesh that this result belongs to. Will be empty for smoothing types not relating to Nodes. When extracted from an analysis package, the Node id will correspond to the node id in the software and match the format and value used in that particular package.')
    MeshFaceId: Any = Field(description='Id of the FEFace that this result belongs to. Will be empty for smoothing types not relating to Faces. When extracted from an analysis package, the face id will correspond to the face id in the software and match the format and value used in that particular package.')
    ResultCase: Any = Field(description='Identifier for the Loadcase or LoadCombination that the result belongs to. Is generally name or number of the loadcase, depending on the analysis package.')
    ModeNumber: int = Field(description='Positive index, starting at one. Only set for cases with modal outputs such as dynamic cases.')
    TimeStep: float = Field(description='Time step for time history results.')
    MeshResultLayer: Structure_oM_MeshResultLayer
    LayerPosition: float = Field(description='Position within the element thickness that result is extracted from, normalised to 1. I.e. 0 = lower surface, 0.5 = middle, 1 = top surface.')
    Smoothing: MeshResultSmoothingType
    Orientation: Basis = Field(description='Vector basis required in order to report results in a particular direction, for example, for anisotropic materials.')
