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

from BH.oM.Analytical.Elements.IRegion import IRegion
from BH.oM.Architecture.Elements.Occupancy import Occupancy
from BH.oM.Base.BHoMObject import BHoMObject
from BH.oM.Environment.Elements.SpaceType import SpaceType as Environment_oM_SpaceType
from BH.oM.Environment.IEnvironmentObject import IEnvironmentObject
from BH.oM.Environment.SpaceCriteria.Acoustics import Acoustics as Environment_oM_Acoustics
from BH.oM.Environment.SpaceCriteria.Equipment import Equipment
from BH.oM.Environment.SpaceCriteria.Exhaust import Exhaust as Environment_oM_Exhaust
from BH.oM.Environment.SpaceCriteria.FireProtection import FireProtection as Environment_oM_FireProtection
from BH.oM.Environment.SpaceCriteria.Infiltration import Infiltration as Environment_oM_Infiltration
from BH.oM.Environment.SpaceCriteria.Lighting import Lighting
from BH.oM.Environment.SpaceCriteria.People import People
from BH.oM.Environment.SpaceCriteria.Plumbing import Plumbing as Environment_oM_Plumbing
from BH.oM.Environment.SpaceCriteria.Ventilation import Ventilation as Environment_oM_Ventilation
from BH.oM.Geometry.ICurve import ICurve
from BH.oM.Geometry.Point import Point
from BH.oM.Geometry.Polyline import Polyline
from bhom_schema._support import Polymorphic


class Space(BHoMObject, IRegion, IEnvironmentObject):
    """A space object is an analytical depiction of a room defined by its environmental conditions (internal gains)"""
    Zones: list[str] = Field(default_factory=list, description='Zones denotes the list of zones that this particular space is associated with. Zones are collections of spaces with similar internal gains and exterior envelope conditions.')
    LightingGain: list[Lighting] = Field(default_factory=list, description='Lighting gains are objects that are defined as the amount of heat contributed by light fixtures within the space')
    EquipmentGain: list[Equipment] = Field(default_factory=list, description='Equipment gains are objects that are defined as the amount of heat contributed by equipment within the space')
    PeopleGain: list[People] = Field(default_factory=list, description='People gains are objects that are defined as the amount of heat contributed by people based on their assumed activity level within the space (dancing, sitting, etc)')
    Infiltration: list[Environment_oM_Infiltration] = Field(default_factory=list, description='Infiltration gains are objects that are defined as the amount of heat or heat loss contributed by cracks in the exterior envelope of the building which allow unconditioned outside air to be introduced to the space')
    Ventilation: list[Environment_oM_Ventilation] = Field(default_factory=list, description='Ventilation are objects that define the amount of outside air that should be introduced to a space, which is typically based on the number of occupants breathing the air and the area of the space.')
    Exhaust: list[Environment_oM_Exhaust] = Field(default_factory=list, description='Exhaust are objects that define the amount of air that should be extracted from a space, which is either based on the objects within the space (toilets, showers) or the space type (kitchen, bathroom).')
    OccupantDensity: Occupancy = Field(default_factory=lambda: Occupancy(), description='Occupant Density is an object that defines the area occupied by each individual in a space (2 m2 per person).')
    Acoustics: Environment_oM_Acoustics = Field(default_factory=lambda: Environment_oM_Acoustics(), description='Acoustics for an Environments Space define the noise within the space, by noise created by the velocity of the air within the ducts in the space, the Noise Rating, and decibel.')
    Plumbing: Environment_oM_Plumbing = Field(default_factory=lambda: Environment_oM_Plumbing(), description='The plumbing attributes of a space are indicative of the amount of cold water, hot water and waste required by a space, as well as requirements for vent, floor drains, hose bibs or natural gas.')
    FireProtection: Environment_oM_FireProtection = Field(default_factory=lambda: Environment_oM_FireProtection(), description='The fire protection attributes of a space are indicative of the hazard level of the space (which influences the sprinkler count), the sprinkler system type required, and the presence of combustible materials or sloped ceilings.')
    ProjectSpaceType: str = Field(default='', description='Project Space Type is a string that defines how the space is used on a given project (Museum, Corridor, etc)')
    SpaceType: Environment_oM_SpaceType = Field(default=Environment_oM_SpaceType.Undefined, description='Space Type is an enum that defines how the space is used (Museum, Corridor, etc)')
    Location: Point = Field(default_factory=lambda: Point(), description='A point in 3D space providing a location point of the space')
    Perimeter: Polymorphic[ICurve] = Field(default_factory=lambda: Polyline(), description='A 2D curve defining the external boundaries of the floor of the space')
