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

from BH.oM.Verification.Reporting.ValueConditionReportingConfig import ValueConditionReportingConfig


class NumberConditionReportingConfig(ValueConditionReportingConfig):
    """Config object containing settings for reporting results of checks against numerical value conditions."""
    UnitLabel: str = Field(default='', description='Text to be used as a label for units expressing the extracted value.')
    ValueMultiplier: float = Field(default=float('nan'), description='Multiplier to be applied to the extracted value prior to reporting.')
    RoundingAccuracy: float = Field(default=float('nan'), description='Rounding accuracy to be used when reporting the extracted value.')
