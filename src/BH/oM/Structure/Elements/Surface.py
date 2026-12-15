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

from BH.oM.Analytical.Elements.ISurface import ISurface
from BH.oM.Base.BHoMObject import BHoMObject
from BH.oM.Geometry.ISurface import ISurface as Geometry_oM_ISurface
from BH.oM.Structure.Constraints.Constraint3DOF import Constraint3DOF
from BH.oM.Structure.Elements.IAreaElement import IAreaElement
from BH.oM.Structure.SurfaceProperties.ISurfaceProperty import ISurfaceProperty
from bhom_schema._support import Polymorphic


class Surface(BHoMObject, ISurface, IAreaElement):
    """2D element for structural analysis. 
    The Surface is a freeform surface object defined by a geometrical surface. For planar elements, the Panel is recommended, as it is generally better supported in analysis packages."""
    Extents: Polymorphic[Geometry_oM_ISurface] | None = Field(default=None, description="A geometrical surface defining the 'centre plane` of the surface.")
    Property: Polymorphic[ISurfaceProperty] | None = Field(default=None, description='Defines the thickness property and material of the Element.')
    PlanarSpring: Constraint3DOF | None = Field(default=None, description='A planar support for the Surface, constraining the movement in the translational degrees of freedom.')
