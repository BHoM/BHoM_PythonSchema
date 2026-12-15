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
from BH.oM.Structure.Fragments.ReinforcementDensity import ReinforcementDensity
from bhom_schema._support import Quantity


class Drophead(BHoMObject):
    """Drophead on a flat slab, i.e. a local thickening of the slab over a column. Thickness is additional to the thickness of the main slab. The material of the drophead is taken from the main slab property.
    Also applicable to be used with waffle slabs for a solid zone over dropheads."""
    Thickness: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Thickness of the drophead. The total thickness of the slab in the drophead zone will be the slab thickness + drophead thickness.')
    XDimension: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Extent of the drophead in the local x (primary) direction.')
    YDimension: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Extent of the drophead in the local y (secondary) direction.')
    Reinforcement: ReinforcementDensity | None = Field(default=None, description='Amount of reinforcement in the dropheads. Will be null if handled by the general Reinforcement layout.')
