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

from BH.oM.LifeCycleAssessment.Module import Module
from BH.oM.LifeCycleAssessment.ObjectCategory import ObjectCategory
from BH.oM.LifeCycleAssessment.Results.IElementResult_1 import IElementResult_1
from BH.oM.LifeCycleAssessment.Results.MaterialResult import MaterialResult
from BH.oM.LifeCycleAssessment.ScopeType import ScopeType
from bhom_schema._support import Polymorphic, SchemaModel


class ElementResult_1[T: Polymorphic[MaterialResult]](SchemaModel, IElementResult_1[T]):
    ObjectId: Any = Field(description='Id of the BHoMObject that this result belongs to.')
    Scope: ScopeType = Field(description='Scope the object this result was generated from belongs to, e.g. Foundation or Facade')
    Category: ObjectCategory = Field(description='Category of the object this result was generated from, e.g. Beam or Wall')
    MaterialResults: list[T] = Field(description='Result breakdown per material type.')
    Indicators: dict[Module, float] = Field(description='Resulting indicators per evaluated module.')
