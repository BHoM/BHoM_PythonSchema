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

from BH.oM.Base.IImmutable import IImmutable
from BH.oM.Dimensional.IElement2D import IElement2D
from BH.oM.Geometry.ICurve import ICurve
from BH.oM.Geometry.ISurface import ISurface
from bhom_schema._support import Polymorphic, SchemaModel


class PlanarSurface(SchemaModel, IImmutable, IElement2D, ISurface):
    """A surface defined by boundary edge curves lying in a common plane. Planarity toleraces default to the BH.oM.Geometry.Tolerace.Distance."""
    ExternalBoundary: Polymorphic[ICurve] = Field(description='Closed planar curve defining the outer boundary of the surface.')
    InternalBoundaries: list[Polymorphic[ICurve]] = Field(description='List of closed (co)planar curves defining any internal openings in the surface.')
