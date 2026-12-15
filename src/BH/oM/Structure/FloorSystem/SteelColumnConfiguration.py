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
from BH.oM.Physical.Materials.Material import Material
from BH.oM.Structure.FloorSystem.IColumnConfiguration_1 import IColumnConfiguration_1
from BH.oM.Structure.SectionProperties.SteelSection import SteelSection
from bhom_schema._support import Quantity


class SteelColumnConfiguration(BHoMObject, IColumnConfiguration_1[SteelSection]):
    """Steel column required to support a given number of stories at a given floor height, including the intumescent paint applied for fire protection."""
    ColumnSection: SteelSection | None = Field(default=None, description='Section of the column required for this configuration.')
    FloorHeight: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Floor-to-floor height that the column configuration is designed for.')
    NumberOfStories: int = Field(default=0, description='Number of stories supported by the column in this configuration.')
    IntumescentPaintThickness: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Thickness of intumescent paint covering exposed steelwork. Allowance used for when computing takeoffs of the configuration.')
    IntumescentPaintMaterial: Material | None = Field(default=None, description='Material of the intumescent paint. Used when computing material takeoffs of the configuration.')
