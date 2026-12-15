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

from BH.oM.Architecture.Theatron.ProfileOrigin import ProfileOrigin
from BH.oM.Architecture.Theatron.TierProfile import TierProfile
from BH.oM.Base.BHoMObject import BHoMObject


class TheatronFullProfile(BHoMObject):
    BaseTierProfiles: list[TierProfile] = Field(default_factory=list, description='The set of tier profiles orientated in the world xz plane, the origin is the focal point for Cvalue calculations')
    MappedProfiles: list[TierProfile] = Field(default_factory=list, description='The set of tier profiles orientated to the plane closest to the focal curve')
    Rounding: float = 0.0
    FullProfileOrigin: ProfileOrigin = Field(default_factory=lambda: ProfileOrigin(), description='The plane at the first surface point, x axis is horizontal and points away from the playing area, y axis points up')
