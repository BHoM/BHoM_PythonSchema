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

from __future__ import annotations

from BH.oM.Structure.FloorSystem.ISecondaryBeamConfiguration_2 import ISecondaryBeamConfiguration_2
from BH.oM.Structure.SectionProperties.IGeometricalSection import IGeometricalSection
from BH.oM.Structure.SectionProperties.TimberSection import TimberSection
from bhom_schema._support import Polymorphic


class ITimberSecondaryBeamConfiguration_1[TPrimary: Polymorphic[IGeometricalSection]](ISecondaryBeamConfiguration_2[TPrimary, TimberSection]):
    """Interface for floor configurations with timber secondary beams spanning between primary beams of any section type."""
