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
from BH.oM.Dimensional.IElement0D import IElement0D
from BH.oM.Geometry.Basis import Basis
from BH.oM.Geometry.Point import Point
from BH.oM.Lighting.Elements.LuminaireType import LuminaireType as Lighting_oM_LuminaireType


class Luminaire(BHoMObject, IElement0D):
    Position: Point | None = Field(default=None, description='Position of the Luminaire in global Cartesian 3D space.')
    Type: str = Field(default='', description='The type of the Luminaire (e.g. recessed cove, task lighting, etc)')
    Orientation: Basis = Field(description='The direction that the Luminaire is oriented towards.')
    LuminaireType: Lighting_oM_LuminaireType = Field(default_factory=lambda: Lighting_oM_LuminaireType(), description='The Luminaire Type applied to the Luminaire.')
