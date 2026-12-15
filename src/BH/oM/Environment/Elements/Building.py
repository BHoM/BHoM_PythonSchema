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
from BH.oM.Environment.Climate.Location import Location as Environment_oM_Location
from BH.oM.Environment.Elements.BuildingType import BuildingType
from BH.oM.Environment.IEnvironmentObject import IEnvironmentObject
from bhom_schema._support import Quantity


class Building(BHoMObject, IEnvironmentObject):
    """This building object is used for setting the location and building type, which is required for some environmental workflows"""
    Location: Environment_oM_Location = Field(default_factory=lambda: Environment_oM_Location(), description='The real-world Earth location for the building')
    Elevation: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='The elevation for the location above sea level')
    Type: BuildingType = Field(default=BuildingType.Undefined, description='The main classification for the building (e.g. Office, Residential). Use BuildingType enum)')
