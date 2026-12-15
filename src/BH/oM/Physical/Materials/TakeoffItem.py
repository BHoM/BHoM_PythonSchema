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

from BH.oM.Base.IObject import IObject
from BH.oM.Physical.Materials.Material import Material as Physical_oM_Material
from bhom_schema._support import Quantity, SchemaModel


class TakeoffItem(SchemaModel, IObject):
    """Class storing takeoff values of relevant quantities corresponding to a particular material."""
    Material: Physical_oM_Material | None = Field(default=None, description='Material to which the takeoff values correspond.')
    Volume: Annotated[float, Quantity('Volume', 'm³')] = Field(default=float('nan'), description='Total volume of the material. Applicable for most takeoffs.')
    Mass: Annotated[float, Quantity('Mass', 'kg')] = Field(default=float('nan'), description='Total mass of the material. Applicable for materials with a set density.')
    Area: Annotated[float, Quantity('Area', 'm²')] = Field(default=float('nan'), description='Total area of the material. Applicable for takeoffs of 2-dimensional elements or 2-dimensional parts.')
    Length: Annotated[float, Quantity('Length', 'm')] = Field(default=float('nan'), description='Total length of the material. Applicable for takeoffs of 1-dimensional elements or elements with 1-dimensional parts.')
    NumberItem: int = Field(default=0, description='Total number of items containing the material in the takeoff. Applicable for most takeoffs.')
    ElectricCurrent: Annotated[float, Quantity('ElectricCurrent', 'A')] = Field(default=float('nan'), description='Total Electric current associated with the material. Applicable for takeoffs of some electrical equipment elements.')
    Energy: Annotated[float, Quantity('Energy', 'J')] = Field(default=float('nan'), description='Total Electric current associated with the material. Applicable for takeoffs of some electrical equipment elements.')
    Power: Annotated[float, Quantity('EnergyPerUnitTime', 'W')] = Field(default=float('nan'), description='Total Power or apparent power associated with the material. Applicable for takeoffs of some electrical equipment elements.')
    VolumetricFlowRate: Annotated[float, Quantity('VolumetricFlowRate', 'm³/s')] = Field(default=float('nan'), description='Total VolumetricFlowRate associated with the material. Applicable for takeoffs of elements relating to flow of substance through the element.')
