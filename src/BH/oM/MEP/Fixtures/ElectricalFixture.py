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
from BH.oM.MEP.Enums.ElectricalFixtureType import ElectricalFixtureType as MEP_oM_ElectricalFixtureType
from BH.oM.MEP.System.Node import Node
from bhom_schema._support import Quantity


class ElectricalFixture(BHoMObject, IElement0D):
    """A device used to convey electricity e.g. duplex sockets/receptacles, disconnect/isolator switches (for electrified mechanical equipment), floors boxes."""
    Location: Node = Field(default_factory=lambda: Node(), description='The point in space for the location of the object.')
    OrientationAngle: Annotated[float, Quantity('Angle', 'rad')] = Field(default=0.0, description='Controls the local plan orientation of the object.')
    ElectricalFixtureType: MEP_oM_ElectricalFixtureType = Field(default=MEP_oM_ElectricalFixtureType.Undefined, description="A type which describes the electrical fixture more specifically whether it's a duplex or quad receptacle/socket, a floor box or a disconnect/isolator switch.")
    GroundFaultCircuitInterrupter: bool = Field(default=False, description='Ground Fault Circuit Interrupter (GFCI) is a boolean value (true/false) that denotes whether a device is a fast acting circuit breaker designed to shut off power in the event of a ground fault.')
    WeatherProof: bool = Field(default=False, description='Weather Proof is a boolean value (true/false) that denotes whether a device has water/weather tight casting.')
    Power: float = Field(default=0.0, description='The power of the electrical fixture described in kilowatts.')
