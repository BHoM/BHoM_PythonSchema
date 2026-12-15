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
from BH.oM.Structure.FloorSystem.IBeamReinforcement import IBeamReinforcement
from BH.oM.Structure.FloorSystem.IConcreteFrameConfiguration import IConcreteFrameConfiguration
from BH.oM.Structure.FloorSystem.IConcreteSlabConfiguration_1 import IConcreteSlabConfiguration_1
from BH.oM.Structure.FloorSystem.ISlabReinforcement import ISlabReinforcement
from BH.oM.Structure.SectionProperties.ConcreteSection import ConcreteSection
from BH.oM.Structure.SurfaceProperties.ConstantThickness import ConstantThickness
from bhom_schema._support import Polymorphic, Quantity


class InSituConcreteFrame(BHoMObject, IConcreteFrameConfiguration, IConcreteSlabConfiguration_1[ConstantThickness]):
    """Floor configuration of an in-situ concrete slab supported on a concrete frame of primary and secondary beams."""
    Slab: ConstantThickness | None = Field(default=None, description='Surface property defining the construction and thickness of the slab.')
    SlabReinforcement: Polymorphic[ISlabReinforcement] | None = Field(default=None, description='Reinforcement of the slab, defined either as an estimated density or as an explicit layout. Can be null if no slab reinforcement is to be accounted for.')
    PrimaryBeam: ConcreteSection | None = Field(default=None, description='Section of the primary beams spanning between columns in the local X direction.')
    SecondaryBeam: ConcreteSection | None = Field(default=None, description='Section of the secondary beams spanning between the primary beams in the local Y direction.')
    BeamReinforcement: Polymorphic[IBeamReinforcement] | None = Field(default=None, description='Reinforcement applied to the beams. Can be left null if more detailed reinforcement is applied to the ConcreteSections for Primary and Secondary beams.')
    NumSecondary: int = Field(default=0, description='Number of secondary (infill) beams in a bay, counting the beam on one edge of the bay but not the one on the opposite edge. Set to zero for no secondary beams.')
    PrimaryBeamTopLevel: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Distance from top of slab to top of primary beam. Set to slab thickness for slab on top but set to zero for within depth of slab.')
    SecondaryBeamTopLevel: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Distance from top of slab to top of secondary beam. Set to slab thickness for slab on top but set to zero for within depth of slab.')
