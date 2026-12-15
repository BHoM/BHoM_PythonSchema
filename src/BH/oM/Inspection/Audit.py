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
from BH.oM.Inspection.InstallationProgress import InstallationProgress


class Audit(BHoMObject):
    """An audit that covers all information associated with a single inspection. This includes issues, areas inspected, project information, construction progress, and distribution information."""
    Title: str = Field(default='', description='Title of Audit (typically the project name or name of a specific scope of the project)')
    Filename: str = Field(default='', description='Filename of Audit used to identify it when saved to reports or other formats')
    AuditID: str = Field(default='', description="Unique ID of Audit provided by the Audit's source")
    SiteVisitNumber: int = Field(default=0, description='Site Visit Number of the Audit (this is a sequential number corresponding to the amount of audits conducted for this project up to this point)')
    Client: str = Field(default='', description='Client for which the Audit is being recorded')
    RevisionNumber: int = Field(default=0, description='Revision Number of the Audit (typically 0, only used when the information related to a specific audit is revised)')
    InspectionDate: datetime = Field(default=datetime.min, description='Date the Audit was conducted in local time.')
    InspectionDateUtc: datetime = Field(default=datetime.min, description='Date the Audit was conducted in UTC time.')
    IssueDate: datetime = Field(default=datetime.min, description='Date the Audit was issued in local time.')
    IssueDateUtc: datetime = Field(default=datetime.min, description='Date the Audit was issued in UTC time.')
    Author: str = Field(default='', description='Creator of the Audit')
    ProjectNumber: str = Field(default='', description='Project Number of the Project the Audit is for')
    JobLeader: str = Field(default='', description='Job leader of the Project the Audit is for')
    Distribution: list[str] = Field(default_factory=list, description='List of people the Audit is distributed to')
    Attendance: list[str] = Field(default_factory=list, description='List of people in attendance during audit')
    VisitPurpose: str = Field(default='', description='Reason(s) for visit and audit')
    AreasInspected: list[str] = Field(default_factory=list, description='List of areas inspected throughout the audit')
    InstallationProgressObjects: list[InstallationProgress] = Field(default_factory=list, description='Installation progress objects from the audit (Each of these corresponds to the status of a specific area inspected)')
    IssueNumbers: list[str] = Field(default_factory=list, description='Issues from audit. These are reference IssueNumbers to corresponding issues identified during the audit for various areas that need to be addressed, which can include supporting images of the work as applicable.')
    Score: str = Field(default='', description='Score as a percentage. This represents the amount of issues / areas that have been resolved, and is an optional value not used by all audits.')
