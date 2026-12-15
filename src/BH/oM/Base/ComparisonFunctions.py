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

from BH.oM.Base.IObject import IObject
from bhom_schema._support import SchemaModel


class ComparisonFunctions(SchemaModel, IObject):
    """Additional functions that can be specified as delegates and that will be executed while determining the uniqueness of an object, i.e. when comparing and when computing the object Hash."""
    PropertyFullNameModifier: SkipJsonSchema[Callable[..., Any]] | None = Field(default=None, description="This function is executed every time a 'property full name' is considered, and it modifies it.\nA `property full name` is the full property path, e.g. for a property named `Position`, the full name could be `BH.oM.Structure.Elements.Node.Position` or `BH.oM.Structure.Elements.Bar.StartNode.Position`, etc., depending on the object being considered.\nFirst parameter (`string`): property full name. Second parameter (`object`): the object holding this property. Return value (`string`): the modified property name.\nExample of property path: if interested in the property `Position`, the property path can be specified as `BH.oM.Structure.Elements.Node.Position` or `BH.oM.Structure.Elements.Bar.StartNode.Position`, etc., depending on the object being considered, or simply as `Position` if any property named as such is to be matched.")
    PropertyFullNameFilter: SkipJsonSchema[Callable[..., Any]] | None = Field(default=None, description="A filter function on each 'property full name' being considered during comparison.\nA `property full name` is the full property path, e.g. for a property named `Position`, the full name could be `BH.oM.Structure.Elements.Node.Position` or `BH.oM.Structure.Elements.Bar.StartNode.Position`, etc., depending on the object being considered.\nIf the Func returns true, the property is skipped (not considered when comparing or computing the Hash).\nFirst parameter (`string`): property full name. Second parameter (`object`): the object holding this property. Return value (`bool`): true if the property is to be skipped, false otherwise.")
    CustomDataKeyFilter: SkipJsonSchema[Callable[..., Any]] | None = Field(default=None, description='A filter function on CustomData keys. If the Func returns true, the key is skipped (not considered when comparing or computing the Hash).\nFirst parameter (`string`): Custom Data key. Second parameter (`object`): the CustomData dictionary. Return value (`bool`): true if the key is to be skipped, false otherwise.')
    PropertyDisplayNameModifier: SkipJsonSchema[Callable[..., Any]] | None = Field(default=None, description="This function is executed before a 'property full name' is returned as a difference, and it modifies it.\nA `property full name` is the full property path, e.g. for a property named `Position`, the full name could be `BH.oM.Structure.Elements.Node.Position` or `BH.oM.Structure.Elements.Bar.StartNode.Position`, etc., depending on the object being considered.\nFirst parameter (`string`): property full name. Second parameter (`object`): the object holding this property. Return value (`string`): the modified property name.\nExample of property path: if interested in the property `Position`, the property path can be specified as `BH.oM.Structure.Elements.Node.Position` or `BH.oM.Structure.Elements.Bar.StartNode.Position`, etc., depending on the object being considered, or simply as `Position` if any property named as such is to be matched.")
