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

from datetime import datetime
from typing import Annotated

from pydantic import Field

from BH.oM.Base.BHoMObject import BHoMObject
from BH.oM.Ground.IContaminantProperty import IContaminantProperty
from bhom_schema._support import Quantity


class AnalysisProperties(BHoMObject, IContaminantProperty):
    """Properties related to the analysis undertaken on the contaminant."""
    TotalOrDissolved: str = Field(default='', description='Whether the specimen is total or dissolved (ERES_TORD).')
    AccreditingBody: str = Field(default='', description='Accrediting body and reference number (when appropriate) (ERES_CRED).')
    LabName: str = Field(default='', description='Name of testing labratory or organisation (ERES_LAB).')
    PercentageRemoved: float = Field(default=float('nan'), description='Percentage of material removed (ERES_PERP).')
    SizeRemoved: Annotated[float, Quantity('Length', 'm')] = Field(default=float('nan'), description='Size of material removed prior to test. Value represents lowest sized material removed (ERES_SIZE).')
    InstrumentReference: str = Field(default='', description='Instrument reference number or identifier (ERES_IREF).')
    LeachateDate: datetime = Field(default=datetime.min, description='Leachate preperation date and time (ERES_LDTM).')
    LeachateMethod: str = Field(default='', description='Leachate preperation method (ERES_LMTH).')
    DilutionFactor: int = Field(default=0, description='Dilution factor (ERES_DIL).')
    Basis: str = Field(default='', description='Basis (ERES_BAS).')
    Location: str = Field(default='', description='Analysis location (ERES_LOCN).')
