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

from typing import Annotated, Any

from pydantic import Field

from BH.oM.Base.IObject import IObject
from BH.oM.Matter.Options.DensityExtractionType import DensityExtractionType
from bhom_schema._support import Quantity, SchemaModel


class DensityExtractionOptions(SchemaModel, IObject):
    """Settings for extraction of Density from a List of IDensityProviders."""
    Type: Any | None = Field(default=None, description='A specific type of IDensityProvider to limit the search to. If null all IDensityProviders on the material are considered.\nErrors will be raised if the type provided is not a IDensityProvider type.')
    AllowFallbackIfNoType: bool = Field(default=False, description='If true, and material does not contain a IDensityProvider of the specified type, DensityExtraction falls back to look for other densities. If false and material does not contain the type DensityExtraction exits.')
    ExtractionType: DensityExtractionType = DensityExtractionType.AllMatching
    EqualTolerance: Annotated[float, Quantity('Ratio', '-')] = Field(default=0.001, description='The ratio tolerance for considering the value of the densities as equal. Density values are deemed equal if (max - min / mean) is smaller than this value, where mean = (max + min)/2, i.e. a tolerance of 0.01 means an allowable difference of 1% normalised to the mean value of found densities.')
    IgnoreZeroValues: bool = Field(default=True, description='Ignores densities of 0 if true when computing average or checking for equality.')
    ZeroTolerance: float = Field(default=1e-06, description='Threshold for density values to be seen as 0.')
