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

from bhom_schema._support import BHoMEnum


class DOFType(BHoMEnum):
    """Enumerator outlining the fixity of a particular degree of freedom. Controls if the DOF should be free, fixed or stiffness based."""
    # Free to translate or rotate, depending on the DOF.
    Free = 0
    # Fixed in translation or rotation, depending on the DOF.
    Fixed = 1
    # Zero stiffness in the positive direction.
    FixedNegative = 2
    # Zero stiffness in the negative direction.
    FixedPositive = 3
    # Linear spring constant.
    Spring = 4
    # Nonlinear, zero stiffness in the positive direction.
    SpringNegative = 5
    # Nonlinear, zero stiffness in the negative direction.
    SpringPositive = 6
    # Spring stiffness between 0-1 relates to the element to which the DOF applies (e.g. bar end stiffness).
    SpringRelative = 7
    # Nonlinear, Spring stiffness between 0-1 relates to the element to which the DOF applies (e.g. bar end stiffness), zero stiffness in the positive direction.
    SpringRelativeNegative = 8
    # Nonlinear, Spring stiffness between 0-1 relates to the element to which the DOF applies (e.g. bar end stiffness), zero stiffness in the negative direction.
    SpringRelativePositive = 9
    # Nonlinear spring model.
    NonLinear = 10
    # Friction model (relative to the load applied).
    Friction = 11
    # Damped velocities/accelerations.
    Damped = 12
    # Gap model.
    Gap = 13
