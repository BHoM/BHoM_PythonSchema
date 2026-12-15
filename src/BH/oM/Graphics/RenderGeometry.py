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

from BH.oM.Geometry.IGeometry import IGeometry
from BH.oM.Graphics.IRender import IRender
from BH.oM.Graphics.Texture import Texture
from bhom_schema._support import Color, Polymorphic, SchemaModel


class RenderGeometry(SchemaModel, IRender):
    """Render geometry with a specific colour."""
    Geometry: Polymorphic[IGeometry] | None = Field(default=None, description='A geometry (or many geometry objects collected into a single `CompositeGeometry` object).')
    Colour: Color = Field(default_factory=lambda: Color(A=80, R=255, G=41, B=105), description='Colour used to render the edges of the Geometry. If texture is not set, this colour will also be used to render any meshes and surfaces of the Geometry. Default is BHoM Coral with a subtle transparency (Color.FromArgb(80, 255, 41, 105)).')
    SurfaceColour: Texture | None = Field(default=None, description='Optional texture or colour to be used for mesh and surface geometry. If null, the colour will be used for mesh and surface rendering instead.')
    EdgeThickness: int = Field(default=1, description='The thickness of the curve. Should be a value greater or equal to 1.')
