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

from BH.oM.Verification.Conditions.Formula import Formula
from BH.oM.Verification.Conditions.ICondition import ICondition
from BH.oM.Verification.Conditions.IValueSource import IValueSource
from bhom_schema._support import Polymorphic, SchemaModel


class FormulaCondition(SchemaModel, ICondition):
    """Condition that verifies an object based on a given formula."""
    Inputs: dict[str, Polymorphic[IValueSource]] = Field(default_factory=dict, description='Initial values to be extracted from the verified object.\nKeys are the names of variables to be used in the calculations.\nValues are value sources to extract the values from.')
    CalculationFormulae: dict[str, Formula] = Field(default_factory=dict, description='Formulae to calculate the variables to be verified in the verification formula.\nFormulae can be chained, i.e. one calculated variable can be derived from the previously calculated ones.\nKeys are the names of variables to be used in the calculations.\nValues are the formulae correspondent to each given variable name.')
    VerificationFormula: Formula | None = Field(default=None, description="Final formula to verify, needs to return a Boolean value, e.g. 'a > b'.")
