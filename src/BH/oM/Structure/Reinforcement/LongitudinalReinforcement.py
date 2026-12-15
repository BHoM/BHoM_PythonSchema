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
from BH.oM.Spatial.Layouts.ILayout2D import ILayout2D
from BH.oM.Structure.MaterialFragments.IMaterialFragment import IMaterialFragment
from BH.oM.Structure.Reinforcement.IBarReinforcement import IBarReinforcement
from bhom_schema._support import Polymorphic, Quantity


class LongitudinalReinforcement(BHoMObject, IBarReinforcement):
    """Defines any longitudinal reinforcement along a Bar."""
    RebarLayout: Polymorphic[ILayout2D] | None = Field(default=None, description='Layout controlling the distribution of the rebars across the SectionProperty.')
    Diameter: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Diameter of a single rebar.')
    Material: Polymorphic[IMaterialFragment] | None = None
    StartLocation: float = Field(default=0.0, description='Normalised length (0 means start, 1 means end) along the element where the rebars start.')
    EndLocation: float = Field(default=1.0, description='Normalised length (0 means start, 1 means end) along the element where the rebars ends.')
