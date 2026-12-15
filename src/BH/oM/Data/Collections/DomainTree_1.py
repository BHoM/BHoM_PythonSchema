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

from BH.oM.Data.Collections.DomainBox import DomainBox as Data_oM_DomainBox
from BH.oM.Data.Collections.INode_1 import INode_1
from bhom_schema._support import SchemaModel


class DomainTree_1[T](SchemaModel, INode_1[T]):
    """A data tree which is traversed through DomainBoxes. Each node's DomainBox is assumed to be enclosed by its parent's DomainBox and to enclose its own data. All the tree's data is stored in its leaves."""
    Children: list[DomainTree_1[T]] = Field(default_factory=lambda: [], description='The child nodes of this node. All child nodes DomainBoxes are assumed to be enclosed by this nodes DomainBox. An empty list indicates this node as a leaf node')
    Values: list[T] | None = Field(default=None, description='The data values stored on this node. The DomainTree assumes that only nodes with an empty list of children have values.')
    DomainBox: Data_oM_DomainBox | None = Field(default=None, description="This nodes DomainBox, enclosing either all the child nodes' DomainBoxes or this node's Values.")
