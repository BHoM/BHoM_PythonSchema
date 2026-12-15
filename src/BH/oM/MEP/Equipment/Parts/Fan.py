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
from BH.oM.MEP.Equipment.Parts.IPart import IPart


class Fan(BHoMObject, IPart):
    """Fans are devices that create a current of air (used for ventilation and cooling) by rotating blades"""
    FlowRate: float = Field(default=0.0, description='Flow Rate denotes the amount of air that is drawn across the fan, measured in m3/s')
    ExternalStaticPressure: float = Field(default=0.0, description='External static pressure denotes the resistance within the system that the fan has to overcome from filters, grilles, coils, etc')
    Speed: float = Field(default=0.0, description='Speed denotes the rotational speed of the fan blades')
    DriveType: str = Field(default='', description='Drive type denotes the drive type as either direct or belt')
    SpeedControl: str = Field(default='', description='A device for controlling the fan speed.')
    BrakeHorsePower: float = 0.0
    HorsePower: float = 0.0
    Efficiency: float = Field(default=0.0, description='Efficiency denotes the ratio between the power transferred to airflow produced by the fan and the power used by the fan')
