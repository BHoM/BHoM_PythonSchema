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
from BH.oM.Physical.IPhysical import IPhysical
from BH.oM.Physical.Materials.IMaterialProperties import IMaterialProperties
from bhom_schema._support import Polymorphic, Quantity


class Material(BHoMObject, IPhysical):
    """Physical material to be used for Takeoffs and asigned to Physical elements. Material is capable of storing discipline specific data in Properties."""
    Density: Annotated[float, Quantity('Density', 'kg/m³')] = Field(default=float('nan'), description='The density to be used for material takeoffs. Can differ from discipline specific densities assigned on Properties as required for analysis.')
    Properties: list[Polymorphic[IMaterialProperties]] = Field(default_factory=list, description='Discipline data related to the material.')
