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
from BH.oM.LifeCycleAssessment.MaterialFragments.IEnvironmentalFactor import IEnvironmentalFactor
from bhom_schema._support import Polymorphic, Quantity


class PreConstructionDemolition(BHoMObject):
    """A class defining the environmental impacts associated with the demolition of existing buildings prior to construction of a new building."""
    EnvironmentalFactors: list[Polymorphic[IEnvironmentalFactor]] = Field(default_factory=list, description='List of environmental factors associated with the demolition process. The default values are indicative only and should be replaced with project specific data where available. All factors stated per unit area.')
    DemolishedFloorArea: Annotated[float, Quantity('Area', 'm²')] = Field(default=0.0, description='The area of floor that is demolished prior to construction of the new building. This is used to scale the environmental factors above.')
