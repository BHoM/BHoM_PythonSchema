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


class DetectionProperties(BHoMObject, IContaminantProperty):
    """Properties related to the results based on the tests of the contaminant."""
    DetectionLimit: float = Field(default=float('nan'), description='Reporting detection limit (ERES_RDLM).')
    MethodDetectionLimit: float = Field(default=float('nan'), description='Method detection limit (ERES_MDLM).')
    QuantificationLimit: float = Field(default=float('nan'), description='Quanification limit (ERES_QLM).')
    TICProbability: float = Field(default=float('nan'), description='Tentatively Identified Compound (TIC) probability (ERES_TICP).')
    TICRetention: float = Field(default=float('nan'), description='Tentatively Identified Compound (ERES_TICT) retention time.')
