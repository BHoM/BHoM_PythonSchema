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

from BH.oM.Verification.Conditions.IValueSource import IValueSource
from bhom_schema._support import SchemaModel


class PropertyValueSource(SchemaModel, IValueSource):
    """Object pointing at a property as the source of a value to extract."""
    PropertyName: str = Field(default='', description='Name of the property to get the value from. If the property under given name is not found, other sources are also searched:\n- CustomData for key matching PropertyName (only for IBHoMObjects)\n- Fragment with type name matching PropertyName (only for IBHoMObjects)\n- Parameterless extension method with name matching PropertyName')
