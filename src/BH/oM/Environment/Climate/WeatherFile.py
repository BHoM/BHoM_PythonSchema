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
from BH.oM.Environment.Climate.SpaceTime import SpaceTime as Environment_oM_SpaceTime


class WeatherFile(BHoMObject):
    CityName: str | None = None
    StateName: str | None = None
    Country: str | None = None
    WeatherSource: str | None = None
    WMOID: str | None = None
    SpaceTime: Environment_oM_SpaceTime = Field(default_factory=lambda: Environment_oM_SpaceTime())
    Year: list[int] | None = None
    Month: list[int] | None = None
    Day: list[int] | None = None
    Hour: list[int] | None = None
    Minute: list[int] | None = None
    UncertaintyFlag: list[str] | None = None
    DryBulbTemperature: list[float] | None = None
    DewPointTemperature: list[float] | None = None
    RelativeHumidity: list[float] | None = None
    AtmosphericStationPressure: list[float] | None = None
    ExtraterrestrialHorizontalRadiation: list[float] | None = None
    ExtraterrestrialDirectNormalRadiation: list[float] | None = None
    HorizontalInfraredRadiationIntensity: list[float] | None = None
    GlobalHorizontalRadiation: list[float] | None = None
    DirectNormalRadiation: list[float] | None = None
    DiffuseHorizontalRadiation: list[float] | None = None
    GlobalHorizontalIlluminance: list[float] | None = None
    DirectNormalIlluminance: list[float] | None = None
    DiffuseHorizontalIlluminance: list[float] | None = None
    ZenithLuminance: list[float] | None = None
    WindDirection: list[float] | None = None
    WindSpeed: list[float] | None = None
    TotalSkyCover: list[float] | None = None
    OpaqueSkyCover: list[float] | None = None
    Visibility: list[float] | None = None
    CeilingHeight: list[float] | None = None
    PresentWeatherObservation: list[float] | None = None
    PresentWeatherCodes: list[float] | None = None
    PrecipitableWater: list[float] | None = None
    AerosolOpticalDepth: list[float] | None = None
    SnowDepth: list[float] | None = None
    DaysSinceLastSnowfall: list[float] | None = None
    Albedo: list[float] | None = None
    LiquidPrecipitationDepth: list[float] | None = None
    LiquidPrecipitationQuantity: list[float] | None = None
