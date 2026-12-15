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
from BH.oM.Dimensional.IElement0D import IElement0D
from BH.oM.Dimensional.IElementM import IElementM
from BH.oM.Geometry.Point import Point
from BH.oM.Security.Enums.CameraType import CameraType
from BH.oM.Security.Enums.MountingType import MountingType
from bhom_schema._support import Quantity


class CameraDevice(BHoMObject, IElement0D, IElementM):
    """A camera object is a electronic security device typically used in closed-circuit television (CCTV) systems."""
    EyePosition: Point = Field(default_factory=lambda: Point(), description='The point at which the Camera is installed, known as the eye position.')
    TargetPosition: Point = Field(default_factory=lambda: Point(), description='The point at which the Camera is looking at, known as the target position.')
    Angle: Annotated[float, Quantity('Angle', 'rad')] = Field(default=0.0, description='Angle of the Camera, known as the real-world angle of what the camera views.')
    Mounting: MountingType = Field(default=MountingType.Undefined, description="The Camera mounting type that describes how it's installed.")
    Type: CameraType = Field(default=CameraType.Undefined, description='The Camera type that describes its characteristics.')
    Megapixels: float = Field(default=0.0, description='The Camera megapixels that determines its image quality.')
