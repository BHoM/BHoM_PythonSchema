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


class RICSCategory(BHoMEnum):
    """A building element category from the RICS Whole Life Carbon Assessment standard, version 2 (2023), which breaks a building down into the elements that carbon is reported against. The categories are hierarchical: each member carries its code (for example 2.1.2) and the reporting stage it belongs to (1 concept, 2 planning, 3 post-completion, or 0 for a grouping that is not itself selectable) as attributes, and a detailed category rolls up into the coarser ones whose code it starts with. Members are named after their code, with the dots replaced by underscores. Source: the RICS Whole Life Carbon Assessment standard, published by RICS. Its supporting building element categories spreadsheet holds the scope notes for each category."""
    Undefined = 0
    _0_1 = 1
    _0_1_1 = 2
    _0_1_1_1 = 3
    _0_1_1_2 = 4
    _0_1_2 = 5
    _0_1_2_1 = 6
    _0_1_2_2 = 7
    _0_1_2_3 = 8
    _0_1_2_4 = 9
    _0_1_2_5 = 10
    _0_1_2_6 = 11
    _1 = 12
    _1_1 = 13
    _1_2 = 14
    _1_2_1 = 15
    _1_2_2 = 16
    _1_2_3 = 17
    _2 = 18
    _2_1 = 19
    _2_1_1 = 20
    _2_1_2 = 21
    _2_2 = 22
    _2_2_1 = 23
    _2_2_2 = 24
    _2_3 = 25
    _2_4 = 26
    _2_4_1 = 27
    _2_4_2 = 28
    _2_4_3 = 29
    _2_5 = 30
    _2_5_1 = 31
    _2_5_2 = 32
    _2_5_3 = 33
    _2_5_4 = 34
    _2_6 = 35
    _2_6_1 = 36
    _2_6_2 = 37
    _2_6_3 = 38
    _2_7 = 39
    _2_7_1 = 40
    _2_7_2 = 41
    _2_8 = 42
    _3 = 43
    _3_1 = 44
    _3_2 = 45
    _3_2_1 = 46
    _3_2_2 = 47
    _3_2_3 = 48
    _3_3 = 49
    _4 = 50
    _4_1 = 51
    _4_2 = 52
    _4_3 = 53
    _4_4 = 54
    _4_5 = 55
    _4_6 = 56
    _5 = 57
    _5_1 = 58
    _5_1_1 = 59
    _5_1_2 = 60
    _5_1_2_1 = 61
    _5_1_2_2 = 62
    _5_1_3 = 63
    _5_1_3_1 = 64
    _5_1_3_2 = 65
    _5_2 = 66
    _5_2_1 = 67
    _5_2_1_1 = 68
    _5_2_1_2 = 69
    _5_2_1_3 = 70
    # If the system does both heating and cooling, include it in heating (5.2.1).
    _5_2_2 = 71
    _5_2_2_1 = 72
    _5_2_2_2 = 73
    _5_2_3 = 74
    _5_2_4 = 75
    _5_2_4_1 = 76
    _5_2_4_2 = 77
    _5_2_4_3 = 78
    _5_3 = 79
    _5_3_1 = 80
    _5_3_1_1 = 81
    _5_3_1_2 = 82
    _5_3_1_3 = 83
    _5_3_1_4 = 84
    _5_3_2 = 85
    _5_3_2_1 = 86
    _5_3_2_2 = 87
    _5_3_2_3 = 88
    _5_3_2_4 = 89
    _5_3_2_5 = 90
    _5_3_2_6 = 91
    _5_4 = 92
    _5_4_1 = 93
    _5_4_1_1 = 94
    _5_4_1_2 = 95
    _5_5 = 96
    _5_5_1 = 97
    _5_5_1_1 = 98
    _5_5_1_2 = 99
    _5_5_1_3 = 100
    _5_5_2 = 101
    _5_5_3 = 102
    _5_5_3_2 = 103
    _5_5_3_3 = 104
    _5_5_4 = 105
    _5_5_5 = 106
    _5_5_6 = 107
    _6 = 108
    _7 = 109
    _7_1 = 110
    _7_2 = 111
    _7_3 = 112
    _8 = 113
    _8_1 = 114
    _8_1_1 = 115
    _8_1_2 = 116
    _8_1_3 = 117
    _8_2 = 118
    _8_3 = 119
    _8_3_1 = 120
    _8_3_2 = 121
    _8_3_3 = 122
    _9 = 123
