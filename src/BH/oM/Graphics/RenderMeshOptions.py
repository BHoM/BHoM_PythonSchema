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
from BH.oM.Graphics.RepresentationOptions import RepresentationOptions as Graphics_oM_RepresentationOptions


class RenderMeshOptions(BHoMObject):
    """Defines options for the Meshing of BHoM Objects."""
    RepresentationOptions: Graphics_oM_RepresentationOptions = Field(default_factory=lambda: Graphics_oM_RepresentationOptions(), description='Regulate how the Representation of the objects is computed.')
    Element1DRefinement: float = Field(default=1.0, description='Regulates the refinement of Pipe meshes for 1DElements, i.e. the number of faces of the Pipes.')
    Element2DRefinement: float = Field(default=1.0, description='Regulates the refinement of surface meshes for 2DElements.')
    CustomDataColorKey: str = Field(default='Colour', description="The key of the BHoMObjects' CustomData dictionary where colour information might be found.")
