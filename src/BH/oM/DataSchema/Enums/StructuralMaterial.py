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


class StructuralMaterial(BHoMEnum):
    """Material of a column or beam, as classified from the Revit model. Used by Column and Beam only."""
    # Steel - Hot Rolled: Classified as Steel or Steel Plate.
    SteelHotRolled = 0
    # Steel - Light Gauge: Classified as Metal - Light Gauge, Metal Deck or Composite Metal Deck.
    SteelLightGauge = 1
    # Composite: Filled, encased or SRC sections.
    Composite = 2
    # Concrete - In-Situ: In-situ concrete without PT keywords.
    ConcreteInSitu = 3
    # Concrete - Post Tension (PT): In-situ concrete with a PT keyword in the type name or name.
    ConcretePostTension = 4
    # Concrete - Precast: Classified as precast.
    ConcretePrecast = 5
    # Timber - Glulam: Glulam.
    TimberGlulam = 6
    # Timber - LVL: LVL.
    TimberLVL = 7
    # Timber - CLT: CLT.
    TimberCLT = 8
    # Timber - Sawn: Sawn timber.
    TimberSawn = 9
    # Timber - General: Timber, not more specific.
    TimberGeneral = 10
    # Masonry - Concrete Blockwork: Blockwork or CMU.
    MasonryConcreteBlockwork = 11
    # Masonry - Brickwork: Brick.
    MasonryBrickwork = 12
    # Other: Unclassified, including stone or gabion.
    Other = 13
