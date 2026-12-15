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
from BH.oM.Graphics.Components.Boxes import Boxes as Graphics_oM_Boxes
from BH.oM.Graphics.Components.Links import Links as Graphics_oM_Links
from BH.oM.Graphics.Views.IView import IView
from BH.oM.Graphics.Views.ViewConfig import ViewConfig as Graphics_oM_ViewConfig


class DependencyChart(BHoMObject, IView):
    """Scale for mapping from a discrete domain and range."""
    Boxes: Graphics_oM_Boxes | None = None
    Links: Graphics_oM_Links | None = None
    ViewConfig: Graphics_oM_ViewConfig = Field(default_factory=lambda: Graphics_oM_ViewConfig())
