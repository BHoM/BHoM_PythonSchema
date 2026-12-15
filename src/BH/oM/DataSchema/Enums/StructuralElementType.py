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


class StructuralElementType(BHoMEnum):
    """Predominant system or type of a slab, a roof or a foundation. The slab types are used by Slab and Roof; the foundation types by PileFoundation."""
    # Concrete - Flat Slab: Slab and Roof: in-situ concrete slab (any form).
    ConcreteFlatSlab = 0
    # Concrete - Post Tension (PT): Slab and Roof: concrete slab with a PT keyword.
    ConcretePostTension = 1
    # Precast Concrete - Hollowcore Slab: Slab and Roof: precast slab.
    PrecastConcreteHollowcoreSlab = 2
    # Composite Metal Deck: Slab and Roof: deck with concrete topping.
    CompositeMetalDeck = 3
    # Metal Deck: Slab and Roof: deck without topping.
    MetalDeck = 4
    # Steel Plate: Slab and Roof: steel plate floor.
    SteelPlate = 5
    # Timber - CLT Slab: Slab and Roof: CLT.
    TimberCLTSlab = 6
    # Timber - LVL Slab: Slab and Roof: LVL.
    TimberLVLSlab = 7
    # Timber - General: Slab and Roof: other timber, including glulam-classified slabs.
    TimberGeneral = 8
    # Masonry - Concrete Blockwork: Slab and Roof: blockwork.
    MasonryConcreteBlockwork = 9
    # Masonry - Brickwork: Slab and Roof: brick.
    MasonryBrickwork = 10
    # Concrete: Pad/Footing: PileFoundation: no piles or raft; mainly concrete.
    FoundationConcretePadFooting = 11
    # Concrete: Piles and Caps: PileFoundation: concrete piles, no raft.
    FoundationConcretePilesAndCaps = 12
    # Concrete Piled Raft: PileFoundation: concrete piles with a raft.
    FoundationConcretePiledRaft = 13
    # Concrete: Raft/Mat Slab: PileFoundation: raft or mat, no piles.
    FoundationConcreteRaftMatSlab = 14
    # Steel: Driven Piles: PileFoundation: piles mainly steel.
    FoundationSteelDrivenPiles = 15
    # Timber: Driven Piles: PileFoundation: piles mainly timber.
    FoundationTimberDrivenPiles = 16
    # Stone: Vibro Columns: PileFoundation: vibro or stone column keywords.
    FoundationStoneVibroColumns = 17
    # Stone: Blocks: PileFoundation: stone or block keywords.
    FoundationStoneBlocks = 18
    # Other: Slab, Roof and PileFoundation: unclassified, or none of the above.
    Other = 19
