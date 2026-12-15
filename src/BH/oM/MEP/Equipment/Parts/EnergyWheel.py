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


class EnergyWheel(BHoMObject, IPart):
    """Energy wheels are devices that capture sensible and/or latent heat from air which would otherwise be lost to the atmosphere"""
    OutdoorSummerEnteringDryBulbTemperature: float = Field(default=0.0, description='Outdoor Summer Entering Dry Bulb Temperature indicates the temperature of the air entering the system in degrees Celsius, without taking humidity into consideration')
    OutdoorSummerEnteringWetBulbTemperature: float = Field(default=0.0, description='Outdoor Summer Entering Wet Bulb Temperature indicates the temperature of the air entering the system in degrees Celsius, while taking humidity into consideration')
    OutdoorSummerLeavingDryBulbTemperature: float = Field(default=0.0, description='Outdoor Summer Leaving Dry Bulb Temperature indicates the temperature of the air leaving the system in degrees Celsius, without taking humidity into consideration')
    OutdoorSummerLeavingWetBulbTemperature: float = Field(default=0.0, description='Outdoor Summer Leaving Wet Bulb Temperature indicates the temperature of the air leaving the system in degrees Celsius, while taking humidity into consideration')
    ReliefSummerEnteringDryBulbTemperature: float = Field(default=0.0, description='Relief Summer Entering Dry Bulb Temperature indicates the temperature of the air entering the system in degrees Celsius, without taking humidity into consideration')
    ReliefSummerEnteringWetBulbTemperature: float = Field(default=0.0, description='Relief Summer Entering Wet Bulb Temperature indicates the temperature of the air entering the system in degrees Celsius, while taking humidity into consideration')
    ReliefSummerLeavingDryBulbTemperature: float = Field(default=0.0, description='Relief Summer Leaving Dry Bulb Temperature indicates the temperature of the air leaving the system in degrees Celsius, without taking humidity into consideration')
    ReliefSummerLeavingWetBulbTemperature: float = Field(default=0.0, description='Relief Summer Leaving Wet Bulb Temperature indicates the temperature of the air leaving the system in degrees Celsius, while taking humidity into consideration')
    SummerSensibleEffectiveness: float = Field(default=0.0, description="Summer Sensible Effectiveness denotes the wheel's ability to extract sensible heat as a percentage")
    SummerTotalEffectiveness: float = Field(default=0.0, description="Summer Sensible Effectiveness denotes the wheel's ability to extract sensible and latent heat (also known as the total) as a percentage")
    OutdoorWinterEnteringDryBulbTemperature: float = Field(default=0.0, description='Outdoor Winter Entering Dry Bulb Temperature indicates the temperature of the air entering the system in degrees Celsius, without taking humidity into consideration')
    OutdoorWinterEnteringWetBulbTemperature: float = Field(default=0.0, description='Outdoor Winter Entering Wet Bulb Temperature indicates the temperature of the air entering the system in degrees Celsius, while taking humidity into consideration')
    OutdoorWinterLeavingDryBulbTemperature: float = Field(default=0.0, description='Outdoor Winter Leaving Dry Bulb Temperature indicates the temperature of the air leaving the system in degrees Celsius, without taking humidity into consideration')
    OutdoorWinterLeavingWetBulbTemperature: float = Field(default=0.0, description='Outdoor Winter Leaving Wet Bulb Temperature indicates the temperature of the air leaving the system in degrees Celsius, while taking humidity into consideration')
    ReliefWinterEnteringDryBulbTemperature: float = Field(default=0.0, description='Relief Winter Entering Dry Bulb Temperature indicates the temperature of the air entering the system in degrees Celsius, without taking humidity into consideration')
    ReliefWinterEnteringWetBulbTemperature: float = Field(default=0.0, description='Relief Winter Entering Wet Bulb Temperature indicates the temperature of the air entering the system in degrees Celsius, while taking humidity into consideration')
    ReliefWinterLeavingDryBulbTemperature: float = Field(default=0.0, description='Relief Winter Leaving Dry Bulb Temperature indicates the temperature of the air leaving the system in degrees Celsius, without taking humidity into consideration')
    ReliefWinterLeavingWetBulbTemperature: float = Field(default=0.0, description='Relief Winter Leaving Wet Bulb Temperature indicates the temperature of the air leaving the system in degrees Celsius, while taking humidity into consideration')
    WinterSensibleEffectiveness: float = Field(default=0.0, description="Winter Sensible Effectiveness denotes the wheel's ability to extract sensible heat as a percentage")
    WinterTotalEffectiveness: float = Field(default=0.0, description="Winter Sensible Effectiveness denotes the wheel's ability to extract sensible and latent heat (also known as the total) as a percentage")
    Type: str = Field(default='', description='Type indicates the type of wheel (eg air-to-air enthalpy or heat recovery')
    Control: str = Field(default='', description='Control indicates the means of controlling the unit (eg variable frequency controller)')
