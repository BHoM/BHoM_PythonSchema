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
from bhom_schema._support import DisplayText


class Delivered_By(BHoMObject):
    """Relationship from a Project to the ProjectDiscipline delivering work on it, with the revenue recognised per financial year."""
    ProjectCode: Annotated[str, DisplayText('Project Code')] = Field(default='', description='From node: Project (graph.node_Project.ProjectCode). Zero-padded numeric project code. Example: 0044732.')
    ProjectDisciplineName: Annotated[str, DisplayText('Project Discipline Name')] = Field(default='', description='To node: ProjectDiscipline (graph.node_ProjectDiscipline.ProjectDisciplineName). Engineering or consulting discipline delivering the work. Example: Structures.')
    FinancialYear: Annotated[int, DisplayText('Financial Year')] = Field(default=0, description='Financial year in which the revenue was recognised, labelled by the year the financial year ends; the current financial year is year-to-date. -1 means the financial year is unknown in SSAS. Example: 2025.')
    ActualRevenue: Annotated[float, DisplayText('Actual Revenue')] = Field(default=0.0, description='Actual revenue recognised for this project / discipline / financial year combination, in reporting currency. Example: 17722.17.')
    gold_refreshed_at: Annotated[datetime, DisplayText('Gold Refreshed At')] = Field(default=datetime.min, description='When this materialized view was last refreshed.')
