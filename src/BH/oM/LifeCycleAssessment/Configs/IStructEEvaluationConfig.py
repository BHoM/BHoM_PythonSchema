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
from BH.oM.LifeCycleAssessment.Configs.IEvaluationConfig import IEvaluationConfig
from bhom_schema._support import Quantity


class IStructEEvaluationConfig(BHoMObject, IEvaluationConfig):
    """Config for evaluation of climate change metrics using methodology from IStructE."""
    ProjectCost: float = Field(default=0.0, description='Total cost of the project.')
    FloorArea: Annotated[float, Quantity('Area', 'm²')] = Field(default=0.0, description='Total floor area for the project.')
    TotalWeight: Annotated[float, Quantity('Mass', 'kg')] = Field(default=0.0, description='Total mass for the project.')
    A5CarbonFactor: Annotated[float, Quantity('ClimateChangePerQuantity', 'kg CO2 eq per unit')] = Field(default=0.007, description='Carbon factor for installation for the project. Gives an additional factor based on project cost and element weight.')
    C1CarbonFactor: Annotated[float, Quantity('ClimateChangePerQuantity', 'kg CO2 eq per unit')] = Field(default=3.4, description='Carbon factor for De-construction Demolition for the project. C1 for each element is computed based on this value and total floor area times elements proportional weight to the total.')
