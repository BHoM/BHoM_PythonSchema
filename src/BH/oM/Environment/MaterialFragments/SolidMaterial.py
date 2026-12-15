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
from BH.oM.Environment.MaterialFragments.IEnvironmentMaterial import IEnvironmentMaterial
from BH.oM.Environment.MaterialFragments.Roughness import Roughness as Environment_oM_Roughness


class SolidMaterial(BHoMObject, IEnvironmentMaterial):
    """Fragment containing solid material properties related to material"""
    Density: float = 0.0
    Conductivity: float = 0.0
    SpecificHeat: float = 0.0
    VapourResistivity: float = 0.0
    Description: str = ''
    Roughness: Environment_oM_Roughness = Field(default=Environment_oM_Roughness.Undefined, description='Required for some calculations, such as determining the convective heat transfer coefficient. Use Roughness enum')
    Refraction: float = 0.0
    SolarReflectanceExternal: float = 0.0
    SolarReflectanceInternal: float = 0.0
    SolarTransmittance: float = 0.0
    LightReflectanceExternal: float = 0.0
    LightReflectanceInternal: float = 0.0
    LightTransmittance: float = 0.0
    EmissivityExternal: float = 0.0
    EmissivityInternal: float = 0.0
    Specularity: float = 0.0
    TransmittedDiffusivity: float = 0.0
    TransmittedSpecularity: float = 0.0
    IgnoreInUValueCalculation: bool = Field(default=False, description='Define whether or not this material should be ignored in any uValue calculations')
