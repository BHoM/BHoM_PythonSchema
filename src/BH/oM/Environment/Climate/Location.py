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
from BH.oM.Environment.IClimateObject import IClimateObject
from bhom_schema._support import Quantity


class Location(BHoMObject, IClimateObject):
    """Defines a uniquely identifiable point on the Earth in standard global Latitude, Longitude and Elevation, coordinate system. Particularly useful for specifying local climate conditions for environmental analysis."""
    Latitude: float = Field(default=0.0, description='Defines North-South position on the Earth. Between -90 to +90 degrees.')
    Longitude: float = Field(default=0.0, description='Defines the East-West position on the Earth. Between -180 to +180 degrees.')
    Elevation: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='The elevation for the location, measured relative to sea level.')
    UtcOffset: float = Field(default=0.0, description='The Coordinated Universal Time (UTC) for the location (in -12 to +14 hours)')
