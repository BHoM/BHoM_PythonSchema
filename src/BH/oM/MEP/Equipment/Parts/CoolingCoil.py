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


class CoolingCoil(BHoMObject, IPart):
    """Cooling coils allow fluids (air) to lower their temperature as they pass through the coil"""
    TotalCapacity: float = Field(default=0.0, description='Total capacity indicates the combined sensible and latent capacity of the cooling coil')
    SensibleCapacity: float = Field(default=0.0, description='Sensible capacity indicates the ability for the cooling coil to change the temperature (rather than the phase) of the fluid (air).')
    EnteringDryBulbAirTemperature: float = Field(default=0.0, description='Entering Dry Bulb Air Temperature indicates the heat intensity of the air entering the system in degrees Celsius, without taking humidity into consideration')
    EnteringWetBulbAirTemperature: float = Field(default=0.0, description='Entering Wet Bulb Air Temperature indicates the heat intensity of the air entering the system in degrees Celsius, while taking humidity into consideration')
    LeavingDryBulbAirTemperature: float = Field(default=0.0, description='Leaving Dry Bulb Air Temperature indicates the heat intensity of the air leaving the system in degrees Celsius, without taking humidity into consideration')
    LeavingWetBulbAirTemperature: float = Field(default=0.0, description='Leaving Wet Bulb Air Temperature indicates the heat intensity of the air leaving the system in degrees Celsius, while taking humidity into consideration')
    EnteringWaterTemperature: float = Field(default=0.0, description='Entering Water Temperature indicates the heat intensity of the water entering the system in degrees Celsius')
    LeavingWaterTemperature: float = Field(default=0.0, description='Leaving Water Temperature indicates the heat intensity of the water leaving the system in degrees Celsius')
    PressureDrop: float = Field(default=0.0, description='Pressure Drop indicates the amount of resistance created by the coil which creates a loss in pressure of the fluid (air)')
    NumberOfRows: int = Field(default=0, description='Number of Rows indicates the number of rows of coils that the fluid (air) passes through')
