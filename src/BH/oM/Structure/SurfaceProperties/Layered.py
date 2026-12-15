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
from BH.oM.Structure.MaterialFragments.IMaterialFragment import IMaterialFragment
from BH.oM.Structure.SurfaceProperties.ISurfaceProperty import ISurfaceProperty
from BH.oM.Structure.SurfaceProperties.Layer import Layer
from BH.oM.Structure.SurfaceProperties.PanelType import PanelType as Structure_oM_PanelType
from bhom_schema._support import Polymorphic


class Layered(BHoMObject, ISurfaceProperty):
    """Property for 2D analytical elements representing a series of layers, each with different thickness, material, and orientation."""
    Name: str | None = Field(default=None, description='A unique name is required for some structural packages to create and identify the object.')
    Material: Polymorphic[IMaterialFragment] | None = Field(default=None, description="The primary material of the Surface Property. This may represent an 'effective' material model accounting for the composite behavior of the layers, or could be a single material for filtering and take-off.")
    Layers: list[Layer] = Field(default_factory=list, description='The material layers which compose the surface property listed from top surface to bottom.')
    PanelType: Structure_oM_PanelType = Field(default=Structure_oM_PanelType.Slab, description='Defines what type of element this property will be used. Used by some analysis packages.')
