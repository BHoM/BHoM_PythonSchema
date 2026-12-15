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

from BH.oM.Analytical.Fragments.IDependencyFragment import IDependencyFragment
from BH.oM.Geometry.ICurve import ICurve
from bhom_schema._support import Polymorphic, SchemaModel


class TargetsDependencyFragment(SchemaModel, IDependencyFragment):
    """Dependency fragment used to define one or more Relations that terminate at the specified targets and use the IBHoMObject owning this fragment as the source."""
    Targets: list[UUID] | None = Field(default=None, description='Collection of Guids of entities that are targets for Relations where the IBHoMObject owning this fragment is the source.')
    Curves: list[Polymorphic[ICurve]] | None = Field(default=None, description='Collection of ICurves used to represent the Relations.')
