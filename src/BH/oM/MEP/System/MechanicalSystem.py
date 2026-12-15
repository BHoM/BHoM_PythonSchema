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
from BH.oM.MEP.Enums.FluidType import FluidType as MEP_oM_FluidType
from BH.oM.MEP.System.ISystemType import ISystemType


class MechanicalSystem(BHoMObject, ISystemType):
    """Mechanical systems are qualified by their ability to convey air, water, etc to a building/room/area"""
    FluidType: MEP_oM_FluidType = Field(default=MEP_oM_FluidType.Undefined, description='Fluid type that flows throughout the specified flow objects.')
    FluidTemperature: float = Field(default=0.0, description='The mean temperature of the fluid within the mechanical system (degrees Celsius).')
    FluidViscosity: float = Field(default=0.0, description='The viscosity of the fluid is the measure of its resistance to flow.')
    FluidDensity: float = Field(default=0.0, description='The mass per unit volume of the fluid within the mechanical system.')
