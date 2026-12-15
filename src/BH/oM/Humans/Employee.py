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
from BH.oM.Humans.IHumanRole import IHumanRole


class Employee(BHoMObject, IHumanRole):
    Company: str | None = Field(default=None, description='Company the Employee works for.')
    Office: str | None = Field(default=None, description='Office assigned to the Employee.')
    Discipline: str | None = Field(default=None, description='Discipline the Employee works in.')
    Team: str | None = Field(default=None, description='Team the Employee belongs to.')
    Manager: Employee | None = Field(default=None, description='Manager of the Employee.')
    Grade: str | None = Field(default=None, description='Seniority of the Employee.')
    Email: str | None = Field(default=None, description='Company email of the Employee.')
    Phone: str | None = Field(default=None, description='Company phone number of the Employee.')
    CodeDevelopmentRole: str | None = None
    BusinessUnit: str | None = Field(default=None, description='Business Unit the Employee is assigned to.')
