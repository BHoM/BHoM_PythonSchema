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
from BH.oM.Structure.IProperty import IProperty


class LinkConstraint(BHoMObject, IProperty):
    """Defines the rigid connectivity between a primary and set of secondary nodes."""
    Name: str | None = Field(default=None, description='A unique Name is required for some structural packages to create and identify the object.')
    XtoX: bool = Field(default=False, description='True defines a rigid connectivity between primary and secondary nodes for translations along the X-axis, i.e. true prohibits relative translation along the X-axis between primary and secondary nodes.')
    YtoY: bool = Field(default=False, description='True defines a rigid connectivity between primary and secondary nodes for translations along the Y-axis, i.e. true prohibits relative translation along the Y-axis between primary and secondary nodes.')
    ZtoZ: bool = Field(default=False, description='True defines a rigid connectivity between primary and secondary nodes for translations along the Z-axis, i.e. true prohibits relative translation along the Z-axis between primary and secondary nodes.')
    XtoYY: bool = Field(default=False, description='True means that a X-translation imposes a rigid Y-axis rotation.')
    XtoZZ: bool = Field(default=False, description='True means that a X-translation imposes a rigid Z-axis rotation.')
    YtoXX: bool = Field(default=False, description='True means that a Y-translation imposes a rigid X-axis rotation.')
    YtoZZ: bool = Field(default=False, description='True means that a Y-translation imposes a rigid Z-axis rotation.')
    ZtoXX: bool = Field(default=False, description='True means that a Z-translation imposes a rigid X-axis rotation.')
    ZtoYY: bool = Field(default=False, description='True means that a Z-translation imposes a rigid Y-axis rotation.')
    XXtoXX: bool = Field(default=False, description='True defines a rigid connectivity between primary and secondary nodes for rotations about the X-axis, i.e. true prohibits relative rotation about the X-axis between primary and secondary nodes.')
    YYtoYY: bool = Field(default=False, description='True defines a rigid connectivity between primary and secondary nodes for rotations about the Y-axis, i.e. true prohibits relative rotation about the Y-axis between primary and secondary nodes.')
    ZZtoZZ: bool = Field(default=False, description='True defines a rigid connectivity between primary and secondary nodes for rotations about the Z-axis, i.e. true prohibits relative rotation about the Z-axis between primary and secondary nodes.')
