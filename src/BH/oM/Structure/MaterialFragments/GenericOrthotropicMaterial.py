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
from BH.oM.Geometry.Vector import Vector
from BH.oM.Structure.MaterialFragments.IOrthotropic import IOrthotropic
from bhom_schema._support import Quantity


class GenericOrthotropicMaterial(BHoMObject, IOrthotropic):
    """Generic orthotropic material to be used for orthotropic materials not yet explicitly supported."""
    Name: str | None = Field(default=None, description='A unique Name is required for some structural packages to create and identify the object.')
    Density: Annotated[float, Quantity('Density', 'kg/m³')] = 0.0
    DampingRatio: Annotated[float, Quantity('Ratio', '-')] = Field(default=0.0, description='Dynamic damping ratio, expressed as a ratio between actual damping and critical damping. For structures, typically taken as 0.02 (i.e. 2%).')
    YoungsModulus: Annotated[Vector | None, Quantity('YoungsModulus', 'Pa')] = Field(default=None, description='Modulus of elasticity of the material. Ratio between axial stress and axial strain.')
    PoissonsRatio: Annotated[Vector | None, Quantity('Ratio', '-')] = Field(default=None, description='Ratio between axial and transverse strain.')
    ThermalExpansionCoeff: Annotated[Vector | None, Quantity('ThermalExpansionCoefficient', '1/K')] = Field(default=None, description='The strain induced in the material per unit change of temperature.')
    ShearModulus: Annotated[Vector | None, Quantity('ShearModulus', 'Pa')] = Field(default=None, description='The shear modulus or modulus of rigidity. Defined as the ratio between shear stress and shear strain.')
