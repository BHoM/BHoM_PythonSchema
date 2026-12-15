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

from typing import Annotated, Any

from pydantic import Field

from BH.oM.Base.BHoMObject import BHoMObject
from BH.oM.Ground.IContaminantProperty import IContaminantProperty
from bhom_schema._support import Polymorphic, Quantity


class ContaminantSample(BHoMObject):
    """A representation of a contaminant sample defined by the depth of the sample, the chemical code and name based on the AGS schema."""
    Id: str | None = Field(default=None, description='Location identifier relating the borehole to the strata (LOCA_ID).')
    Top: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Depth to the top of the sample, measured from the top of the borehole (SAMP_TOP).')
    Chemical: str | None = Field(default=None, description='Chemical code for the contaminant (ERES_CODE).')
    Result: Annotated[float, Quantity('MassFraction', 'kg/kg')] = Field(default=0.0, description='The amount of the chemical present (ERES_RTXT).')
    Type: str | None = Field(default=None, description='The type of sample (SAMP_TYPE).')
    ResultQuantity: Any | None = Field(default=None, description='The quantity of the Result as a QuantityType such as Concentration, Molality, Molarity.')
    ContaminantProperties: list[Polymorphic[IContaminantProperty]] | None = Field(default=None, description='A list of different properties including references, tests, analysis, results and detection.')
