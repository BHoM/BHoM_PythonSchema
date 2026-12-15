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
from BH.oM.Graphics.Enums.GradientCenteringOptions import GradientCenteringOptions as Graphics_oM_GradientCenteringOptions
from BH.oM.Graphics.IGradient import IGradient
from bhom_schema._support import Polymorphic


class GradientOptions(BHoMObject):
    """Defines options for range and centering for a Gradient."""
    Name: str = Field(default='', description='Name of the GradientOption. Will be displayed for Gradient legends.')
    Gradient: Polymorphic[IGradient] | None = Field(default=None, description='The Gradient to colour by.')
    LowerBound: float = Field(default=float('nan'), description='The lower bound of the Gradient. Leave empty to allow other methods to set automatically.')
    UpperBound: float = Field(default=float('nan'), description='The upper bound of the Gradient. Leave empty to allow other methods to set automatically.')
    GradientCenteringOptions: Graphics_oM_GradientCenteringOptions = Field(default=Graphics_oM_GradientCenteringOptions.None_, description='A GradientCenteringOptions enum to set centering options. Defaults to no centering.')
