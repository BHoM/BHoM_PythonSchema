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

from BH.oM.Base.BHoMObject import BHoMObject
from BH.oM.Ground.IBoreholeProperty import IBoreholeProperty


class Location(BHoMObject, IBoreholeProperty):
    """Details for the location of the borehole including project references, phasing and location algorithms."""
    Method: str = Field(default='', description='Method of location (LOCA_LOCM).')
    SubDivision: str = Field(default='', description='Site location sub division (within project) code or description (LOCA_LOCA).')
    Phase: str = Field(default='', description='Investigation phase grouping code or description (LOCA_CLST).')
    Alignment: str = Field(default='', description='Alignment identifier (LOCA_ALID).')
    Offset: float = Field(default=float('nan'), description='Offset from the alignment (LOCA_OFFS).')
    Chainage: str = Field(default='', description='Chainage relating to the project (LOCA_CNGE).')
    Algorithm: str = Field(default='', description='Reference to details of algorithm used to calculate local grid reference, local ground levels or chainage (LOCA_TRAN).')
