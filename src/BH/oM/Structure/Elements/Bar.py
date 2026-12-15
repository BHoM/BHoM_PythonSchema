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

from typing import Annotated

from pydantic import Field

from BH.oM.Analytical.Elements.ILink_1 import ILink_1
from BH.oM.Base.BHoMObject import BHoMObject
from BH.oM.Dimensional.IElementM import IElementM
from BH.oM.Structure.Constraints.BarRelease import BarRelease
from BH.oM.Structure.Constraints.Constraint4DOF import Constraint4DOF
from BH.oM.Structure.Elements.BarFEAType import BarFEAType
from BH.oM.Structure.Elements.Node import Node
from BH.oM.Structure.Offsets.Offset import Offset as Structure_oM_Offset
from BH.oM.Structure.SectionProperties.ISectionProperty import ISectionProperty
from bhom_schema._support import Polymorphic, Quantity


class Bar(BHoMObject, ILink_1[Node], IElementM):
    """1D finite element for structural analysis. Linear 2-noded element defined by a start and end node.For structural conventions and orientation of the bar please see the documentation."""
    Start: Node | None = Field(default=None, description='Defines the start position of the element. Note that Nodes can contain Supports which should not be confused with Releases.')
    End: Node | None = Field(default=None, description='Defines the end position of the element. Note that Nodes can contain Supports which should not be confused with Releases.')
    SectionProperty: Polymorphic[ISectionProperty] | None = Field(default=None, description='Section property of the bar, containing all sectional constants and material as well as profile geometry and dimensions, where applicable.')
    OrientationAngle: Annotated[float, Quantity('Angle', 'rad')] = Field(default=0.0, description='Controls the local axis orientation of the bar \nFor non-vertical members the local z is aligned with the global Z and rotated with the orientation angle about the local x. \nFor vertical members the local y is aligned with the global Y and rotated with the orientation angle about the local x. \nA bar is vertical if its projected length to the horizontal plane is less than 0.0001, i.e. a tolerance of 0.1mm on verticality. \nFor general structural conventions please see the documentation.')
    Release: BarRelease | None = Field(default=None, description='Defines the start and end release of the Bar. The releases defines how the bar is attached to its end nodes. If not set, full fixity will be assumed.')
    FEAType: BarFEAType = BarFEAType.Flexural
    Support: Constraint4DOF | None = Field(default=None, description='Linear support for the bar. Three translational degrees of freedom and one rotational. The rotational DOF defines constraint about the axis of the bar.')
    Offset: Structure_oM_Offset | None = Field(default=None, description='Offset of the bar as two vectors, one per end node, in bar local coordinates. Defines offsets from centreline to be applied in analysis packages.')
