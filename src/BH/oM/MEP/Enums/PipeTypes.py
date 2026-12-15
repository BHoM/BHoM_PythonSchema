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


class PipeTypes(BHoMEnum):
    """The type of pipe (e.g. Sanitary, Storm, Domestic Cold Water)"""
    Undefined = 0
    ChilledWaterSupply = 1
    ChilledWaterReturn = 2
    Condensate = 3
    CondenserWaterSupply = 4
    CondenserWaterReturn = 5
    DomesticColdWater = 6
    DomesticHotWater = 7
    DomesticHotWaterRecirculation = 8
    FuelOilSupply = 9
    FuelOilReturn = 10
    Gas = 11
    HeatingHotWaterSupply = 12
    HeatingHotWaterReturn = 13
    HeatRecoveryWaterSupply = 14
    HeatRecoveryWaterReturn = 15
    Sanitary = 16
    Sprinkler = 17
    Storm = 18
    Vent = 19
    Waste = 20
