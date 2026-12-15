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
from BH.oM.Dimensional.IElement2D import IElement2D
from BH.oM.Dimensional.IElementM import IElementM
from BH.oM.Geometry.PlanarSurface import PlanarSurface
from BH.oM.Physical.Constructions.Construction import Construction as Physical_oM_Construction
from BH.oM.Physical.Constructions.IConstruction import IConstruction
from BH.oM.Physical.IPhysical import IPhysical
from bhom_schema._support import Polymorphic


class PadFoundation(BHoMObject, IElement2D, IElementM, IPhysical):
    """Physical representation of a flat pad foundation (parallel top and bottom faces)."""
    Location: PlanarSurface | None = Field(default=None, description='PlanarSurface defining the top face of a pad foundation.')
    Construction: Polymorphic[IConstruction] = Field(default_factory=lambda: Physical_oM_Construction(), description='Construction of the pad foundation defining its thickness and Material.')
