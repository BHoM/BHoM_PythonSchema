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
from BH.oM.Ground.IStratumProperty import IStratumProperty
from bhom_schema._support import Polymorphic, Quantity


class Stratum(BHoMObject):
    """A stratum containing the geological information based on the AGS schema."""
    Id: str | None = Field(default=None, description='Location identifier relating the borehole to the strata (LOCA_ID).')
    Top: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Depth to the top of the strata based on the datum provided on the Borehole (GEOL_TOP).')
    Bottom: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Depth to the bottom of the strata based on the datum provided on the Borehole (GEOL_BOT).')
    LogDescription: str | None = Field(default=None, description='General description of the strata (GEOL_DESC).')
    Legend: str | None = Field(default=None, description='The legend code summarising the LogDescription (GEOL_LEG).')
    ObservedGeology: str | None = Field(default=None, description='The observed geology expressed as a GeologicalUnit (GEOL_GEOL).')
    InterpretedGeology: str | None = Field(default=None, description='The interpreted geology expressed as an engineering material (GEOL_GEO2).')
    OptionalInterpretedGeology: str | None = Field(default=None, description='The optional interpreted geology expressed as an engineering material (GEOL_GEO3).')
    Properties: list[Polymorphic[IStratumProperty]] | None = Field(default=None, description='The optional stratum properties.')
