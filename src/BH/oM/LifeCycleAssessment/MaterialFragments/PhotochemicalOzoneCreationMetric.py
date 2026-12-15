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
from BH.oM.Base.IDynamicObject import IDynamicObject
from BH.oM.LifeCycleAssessment.MaterialFragments.IEnvironmentalMetric import IEnvironmentalMetric
from BH.oM.LifeCycleAssessment.Module import Module
from bhom_schema._support import DynamicProperty, Quantity


class PhotochemicalOzoneCreationMetric(BHoMObject, IDynamicObject, IEnvironmentalMetric):
    """Photochemical Ozone Formation, measured in kg NMVOC eq, refers to the formation of ozone at the ground level of the troposphere caused by photochemical oxidation of volatile organic compounds (VOCs) and carbon monoxide in the presence of sunlight. This environmental indicator forms part of an Environmental Product Declaration and should be evaluated based on the Quantity Type stated on the Environmental Product Declaration."""
    Indicators: Annotated[dict[Module, float], Quantity('PhotochemicalOzoneCreationPerQuantity', 'kg NMVOC eq per unit'), DynamicProperty()] = Field(default_factory=dict, description='Set of factors per module.')
