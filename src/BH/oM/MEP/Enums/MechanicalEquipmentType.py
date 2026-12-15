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


class MechanicalEquipmentType(BHoMEnum):
    """A type of mechanical equipment (air handling unit, boiler, chiller, fan coil unit.)"""
    Undefined = 0
    AirHandlingUnit = 1
    AirSeparator = 2
    AirSourceHeatPump = 3
    Boiler = 4
    CabinetUnitHeater = 5
    Chiller = 6
    CoolingTower = 7
    ExpansionTankVessel = 8
    Fan = 9
    FanCoilUnit = 10
    HeatExchanger = 11
    HeatingAndVentilationUnit = 12
    Pump = 13
    UnitHeater = 14
    VariableAirVolumeBox = 15
    VariableRefrigerantFlowCondenserIndoor = 16
    VariableRefrigerantFlowEvaporatorOutdoor = 17
    WaterSourceHeatPump = 18
    WaterStorageTank = 19
