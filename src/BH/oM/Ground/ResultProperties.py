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
from BH.oM.Ground.IContaminantProperty import IContaminantProperty


class ResultProperties(BHoMObject, IContaminantProperty):
    """Properties related to the results based on the tests of the contaminant."""
    Type: str = Field(default='', description='The result type for the contaminant sample (ERES_RTCD).')
    Qualifier: str = Field(default='', description='The interepreted qualifier that shows whether a Result was lower than a detection threshold (ERES_IQLF).')
    Reportable: bool = Field(default=False, description='Is the result reportable (ERES_RRES).')
    DetectFlag: bool = Field(default=False, description='Detect flag (ERES_DETF).')
    Organic: bool = Field(default=False, description='Is the contaminant sample organic (ERES_ORG).')
