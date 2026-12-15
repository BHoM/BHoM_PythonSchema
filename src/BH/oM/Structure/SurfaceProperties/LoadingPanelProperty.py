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
from BH.oM.Structure.SurfaceProperties.LoadPanelSupportConditions import LoadPanelSupportConditions
from bhom_schema._support import Polymorphic


class LoadingPanelProperty(BHoMObject, ISurfaceProperty):
    """Property for 2D analytical elements used to distribute load, without any structural stiffness."""
    Name: str | None = Field(default=None, description='A unique Name is required for some structural packages to create and identify the object.')
    LoadApplication: LoadPanelSupportConditions = Field(default=LoadPanelSupportConditions.AllSides, description='Load application enum defining to which edges the load should be distributed.')
    ReferenceEdge: int = Field(default=1, description='Used to define the direction of the load for when LoadApplication is not AllSides.')
    Material: Polymorphic[IMaterialFragment] | None = Field(default=None, description='Material of the property, redundant for most structural applications.')
