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


class Lighting(BHoMObject, IGain):
    """Lighting gains are defined as the amount of heat contributed by light fixtures"""
    Sensible: float = Field(default=0.0, description='The sensible heat contributed by light fixtures, which contributes to a rise in temperature with no change in phase.')
    Profile: Environment_oM_Profile = Field(default_factory=lambda: Environment_oM_Profile(), description='Profiles depict the time period (hours per day, days per week) during which the lighting gain is contributing heat to the space.')
    RadiantFraction: float = Field(default=0.0, description='The radiant fraction depicts the percentage of long wave radiant heat given off by the light fixtures.')
    LuminousEfficacy: float = Field(default=0.0, description='Luminous efficacy is a measure of how well a light fixture produces visible light')
