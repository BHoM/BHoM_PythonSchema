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


class Constraint6DOF(BHoMObject, IProperty):
    """Constraint objects with six degrees of freedom, three translational and three rotational, used for supports and bar end releases."""
    Name: str | None = Field(default=None, description='A unique Name is required for some structural packages to create and identify the object.')
    TranslationalStiffnessX: Annotated[float, Quantity('ForcePerUnitLength', 'N/m')] = Field(default=0.0, description='Defines the stiffness in X-direction. This will only be active when corresponding degree of freedom has a DOFType with a stiffness dependency, such as Spring.')
    TranslationalStiffnessY: Annotated[float, Quantity('ForcePerUnitLength', 'N/m')] = Field(default=0.0, description='Defines the stiffness in Y-direction. This will only be active when corresponding degree of freedom has a DOFType with a stiffness dependency, such as Spring.')
    TranslationalStiffnessZ: Annotated[float, Quantity('ForcePerUnitLength', 'N/m')] = Field(default=0.0, description='Defines the stiffness in Z-direction. This will only be active when corresponding degree of freedom has a DOFType with a stiffness dependency, such as Spring.')
    RotationalStiffnessX: Annotated[float, Quantity('MomentPerUnitAngle', 'N.m/rad')] = Field(default=0.0, description='Defines the stiffness for rotation about the X-axis. This will only be active when corresponding degree of freedom has a DOFType with a stiffness dependency, such as Spring.')
    RotationalStiffnessY: Annotated[float, Quantity('MomentPerUnitAngle', 'N.m/rad')] = Field(default=0.0, description='Defines the stiffness for rotation about the Y-axis. This will only be active when corresponding degree of freedom has a DOFType with a stiffness dependency, such as Spring.')
    RotationalStiffnessZ: Annotated[float, Quantity('MomentPerUnitAngle', 'N.m/rad')] = Field(default=0.0, description='Defines the stiffness for rotation about the Z-axis. This will only be active when corresponding degree of freedom has a DOFType with a stiffness dependency, such as Spring.')
    TranslationX: DOFType = Field(default=DOFType.Free, description='Defines the translational fixity in the X-direction.')
    TranslationY: DOFType = Field(default=DOFType.Free, description='Defines the translational fixity in the Y-direction.')
    TranslationZ: DOFType = Field(default=DOFType.Free, description='Defines the translational fixity in the Z-direction.')
    RotationX: DOFType = Field(default=DOFType.Free, description='Defines the rotational fixity about the X-axis.')
    RotationY: DOFType = Field(default=DOFType.Free, description='Defines the rotational fixity about the Y-axis.')
    RotationZ: DOFType = Field(default=DOFType.Free, description='Defines the rotational fixity about the Z-axis.')
