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
from BH.oM.Environment.SpaceCriteria.IGain import IGain
from BH.oM.Environment.SpaceCriteria.Profile import Profile as Environment_oM_Profile


class People(BHoMObject, IGain):
    """People gains are defined as the amount of both latent and sensible heat contributed by people based on their assumed activity level within the space (dancing, sitting, etc)"""
    Sensible: float = Field(default=0.0, description='The sensible heat contributed by people, which contributes to a rise in temperature with no change in phase.')
    Latent: float = Field(default=0.0, description='The latent heat contributed by people, which contributes to a change in phase from solid to liquid.')
    Profile: Environment_oM_Profile = Field(default_factory=lambda: Environment_oM_Profile(), description='Profiles depict the time period (hours per day, days per week) during which people are contributing heat to the space.')
    RadiantFraction: float = Field(default=0.0, description='The radiant fraction depicts the percentage of long wave radiant heat given off by people.')
