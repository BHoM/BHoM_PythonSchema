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
from BH.oM.Geometry.Point import Point
from BH.oM.Inspection.Comment import Comment


class Issue(BHoMObject):
    """An issue belonging to an audit"""
    IssueNumber: str = Field(default='', description='Issue number to identify this specific issue. This is typically a combination of the audit number and the issue number within its audit.')
    DateCreated: datetime = Field(default=datetime.min, description='Date the issue was initially created')
    DateClosed: datetime = Field(default=datetime.min, description='Date the issue was Closed')
    Priority: str = Field(default='', description='Priority tag to better categorize your issue  identifying its urgency')
    Status: str = Field(default='', description='Status description of the issue (eg open, in progress, closed)')
    Assign: list[str] = Field(default_factory=list, description='A list of assignees for the issue. These are the individuals / companies responsible for resolving the issue.')
    Type: str = Field(default='unassigned', description='Issue type (eg For Information)')
    Description: str = Field(default='', description='The scope and nature of the issue')
    Media: list[str] = Field(default_factory=list, description='Filenames of the images associated with the issue.These must include the file extension.')
    Position: Point = Field(default_factory=lambda: Point(), description="Location of the issue in 3D space in terms of the project's coordinate system")
    Comments: list[Comment] = Field(default_factory=list, description='List of comments made on the issue, identifying either the nature of the issue, the actions being taken to resolve the issue, or the approval / rejection of actions taken.')
    AuditID: str = Field(default='', description='Unique ID of Audit the Issue was originally recorded within.')
