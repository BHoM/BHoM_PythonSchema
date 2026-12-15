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


class Project(BHoMObject):
    """A Buro Happold project, identified by its job number. The project name is the inherited Name property."""
    Number: Annotated[str, DisplayText('Project number')] = Field(default='', description='Buro Happold job number identifying the project. Not nullable. Derivation: Not read from the model. Aliases: job number, project code.')
    ProjectCode: Annotated[str, DisplayText('Project Code')] = Field(default='', description='Zero-padded numeric project code. Primary key of this table and of Project nodes in the Graph DB; join key to OpenAsset project_code and other project datasets. Example: 0044732.')
    ProjectName: Annotated[str, DisplayText('Project Name')] = Field(default='', description='Project display name. Example: Pitlochry Festival Theatre - Master.')
    ProjectNameLong: Annotated[str, DisplayText('Project Name Long')] = Field(default='', description='Full project name as held in SSAS, combining code and name. Example: 0044732 - Sandymoor South and Wharford Farm.')
    ProjectStatus: Annotated[str, DisplayText('Project Status')] = Field(default='', description='Lifecycle status of the project. Example: Active.')
    ProjectBusinessUnit: Annotated[str, DisplayText('Project Business Unit')] = Field(default='', description='Business unit responsible for the project. Example: UK+.')
    ProjectStartYear: Annotated[int, DisplayText('Project Start Year')] = Field(default=0, description='Calendar year the project started. Example: 2019.')
    ProjectDescription: Annotated[str, DisplayText('Project Description')] = Field(default='', description='OpenAsset: short descriptive summary or abstract of the project, typically one or two sentences; frequently empty or null.')
    ProjectServices: Annotated[str, DisplayText('Project Services')] = Field(default='', description='OpenAsset: comma-separated list of the Buro Happold services and disciplines delivered on the project.')
    ProjectOpenassetUrl: Annotated[str, DisplayText('Project OpenAsset URL')] = Field(default='', description='OpenAsset: deep link to the project overview page in OpenAsset.')
    ProjectFilingLocations: Annotated[list[str], DisplayText('Project Filing Locations')] = Field(default_factory=list, description='Filing: every UNC / file path to the project filing folder(s) on the regional Buro Happold file servers (sorted); the server host indicates the office (e.g. srv-newyork07, srv-bath05). Empty when the project has no filing location.')
    row_hash: Annotated[str, DisplayText('Row Hash')] = Field(default='', description='SHA-256 of all the attributes above. Graph: update the node when it differs from the stored value.')
    gold_refreshed_at: Annotated[datetime, DisplayText('Gold Refreshed At')] = Field(default=datetime.min, description='When this materialized view was last refreshed.')
    MarketingProjectDescription: Annotated[str, DisplayText('Marketing Project Description')] = Field(default='', description='Long-form marketing narrative describing the project, its scope and Buro Happolds role; free text that can run to several paragraphs and may be null. Example: Buro Happold was appointed to manage the Environmental Impact Assessment (EIA) process and prepare the Environmental Statement (ES) for 101 Prince of Wales Drive. The development provides over 800 homes alongside commercial, financial and education spaces across 12 buildings.')
    IsRefurbished: Annotated[bool, DisplayText('IsRefurbished')] = Field(default=False, description='IsRefurbished. Indicates whether the project is a refurbishment.')
