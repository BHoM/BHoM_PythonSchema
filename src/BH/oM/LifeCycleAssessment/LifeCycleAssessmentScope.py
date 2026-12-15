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

from BH.oM.Base.IFragment import IFragment
from BH.oM.Environment.Climate.Location import Location as Environment_oM_Location
from BH.oM.LifeCycleAssessment.GravityStructuralMaterial import GravityStructuralMaterial as LifeCycleAssessment_oM_GravityStructuralMaterial
from BH.oM.LifeCycleAssessment.LateralStructuralMaterial import LateralStructuralMaterial as LifeCycleAssessment_oM_LateralStructuralMaterial
from BH.oM.LifeCycleAssessment.LevelOfDevelopment import LevelOfDevelopment as LifeCycleAssessment_oM_LevelOfDevelopment
from BH.oM.LifeCycleAssessment.Module import Module
from BH.oM.LifeCycleAssessment.ProjectType import ProjectType as LifeCycleAssessment_oM_ProjectType
from BH.oM.LifeCycleAssessment.SeismicDesignCategory import SeismicDesignCategory as LifeCycleAssessment_oM_SeismicDesignCategory
from BH.oM.LifeCycleAssessment.WindSpeedCategory import WindSpeedCategory as LifeCycleAssessment_oM_WindSpeedCategory
from bhom_schema._support import Quantity, SchemaModel


class LifeCycleAssessmentScope(SchemaModel, IFragment):
    """The Life Cycle Assessment Scope fragment intends to provide a method of reporting project criteria (name, area, type, location). This object may be used for studies at any stage of development and can serve as a true means of 'apples to apples' comparison when catalogued. The information provided within this object is utilised for database construction and organisation only, therefore all values will not effect the overall life cycle assessment results."""
    AdditionalNotes: str = Field(default='N/A', description='Additional notes should convey project design constraints (eg design for seismic activity) that could affect the overall embodied carbon.')
    BiogenicCarbon: bool = Field(default=False, description='Biogenic Carbon is a true/false that indicates that the project contains materials that originated from a biological source (trees, soil), these materials have the ability sequester/store carbon.')
    BuildingLifespan: int = Field(default=0, description='The assumed lifespan of the building being evaluated.  These values are for categorisation purposes only and will not effect the overall results.')
    ConstructionScopeNew: bool = Field(default=False, description='Identifies the overall construction scope for the project. Set True if New Construction exists within your project.')
    ConstructionScopeRenovation: bool = Field(default=False, description='Identifies the overall construction scope for the project. Set True if Renovation exists within your project.')
    ContactName: str = Field(default='No contact provided.', description='The Contact Name denotes the person/people who performed the LCA study.')
    GravityStructuralMaterial: LifeCycleAssessment_oM_GravityStructuralMaterial = Field(default=LifeCycleAssessment_oM_GravityStructuralMaterial.Undefined, description='The primary structural system providing gravity support for the building.')
    LateralStructuralMaterial: LifeCycleAssessment_oM_LateralStructuralMaterial = Field(default=LifeCycleAssessment_oM_LateralStructuralMaterial.Undefined, description='The primary structural system providing lateral support for the building.')
    LevelOfDevelopment: LifeCycleAssessment_oM_LevelOfDevelopment = Field(default=LifeCycleAssessment_oM_LevelOfDevelopment.Undefined, description='Typically a term utilised in BIM practices to clearly identify the scope of work being account for. Equivalents for LOD classifications can offen times be linked to design and construction phases common to the projects locale.')
    LifeCycleAssessmentPhases: list[Module] = Field(default_factory=list, description='This is a list of life cycle assessment phases to be accounted for within this assessment. These values are for categorisation purposes only and will not effect the overall results.')
    ProjectType: LifeCycleAssessment_oM_ProjectType = Field(default=LifeCycleAssessment_oM_ProjectType.Undefined, description='A general classification of the buildings primary function. This value is for categorisation purposes only and will not effect the overall results.')
    ProjectName: str = Field(default='Please provided a project name.', description='The Project Name denotes the name of the project for reporting purposes.')
    ProjectArea: Annotated[float, Quantity('Area', 'm²')] = Field(default=float('nan'), description='The Project Area (m2) denotes the more precise project area which will allow assessment of kgCO2eq/m2 metrics.')
    SeismicDesignCategory: LifeCycleAssessment_oM_SeismicDesignCategory = Field(default=LifeCycleAssessment_oM_SeismicDesignCategory.Undefined, description="Seismic Design Category is a classification assigned to a structure based on it's occupancy category, and the severity of the design earthquake ground motion. These categories are currently in reference to ASCE 7-05.")
    WindSpeedCategory: LifeCycleAssessment_oM_WindSpeedCategory = Field(default=LifeCycleAssessment_oM_WindSpeedCategory.Undefined, description='Wind speed category is in reference to the Beaufort Scale of wind speeds. Values are arranged from 0-12 equivalent, 0 being Calm and 12 being Hurricane, and are used only to represent an average site-based, wind condition. Specific informaion on categorisation can be found at https://www.spc.noaa.gov/faq/tornado/beaufort.html')
    Location: Environment_oM_Location | None = Field(default=None, description='Provide the projects geographic location for database organisation purposes. This value is for categorisation purposes only and will not effect the overall results.')
