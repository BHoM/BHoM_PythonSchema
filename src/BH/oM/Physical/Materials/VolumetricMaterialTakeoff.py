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
from BH.oM.Base.IFragment import IFragment
from BH.oM.Base.IImmutable import IImmutable
from BH.oM.Physical.IPhysical import IPhysical
from BH.oM.Physical.Materials.Material import Material
from bhom_schema._support import Quantity


class VolumetricMaterialTakeoff(BHoMObject, IFragment, IImmutable, IPhysical):
    """Defines the make up of an object through a list of Materials and their corresponding volumes.
    There must be the same number of items in both lists, assigning a single Volume for each Material."""
    Materials: list[Material] = Field(description="The Materials that form an object's make up, the order of which corresponds to the order of the Volumes.")
    Volumes: Annotated[list[float], Quantity('Volume', 'm³')] = Field(description='The list of Material Volumes order corresponding to the Materials list, i.e. the amount of each material.')
