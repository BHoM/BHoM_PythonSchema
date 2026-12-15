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

from typing import Any

from pydantic import Field

from BH.oM.Base.IImmutable import IImmutable
from BH.oM.Diffing.DiffingConfig import DiffingConfig as Diffing_oM_DiffingConfig
from BH.oM.Diffing.ObjectDifferences import ObjectDifferences
from bhom_schema._support import SchemaModel


class Diff(SchemaModel, IImmutable):
    """Represents the differences between two sets of objects."""
    AddedObjects: list[Any] = Field(description='Objects present in the second set that are not present in the first set.')
    RemovedObjects: list[Any] = Field(description='Objects not present in the second set that were present in the first set.')
    ModifiedObjects: list[Any] = Field(description='Objects that are recognised as present both in the first set and the second set, but that have some property that is different.\nThe rules that were used to recognise modification are in the `DiffingConfig.ComparisonConfig`.')
    UnchangedObjects: list[Any] = Field(description='Objects that are recognised as the same in the first and second set.')
    ModifiedObjectsDifferences: list[ObjectDifferences]
    DiffingConfig: Diffing_oM_DiffingConfig = Field(description='Default diffing settings for this Stream. Hashes of objects contained in this stream will be computed based on these configs.')
