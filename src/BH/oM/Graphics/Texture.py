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
from bhom_schema._support import Color


class Texture(BHoMObject):
    """Texture material for rendering of geometry."""
    Name: str = Field(default='', description='Name of the Texture')
    Diffuse: Color = Field(default_factory=lambda: Color(A=255, R=255, G=41, B=105), description='The governing colour of the texture. The colour under direct illumination in white light. Alpha channel is generally ignored. Default is BHoM Coral (Color.FromArgb(255, 255, 41, 105)).')
    Ambient: Color = Field(default_factory=lambda: Color(A=255, R=128, G=128, B=128), description='The colour under ambient lighting conditions. Alpha channel is generally ignored. Default is Gray.')
    Specular: Color = Field(default_factory=lambda: Color(A=255, R=255, G=255, B=255), description='Controls shine and highlights. Alpha channel is generally ignored. Default is White.')
    Emission: Color = Field(default_factory=lambda: Color(A=255, R=77, G=12, B=32), description='Self-illumination colour. Alpha channel is generally ignored. Default is a darker BHoM Coral (Color.FromArgb(255, 77, 12, 32))')
    Transparency: float = Field(default=0.0, description='Level of transparency of the material. Should be a value between 0 and 1, where 0.0 is opaque and 1.0 is transparent. Defaults to fully opaque.')
    Shine: float = Field(default=0.5, description='Shine factor of the material. Should be a value between 0 and 1, where 0 is no shine and 1 is full shine.')
    BitmapTexture: str = Field(default='', description='Optional file path to a image file to use as bitmap texture for the material.')
