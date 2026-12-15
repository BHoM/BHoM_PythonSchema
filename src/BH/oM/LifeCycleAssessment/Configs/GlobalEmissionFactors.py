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
from BH.oM.LifeCycleAssessment.MaterialFragments.Construction.ConstructionActivities import ConstructionActivities as LifeCycleAssessment_oM_ConstructionActivities
from BH.oM.LifeCycleAssessment.MaterialFragments.Construction.PreConstructionDemolition import PreConstructionDemolition as LifeCycleAssessment_oM_PreConstructionDemolition
from bhom_schema._support import Quantity


class GlobalEmissionFactors(BHoMObject, IEvaluationConfig):
    PreConstructionDemolition: LifeCycleAssessment_oM_PreConstructionDemolition | None = Field(default=None, description='The demolition activities associated with the pre-construction process, which will increase the emissions associated with the construction phase of the building lifecycle. The impact on the final element will be scaled according to its part of the total mass of the building.')
    ConstructionActivities: LifeCycleAssessment_oM_ConstructionActivities | None = Field(default=None, description='The construction activities associated with the construction process, which will increase the emissions associated with the construction phase of the building lifecycle. The impact on the final element will be scaled according to its part of the total mass of the building.')
    TotalBuildingMass: Annotated[float, Quantity('Mass', 'kg')] = Field(default=0.0, description='The total mass of the building. When evaluating an element, its part impact for pre-construction demolition as well as site activities will be scaled by this factor.')
    StructuresOnlyMass: bool = Field(default=False, description='Boolean that indicates if the provided mass is only the mass of the structure (true) or the total mass of the building including non-structural elements (false). This is relevant for scaling the pre-construction demolition and construction activities emissions which are provided per unit area.')
