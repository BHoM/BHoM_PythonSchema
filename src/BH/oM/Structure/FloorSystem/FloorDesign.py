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
from BH.oM.Base.IImmutable import IImmutable
from BH.oM.Structure.FloorSystem.ColumnData import ColumnData
from BH.oM.Structure.FloorSystem.EdgeCondition import EdgeCondition as Structure_oM_EdgeCondition
from BH.oM.Structure.FloorSystem.IFloorConfiguration import IFloorConfiguration
from bhom_schema._support import Polymorphic, Quantity


class FloorDesign(BHoMObject, IImmutable):
    """Design of a floor bay, combining a floor configuration and its column configurations with the spans, loading and performance data (depth, mass, fire rating, edge condition and design code) the design was developed for."""
    Name: str = Field(description='Name of the floor design.')
    FloorConfiguration: Polymorphic[IFloorConfiguration] = Field(description='Configuration of the floor structure, i.e. the slab and framing, that the design is based on.')
    ColumnConfiguration: ColumnData = Field(description='Column data for the columns supporting the floor, giving the column required for different numbers of supported stories.')
    SpanX: Annotated[float, Quantity('Length', 'm')] = Field(description='Length of the primary beam or local X dimension.')
    SpanY: Annotated[float, Quantity('Length', 'm')] = Field(description='Length of the secondary beam or local Y dimension.')
    LoadSDL: Annotated[float, Quantity('Pressure', 'Pa')] = Field(description='Uniformly applied super-imposed dead load on the floor area.')
    LoadLL: Annotated[float, Quantity('Pressure', 'Pa')] = Field(description='Uniformly applied live load on the floor area.')
    Depth: Annotated[float, Quantity('Length', 'm')] = Field(description='Total floor depth from top of slab to bottom of deepest beam.')
    Mass: Annotated[float, Quantity('MassPerUnitArea', 'kg/m²')] = Field(description='Mass of the floor bay per area.')
    FireRating: Annotated[float, Quantity('Time', 's')] = Field(description='Structural fire rating requirement.')
    EdgeCondition: Structure_oM_EdgeCondition = Field(description='Position of the floor bay within the floor plate that the design applies to. Defaults to Interior.')
    DesignCode: str = Field(description='Structural engineering code to which the floor bay has been designed.')
    DesignNotes: str = Field(description='Design assumptions and additional information about the design.')
