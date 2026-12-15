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


class LateralSystemType(BHoMEnum):
    """Building-level system resisting horizontal loads, as Material: Type."""
    # Concrete: Shear Walls: Concrete is more than 10% of full-height walls; no bracing.
    ConcreteShearWalls = 0
    # Masonry: Shear Walls: Masonry or brick is more than 10% of full-height walls, concrete is not; no bracing.
    MasonryShearWalls = 1
    # Timber: Shear Panels: Timber is more than 10% of full-height walls, concrete and masonry are not; no bracing.
    TimberShearPanels = 2
    # Steel: Braced Frames: No significant walls; more than 10 diagonal members, mostly non-timber.
    SteelBracedFrames = 3
    # Timber: Braced Frames: No significant walls; more than 10 diagonal members, mostly timber.
    TimberBracedFrames = 4
    # Concrete: Moment Frames: No walls or bracing; typical column is concrete (in-situ, precast or PT).
    ConcreteMomentFrames = 5
    # Steel: Moment Frames: No walls or bracing; typical column is steel (hot rolled or light gauge).
    SteelMomentFrames = 6
    # Hybrid: Concrete Shear Walls and Steel Braced Frames: Both detected.
    HybridConcreteShearWallsAndSteelBracedFrames = 7
    # Hybrid: Concrete Shear Walls and Timber Braced Frames: Both detected.
    HybridConcreteShearWallsAndTimberBracedFrames = 8
    # Hybrid: Masonry Shear Walls and Steel Braced Frames: Both detected.
    HybridMasonryShearWallsAndSteelBracedFrames = 9
    # Hybrid: Masonry Shear Walls and Timber Braced Frames: Both detected.
    HybridMasonryShearWallsAndTimberBracedFrames = 10
    # Hybrid: Timber Shear Walls and Steel Braced Frames: Both detected.
    HybridTimberShearWallsAndSteelBracedFrames = 11
    # Timber: Shear Walls and Braced Frames: Timber walls and timber bracing both detected.
    TimberShearWallsAndBracedFrames = 12
    # Other: Other: No walls or bracing, and the typical column is neither concrete nor steel (e.g. timber).
    Other = 13
