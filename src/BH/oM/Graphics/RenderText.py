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

from BH.oM.Geometry.CoordinateSystem.Cartesian import Cartesian as Geometry_oM_Cartesian
from BH.oM.Graphics.IRender import IRender
from bhom_schema._support import Color, SchemaModel


class RenderText(SchemaModel, IRender):
    """Render text at a location and orientation in space with specified height, font and colour."""
    Text: str = Field(default='', description='The text to render.')
    Cartesian: Geometry_oM_Cartesian = Field(default_factory=lambda: Geometry_oM_Cartesian(), description='Cartesian to locate and orientate the text.')
    Height: float = Field(default=1.0, description='Height of the text. Default is 1. Units will be determined by the setting of the user interface that renders the text.')
    FontName: str = Field(default='Arial', description='Font used to render the text. Default is Arial.')
    Colour: Color = Field(default_factory=lambda: Color(A=80, R=255, G=41, B=105), description='Colour used to render the text. Default is BHoM Coral with a subtle transparency (Color.FromArgb(80, 255, 41, 105)).')
