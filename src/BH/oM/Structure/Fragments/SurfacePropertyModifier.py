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

from BH.oM.Base.IFragment import IFragment
from bhom_schema._support import Quantity, SchemaModel


class SurfacePropertyModifier(SchemaModel, IFragment):
    """Sets modifiers to a SurfaceProperty. The modifiers are used to scale one or more of the property constants for analysis. Constants are multiplied with the modifiers, hence a modifier value of 1 means no change."""
    FXX: Annotated[float, Quantity('Ratio', '-')] = Field(default=1.0, description='Modifier of the axial stiffness along the local x-axis. Value of the SurfaceProperty is multiplied by this value, hence 1 means no scaling applied.')
    FYY: Annotated[float, Quantity('Ratio', '-')] = Field(default=1.0, description='Modifier of the axial stiffness along the local y-axis. Value of the SurfaceProperty is multiplied by this value, hence 1 means no scaling applied.')
    FXY: Annotated[float, Quantity('Ratio', '-')] = Field(default=1.0, description='Modifier of the the in-plane shear. Value of the SurfaceProperty is multiplied by this value, hence 1 means no scaling applied.')
    MXX: Annotated[float, Quantity('Ratio', '-')] = Field(default=1.0, description='Modifier of the bending stiffness about the local x-axis. Value of the SurfaceProperty is multiplied by this value, hence 1 means no scaling applied.')
    MYY: Annotated[float, Quantity('Ratio', '-')] = Field(default=1.0, description='Modifier of the bending stiffness about the local y-axis. Value of the SurfaceProperty is multiplied by this value, hence 1 means no scaling applied.')
    MXY: Annotated[float, Quantity('Ratio', '-')] = Field(default=1.0, description='Modifier of the in-plane twist stiffness. Value of the SurfaceProperty is multiplied by this value, hence 1 means no scaling applied.')
    VXZ: Annotated[float, Quantity('Ratio', '-')] = Field(default=1.0, description='Modifier of the xz-out of plane shear stiffness. Value of the SurfaceProperty is multiplied by this value, hence 1 means no scaling applied.')
    VYZ: Annotated[float, Quantity('Ratio', '-')] = Field(default=1.0, description='Modifier of the yz-out of plane shear stiffness. Value of the SurfaceProperty is multiplied by this value, hence 1 means no scaling applied.')
    Mass: Annotated[float, Quantity('Ratio', '-')] = Field(default=1.0, description='Modifier of the mass. Value of the SurfaceProperty is multiplied by this value, hence 1 means no scaling applied.')
    Weight: Annotated[float, Quantity('Ratio', '-')] = Field(default=1.0, description='Modifier of the weight. Value of the SurfaceProperty is multiplied by this value, hence 1 means no scaling applied.')
