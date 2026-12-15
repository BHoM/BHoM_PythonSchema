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

from BH.oM.Base.BHoMObject import BHoMObject
from BH.oM.MEP.Fixtures.IFixtureUsage import IFixtureUsage


class ResidentialFixtureUsage(BHoMObject, IFixtureUsage):
    """Fixture Usage data for residential plumbing fixtures."""
    KitchenFaucetNumberOfUsesMale: float = 0.0
    KitchenFaucetNumberOfUsesFemale: float = 0.0
    KitchenFaucetNumberOfUsesGenderNeutral: float = 0.0
    LavatoryNumberOfUsesMale: float = 0.0
    LavatoryNumberOfUsesFemale: float = 0.0
    LavatoryNumberOfUsesGenderNeutral: float = 0.0
    ShowerNumberOfUsesMale: float = 0.0
    ShowerNumberOfUsesFemale: float = 0.0
    ShowerNumberOfUsesGenderNeutral: float = 0.0
    ToiletNumberOfUsesMale: float = 0.0
    ToiletNumberOfUsesFemale: float = 0.0
    ToiletNumberOfUsesGenderNeutral: float = 0.0
    UrinalNumberOfUsesMale: float = 0.0
