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
from BH.oM.Base.ISpecification import ISpecification
from BH.oM.Verification.Extraction.IExtraction import IExtraction
from BH.oM.Verification.Requirements.IRequirement import IRequirement
from bhom_schema._support import Polymorphic


class Specification(BHoMObject, ISpecification):
    """A top level object in verification workflow. Contains the information about the whole workflow, from extraction, to checking, to reporting."""
    Clause: str | None = Field(default=None, description='Human readable identifier to reference the Specification.')
    Description: str | None = Field(default=None, description='Description of the Specification.')
    Extraction: Polymorphic[IExtraction] | None = Field(default=None, description='Object describing how to extract the objects to be verify against Requirements.')
    Requirements: list[Polymorphic[IRequirement]] | None = Field(default=None, description='A collection of objects, each containing an atomic check together with reporting config and metadata.')
