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
from BH.oM.Geometry.BoundaryRepresentation import BoundaryRepresentation


class LuminaireType(BHoMObject):
    """A LuminaireType containing manufacturer, dimensional, and other property data applied to a Luminaire."""
    Manufacturer: str = Field(default='', description='Name of the Manufacturer of this LuminaireType')
    LuminaireGeometry: BoundaryRepresentation | None = Field(default=None, description="Boundary Representation of the LuminaireType's Geometry")
    Load: float = Field(default=0.0, description='Total Load of the LuminaireType')
    Flux: float = Field(default=0.0, description='Total Flux of the LuminaireType')
    NumberOfLamps: int = Field(default=1, description='Number of lamps included in this LuminaireType')
    MountingType: str = Field(default='', description='Mounting type eg Wall-Mounted, Ceiling Recessed, etc)')
    Description: str = Field(default='', description='General description')
    Model: str = Field(default='', description='Model name of the LuminaireType as per the Manufacturer')
