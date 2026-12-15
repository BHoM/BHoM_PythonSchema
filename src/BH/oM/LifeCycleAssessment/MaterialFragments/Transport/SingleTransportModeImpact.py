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
from BH.oM.LifeCycleAssessment.MaterialFragments.Transport.ITransportFactors import ITransportFactors
from BH.oM.LifeCycleAssessment.MaterialFragments.Transport.VehicleEmissions import VehicleEmissions as LifeCycleAssessment_oM_VehicleEmissions
from bhom_schema._support import Quantity


class SingleTransportModeImpact(BHoMObject, ITransportFactors):
    """Class for computing Transport emissions for a particular part of journey to site."""
    VehicleEmissions: LifeCycleAssessment_oM_VehicleEmissions | None = Field(default=None, description='Emissions for the vechicle for the particular part of the journey.')
    DistanceTraveled: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Total distance transported with the particular vehicle.')
    Factor: float = Field(default=1.0, description='Factor applied to the resulting emission for this single mode transport. Resulting value will be multiplied by this factor. Mainly used for creating end of life routes where parts of the material will be going to different facilities.')
