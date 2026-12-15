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


class FireAlarmDeviceType(BHoMEnum):
    """A type of fire alarm device (smoke detector, heat detector, speaker strobe.)"""
    Undefined = 0
    BeamDetector = 1
    CarbonMonoxideDetector = 2
    DuctSmokeDetector = 3
    FireAlarmControlPanel = 4
    FireAlarmRelay = 5
    FireSmokeDamper = 6
    FlowSwitch = 7
    HeatDetector = 8
    MonitorModule = 9
    PostSmokePurgePanel = 10
    PullStation = 11
    RemoteAnnunciator = 12
    SmokeDetector = 13
    Speaker = 14
    SpeakerStrobe = 15
    Strobe = 16
    TamperSwitch = 17
    WardenStation = 18
