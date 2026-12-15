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

from BH.oM.Base.BHoMObject import BHoMObject
from BH.oM.Structure.Loads.Loadcase import Loadcase as Structure_oM_Loadcase
from bhom_schema._support import Quantity


class UniformLoadSetRecord(BHoMObject):
    """Definition of a single uniform load in the gravity direction (-Z), to be added to a UniformLoadSet."""
    Name: str = Field(default='', description="Description of the source of this load, such as: 'Partitions', 'Occupancy', or 'MEP & Ceiling'")
    Loadcase: Structure_oM_Loadcase | None = Field(default=None, description='The Loadcase in which to apply this load.')
    Load: Annotated[float, Quantity('Pressure', 'Pa')] = Field(default=0.0, description='The magnitude of this load, generally to be applied as an AreaUniformLoad in the gravity direction (-Z)')
