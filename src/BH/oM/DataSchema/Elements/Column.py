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
# pyright: reportUnknownVariableType=false, reportIncompatibleVariableOverride=false

from __future__ import annotations

from typing import Annotated

from pydantic import Field

from BH.oM.DataSchema.Elements.BaseStructuralElement import BaseStructuralElement
from BH.oM.DataSchema.Enums.StructuralMaterial import StructuralMaterial
from bhom_schema._support import DisplayText


class Column(BaseStructuralElement):
    """The columns of a building: typical material, size and count per floor."""
    TypicalMaterial: Annotated[StructuralMaterial | None, DisplayText('Typical material')] = Field(default=None, description='The predominant material of this element type in the building. Derivation: Column: most frequent material by count among columns at least 60% of slab-to-slab height. Beam: material with the largest total plan length on suspended floors. Edge cases: Columns become Concrete - In-Situ when the slab is concrete and RC columns number at least 80% of the steel columns. Beams become Concrete - In-Situ when the columns are concrete and concrete beams are at least a third of the beam length. Aliases: frame material, primary material.')
    TypicalCountPerSlab: Annotated[int | None, DisplayText('Typical columns per floor')] = Field(default=None, description="Median number of columns crossing each floor, from ground up to the floor below the roof. Derivation: At each merged floor level from ground up to the floor below the roof, count the columns crossing a horizontal plane 1.0 m above the floor; a column through several storeys counts on each. Excludes columns shorter than 60% of slab-to-slab height, and thin posts (HSS, SHS, RHS, CHS or WP up to 110 mm thick) unless they are the most common type. Median across floors. Only the typical material is counted unless it is under 50% of all columns, in which case all are counted. Edge cases: Median, not most frequent. Wall-bearing buildings with no columns are null, not 0, so they can't be told apart from missing data. Light-gauge studs are counted as columns. Aliases: columns per floor, column count per floor.")
    MaterialDistribution: Annotated[dict[StructuralMaterial, float] | None, DisplayText('Number of columns of each material')] = Field(default=None, description='Breakdown of the columns by material: the number of columns of each material. Unit: count per key. Null when there are no elements. Dictionary keys: the StructuralMaterial values (the TypicalMaterial values). Derivation: Count per material among columns at least 60% of slab-to-slab height. Edge cases: Not volume; use Building.MaterialVolumesAboveGround and MaterialVolumesBelowGround for m³. Column counts include thin posts, even if not structural. Aliases: material split, material breakdown.')
