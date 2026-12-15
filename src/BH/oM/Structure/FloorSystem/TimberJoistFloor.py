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

from BH.oM.Base.BHoMObject import BHoMObject
from BH.oM.Structure.FloorSystem.ITimberSlabConfiguration_1 import ITimberSlabConfiguration_1
from BH.oM.Structure.FloorSystem.ITimberTertiaryBeamFloorConfiguration import ITimberTertiaryBeamFloorConfiguration
from BH.oM.Structure.SectionProperties.TimberSection import TimberSection
from BH.oM.Structure.SurfaceProperties.ConstantThickness import ConstantThickness
from bhom_schema._support import Quantity


class TimberJoistFloor(BHoMObject, ITimberSlabConfiguration_1[ConstantThickness], ITimberTertiaryBeamFloorConfiguration):
    """Floor configuration of timber primary and secondary beams with tertiary beams (joists) spanning between the secondary beams, supporting a timber slab of constant thickness."""
    Slab: ConstantThickness | None = Field(default=None, description='Surface property defining the construction and thickness of the slab.')
    PrimaryBeam: TimberSection | None = Field(default=None, description='Section of the primary beams (girders) spanning between columns in the local X direction.')
    SecondaryBeam: TimberSection | None = Field(default=None, description='Section of the secondary (infill) beams spanning between the primary beams in the local Y direction.')
    TertiaryBeam: TimberSection | None = Field(default=None, description='Section of the tertiary beams spanning between the secondary beams in the local X direction.')
    PrimaryBeamTopLevel: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Distance from top of slab to top of primary beam. Set to slab thickness for slab on top but set to zero for within depth of slab.')
    SecondaryBeamTopLevel: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Distance from top of slab to top of secondary beam. Set to slab thickness for slab on top but set to zero for within depth of slab.')
    TertiaryBeamTopLevel: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Distance from top of slab to top of tertiary beam. Set to slab thickness for slab on top but set to zero for within depth of slab.')
    NumSecondary: int = Field(default=0, description='Number of secondary (infill) beams in a bay, counting the beam on one edge of the bay but not the one on the opposite edge. Set to zero for no secondary beams.')
    NumTertiary: int = Field(default=0, description='Number of tertiary beams, evenly spaced across the bay in the local Y direction and spanning in the local X direction between the secondary beams.')
