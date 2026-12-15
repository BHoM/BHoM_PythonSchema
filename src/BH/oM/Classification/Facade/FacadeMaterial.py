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


class FacadeMaterial(BHoMEnum):
    """The principal material of a building facade."""
    Undefined = 0
    Aluminium = 1
    Brick = 2
    CeramicOrTerracotta = 3
    CompositeMetalPanel = 4
    EngineeredStone = 5
    FibreReinforcedConcrete = 6
    FibreReinforcedPlastic = 7
    Glass = 8
    InsituCastConcrete = 9
    NaturalStone = 10
    PrecastConcrete = 11
    Render = 12
    SolidMetalPanel = 13
    Timber = 14
    UltraHighPerformanceConcrete = 15
    Other = 16
