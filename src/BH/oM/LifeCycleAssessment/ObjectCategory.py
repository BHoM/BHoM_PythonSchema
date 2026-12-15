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


class ObjectCategory(BHoMEnum):
    Undefined = 0
    AirTerminals = 1
    AdditionalObjects = 2
    Battery = 3
    Beam = 4
    Bracing = 5
    CableTray = 6
    Ceiling = 7
    Column = 8
    Conduit = 9
    CurtainWall = 10
    Dampers = 11
    Door = 12
    Ducts = 13
    Equipment = 14
    Finishes = 15
    FireAlarmDevices = 16
    Flooring = 17
    Footing = 18
    Furniture = 19
    Generator = 20
    GradeBeam = 21
    InformationCommunicationDevices = 22
    InteriorDoor = 23
    InteriorGlazing = 24
    LightFixtures = 25
    LightingControls = 26
    Meters = 27
    PartitionWall = 28
    Pile = 29
    Pipes = 30
    PlumbingFixtures = 31
    Refrigerants = 32
    SecurityDevices = 33
    Slab = 34
    Sockets = 35
    SolarPanels = 36
    Sprinklers = 37
    Tanks = 38
    Valves = 39
    Wall = 40
    Window = 41
    Wiring = 42
