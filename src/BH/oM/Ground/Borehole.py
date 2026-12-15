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
from BH.oM.Geometry.CoordinateSystem.Cartesian import Cartesian
from BH.oM.Geometry.Point import Point
from BH.oM.Ground.ContaminantSample import ContaminantSample
from BH.oM.Ground.IBoreholeProperty import IBoreholeProperty
from BH.oM.Ground.ITest import ITest
from BH.oM.Ground.Stratum import Stratum
from BH.oM.Ground.WaterStrike import WaterStrike
from bhom_schema._support import Polymorphic


class Borehole(BHoMObject):
    """A representation of a borehole defined by a coordinate system, start point and end point based on the AGS schema."""
    Id: str | None = Field(default=None, description='Location identifier for the borehole unique to the project (LOCA_ID).')
    Top: Point | None = Field(default=None, description='The top of the borehole within the coordinate system provided (LOCA_NATE, LOCA_NATEN, LOCA_GL).')
    Bottom: Point | None = Field(default=None, description='The bottom of the borehole within the coordinate system provided (LOCA_ETRV, LOCA_NTRV, LOCA_FDEP).')
    CoordinateSystem: Cartesian | None = Field(default=None, description='The coordinate system referenced by the top and bottom point. (LOCA_GREF, LOCA_NATD).')
    Strata: list[Stratum] | None = Field(default=None, description='A list of objects containing the strata found within the borehole, based on the GEOL table.')
    ContaminantSamples: list[ContaminantSample] | None = Field(default=None, description='A list of objects containing the contaminant samples found within the borehole, based on the ERES table.')
    GeotechnicalTestResults: list[Polymorphic[ITest]] | None = Field(default=None, description='A list of objects containing the geotechnical results found within the borehole.')
    WaterStrikeResults: list[WaterStrike] | None = Field(default=None, description='A list of objects containing the water strike results found within the borehole.')
    BoreholeProperties: list[Polymorphic[IBoreholeProperty]] | None = Field(default=None, description='A list of properties related to the borehole.')
