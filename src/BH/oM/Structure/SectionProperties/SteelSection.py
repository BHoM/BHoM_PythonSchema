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
from BH.oM.Base.IImmutable import IImmutable
from BH.oM.Spatial.ShapeProfiles.IProfile import IProfile
from BH.oM.Structure.MaterialFragments.IMaterialFragment import IMaterialFragment
from BH.oM.Structure.SectionProperties.ISteelSection import ISteelSection
from BH.oM.Structure.SectionProperties.SteelFabrication import SteelFabrication
from BH.oM.Structure.SectionProperties.SteelPlateRestraint import SteelPlateRestraint
from bhom_schema._support import Polymorphic, Quantity


class SteelSection(BHoMObject, IImmutable, ISteelSection):
    """Steel section to be used on Bars. Defined by a section profile."""
    Name: str = Field(description='A unique Name is required for some structural packages to create and identify the object.')
    Fabrication: SteelFabrication = Field(description='The fabrication method used for the section.')
    PlateRestraint: SteelPlateRestraint = Field(description='Defines whether any of the plates of the section have any external restraint, from for example a connecting slab.')
    Material: Polymorphic[IMaterialFragment] = Field(description='Homogeneous material used throughout the full section.')
    SectionProfile: Polymorphic[IProfile] = Field(description='Profile of the section, containing dimensions and section geometry.')
    Area: Annotated[float, Quantity('Area', 'm²')] = Field(description='Gross Area of the cross section.')
    Rgy: Annotated[float, Quantity('Length', 'm')] = Field(description='Radius of Gyration about the local Y-Axis.')
    Rgz: Annotated[float, Quantity('Length', 'm')] = Field(description='Radius of Gyration about the local Z-Axis.')
    J: Annotated[float, Quantity('TorsionConstant', 'm⁴')] = Field(description='Torsion Constant.')
    Iy: Annotated[float, Quantity('SecondMomentOfArea', 'm⁴')] = Field(description='Moment of Inertia about the local Y-Axis.')
    Iz: Annotated[float, Quantity('SecondMomentOfArea', 'm⁴')] = Field(description='Moment of Inertia about the local Z-Axis.')
    Iw: Annotated[float, Quantity('WarpingConstant', 'm⁶')] = Field(description='Warping Constant.')
    Wely: Annotated[float, Quantity('SectionModulus', 'm³')] = Field(description='Elastic Modulus of the section about the local Y-Axis.')
    Welz: Annotated[float, Quantity('SectionModulus', 'm³')] = Field(description='Elastic Modulus of the section about the local Z-Axis.')
    Wply: Annotated[float, Quantity('SectionModulus', 'm³')] = Field(description='Plastic Modulus of the section about the local Y-Axis.')
    Wplz: Annotated[float, Quantity('SectionModulus', 'm³')] = Field(description='Plastic Modulus of the section about the local Z-Axis.')
    CentreZ: Annotated[float, Quantity('Length', 'm')] = Field(description='Geometric centre of the section in the local Z direction.')
    CentreY: Annotated[float, Quantity('Length', 'm')] = Field(description='Geometric centre of the section in the local Y direction.')
    Vz: Annotated[float, Quantity('Length', 'm')] = Field(description='Z distance from the centroid of the section to top edge of the section.')
    Vpz: Annotated[float, Quantity('Length', 'm')] = Field(description='Z distance from the centroid of the section to bottom edge of the section.')
    Vy: Annotated[float, Quantity('Length', 'm')] = Field(description='Y distance from the centroid of the section to right edge of the section.')
    Vpy: Annotated[float, Quantity('Length', 'm')] = Field(description='Y distance from the centroid of the section to Left edge of the section.')
    Asy: Annotated[float, Quantity('Area', 'm²')] = Field(description='Shear Area in the local Y direction.')
    Asz: Annotated[float, Quantity('Area', 'm²')] = Field(description='Shear Area in the local Z direction.')
