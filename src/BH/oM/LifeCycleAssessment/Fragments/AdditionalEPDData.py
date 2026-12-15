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

from BH.oM.Base.IFragment import IFragment
from bhom_schema._support import SchemaModel


class AdditionalEPDData(SchemaModel, IFragment):
    """A data fragment containing other optional information regarding the production and documentation of any Environmental Product Declaration. 
    Use AddFragment() to combine this information with any EPD for continuous integration."""
    Description: str = Field(default='', description='Brief summary of the EPD from the data source.')
    EndOfLifeTreatment: str = Field(default='', description="Description of the material's treatment after its useful life.")
    Id: str = Field(default='', description='Unique identifier of the EPD from the source of the information.')
    IndustryStandards: list[str] = Field(default_factory=list, description='Industry Standards referenced in creating the product.')
    Jurisdiction: str = Field(default='', description='Jurisdiction within which the sector based product EPD originates.')
    LifeSpan: int = Field(default=-1, description='The period of useful life of the product measured in years.')
    Manufacturer: str = Field(default='', description='Manufacturer name responsible for the product being documented.')
    PlantName: str = Field(default='', description='Manufacturing facility name within which the product was created.')
    PostalCode: int = Field(default=0, description='Postal Code within which the product was created.')
    Publisher: str = Field(default='', description='Publisher responsible for recording and presenting all EPD information.')
    ReferenceYear: int = Field(default=2026, description='Year in which the EPD was created. Default set to the current year, please override if creating an EPD from legacy information.')
