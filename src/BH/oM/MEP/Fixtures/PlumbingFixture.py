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
from BH.oM.Dimensional.IElement0D import IElement0D
from BH.oM.MEP.Enums.PlumbingFixtureType import PlumbingFixtureType as MEP_oM_PlumbingFixtureType
from BH.oM.MEP.Fragments.PlumbingFlowFragment import PlumbingFlowFragment
from BH.oM.MEP.Fragments.PlumbingLoadingFixtureUnitFragment import PlumbingLoadingFixtureUnitFragment
from BH.oM.MEP.System.Node import Node
from bhom_schema._support import Quantity


class PlumbingFixture(BHoMObject, IElement0D):
    """A device used to convey public health (plumbing) fluids (water, waste.)"""
    Location: Node = Field(default_factory=lambda: Node(), description='The point in space for the location of the object.')
    OrientationAngle: Annotated[float, Quantity('Angle', 'rad')] = Field(default=0.0, description='Controls the local plan orientation of the object.')
    PlumbingFixtureType: MEP_oM_PlumbingFixtureType = Field(default=MEP_oM_PlumbingFixtureType.Undefined, description="A type which describes the plumbing fixture more specifically whether it's a water closet (toilet), urinal or lavatory.")
    Flow: PlumbingFlowFragment = Field(default_factory=lambda: PlumbingFlowFragment(), description='Depiction of the plumbing flow associated with the plumbing fixture (cold water, hot water and drainage.)')
    LoadingFixtureUnits: PlumbingLoadingFixtureUnitFragment = Field(default_factory=lambda: PlumbingLoadingFixtureUnitFragment(), description='Depiction of the plumbing loading/fixture units associated with the plumbing fixture (cold water, hot water and drainage.)')
