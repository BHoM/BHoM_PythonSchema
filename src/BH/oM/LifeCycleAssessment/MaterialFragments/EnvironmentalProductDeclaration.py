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
from BH.oM.LifeCycleAssessment.EPDType import EPDType
from BH.oM.LifeCycleAssessment.MaterialFragments.IEnvironmentalFactorsProvider import IEnvironmentalFactorsProvider
from BH.oM.LifeCycleAssessment.MaterialFragments.IEnvironmentalMetric import IEnvironmentalMetric
from BH.oM.LifeCycleAssessment.QuantityType import QuantityType as LifeCycleAssessment_oM_QuantityType
from bhom_schema._support import Polymorphic


class EnvironmentalProductDeclaration(BHoMObject, IEnvironmentalFactorsProvider):
    """An Environmental Product Declaration or EPD is an independently verified and registered document that communicates transparent and comparable information about the life-cycle environmental impact of products in a credible way. 
    More information can be found on the Environdec website (environdec.com/all-about-epds0/all-about-epds.) 
    All EPDs within the BHoM have been provided for general use and are updated as frequently as possible, but by using any supplied EPDs you assume all responsibility for the data used on any applications. 
    For additional comments, questions, or feature requests, please visit the LifeCycleAssessment_Toolkit at github.com/BHoM/LifeCycleAssessment_Toolkit."""
    Type: EPDType = Field(default=EPDType.Product, description='The Type of Environmental Product Declaration.')
    EnvironmentalMetrics: list[Polymorphic[IEnvironmentalMetric]] = Field(default_factory=list, description='An Environmental Module Factors contains EnvironmentalFactors of a particular quantity for one or more modules. These factors are used in all LCA calculations.')
    QuantityType: LifeCycleAssessment_oM_QuantityType = Field(default=LifeCycleAssessment_oM_QuantityType.Undefined, description='Note that any EPD that does not contain this parameter will not be evaluated. \nThis metric is based on the declared unit of the reference EPD, i.e. a declared unit of kg refers to QuantityType of mass, a declared unit of m3 refers to a QuantityType of volume, etc. \nAll data should be normalized to metric declared units before integration in the BHoM. \nThe quantity type is a key metric for evaluation methods to function. \nThis property determines how the material is to be evaluated, based on Mass, Volume, Area, Item, or Length.')
