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


class MetricType(BHoMEnum):
    """Enum of all available environmental indicators. Used for filtering metrics and results."""
    Undefined = 0
    AbioticDepletionFossilResources = 1
    AbioticDepletionMineralsAndMetals = 2
    Acidification = 3
    ClimateChangeBiogenic = 4
    ClimateChangeFossil = 5
    ClimateChangeLandUse = 6
    ClimateChangeTotal = 7
    ClimateChangeTotalNoBiogenic = 8
    EutrophicationCML = 9
    EutrophicationAquaticFreshwater = 10
    EutrophicationAquaticMarine = 11
    EutrophicationTerrestrial = 12
    EutrophicationTRACI = 13
    OzoneDepletion = 14
    PhotochemicalOzoneCreation = 15
    PhotochemicalOzoneCreationCML = 16
    PhotochemicalOzoneCreationTRACI = 17
    WaterDeprivation = 18
