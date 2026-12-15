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
from BH.oM.MEP.Equipment.Parts.IPart import IPart


class ElectricalConnector(BHoMObject, IPart):
    """Electrical Connectors are the devices (motors, disconnects/isolators) that serve as a source of power for mechanical equipment"""
    MotorHorsePower: float = Field(default=0.0, description='Motor Horsepower indicates the power required for the electrical connector without any power losses')
    BrakeHorsePower: float = Field(default=0.0, description='Brake Horsepower indicates the power required for the electrical connector including any power losses')
    FullLoadAmps: float = Field(default=0.0, description='Full Load Amps indicates the amount of current drawn by the motor when running, and is used for sizing the conductors')
    MaximumOvercurrentProtection: float = Field(default=0.0, description='Maximum Overcurrent Protection indicates the maximum size of the fuse or breaker')
    Phase: float = Field(default=0.0, description='Phase denotes the distribution of alternating current (example: single or three phase)')
    Frequency: float = Field(default=0.0, description='Frequency is the rate of oscillation')
    Voltage: float = Field(default=0.0, description='Voltage denotes the electrical potential difference (120/208, 277/480 (US), 240, 415 (UK)')
    EmergencyPower: bool = Field(default=False, description='Emergency Power is a boolean value (true/false) that denotes whether a device requires backup from an emergency power source')
    StandBy: bool = Field(default=False, description='Optional Standby is a boolean value (true/false) that denotes whether a device requires backup from a secondary power source, for non-critical systems')
