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

from pydantic import Field

from BH.oM.Base.BHoMObject import BHoMObject
from BH.oM.Ground.IBoreholeProperty import IBoreholeProperty


class BoreholeReference(BHoMObject, IBoreholeProperty):
    """References to associated files, storage links or previous boreholes."""
    StartDate: datetime = Field(default=datetime.min, description='Start date of the activity (LOCA_STAR).')
    EndDate: datetime = Field(default=datetime.min, description='End date of the activity (LOCA_ENDD).')
    File: str = Field(default='', description='Associated file reference including instructions and photographs (FILE_FSET).')
    URL: str = Field(default='', description='Link to storage of borehole data.')
    OriginalId: str = Field(default='', description='Original hole id (LOCA_ORID).')
    OriginalReference: str = Field(default='', description='Original job reference (LOCA_ORJO).')
    OriginalCompany: str = Field(default='', description='Originating company (LOCA_ORCO).')
