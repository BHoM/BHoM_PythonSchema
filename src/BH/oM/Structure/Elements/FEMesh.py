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

from pydantic import Field

from BH.oM.Analytical.Elements.IMesh_2 import IMesh_2
from BH.oM.Base.BHoMObject import BHoMObject
from BH.oM.Structure.Elements.FEMeshFace import FEMeshFace
from BH.oM.Structure.Elements.IAreaElement import IAreaElement
from BH.oM.Structure.Elements.Node import Node
from BH.oM.Structure.SurfaceProperties.ISurfaceProperty import ISurfaceProperty
from bhom_schema._support import Polymorphic


class FEMesh(BHoMObject, IMesh_2[Node, FEMeshFace], IAreaElement):
    """2D finite element mesh for structural analysis. Defined by a list of nodes and faces."""
    Nodes: list[Node] = Field(default_factory=list, description='The nodes of the FEMesh. Mesh faces reference these nodes by their position in this list, so it is important to maintain the order.')
    Faces: list[FEMeshFace] = Field(default_factory=list, description='The faces of the FEMesh. Each face contains a list of indices referring to the nodes in the node list it is connecting.')
    Property: Polymorphic[ISurfaceProperty] | None = Field(default=None, description='Defines the thickness property and material of the FEMesh.')
