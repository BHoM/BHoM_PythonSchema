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
from BH.oM.Base.IFragment import IFragment
from BH.oM.Physical.Materials.IMaterialProperties import IMaterialProperties


class MaterialClassification(BHoMObject, IFragment, IMaterialProperties):
    """Represents a generic material by its category, type, grade, and constituent. This classification can be used to identify and group materials for various purposes, such as material selection, specification, and analysis.
    The classification can be put on a phsyical Material as a IMaterialProeprties or on a MaterialFragment as a IFragment."""
    Category: str = Field(default='', description="The category of the material, e.g., 'Concrete', 'Steel', 'Wood', etc.")
    Type: str = Field(default='', description="The type of the material, e.g., 'Reinforced', 'Prestressed', etc.")
    Grade: str = Field(default='', description="The grade of the material, e.g., 'C30/37', 'S420', 'F175', etc.")
    Constituent: str = Field(default='', description='The constituent of the material, e.g., Fly Ash, GGBS, etc.')
