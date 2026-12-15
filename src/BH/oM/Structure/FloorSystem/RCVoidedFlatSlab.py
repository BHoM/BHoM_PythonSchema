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

from pydantic import Field

from BH.oM.Base.BHoMObject import BHoMObject
from BH.oM.Physical.Materials.Material import Material
from BH.oM.Structure.FloorSystem.IConcreteSlabConfiguration_1 import IConcreteSlabConfiguration_1
from BH.oM.Structure.FloorSystem.ISlabReinforcement import ISlabReinforcement
from BH.oM.Structure.SurfaceProperties.BiDirectionalVoided import BiDirectionalVoided
from bhom_schema._support import Polymorphic


class RCVoidedFlatSlab(BHoMObject, IConcreteSlabConfiguration_1[BiDirectionalVoided]):
    """Floor configuration of a two-way spanning reinforced concrete flat slab containing voids in both directions, supported directly on columns."""
    Slab: BiDirectionalVoided | None = Field(default=None, description='Surface property defining the construction and thickness of the slab.')
    SlabReinforcement: Polymorphic[ISlabReinforcement] | None = Field(default=None, description='Reinforcement of the slab, defined either as an estimated density or as an explicit layout. Can be null if no slab reinforcement is to be accounted for.')
    VoidMaterial: Material | None = Field(default=None, description='Material in the voided zone of the slab. If null, assumed to be no material in the voided zone (air).')
