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

from collections.abc import Callable
from typing import Any

from pydantic import Field
from pydantic.json_schema import SkipJsonSchema

from BH.oM.Base.BaseComparisonConfig import BaseComparisonConfig
from BH.oM.Base.ComparisonConfig import ComparisonConfig as BHoM_ComparisonConfig
from BH.oM.Base.IObject import IObject
from bhom_schema._support import Polymorphic, SchemaModel


class DiffingConfig(SchemaModel, IObject):
    """General configurations for the Diffing process, including settings for the Hash computation."""
    ComparisonConfig: Polymorphic[BaseComparisonConfig] = Field(default_factory=lambda: BHoM_ComparisonConfig(), description='Settings to determine the uniqueness of an Object.')
    EnablePropertyDiffing: bool = Field(default=True, description='Enables the property-level diffing: differences in object properties are stored in the `ModifiedPropsPerObject` dictionary of the Diff object.\nWARNING: may be slow.\nFor large object collections, if you are not interested in what properties changed, you can turn this to false to speed up.')
    IncludeUnchangedObjects: bool = Field(default=True, description='If enabled, the Diff includes also the objects that did not change (`Unchanged`).\nWhen dealing with very large sets, you can keep this on `false` to improve performance: the UnchangedObjects can be derived from the original set, minus the Deleted and Modified objects.')
    AllowDuplicateIDs: bool = Field(default=False, description='By default, duplicate IDs are not allowed and Diffing will not consider them. If you want to be able to specify duplicate IDs, set this to true.')
    CustomObjectDifferencesComparers: list[SkipJsonSchema[Callable[..., Any]]] = Field(default_factory=list, description='List of Delegate functions that can be assigned to customise the ObjectDifferences computation of the Diffing.The method delegate must have three inputs: the past_object, the following_object, and a BaseComparisonConfig; it must return a List<PropertyDifference>.The Differences found in the ObjectDifferences object will be added to any other difference found between the two objects.For this reason, make sure that you also set relevant PropertyExceptions in your ComparisonConfig to avoid finding duplicate Differences.See RevitDiffing for an example usage.')
