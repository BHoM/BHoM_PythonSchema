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
from BH.oM.Humans.BodyParts.Head import Head as Humans_oM_Head
from BH.oM.Humans.BodyParts.LeftFoot import LeftFoot as Humans_oM_LeftFoot
from BH.oM.Humans.BodyParts.LeftHand import LeftHand as Humans_oM_LeftHand
from BH.oM.Humans.BodyParts.LeftHip import LeftHip as Humans_oM_LeftHip
from BH.oM.Humans.BodyParts.LeftLowerArm import LeftLowerArm as Humans_oM_LeftLowerArm
from BH.oM.Humans.BodyParts.LeftLowerLeg import LeftLowerLeg as Humans_oM_LeftLowerLeg
from BH.oM.Humans.BodyParts.LeftShoulder import LeftShoulder as Humans_oM_LeftShoulder
from BH.oM.Humans.BodyParts.LeftThumb import LeftThumb as Humans_oM_LeftThumb
from BH.oM.Humans.BodyParts.LeftUpperArm import LeftUpperArm as Humans_oM_LeftUpperArm
from BH.oM.Humans.BodyParts.LeftUpperLeg import LeftUpperLeg as Humans_oM_LeftUpperLeg
from BH.oM.Humans.BodyParts.Neck import Neck as Humans_oM_Neck
from BH.oM.Humans.BodyParts.RightFoot import RightFoot as Humans_oM_RightFoot
from BH.oM.Humans.BodyParts.RightHand import RightHand as Humans_oM_RightHand
from BH.oM.Humans.BodyParts.RightHip import RightHip as Humans_oM_RightHip
from BH.oM.Humans.BodyParts.RightLowerArm import RightLowerArm as Humans_oM_RightLowerArm
from BH.oM.Humans.BodyParts.RightLowerLeg import RightLowerLeg as Humans_oM_RightLowerLeg
from BH.oM.Humans.BodyParts.RightShoulder import RightShoulder as Humans_oM_RightShoulder
from BH.oM.Humans.BodyParts.RightThumb import RightThumb as Humans_oM_RightThumb
from BH.oM.Humans.BodyParts.RightUpperArm import RightUpperArm as Humans_oM_RightUpperArm
from BH.oM.Humans.BodyParts.RightUpperLeg import RightUpperLeg as Humans_oM_RightUpperLeg
from BH.oM.Humans.BodyParts.Spine import Spine as Humans_oM_Spine
from BH.oM.Humans.IHumanRole import IHumanRole


class Skeleton(BHoMObject, IHumanRole):
    Head: Humans_oM_Head = Field(default_factory=lambda: Humans_oM_Head())
    RightHand: Humans_oM_RightHand = Field(default_factory=lambda: Humans_oM_RightHand())
    LeftHand: Humans_oM_LeftHand = Field(default_factory=lambda: Humans_oM_LeftHand())
    RightThumb: Humans_oM_RightThumb = Field(default_factory=lambda: Humans_oM_RightThumb())
    LeftThumb: Humans_oM_LeftThumb = Field(default_factory=lambda: Humans_oM_LeftThumb())
    Neck: Humans_oM_Neck = Field(default_factory=lambda: Humans_oM_Neck())
    RightShoulder: Humans_oM_RightShoulder = Field(default_factory=lambda: Humans_oM_RightShoulder())
    LeftShoulder: Humans_oM_LeftShoulder = Field(default_factory=lambda: Humans_oM_LeftShoulder())
    Spine: Humans_oM_Spine = Field(default_factory=lambda: Humans_oM_Spine())
    RightHip: Humans_oM_RightHip = Field(default_factory=lambda: Humans_oM_RightHip())
    LeftHip: Humans_oM_LeftHip = Field(default_factory=lambda: Humans_oM_LeftHip())
    RightUpperArm: Humans_oM_RightUpperArm = Field(default_factory=lambda: Humans_oM_RightUpperArm())
    LeftUpperArm: Humans_oM_LeftUpperArm = Field(default_factory=lambda: Humans_oM_LeftUpperArm())
    RightLowerArm: Humans_oM_RightLowerArm = Field(default_factory=lambda: Humans_oM_RightLowerArm())
    LeftLowerArm: Humans_oM_LeftLowerArm = Field(default_factory=lambda: Humans_oM_LeftLowerArm())
    RightUpperLeg: Humans_oM_RightUpperLeg = Field(default_factory=lambda: Humans_oM_RightUpperLeg())
    LeftUpperLeg: Humans_oM_LeftUpperLeg = Field(default_factory=lambda: Humans_oM_LeftUpperLeg())
    RightLowerLeg: Humans_oM_RightLowerLeg = Field(default_factory=lambda: Humans_oM_RightLowerLeg())
    LeftLowerLeg: Humans_oM_LeftLowerLeg = Field(default_factory=lambda: Humans_oM_LeftLowerLeg())
    RightFoot: Humans_oM_RightFoot = Field(default_factory=lambda: Humans_oM_RightFoot())
    LeftFoot: Humans_oM_LeftFoot = Field(default_factory=lambda: Humans_oM_LeftFoot())
