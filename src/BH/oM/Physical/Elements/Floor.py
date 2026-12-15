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
from BH.oM.Geometry.ISurface import ISurface as Geometry_oM_ISurface
from BH.oM.Physical.Constructions.Construction import Construction as Physical_oM_Construction
from BH.oM.Physical.Constructions.IConstruction import IConstruction
from BH.oM.Physical.Elements.IOpening import IOpening
from BH.oM.Physical.Elements.ISurface import ISurface
from BH.oM.Physical.Elements.Offset import Offset as Physical_oM_Offset
from bhom_schema._support import Polymorphic


class Floor(BHoMObject, ISurface):
    Location: Polymorphic[Geometry_oM_ISurface] | None = None
    Construction: Polymorphic[IConstruction] = Field(default_factory=lambda: Physical_oM_Construction())
    Openings: list[Polymorphic[IOpening]] = Field(default_factory=list)
    Offset: Physical_oM_Offset = Physical_oM_Offset.Centre
