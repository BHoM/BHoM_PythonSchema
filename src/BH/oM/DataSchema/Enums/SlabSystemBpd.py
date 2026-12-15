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


class SlabSystemBpd(BHoMEnum):
    """Building-level slab system, in the vocabulary of the Building performance dashboard."""
    # Steel: Hot Rolled Steel: Typical slab is Composite Metal Deck or Steel Plate, with beams of the same family.
    SteelHotRolledSteel = 0
    # Steel: Light Gauge Steel: Typical slab is non-composite Metal Deck.
    SteelLightGaugeSteel = 1
    # Concrete: In-Situ: Typical slab is Concrete - Flat Slab (any in-situ concrete slab).
    ConcreteInSitu = 2
    # Concrete: Post Tension (PT): Typical slab is Concrete - Post Tension (PT).
    ConcretePostTension = 3
    # Concrete: Precast: Typical slab is Precast Concrete - Hollowcore Slab.
    ConcretePrecast = 4
    # Timber: Engineered Timber: Typical slab is CLT or LVL.
    TimberEngineeredTimber = 5
    # Timber: Softwood/Hardwood: Typical slab is Timber - General (includes glulam-classified slabs).
    TimberSoftwoodHardwood = 6
    # Masonry: Concrete Blockwork: Typical slab is Masonry - Concrete Blockwork.
    MasonryConcreteBlockwork = 7
    # Masonry: Brickwork: Typical slab is Masonry - Brickwork.
    MasonryBrickwork = 8
    # Hybrid: Hybrid: Slab and typical beam are in different material families (steel, concrete, timber or masonry).
    Hybrid = 9
    # Other: Other: Slab type identified but not mapped. Missing slab data is null, not Other.
    Other = 10
