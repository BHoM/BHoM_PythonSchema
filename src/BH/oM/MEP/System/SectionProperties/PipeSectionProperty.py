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
from BH.oM.Base.IImmutable import IImmutable
from BH.oM.MEP.System.SectionProperties.IFlowSectionProperty import IFlowSectionProperty
from BH.oM.MEP.System.SectionProperties.SectionProfile import SectionProfile as MEP_oM_SectionProfile
from BH.oM.Physical.Materials.Material import Material


class PipeSectionProperty(BHoMObject, IImmutable, IFlowSectionProperty):
    PipeMaterial: Material = Field(description='The pipe material is the primary material that the pipe is composed of (copper, black steel, PEX)')
    InsulationMaterial: Material = Field(description='The insulation is the layer of material outside of the pipe material, meant to insulate the internal conditions of the material being conveyed.')
    SectionProfile: MEP_oM_SectionProfile = Field(description='The section profile of the object that will determine its use within a System.')
    ElementSolidArea: float = Field(description="This area takes the element's thickness into account to determine the actual area of the 'solid' portion of the element's composite ShapeProfiles.")
    ElementVoidArea: float = Field(description="The interior area within the element's shapeProfile. This corresponds to the actual open area less any material thickness.")
    LiningSolidArea: float = Field(description='The solid area of the lining within the element. This area takes into account the ElementSolidArea.')
    LiningVoidArea: float = Field(description='The innermost, open area within the Element and its interior lining. This corresponds to the actual open area of the element.')
    InsulationSolidArea: float = Field(description='The actual area of the exterior insulation material.')
    InsulationVoidArea: float = Field(description="The interior area within the Insulation. This should correspond to the element's height and width properties.")
