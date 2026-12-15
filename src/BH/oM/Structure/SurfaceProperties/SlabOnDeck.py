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
from BH.oM.Structure.MaterialFragments.IMaterialFragment import IMaterialFragment
from BH.oM.Structure.SurfaceProperties.ISurfaceProperty import ISurfaceProperty
from BH.oM.Structure.SurfaceProperties.PanelDirection import PanelDirection
from BH.oM.Structure.SurfaceProperties.PanelType import PanelType as Structure_oM_PanelType
from bhom_schema._support import Polymorphic, Quantity


class SlabOnDeck(BHoMObject, ISurfaceProperty):
    """Property for 2D analytical elements representing a slab on a corrugated deck. Generally used to represent concrete on metal deck."""
    Name: str | None = Field(default=None, description='A unique name is required for some structural packages to create and identify the object.')
    Material: Polymorphic[IMaterialFragment] | None = Field(default=None, description='The primary material for the SurfaceProperty, representing the material above the corrugated deck, generally concrete.')
    DeckMaterial: Polymorphic[IMaterialFragment] | None = Field(default=None, description='The secondary material for the SurfaceProperty, representing the corrugated deck, generally steel.')
    SlabThickness: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='The thickness of slab above the top flute of the deck ribs.')
    Direction: PanelDirection = Field(default=PanelDirection.X, description='Specifies if the ribs are running in local x or y direction.')
    DeckName: str | None = Field(default=None, description='The name of the deck used; especially important if it is a specific manufactured product.')
    DeckHeight: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Nominal height of the metal deck, from top flute to bottom flute.')
    DeckSpacing: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Centre-centre distance between the ribs. Measured perpendicular to the rib direction. If this length is greater than the sum of BottomWidth and TopWidth, the deck is trapezoidal. If lesser, the deck has a dovetail shape.')
    DeckBottomWidth: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Width of bottom flute.')
    DeckTopWidth: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Width of the top flute.')
    DeckThickness: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Thickness of the decking stock. This is generally very small compared to the total thickness of the slab')
    DeckVolumeFactor: float = Field(default=0.0, description='The ratio between the actual volume of deck material in a given panel and the value calculated as DeckThickness * area of the panel.')
    PanelType: Structure_oM_PanelType = Field(default=Structure_oM_PanelType.Slab, description='Defines what type of element this property will be used. Used by some analysis packages.')
