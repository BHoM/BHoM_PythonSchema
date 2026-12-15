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
from BH.oM.Geometry.ICurve import ICurve
from BH.oM.Physical.Materials.Material import Material as Physical_oM_Material
from BH.oM.Physical.Reinforcement.IReinforcingBar import IReinforcingBar
from bhom_schema._support import Polymorphic, Quantity


class PrimaryReinforcingBar(BHoMObject, IReinforcingBar):
    """Defining reinforcement running along the element."""
    CentreCurve: Polymorphic[ICurve] | None = Field(default=None, description='Centreline of the Reinforcing bar in three-dimensional space. When the BendRadius is sufficient for any kinks in the rebar, this can be defined as a polyline, ommiting any arcs in corners.')
    Diameter: Annotated[float, Quantity('Length', 'm')] = 0.0
    Material: Physical_oM_Material | None = None
    BendRadius: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Bend radius used for any discontinuities in the CentreCurve.')
