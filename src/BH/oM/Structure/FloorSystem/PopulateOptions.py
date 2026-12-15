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

from BH.oM.Base.IObject import IObject
from bhom_schema._support import Quantity, SchemaModel


class PopulateOptions(SchemaModel, IObject):
    """Options controlling how a floor design is populated as structural elements in space."""
    AtCenterLine: bool = Field(default=False, description='Output all objects in one plane, best for FE. Defaults to false; objects will be output at their physical elevations.')
    IncludeSGirder: bool = Field(default=True, description='Include south primary girder; true by default.')
    IncludeWGirder: bool = Field(default=True, description='Include west secondary girder; true by default.')
    IncludeNGirder: bool = Field(default=False, description='Include north primary girder; false by default.')
    IncludeEGirder: bool = Field(default=False, description='Include east secondary girder; false by default.')
    OffsetBarsFromConnectingElements: bool = Field(default=False, description='If true, bar centrelines are offset based on the element they are connecting to. For Primary beams, and secondary end beams, this relates to the column size. For other secondary beams, relates to thickness of Primary beams, and tertiary beams cutoff by secondary beams.')
    IncludeColumns: bool = Field(default=False, description='Include Columns; false by default.')
    NumberOfStories: int = Field(default=-1, description='The number of stories that the column data should be evaluated for. If a negative value is provided, the median configuration will be assumed ordered by number of stories.')
    FloorHeight: Annotated[float, Quantity('Length', 'm')] = Field(default=float('nan'), description='The height of a populated column. By default, the value on the picked column configuration will be used.')
