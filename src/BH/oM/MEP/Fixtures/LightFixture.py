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
from BH.oM.MEP.Equipment.Parts.IPart import IPart
from BH.oM.MEP.System.Node import Node
from bhom_schema._support import Polymorphic, Quantity


class LightFixture(BHoMObject, IElement0D):
    """A light fixture is an electrical device that provides illumination."""
    Location: Node = Field(default_factory=lambda: Node(), description='The point in space for the location of the object.')
    OrientationAngle: Annotated[float, Quantity('Angle', 'rad')] = Field(default=0.0, description='Controls the local plan orientation of the object.')
    LuminousFlux: float = Field(default=0.0, description='The luminous flux is the measure of the perceived power of light.')
    ColourTemperature: float = Field(default=0.0, description="The colour temperature is a means of describing the light fixture's appearance, measured in degrees Kelvin")
    ControlZone: str = Field(default='', description='A means of denoting light fixtures that should be controlled in a similar manner.')
    Power: float = Field(default=0.0, description='The power of the light fixture described in kilowatts.')
    Parts: list[Polymorphic[IPart]] = Field(default_factory=list, description="A means of adding an electrical connector part to the light fixture's properties. Gives the ability to add the voltage, amps, and denotes if the fixture should be on emergency power.")
