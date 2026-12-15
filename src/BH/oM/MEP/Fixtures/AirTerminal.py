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
from BH.oM.Dimensional.IElement0D import IElement0D
from BH.oM.MEP.System.Node import Node
from BH.oM.MEP.System.SectionProperties.DuctSectionProperty import DuctSectionProperty
from bhom_schema._support import Quantity


class AirTerminal(BHoMObject, IElement0D):
    """A device used to regulate the volume of air to or from an air handling unit, variable air volume device or similar, to or from the occupied space. These devices may be ducted or connect directly to a plenum, in which case no duct connection will be present."""
    Location: Node = Field(default_factory=lambda: Node(), description='The point in space for the location of the object.')
    OrientationAngle: Annotated[float, Quantity('Angle', 'rad')] = Field(default=0.0, description='Controls the local plan orientation of the object.')
    AirFlowRate: Annotated[float, Quantity('VolumetricFlowRate', 'm³/s')] = Field(default=0.0, description='The volume of air being conveyed by the Duct per second (m3/s).')
    PressureDrop: Annotated[float, Quantity('Pressure', 'Pa')] = Field(default=0.0, description='The difference in total pressure between two points of a system measured in Pascals.')
    ConnectedDuctProperties: DuctSectionProperty | None = Field(default=None, description='The DuctSectionProperties for the duct connected to the air terminal.')
