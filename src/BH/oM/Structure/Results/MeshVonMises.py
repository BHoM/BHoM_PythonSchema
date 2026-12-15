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

from BH.oM.Analytical.Results.IResultItem import IResultItem
from BH.oM.Structure.Results.MeshElementResult import MeshElementResult
from bhom_schema._support import Quantity


class MeshVonMises(MeshElementResult, IResultItem):
    """von Mises stress, force and moment at a discrete location in the Panel/FEMesh."""
    S: Annotated[float, Quantity('Stress', 'Pa')] = Field(description='von Mises Stress.')
    N: Annotated[float, Quantity('ForcePerUnitLength', 'N/m')] = Field(description='von Mises normal/membrane forces.')
    M: Annotated[float, Quantity('MomentPerUnitLength', 'N.m/m')] = Field(description='von Mises moments.')
