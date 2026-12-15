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
from BH.oM.Data.Library.Confidence import Confidence as Data_oM_Confidence


class Source(BHoMObject):
    SourceLink: str = Field(default='', description='Hyperlink or file path to where the source information used can be found.')
    Title: str = Field(default='', description='Title of the source. For example Book title, Paper title, Code title etc.')
    Author: str = Field(default='', description='Author of the source.')
    ItemReference: str = Field(default='', description='Table, figure or code reference etc.')
    Version: str = Field(default='', description='Version or edition of the source.')
    Publisher: str = Field(default='', description='Publisher of the source.')
    Schema: str = Field(default='', description='Schema of the source.')
    Language: str = Field(default='', description='Language of the source.')
    Location: str = Field(default='', description='Country/Region of the source.')
    Copyright: str = Field(default='', description='Any applicable copyright information associated with the source.')
    Contributors: str = Field(default='', description='Contributors to the source.')
    Confidence: Data_oM_Confidence = Field(default=Data_oM_Confidence.Undefined, description='Level of confidence of the data related to the source.')
