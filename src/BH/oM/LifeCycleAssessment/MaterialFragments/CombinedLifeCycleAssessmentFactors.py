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
from BH.oM.LifeCycleAssessment.MaterialFragments.Construction.ConstructionWasteEmissions import ConstructionWasteEmissions
from BH.oM.LifeCycleAssessment.MaterialFragments.EndOfLife.WasteAndDisposalFactors import WasteAndDisposalFactors
from BH.oM.LifeCycleAssessment.MaterialFragments.EnvironmentalProductDeclaration import EnvironmentalProductDeclaration as LifeCycleAssessment_oM_EnvironmentalProductDeclaration
from BH.oM.LifeCycleAssessment.MaterialFragments.IEnvironmentalFactorsProvider import IEnvironmentalFactorsProvider
from BH.oM.LifeCycleAssessment.MaterialFragments.Transport.ITransportFactors import ITransportFactors
from bhom_schema._support import Polymorphic


class CombinedLifeCycleAssessmentFactors(BHoMObject, IEnvironmentalFactorsProvider):
    """An Combined Life Cycle Assessment Factors is aggregate class to compute final impact factors.
    This object is commonly created based on a EPD for cradle to gate metrics (A1 - A3) with addional project and site specific data added for relevant stages beyond the product stage."""
    EnvironmentalProductDeclaration: LifeCycleAssessment_oM_EnvironmentalProductDeclaration | None = Field(default=None, description='THe Environmental Product Declaration as the basis for the life cycle assessment. Commnly outlines the metrics for A1-A3 modules, but might contain metrics beyond those modules.')
    A4TransportFactors: Polymorphic[ITransportFactors] | None = Field(default=None, description='Factors for computing the emissions relating to Module A4 which captures the impacts associated with the transportation of the materials and components from the factory gate to and from the project site.')
    A5_3ConstructionWasteEmissions: ConstructionWasteEmissions | None = Field(default=None, description='Factors for computing the emissions relating to the Construction and instalation process (A5).')
    C2TransportFactors: Polymorphic[ITransportFactors] | None = Field(default=None, description='Factors for computing the emissions relating to Module C2. Module C2 Transport impacts consists of any carbon impacts associated with the transportation of material from deconstruction and demolition to the appropriate final location, including any interim stations.')
    C3C4WasteAndDisposalFactors: WasteAndDisposalFactors | None = Field(default=None, description='Factors for computing the emissions relating to Module C3 (waste processing) and C4 (disposal). WasteAndDisposalFactors defines the end of life waste processing and disposal factors to be applied to the material fragment. These factors are applied in addition to any end of life factors provided by an Environmental Product Declaration, and can be used to fill gaps where no EPD data is available. If applied this will help populate all Climate change metrics available, with LandUseFactor being set to 0.')
