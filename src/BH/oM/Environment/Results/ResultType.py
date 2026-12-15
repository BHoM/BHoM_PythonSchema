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


class ResultType(BHoMEnum):
    Undefined = 0
    AtmosphericPressure = 1
    DewPointTemperature = 2
    DiffuseHorizontalRadiation = 3
    DirectNormalRadiation = 4
    DryBulbTemperature = 5
    Enthalpy = 6
    GlobalHorizontalRadiation = 7
    HumidityRatio = 8
    Illuminance = 9
    Insolation = 10
    MeanRadiantTemperature = 11
    Power = 12
    RelativeHumidity = 13
    SkyTemperature = 14
    SurfaceTemperature = 15
    UniversalThermalClimateIndex = 16
    WetBulbTemperature = 17
    WindDirection = 18
    WindSpeed = 19
