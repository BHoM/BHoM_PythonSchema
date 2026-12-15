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
from BH.oM.Dimensional.IElementM import IElementM
from BH.oM.LifeCycleAssessment.LifeCycleAssessmentScope import LifeCycleAssessmentScope
from bhom_schema._support import Polymorphic


class ProjectLifeCycleAssessment(BHoMObject):
    """Project LCA can be used to collect all objects used in an evaluation along with the project's specific metatdata for tracking within a user-specified database."""
    LCAScope: LifeCycleAssessmentScope = Field(default_factory=lambda: LifeCycleAssessmentScope(), description='LCA Scope metadata designed to help differentiate between project specifications.')
    Elements: list[Polymorphic[IElementM]] | None = Field(default=None, description='A collection of elements you wish to include in the project LCA.')
