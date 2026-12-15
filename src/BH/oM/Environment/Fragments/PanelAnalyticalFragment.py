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

from BH.oM.Base.IFragment import IFragment
from bhom_schema._support import SchemaModel


class PanelAnalyticalFragment(SchemaModel, IFragment):
    """Fragment containing geometric and thermal properties of a panel"""
    Altitude: float = 0.0
    AltitudeRange: float = 0.0
    Inclination: float = 0.0
    InclinationRange: float = 0.0
    Orientation: float = 0.0
    GValue: float = 0.0
    LTValue: float = 0.0
    UValue: float = 0.0
    ApertureFlowIn: float = 0.0
    ApertureFlowOut: float = 0.0
    ApertureOpening: float = 0.0
    ExternalCondensation: float = 0.0
    ExternalConduction: float = 0.0
    ExternalConvection: float = 0.0
    ExternalLongWave: float = 0.0
    ExternalSolar: float = 0.0
    ExternalTemperature: float = 0.0
    InternalCondensation: float = 0.0
    InternalConduction: float = 0.0
    InternalConvection: float = 0.0
    InternalLongWave: float = 0.0
    InternalSolar: float = 0.0
    InternalTemperature: float = 0.0
    InterstitialCondensation: float = 0.0
