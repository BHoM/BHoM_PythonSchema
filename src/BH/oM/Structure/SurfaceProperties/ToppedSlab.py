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
from BH.oM.Structure.MaterialFragments.IMaterialFragment import IMaterialFragment
from BH.oM.Structure.SurfaceProperties.ISurfaceProperty import ISurfaceProperty
from BH.oM.Structure.SurfaceProperties.PanelType import PanelType as Structure_oM_PanelType
from bhom_schema._support import Polymorphic, Quantity


class ToppedSlab(BHoMObject, ISurfaceProperty):
    """Property for 2D analytical elements, made up of a slab property with concrete topping."""
    Name: str | None = Field(default=None, description='A unique Name is required for some structural packages to create and identify the object.')
    BaseProperty: Polymorphic[ISurfaceProperty] | None = Field(default=None, description='Base property which is being topped.')
    ToppingThickness: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Thickness of the topping added on top of the base surface property.')
    Material: Polymorphic[IMaterialFragment] | None = Field(default=None, description='Material for the topping of the slab.')
    PanelType: Structure_oM_PanelType = Field(default=Structure_oM_PanelType.Slab, description='Defines what type of element this property will be used. Used by some analysis packages.')
