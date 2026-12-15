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
from BH.oM.Structure.MaterialFragments.ITimber import ITimber
from bhom_schema._support import Quantity


class Timber(BHoMObject, ITimber):
    """Structural timber material to be used on structural elements and properties or as a fragment of the physical material."""
    Name: str | None = Field(default=None, description='Name. A unique name is required for some structural packages to create and identify the object.')
    DensityCharacteristic: Annotated[float, Quantity('Density', 'kg/m³')] = Field(default=0.0, description='Characteristic Density. Used to calculate other mechanical properties (not mass). Called G (specific gravity) in American codes, p_k in Eurocode.')
    Density: Annotated[float, Quantity('Density', 'kg/m³')] = Field(default=0.0, description='Mean Density. Used to calculate mass. Called p_mean in Eurocode.')
    DampingRatio: Annotated[float, Quantity('Ratio', '-')] = Field(default=0.0, description='Dynamic Damping Ratio. Ratio between actual damping and critical damping.')
    YoungsModulus: Annotated[Vector | None, Quantity('YoungsModulus', 'Pa')] = Field(default=None, description='Characteristic Modulus Of Elasticity of the material. Ratio between stress and strain in all directions. Vector components made up of: X - Parallel, E_0,k in Eurocode; Y - Perpendicular, E_90,k in Eurocode; Z - Perpendicular, E_90,k in Eurocode.')
    YoungsModulusMean: Annotated[Vector | None, Quantity('YoungsModulus', 'Pa')] = Field(default=None, description='Mean Modulus Of Elasticity of the material. Ratio between stress and strain in all directions. Vector components made up of: X - Parallel, E_0,mean in Eurocode; Y - Perpendicular, E_90,mean in Eurocode; Z - Perpendicular, E_90,mean in Eurocode.')
    PoissonsRatio: Annotated[Vector | None, Quantity('Ratio', '-')] = Field(default=None, description="Poisson's Ratio. Ratio between axial and transverse strain. Typically take as 0.4 in all directions, though value varies depending on timber species. Vector components made up of: X - Parallel; Y - Perpendicular; Z - Perpendicular.")
    ThermalExpansionCoeff: Annotated[Vector | None, Quantity('ThermalExpansionCoefficient', '1/K')] = Field(default=None, description='Thermal Expansion Coefficeint. Strain induced in the material per unit change of temperature. Typically take as 5x10^-6 in all directions, though value varies depending on timber species. Vector components made up of: X - Parallel; Y - Perpendicular; Z - Perpendicular.')
    ShearModulus: Annotated[Vector | None, Quantity('ShearModulus', 'Pa')] = Field(default=None, description='Characterstic Shear Modulus or Modulus of Rigidity. Ratio between shear stress and shear strain. Vector components made up of: X - Parallel, G_k in Eurocode; Y - Parallel, G_k in Eurocode; Z - Perpendicular, G_r,05 in Eurocode.')
    ShearModulusMean: Annotated[Vector | None, Quantity('ShearModulus', 'Pa')] = Field(default=None, description='Mean Shear Modulus or Modulus of Rigidity. Ratio between shear stress and shear strain. Vector components made up of: X - Parallel, G_mean in Eurocode; Y - Parallel, G_mean in Eurocode; Z - Perpendicular, G_r,mean in Eurocode.')
    BendingStrength: Annotated[float, Quantity('Stress', 'Pa')] = Field(default=0.0, description='Bending Strength. Tension stress parallel to the grain at failure in bending as calculated from beam equations. Called F_b in American codes, f_mk in Eurocode.')
    TensionParallelStrength: Annotated[float, Quantity('Stress', 'Pa')] = Field(default=0.0, description='Tension Parallel Strength. Tension stress parallel to the grain at failure in net tension. Called F_t∥ in American codes, f_t0k in Eurocode.')
    TensionPerpendicularStrength: Annotated[float, Quantity('Stress', 'Pa')] = Field(default=0.0, description='Tension Perpendicular Strength. Tension stress perpendicular to the grain at failure in net tension. Called F_t⟂ in American codes, f_t90k in Eurocode.')
    CompressionParallelStrength: Annotated[float, Quantity('Stress', 'Pa')] = Field(default=0.0, description='Compression Parallel Strength. Compression stress parallel to the grain at failure in net compression. Called F_c∥ in American codes, f_c0k in Eurocode.')
    CompressionPerpendicularStrength: Annotated[float, Quantity('Stress', 'Pa')] = Field(default=0.0, description='Compression Perpendicular Strength. Compression stress perpendicular to the grain at failure in net compression. Called F_c⟂ in American codes, f_c90k in Eurocode.')
    ShearStrength: Annotated[float, Quantity('Stress', 'Pa')] = Field(default=0.0, description='Shear Strength. Shear stress parallel to the grain at failure in net shear, i.e. shear relevant to beam bending. Called F_v in American codes, f_vk in Eurocode.')
    RollingShearStrength: Annotated[float, Quantity('Stress', 'Pa')] = Field(default=0.0, description='Rolling Shear Strength. Shear stress perpendicular to the grain at failure in net shear. Called F_s in American codes, F_rk in Eurocode.')
