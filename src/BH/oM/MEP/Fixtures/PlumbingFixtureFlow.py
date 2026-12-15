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
from BH.oM.MEP.Fixtures.IFixtureFlow import IFixtureFlow
from bhom_schema._support import Quantity


class PlumbingFixtureFlow(BHoMObject, IFixtureFlow):
    """Flow properties of a plumbing fixture"""
    ClothesWasherVolumePerUse: Annotated[float, Quantity('Volume', 'm³')] = Field(default=0.0, description='Volume of fluid supplied to a clothes washer per use through the plumbing fixture.')
    DishWasherVolumePerUse: Annotated[float, Quantity('Volume', 'm³')] = Field(default=0.0, description='Volume of fluid supplied to a dish washer per use through the plumbing fixture.')
    KitchenFaucetAssumedUse: Annotated[float, Quantity('Time', 's')] = Field(default=0.0, description='Duration of use measured in seconds.')
    KitchenFaucetVolumePerUse: Annotated[float, Quantity('Volume', 'm³')] = Field(default=0.0, description='Volume of fluid supplied to a kitchen faucet per use through the plumbing fixture.')
    LavatoryAssumedUse: Annotated[float, Quantity('Time', 's')] = Field(default=0.0, description='Duration of use measured in seconds.')
    LavatoryVolumePerUse: Annotated[float, Quantity('Volume', 'm³')] = Field(default=0.0, description='Volume of fluid supplied to a lavatory per use through the plumbing fixture.')
    ShowerVolumePerUse: Annotated[float, Quantity('Volume', 'm³')] = Field(default=0.0, description='Volume of fluid supplied to a people washer per use through the plumbing fixture.')
    ShowerAssumedUse: Annotated[float, Quantity('Time', 's')] = Field(default=0.0, description='Duration of use measured in seconds.')
    ToiletVolumePerUse: Annotated[float, Quantity('Volume', 'm³')] = Field(default=0.0, description='Volume of fluid supplied to a toilet per use through the plumbing fixture.')
    UrinalVolumePerUse: Annotated[float, Quantity('Volume', 'm³')] = Field(default=0.0, description='Volume of fluid supplied to a urinal per use through the plumbing fixture.')
