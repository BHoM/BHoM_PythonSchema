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


class SpaceType(BHoMEnum):
    """The main use of a space (e.g. Classroom, Lobby, Open Office)"""
    Undefined = 0
    ActiveStorage = 1
    Assembly = 2
    AtriumAdditionalFloor = 3
    AtriumFloors1to3 = 4
    AudienceSeating = 5
    Baggage = 6
    BankVault = 7
    Barber = 8
    Bathroom = 9
    Bedroom = 10
    Casino = 11
    Classroom = 12
    ComputerLab = 13
    Concourse = 14
    Conference = 15
    ConfinementCell = 16
    ConventionCenter = 17
    Corridor = 18
    Courtroom = 19
    Daycare = 20
    Dining = 21
    EmergencyRoom = 22
    ExamRoom = 23
    FellowshipHall = 24
    FireStation = 25
    FoodPreparation = 26
    Freezer = 27
    GameArcade = 28
    Garage = 29
    GeneralIndustry = 30
    Hospital = 31
    Hotel = 32
    InactiveStorage = 33
    IndoorSwimmingPool = 34
    IntensePhysicalActivity = 35
    ITServerRoom = 36
    JudgesChambers = 37
    Kitchen = 38
    Laboratory = 39
    Laundry = 40
    LectureHall = 41
    Library = 42
    LibraryAV = 43
    LibraryCataloguing = 44
    LivingQuarters = 45
    Lobby = 46
    LockerRoom = 47
    Lounge = 48
    MailRoom = 49
    Manufacturing = 50
    MEP = 51
    ModeratePhysicalActivity = 52
    Motel = 53
    MuseumGallery = 54
    MuseumRestoration = 55
    NailSalon = 56
    OfficeEnclosed = 57
    OfficeOpen = 58
    OperatingRoom = 59
    PatientRoom = 60
    PetShop = 61
    Pharmacy = 62
    PhotoStudio = 63
    PhysicalTherapy = 64
    Plenum = 65
    Reception = 66
    Restroom = 67
    Retail = 68
    SportsArena = 69
    Stage = 70
    Stairs = 71
    Storage = 72
    TelephoneCloset = 73
    TicketCounter = 74
    Warehouse = 75
    Workshop = 76
    Worship = 77
    Unconditioned = 78
