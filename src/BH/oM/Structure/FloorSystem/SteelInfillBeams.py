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
from BH.oM.Physical.Materials.Material import Material
from BH.oM.Structure.FloorSystem.IConcreteSlabConfiguration_1 import IConcreteSlabConfiguration_1
from BH.oM.Structure.FloorSystem.ISlabReinforcement import ISlabReinforcement
from BH.oM.Structure.FloorSystem.ISteelFrameConfiguration import ISteelFrameConfiguration
from BH.oM.Structure.SectionProperties.ISteelSection import ISteelSection
from BH.oM.Structure.SurfaceProperties.ISurfaceProperty import ISurfaceProperty
from bhom_schema._support import Polymorphic, Quantity


class SteelInfillBeams(BHoMObject, IConcreteSlabConfiguration_1[ISurfaceProperty], ISteelFrameConfiguration):
    """Floor configuration of steel primary beams (girders) and steel secondary (infill) beams supporting a concrete slab. For a slab acting compositely with the beams through shear studs, see CompositeSteelInfillBeams."""
    Slab: Polymorphic[ISurfaceProperty] | None = Field(default=None, description='Surface property defining the construction and thickness of the slab.')
    SlabReinforcement: Polymorphic[ISlabReinforcement] | None = Field(default=None, description='Reinforcement of the slab, defined either as an estimated density or as an explicit layout. Can be null if no slab reinforcement is to be accounted for.')
    PrimaryBeam: Polymorphic[ISteelSection] | None = Field(default=None, description='Section of the primary beams (girders) spanning between columns in the local X direction.')
    SecondaryBeam: Polymorphic[ISteelSection] | None = Field(default=None, description='Section of the secondary (infill) beams spanning between the primary beams in the local Y direction.')
    PrimaryBeamTopLevel: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Distance from top of slab to top of primary beam. Set to slab thickness for slab on top but set to zero for within depth of slab.')
    SecondaryBeamTopLevel: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Distance from top of slab to top of secondary beam. Set to slab thickness for slab on top but set to zero for within depth of slab.')
    NumSecondary: int = Field(default=0, description='Number of secondary (infill) beams in a bay, counting the beam on one edge of the bay but not the one on the opposite edge. Set to zero for no secondary beams.')
    IntumescentPaintThicknessPrimary: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Thickness of intumescent paint covering exposed primary beam steelwork. Allowance used for when computing takeoffs of the configuration.')
    IntumescentPaintThicknessSecondary: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Thickness of intumescent paint covering exposed secondary beam steelwork. Allowance used for when computing takeoffs of the configuration.')
    IntumescentPaintMaterial: Material | None = Field(default=None, description='Material of the intumescent paint. Used when computing material takeoffs of the configuration.')
