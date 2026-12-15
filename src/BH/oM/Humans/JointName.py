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


class JointName(BHoMEnum):
    Head = 0
    SpineShoulder = 1
    RightShoulder = 2
    LeftShoulder = 3
    Neck = 4
    ElbowRight = 5
    ElbowLeft = 6
    RightHand = 7
    LeftHand = 8
    HandTipRight = 9
    HandTipLeft = 10
    RightThumb = 11
    LeftThumb = 12
    WristRight = 13
    WristLeft = 14
    SpineMid = 15
    SpineBase = 16
    RightHip = 17
    LeftHip = 18
    KneeRight = 19
    KneeLeft = 20
    AnkleRight = 21
    AnkleLeft = 22
    RightFoot = 23
    LeftFoot = 24
