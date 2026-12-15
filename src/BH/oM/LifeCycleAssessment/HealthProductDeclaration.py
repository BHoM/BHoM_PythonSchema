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

from BH.oM.Base.BHoMObject import BHoMObject


class HealthProductDeclaration(BHoMObject):
    MasterFormat: str = ''
    Uniformats: str = ''
    CancerOrange: float = float('nan')
    DevelopmentalOrange: float = float('nan')
    EndocrineOrange: float = float('nan')
    EyeIrritationOrange: float = float('nan')
    MammalianOrange: float = float('nan')
    MutagenicityOrange: float = float('nan')
    NeurotoxicityOrange: float = float('nan')
    OrganToxicantOrange: float = float('nan')
    ReproductiveOrange: float = float('nan')
    RespiratoryOrange: float = float('nan')
    RespiratoryOccupationalOnlyOrange: float = float('nan')
    SkinSensitizationOrange: float = float('nan')
    CancerRed: float = float('nan')
    CancerOccupationalOnlyRed: float = float('nan')
    DevelopmentalRed: float = float('nan')
    MutagenicityRed: float = float('nan')
    PersistantBioaccumulativeToxicantRed: float = float('nan')
    ReproductiveRed: float = float('nan')
    RespiratoryRed: float = float('nan')
    PersistantBioaccumulativeToxicantPurple: float = float('nan')
