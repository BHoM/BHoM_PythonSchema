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


class FoundationType(BHoMEnum):
    """The type of foundation that transfers the building's loads to the ground, classified by material and construction method (e.g. pads, piles, rafts)."""
    Undefined = 0
    Concrete_MassPads = 1
    Concrete_ReinforcedPads = 2
    Concrete_MassAndReinforcedPads = 3
    Concrete_PilesAndCaps = 4
    Concrete_PiledRaft = 5
    Concrete_RaftMatSlab = 6
    Steel_DrivenPiles = 7
    Stone_Blocks = 8
    Stone_VibroColumns = 9
    Timber_DrivenPiles = 10
    None_ = 11
    Other = 12
