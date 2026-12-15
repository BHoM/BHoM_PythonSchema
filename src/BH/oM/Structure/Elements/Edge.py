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

from BH.oM.Analytical.Elements.IEdge import IEdge
from BH.oM.Base.BHoMObject import BHoMObject
from BH.oM.Geometry.ICurve import ICurve
from BH.oM.Structure.Constraints.Constraint4DOF import Constraint4DOF
from BH.oM.Structure.Constraints.Constraint6DOF import Constraint6DOF
from bhom_schema._support import Polymorphic


class Edge(BHoMObject, IEdge):
    """Edge class to describe the edges of panels (or other objects) by a curve and properties."""
    Curve: Polymorphic[ICurve] | None = Field(default=None, description='Curve of the edge. Should be a planar curve if used on panels.')
    Release: Constraint4DOF | None = Field(default=None, description='Release of the edge, defining the connectivity between the host panel and the edge. \n\nThree translational and one rotational degree of freedom, where the rotational refers to the rotation about the axis of the edge.')
    Support: Constraint6DOF | None = Field(default=None, description='Support of the edge, used to constrain the edge in space.')
