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

from typing import Any
from uuid import UUID

from pydantic import Field

from BH.oM.Base.BHoMObject import BHoMObject
from BH.oM.Base.IImmutable import IImmutable
from BH.oM.Diffing.DiffingConfig import DiffingConfig


class Revision(BHoMObject, IImmutable):
    StreamID: UUID = Field(description='ID of the Stream that owns this Revision.')
    RevisionID: UUID = Field(description='Unique GUID of this Revision.')
    RevisionName: str = Field(description='Name assigned to this Revision. It may be descriptive of the changes included in this Revision, e.g. AddedBasementColumns.')
    Timestamp: int = Field(description='In UTC.Now ticks. Automatically defined when creating a new Revision.')
    Author: str = Field(description='Author of the Stream Revision. Automatically calculated as it should be univocally defined.')
    Comment: str = Field(description='Any comment to be added on this this Revision.')
    Objects: list[Any] = Field(description='Objects to be included in this Revision.')
    RevisionDiffConfing: DiffingConfig = Field(description='Diffing settings for this Revision. Hashes of objects contained in this stream will be computed based on these configs.')
