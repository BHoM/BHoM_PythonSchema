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
from BH.oM.Dimensional.IElement0D import IElement0D
from BH.oM.MEP.Enums.MechanicalEquipmentType import MechanicalEquipmentType as MEP_oM_MechanicalEquipmentType
from BH.oM.MEP.Equipment.IEquipment import IEquipment
from BH.oM.MEP.Equipment.Parts.IPart import IPart
from BH.oM.MEP.System.Node import Node
from bhom_schema._support import Polymorphic, Quantity


class MechanicalEquipment(BHoMObject, IElement0D, IEquipment):
    Location: Node = Field(default_factory=lambda: Node(), description='The point in space for the location of the object.')
    OrientationAngle: Annotated[float, Quantity('Angle', 'rad')] = Field(default=0.0, description='Controls the local plan orientation of the object.')
    MechanicalEquipmentType: MEP_oM_MechanicalEquipmentType = Field(default=MEP_oM_MechanicalEquipmentType.Undefined, description="A type which describes the mechanical equipment more specifically whether it's an air handling unit, fan coil unit, boiler or chiller.")
    Parts: list[Polymorphic[IPart]] = Field(default_factory=list, description='A collection of the parts (Air Handling Unit, Fans, Coils, Energy Wheel, Filters, Electrical Connectors) that make up the Air Handling Unit')
    FlowRate: Annotated[float, Quantity('VolumetricFlowRate', 'm³/s')] = Field(default=0.0, description='The primary volume of fluid being conveyed by the mechanical equipment per second (m3/s). For an air handling unit it would be the largest air volume (supply air for example.)')
    Power: float = Field(default=0.0, description='The power of the mechanical equipment described in kilowatts.')
