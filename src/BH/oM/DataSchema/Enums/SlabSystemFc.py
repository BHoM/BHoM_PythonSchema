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


class SlabSystemFc(BHoMEnum):
    """Building-level slab system, in the vocabulary of the Floor configurator: the typical slab type combined with the typical supporting beam material."""
    # Post Tensioned Concrete: PT Flat Slab: Typical slab is PT (any beam).
    PostTensionedConcretePTFlatSlab = 0
    # Steel: Composite Metal Deck on Steel Beams: Typical slab is Composite Metal Deck (any beam).
    SteelCompositeMetalDeckOnSteelBeams = 1
    # Hybrid: Hollowcore Slab on Steel Beams: Precast hollowcore slab; steel beams.
    HybridHollowcoreSlabOnSteelBeams = 2
    # Hybrid: Hollowcore Slab on Glulam Beams: Precast hollowcore slab; glulam or timber beams.
    HybridHollowcoreSlabOnGlulamBeams = 3
    # Precast Concrete: Hollowcore Slab on Concrete Beams: Precast hollowcore slab; any other beam, including unknown.
    PrecastConcreteHollowcoreSlabOnConcreteBeams = 4
    # Timber: CLT Slab on Glulam Beams: CLT slab; glulam or timber beams, or beam unknown (default).
    TimberCLTSlabOnGlulamBeams = 5
    # Hybrid: CLT Slab on Steel Beams: CLT slab; steel beams.
    HybridCLTSlabOnSteelBeams = 6
    # Hybrid: CLT Slab on Concrete Beams: CLT slab; concrete or precast beams.
    HybridCLTSlabOnConcreteBeams = 7
    # Timber: LVL Slab on Glulam Beams: LVL slab; glulam or timber beams, or beam unknown (default).
    TimberLVLSlabOnGlulamBeams = 8
    # Hybrid: LVL Slab on Steel Beams: LVL slab; steel beams.
    HybridLVLSlabOnSteelBeams = 9
    # Hybrid: LVL Slab on Concrete Beams: LVL slab; concrete or precast beams.
    HybridLVLSlabOnConcreteBeams = 10
    # Timber: Timber Slab on Glulam Beams: General timber slab; timber beams, or beam unknown (default).
    TimberTimberSlabOnGlulamBeams = 11
    # Hybrid: Timber Slab on Steel Beams: General timber slab; steel beams.
    HybridTimberSlabOnSteelBeams = 12
    # Hybrid: Timber Slab on Concrete Beams: General timber slab; concrete or precast beams.
    HybridTimberSlabOnConcreteBeams = 13
    # In Situ Concrete: Flat Slab: Any non-precast concrete slab (any beam).
    InSituConcreteFlatSlab = 14
    # Steel: Metal Deck on Steel Beams: Non-composite metal deck (any beam).
    SteelMetalDeckOnSteelBeams = 15
    # Steel: Steel Plate: Steel plate floor.
    SteelSteelPlate = 16
    # Other: Other: Slab type identified but not mapped. Missing slab data is null.
    Other = 17
