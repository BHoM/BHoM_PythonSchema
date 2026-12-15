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
from BH.oM.MEP.Equipment.Parts.IPart import IPart


class AirHandlingUnitBase(BHoMObject, IPart):
    """Air Handling Units are devices which house fans, filter, coils, and energy wheels which produce heated and cooled fresh/partially recirculated air to a building"""
    TotalSupplyAirFlow: float = Field(default=0.0, description='Total Supply Airflow accounts for the total amount of air supplied to the building by the Air Handling Unit')
    TotalSupplyAirExternalStaticPressure: float = Field(default=0.0, description='Total supply external static pressure denotes the resistance within the system that the supply fan has to overcome from filters, grilles, coils, etc')
    TotalReturnAirFlow: float = Field(default=0.0, description='Total Return Airflow accounts for the total amount of air returned from the building to the Air Handling Unit')
    TotalReturnAirExternalStaticPressure: float = Field(default=0.0, description='Total return external static pressure denotes the resistance within the system that the return fan has to overcome from grilles, ducts, etc')
    TotalDesignOutdoorAirFlow: float = Field(default=0.0, description='Total Design Outdoor Airflow accounts for the total amount of outdoor air introduced to the supply air that goes to the building from the Air Handling Unit')
    DemandControlledVentilationMinimumOutdoorAirFlow: float = Field(default=0.0, description='Demand Controlled Ventilation Minimum Outdoor Airflow denotes that amount of outdoor air that is required to be supplied to the building, at a minimum')
    TotalOutdoorAirFlowExternalStaticPressure: float = Field(default=0.0, description='Total outdoor air external static pressure denotes the resistance within the system that the outdoor air intake fan has to overcome')
    TotalReliefAirFlow: float = Field(default=0.0, description='Total Relief Airflow accounts for the total amount of extract/exhaust air that is removed from the system and introduced to the atmosphere')
    TotalReliefExternalStaticPressure: float = Field(default=0.0, description='Total Relief Airflow external static pressure denotes the resistance within the system that the relief/extract/exhaust fan has to overcome')
    SupplyAirEconomiser: bool = Field(default=False, description='Supply Air Economisers allow additional outdoor air to be introduced to the system when outdoor conditions are favorable (typically cool and dry)')
    WaterEconomiser: bool = Field(default=False, description='Water Economisers allow returned fluids to be introduced to the system when conditions are favorable')
