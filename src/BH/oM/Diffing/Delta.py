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

from uuid import UUID

from pydantic import Field

from BH.oM.Base.IImmutable import IImmutable
from BH.oM.Diffing.Diff import Diff as Diffing_oM_Diff
from bhom_schema._support import SchemaModel


class Delta(SchemaModel, IImmutable):
    """Contains the Diff plus context information: parent Stream, Timestamp, etc."""
    StreamID: UUID = Field(description='The ID of the owning Stream. It must be the same for both the Revision that this Delta targets and the Revision that it will produce.')
    Diff: Diffing_oM_Diff = Field(description='Represent the differences between two sets of objects.')
    RevisionFrom: UUID = Field(description='Revision ID that this Delta targets.')
    RevisionTo: UUID = Field(description='Revision ID that this Delta produces.')
    Timestamp: int = Field(description='In UTC ticks.')
    Author: str = Field(description='Any descriptive string identifying either the Author and/or the software used.')
    Comment: str
