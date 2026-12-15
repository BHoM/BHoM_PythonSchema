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

from typing import Annotated

from pydantic import Field

from BH.oM.Base.BHoMObject import BHoMObject
from BH.oM.Structure.Constraints.DOFType import DOFType
from BH.oM.Structure.IProperty import IProperty
from bhom_schema._support import Quantity


class Constraint3DOF(BHoMObject, IProperty):
    """Constraint objects with three translational degrees of freedom, used for support of 2D analytical objects."""
    Name: str | None = Field(default=None, description='A unique Name is required for some structural packages to create and identify the object.')
    UX: DOFType = Field(default=DOFType.Free, description='Defines the translational fixity in the X-direction.')
    UY: DOFType = Field(default=DOFType.Free, description='Defines the translational fixity in the Y-direction.')
    Normal: DOFType = Field(default=DOFType.Free, description='Defines the translational fixity in the Z- or Normal-direction.')
    KX: Annotated[float, Quantity('ForcePerUnitLength', 'N/m')] = Field(default=0.0, description='Defines the stiffness in X-direction. This will only be active when corresponding degree of freedom has a DOFType with a stiffness dependency, such as Spring.')
    KY: Annotated[float, Quantity('ForcePerUnitLength', 'N/m')] = Field(default=0.0, description='Defines the stiffness in Y-direction. This will only be active when corresponding degree of freedom has a DOFType with a stiffness dependency, such as Spring.')
    KNorm: Annotated[float, Quantity('ForcePerUnitLength', 'N/m')] = Field(default=0.0, description='Defines the stiffness in Z- or Normal-direction. This will only be active when corresponding degree of freedom has a DOFType with a stiffness dependency, such as Spring.')
