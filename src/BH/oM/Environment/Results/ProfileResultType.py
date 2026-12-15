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

from __future__ import annotations

from bhom_schema._support import BHoMEnum


class ProfileResultType(BHoMEnum):
    Undefined = 0
    ApertureFlowIn = 1
    ApertureFlowOut = 2
    ApertureOpening = 3
    CloudCover = 4
    CondensationExternal = 5
    CondensationInternal = 6
    CondensationInterstitial = 7
    ConductionExternal = 8
    ConductionExternalGlazing = 9
    ConductionExternalOpaque = 10
    ConductionInternal = 11
    ConvectionExternal = 12
    ConvectionInternal = 13
    GainAirMovement = 14
    GainEquipmentLatent = 15
    GainEquipmentSensible = 16
    GainInfiltrationVentilation = 17
    GainInternalSolar = 18
    GainLighting = 19
    GainOccupancyLatent = 20
    GainOccupantSensible = 21
    GainSolar = 22
    HeatTransferBuilding = 23
    HumidityExternal = 24
    HumidityRatio = 25
    HumidityRelative = 26
    Infiltration = 27
    IZAMIn = 28
    IZAMOut = 29
    LoadCooling = 30
    LoadHeating = 31
    LoadLatent = 32
    LoadLatentAddition = 33
    LoadLatentRemoval = 34
    LoadSensible = 35
    LongWaveExternal = 36
    LongWaveInternal = 37
    Pollutant = 38
    PressureRelative = 39
    PressureVapour = 40
    RadiationDiffuse = 41
    RadiationGlobal = 42
    TemperatureDryBulb = 43
    TemperatureExternal = 44
    TemperatureMeanRadiant = 45
    TemperatureResultant = 46
    Ventilation = 47
    WindDirection = 48
    WindSpeed = 49
