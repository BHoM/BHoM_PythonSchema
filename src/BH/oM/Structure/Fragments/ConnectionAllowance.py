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
from BH.oM.Structure.MaterialFragments.IMaterialFragment import IMaterialFragment
from bhom_schema._support import Polymorphic, Quantity, SchemaModel


class ConnectionAllowance(SchemaModel, IFragment):
    """The connection allowance of an element. Used when evaluating takeoffs to account for additional mass due to connections of the element."""
    Allowance: Annotated[float, Quantity('Ratio', '-')] = Field(default=0.0, description='Additional connection allowance expressed as a ratio of the mass of the element. For example, a value of 0.1 means a connection allowance equal to 10% of the mass of the element to which this fragment is applied.')
    Material: Polymorphic[IMaterialFragment] | None = Field(default=None, description='Optional material to be used for the connection. If null, the material of the element will be assumed.')
    Name: str = Field(default='', description='Optional name for the connection allowance. It will be assigned as the name of the takeoff material. If left empty, the name of the material (or the name of the material of the element) will be used instead.\nThis can be useful if one wants to differentiate between connection and element contributions in the takeoff.')
