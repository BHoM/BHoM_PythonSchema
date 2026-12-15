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
from BH.oM.Structure.MaterialFragments.IMaterialFragment import IMaterialFragment
from BH.oM.Structure.Reinforcement.ReinforcementRegion import ReinforcementRegion
from bhom_schema._support import Polymorphic, Quantity


class PanelReinforcement(BHoMObject):
    """Defines the  reinforcement of a Panel in the longitudinal and transverse direction specified by the Basis of the ReinforcementRegion.
    If the diameter of the reinforcement is set to 0, it will be assumed that no reinforcement is present in this direction."""
    Material: Polymorphic[IMaterialFragment] | None = Field(default=None, description='Material of the reinforcement.')
    Region: ReinforcementRegion | None = Field(default=None, description='The region defining the area of the Panel to be reinforced.')
    LongitudinalDiameter: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='The diameter of the reinforcement in the longitudinal direction, denoted by the local x direction of the ReinforcementRegion.\nIf the diameter is set 0, it will be assumed that no reinforcement is present in the longitudinal direction.')
    LongitudinalSpacing: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='The spacing of the reinforcement in the longitudinal direction, measured perpindicular to the local x direction of the ReinforcementRegion.')
    LongitudinalDepth: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='The depth of longitudinal reinforcement measured from the centre of Panel along the normal. This will be negative for bottom reinforcement.')
    TransverseDiameter: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='The diameter of the reinforcement in the transverse direction, denoted by the local y direction of the ReinforcementRegion.\nIf the diameter is set 0, it will be assumed that no reinforcement is present in the longitudinal direction.')
    TransverseSpacing: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='The spacing of the reinforcement in the transverse direction, measured perpindicular to the local y direction of the ReinforcementRegion.')
    TransverseDepth: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='The depth of transverse reinforcement measured from the centre of Panel along the normal. This will be negative for bottom reinforcement.')
    MinimumCover: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Minimum cover for the reinforcement defined in this PanelReinforcement.')
