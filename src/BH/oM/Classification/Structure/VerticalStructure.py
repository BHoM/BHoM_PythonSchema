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


class VerticalStructure(BHoMEnum):
    """The principal structural system that carries vertical loads down to the foundations: primary and secondary framing, columns and vertically load-bearing walls, classified by material and construction method. Only the principal system is recorded; a wall or frame that also resists lateral loads as part of the stability system is classified here only if it is the main carrier of vertical load. Slabs are not included; they are covered by FloorType."""
    Undefined = 0
    Steel_HotRolledSteel = 1
    Steel_LightGaugeSteel = 2
    Concrete_InSitu = 3
    Concrete_PostTension = 4
    Concrete_Precast = 5
    Timber_SoftwoodHardwood = 6
    Timber_EngineeredTimber = 7
    Masonry_Brickwork = 8
    Masonry_ConcreteBlockwork = 9
    Hybrid = 10
    None_ = 11
    Other = 12
