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


class Legend(BHoMEnum):
    """Geology description expressed as a single legend code based on the AGS schema v4.1."""
    # Sand Backfill from the AGS schema added on 25/05/2010.
    SandBackfill = 901
    # Gravel Backfill from the AGS schema added on 25/05/2010.
    GravelBackfill = 902
    # Bentonite from the AGS schema added on 25/05/2010.
    Bentonite = 903
    # Grout from the AGS schema added on 25/05/2010.
    Grout = 904
    # Arisings from the AGS schema added on 25/05/2010.
    Arisings = 905
    # Concrete from the AGS schema added on 25/05/2010.
    Concrete = 906
    # Asphalt from the AGS schema added on 24/12/2013.
    Asphalt = 907
    # Ballast from the AGS schema added on 24/12/2013.
    Ballast = 908
    # Upstanding Cover from the AGS schema added on 24/12/2013.
    UpstandingCover = 909
    # Flush Cover from the AGS schema added on 24/12/2013.
    FlushCover = 910
    # Paving Slab from the AGS schema added on 09/01/2014.
    PavingSlab = 912
    # Timber from the AGS schema added on 03/11/2017.
    Timber = 913
    # Mortar from the AGS schema added on 08/12/2020.
    Mortar = 914
    # Void from the AGS schema added on 06/07/2016.
    Void = 999
    # Topsoil from the AGS schema added on 25/05/2010.
    Topsoil = 101
    # Made Ground from the AGS schema added on 25/05/2010.
    MadeGround = 102
    # Bituminous Material from the AGS schema added on 25/05/2010.
    BituminousMaterial = 103
    # Concrete from the AGS schema added on 25/05/2010.
    ConcreteMaterial = 104
    # Wood from the AGS schema added on 17/05/2016.
    Wood = 105
    # Brickwork from the AGS schema added on 20/01/2021.
    Brickwork = 108
    # Clay from the AGS schema added on 25/05/2010.
    Clay = 201
    # Silty Clay from the AGS schema added on 25/05/2010.
    SiltyClay = 202
    # Sandy Clay from the AGS schema added on 25/05/2010.
    SandyClay = 203
    # Gravelly Clay from the AGS schema added on 25/05/2010.
    GravellyClay = 204
    # Cobbly Clay from the AGS schema added on 25/05/2010.
    CobblyClay = 205
    # Bouldery Clay from the AGS schema added on 25/05/2010.
    BoulderyClay = 206
    # Silty Sandy Clay from the AGS schema added on 25/05/2010.
    SiltySandyClay = 207
    # Silty Gravelly Clay from the AGS schema added on 25/05/2010.
    SiltyGravellyClay = 208
    # Silty Cobbly Clay from the AGS schema added on 25/05/2010.
    SiltyCobblyClay = 209
    # Silty Bouldery Clay from the AGS schema added on 25/05/2010.
    SiltyBoulderyClay = 210
    # Silty Sandy Gravelly Clay from the AGS schema added on 25/05/2010.
    SiltySandyGravellyClay = 211
    # Silty Sandy Cobbly Clay from the AGS schema added on 25/05/2010.
    SiltySandyCobblyClay = 212
    # Silty Sandy Bouldery Clay from the AGS schema added on 25/05/2010.
    SiltySandyBoulderyClay = 213
    # Silty Sandy Gravelly Cobbly Clay from the AGS schema added on 25/05/2010.
    SiltySandyGravellyCobblyClay = 214
    # Silty Sandy Gravelly Bouldery Clay from the AGS schema added on 25/05/2010.
    SiltySandyGravellyBoulderyClay = 215
    # Silty Sandy Gravelly Cobbly Bouldery Clay from the AGS schema added on 25/05/2010.
    SiltySandyGravellyCobblyBoulderyClay = 216
    # Silty Sandy Organic Clay from the AGS schema added on 25/05/2010.
    SiltySandyOrganicClay = 217
    # Silty Sandy Gravelly Organic Clay from the AGS schema added on 25/05/2010.
    SiltySandyGravellyOrganicClay = 218
    # Silty Organic Clay from the AGS schema added on 25/05/2010.
    SiltyOrganicClay = 219
    # Sandy Gravelly Clay from the AGS schema added on 25/05/2010.
    SandyGravellyClay = 220
    # Sandy Cobbly Clay from the AGS schema added on 25/05/2010.
    SandyCobblyClay = 222
    # Sandy Bouldery Clay from the AGS schema added on 25/05/2010.
    SandyBoulderyClay = 223
    # Sandy Gravelly Cobbly Clay from the AGS schema added on 25/05/2010.
    SandyGravellyCobblyClay = 224
    # Sandy Gravelly Bouldery Clay from the AGS schema added on 25/05/2010.
    SandyGravellyBoulderyClay = 225
    # Sandy Gravelly Cobbly Bouldery Clay from the AGS schema added on 25/05/2010.
    SandyGravellyCobblyBoulderyClay = 226
    # Sandy Organic Clay from the AGS schema added on 25/05/2010.
    SandyOrganicClay = 227
    # Sandy Gravelly Organic Clay from the AGS schema added on 25/05/2010.
    SandyGravellyOrganicClay = 228
    # Organic Clay from the AGS schema added on 25/05/2010.
    OrganicClay = 229
    # Gravelly Cobbly Clay from the AGS schema added on 04/04/2017.
    GravellyCobblyClay = 230
    # Silty Gravelly Cobbly Clay from the AGS schema added on 17/05/2017.
    SiltyGravellyCobblyClay = 231
    # Silt from the AGS schema added on 25/05/2010.
    Silt = 301
    # Clay/Silt from the AGS schema added on 25/05/2010.
    ClayOrSilt = 302
    # Sandy Silt from the AGS schema added on 25/05/2010.
    SandySilt = 303
    # Gravelly Silt from the AGS schema added on 25/05/2010.
    GravellySilt = 304
    # Organic Silt from the AGS schema added on 25/05/2010.
    OrganicSilt = 305
    # Clayey Sandy Silt from the AGS schema added on 19/04/2017.
    ClayeySandySilt = 309
    # Sandy Gravelly Silt from the AGS schema added on 25/05/2010.
    SandyGravellySilt = 310
    # Clayey Sandy Gravelly Silt from the AGS schema added on 26/10/2017.
    ClayeySandyGravellySilt = 312
    # Clayey Sandy Gravelly Organic Cobbly Silt from the AGS schema added on 25/05/2010.
    ClayeySandyGravellyOrganicCobblySilt = 314
    # Sandy Cobbly Silt from the AGS schema added on 25/05/2010.
    SandyCobblySilt = 316
    # Sandy Bouldery Silt from the AGS schema added on 25/05/2010.
    SandyBoulderySilt = 317
    # Sandy Organic Silt from the AGS schema added on 25/05/2010.
    SandyOrganicSilt = 318
    # Sandy Gravelly Organic Silt from the AGS schema added on 25/05/2010.
    SandyGravellyOrganicSilt = 319
    # Sandy Gravelly Cobbly Silt from the AGS schema added on 25/05/2010.
    SandyGravellyCobblySilt = 320
    # Sandy Gravelly Organic Cobbly Silt from the AGS schema added on 25/05/2010.
    SandyGravellyOrganicCobblySilt = 321
    # Gravelly Cobbly Silt from the AGS schema added on 25/05/2010.
    GravellyCobblySilt = 322
    # Gravelly Bouldery Silt from the AGS schema added on 25/05/2010.
    GravellyBoulderySilt = 323
    # Gravelly Organic Silt from the AGS schema added on 25/05/2010.
    GravellyOrganicSilt = 324
    # Gravelly Organic Cobbly Silt from the AGS schema added on 25/05/2010.
    GravellyOrganicCobblySilt = 325
    # Cobbly Silt from the AGS schema added on 25/05/2010.
    CobblySilt = 326
    # Cobbly Bouldery Silt from the AGS schema added on 25/05/2010.
    CobblyBoulderySilt = 327
    # Organic Cobbly Silt from the AGS schema added on 25/05/2010.
    OrganicCobblySilt = 328
    # Bouldery Silt from the AGS schema added on 25/05/2010.
    BoulderySilt = 331
    # Sandy Gravelly Clayey Cobbly Silt from the AGS schema added on 25/07/2017.
    SandyGravellyClayeyCobblySilt = 332
    # Sand from the AGS schema added on 25/05/2010.
    Sand = 401
    # Clayey Sand from the AGS schema added on 25/05/2010.
    ClayeySand = 402
    # Silty Sand from the AGS schema added on 25/05/2010.
    SiltySand = 403
    # Gravelly Sand from the AGS schema added on 25/05/2010.
    GravellySand = 404
    # Cobbly Sand from the AGS schema added on 25/05/2010.
    CobblySand = 405
    # Bouldery Sand from the AGS schema added on 25/05/2010.
    BoulderySand = 406
    # Clayey Gravelly Sand from the AGS schema added on 25/05/2010.
    ClayeyGravellySand = 410
    # Clayey Gravelly Cobbly Sand from the AGS schema added on 25/05/2010.
    ClayeyGravellyCobblySand = 411
    # Silty Gravelly Sand from the AGS schema added on 25/05/2010.
    SiltyGravellySand = 412
    # Silty Gravelly Cobbly Sand from the AGS schema added on 25/05/2010.
    SiltyGravellyCobblySand = 413
    # Silty Gravelly Cobbly Bouldery Sand from the AGS schema added on 25/05/2010.
    SiltyGravellyCobblyBoulderySand = 414
    # Gravelly Cobbly Sand from the AGS schema added on 25/05/2010.
    GravellyCobblySand = 415
    # Gravelly Cobbly Bouldery Sand from the AGS schema added on 25/05/2010.
    GravellyCobblyBoulderySand = 416
    # Gravelly Bouldery Sand from the AGS schema added on 25/05/2010.
    GravellyBoulderySand = 417
    # Cobbly Bouldery Sand from the AGS schema added on 25/05/2010.
    CobblyBoulderySand = 418
    # Silty Cobbly Sand from the AGS schema added on 22/05/2017.
    SiltyCobblySand = 419
    # Sand And Gravel from the AGS schema added on 25/05/2010.
    SandAndGravel = 430
    # Organic Sand from the AGS schema added on 25/05/2010.
    OrganicSand = 431
    # Silty Organic Sand from the AGS schema added on 25/05/2010.
    SiltyOrganicSand = 433
    # Gravelly Organic Sand from the AGS schema added on 25/05/2010.
    GravellyOrganicSand = 434
    # Cobbly Organic Sand from the AGS schema added on 25/05/2010.
    CobblyOrganicSand = 435
    # Bouldery Organic Sand from the AGS schema added on 25/05/2010.
    BoulderyOrganicSand = 436
    # Gravel from the AGS schema added on 25/05/2010.
    Gravel = 501
    # Clayey Gravel from the AGS schema added on 25/05/2010.
    ClayeyGravel = 502
    # Silty Gravel from the AGS schema added on 25/05/2010.
    SiltyGravel = 503
    # Sandy Gravel from the AGS schema added on 25/05/2010.
    SandyGravel = 504
    # Organic Gravel from the AGS schema added on 25/05/2010.
    OrganicGravel = 505
    # Cobbly Gravel from the AGS schema added on 25/05/2010.
    CobblyGravel = 506
    # Bouldery Gravel from the AGS schema added on 25/05/2010.
    BoulderyGravel = 507
    # Clayey Sandy Gravel from the AGS schema added on 25/05/2010.
    ClayeySandyGravel = 509
    # Clayey Cobbly Gravel from the AGS schema added on 25/05/2010.
    ClayeyCobblyGravel = 510
    # Clayey Bouldery Gravel from the AGS schema added on 25/05/2010.
    ClayeyBoulderyGravel = 511
    # Clayey Organic Gravel from the AGS schema added on 25/05/2010.
    ClayeyOrganicGravel = 512
    # Clayey Sandy Cobbly Gravel from the AGS schema added on 04/04/2017.
    ClayeySandyCobblyGravel = 513
    # Clayey Sandy Organic Gravel from the AGS schema added on 25/05/2010.
    ClayeySandyOrganicGravel = 517
    # Silty Sandy Gravel from the AGS schema added on 25/05/2010.
    SiltySandyGravel = 520
    # Silty Cobbly Gravel from the AGS schema added on 25/05/2010.
    SiltyCobblyGravel = 521
    # Silty Bouldery Gravel from the AGS schema added on 25/05/2010.
    SiltyBoulderyGravel = 522
    # Silty Organic Gravel from the AGS schema added on 25/05/2010.
    SiltyOrganicGravel = 523
    # Silty Organic Sandy Gravel from the AGS schema added on 25/05/2010.
    SiltyOrganicSandyGravel = 524
    # Sandy Cobbly Gravel from the AGS schema added on 25/05/2010.
    SandyCobblyGravel = 525
    # Sandy Bouldery Gravel from the AGS schema added on 25/05/2010.
    SandyBoulderyGravel = 526
    # Sandy Organic Gravel from the AGS schema added on 25/05/2010.
    SandyOrganicGravel = 527
    # Silty Sandy Cobbly Gravel from the AGS schema added on 25/05/2010.
    SiltySandyCobblyGravel = 528
    # Peat from the AGS schema added on 25/05/2010.
    Peat = 601
    # Clayey Peat from the AGS schema added on 25/05/2010.
    ClayeyPeat = 602
    # Silty Peat from the AGS schema added on 25/05/2010.
    SiltyPeat = 603
    # Sandy Peat from the AGS schema added on 25/05/2010.
    SandyPeat = 604
    # Gravelly Peat from the AGS schema added on 25/05/2010.
    GravellyPeat = 605
    # Cobbly Peat from the AGS schema added on 25/05/2010.
    CobblyPeat = 606
    # Clayey Sandy Peat from the AGS schema added on 25/05/2010.
    ClayeySandyPeat = 608
    # Clayey Gravelly Peat from the AGS schema added on 25/05/2010.
    ClayeyGravellyPeat = 609
    # Silty Sandy Peat from the AGS schema added on 25/05/2010.
    SiltySandyPeat = 612
    # Silty Sandy Gravelly Peat from the AGS schema added on 25/05/2010.
    SiltySandyGravellyPeat = 613
    # Sandy Gravelly Peat from the AGS schema added on 25/05/2010.
    SandyGravellyPeat = 614
    # Cobbles from the AGS schema added on 25/05/2010.
    Cobbles = 701
    # Clayey Cobbles from the AGS schema added on 25/05/2010.
    ClayeyCobbles = 702
    # Silty Cobbles from the AGS schema added on 25/05/2010.
    SiltyCobbles = 703
    # Sandy Cobbles from the AGS schema added on 25/05/2010.
    SandyCobbles = 704
    # Gravelly Cobbles from the AGS schema added on 25/05/2010.
    GravellyCobbles = 705
    # Organic Cobbles from the AGS schema added on 25/05/2010.
    OrganicCobbles = 706
    # Clayey Sandy Cobbles from the AGS schema added on 25/05/2010.
    ClayeySandyCobbles = 708
    # Clayey Gravelly Cobbles from the AGS schema added on 25/05/2010.
    ClayeyGravellyCobbles = 709
    # Silty Sandy Cobbles from the AGS schema added on 25/05/2010.
    SiltySandyCobbles = 713
    # Silty Gravelly Cobbles from the AGS schema added on 25/05/2010.
    SiltyGravellyCobbles = 714
    # Silty Organic Cobbles from the AGS schema added on 25/05/2010.
    SiltyOrganicCobbles = 715
    # Silty Gravelly Sandy Cobbles from the AGS schema added on 25/05/2010.
    SiltyGravellySandyCobbles = 716
    # Silty Sandy Organic Cobbles from the AGS schema added on 25/05/2010.
    SiltySandyOrganicCobbles = 717
    # Silty Sandy Gravelly Organic Cobbles from the AGS schema added on 25/05/2010.
    SiltySandyGravellyOrganicCobbles = 718
    # Sandy Gravelly Cobbles from the AGS schema added on 25/05/2010.
    SandyGravellyCobbles = 719
    # Sandy Organic Cobbles from the AGS schema added on 25/05/2010.
    SandyOrganicCobbles = 720
    # Gravelly Organic Cobbles from the AGS schema added on 25/05/2010.
    GravellyOrganicCobbles = 721
    # Cobbles And Boulders from the AGS schema added on 25/05/2010.
    CobblesAndBoulders = 725
    # Boulders from the AGS schema added on 25/05/2010.
    Boulders = 730
    # Gravelly Cobbly Boulders from the AGS schema added on 25/05/2010.
    GravellyCobblyBoulders = 731
    # Mudstone from the AGS schema added on 25/05/2010.
    Mudstone = 801
    # Siltstone from the AGS schema added on 25/05/2010.
    Siltstone = 802
    # Sandstone from the AGS schema added on 25/05/2010.
    Sandstone = 803
    # Limestone from the AGS schema added on 25/05/2010.
    Limestone = 804
    # Chalk from the AGS schema added on 25/05/2010.
    Chalk = 805
    # Coal from the AGS schema added on 25/05/2010.
    Coal = 806
    # Breccia from the AGS schema added on 25/05/2010.
    Breccia = 807
    # Conglomerate from the AGS schema added on 25/05/2010.
    Conglomerate = 808
    # Fine Grained Igneous from the AGS schema added on 25/05/2010.
    FineGrainedIgneous = 809
    # Medium Grained Igneous from the AGS schema added on 25/05/2010.
    MediumGrainedIgneous = 810
    # Coarse Grained Igneous from the AGS schema added on 25/05/2010.
    CoarseGrainedIgneous = 811
    # Fine Grained Metamorphic from the AGS schema added on 25/05/2010.
    FineGrainedMetamorphic = 812
    # Medium Grained Metamorphic from the AGS schema added on 25/05/2010.
    MediumGrainedMetamorphic = 813
    # Coarse Grained Metamorphic from the AGS schema added on 25/05/2010.
    CoarseGrainedMetamorphic = 814
    # Pyroclastic(Volcanic Ash) from the AGS schema added on 25/05/2010.
    PyroclasticVolcanicAsh = 815
    # Gypsum, Rocksalt from the AGS schema added on 25/05/2010.
    Gypsum = 816
    Rocksalt = 816
    # Shale from the AGS schema added on 25/05/2010.
    Shale = 817
    # Ironstone from the AGS schema added on 10/04/2017.
    Ironstone = 818
    # Slate from the AGS schema added on 04/12/2017.
    Slate = 819
    # Broken Ground from the AGS schema added on 27/06/2017.
    BrokenGround = 996
    # Undetermined from the AGS schema added on 01/10/2015.
    Undetermined = 997
    # No Recovery from the AGS schema added on 01/10/2015.
    NoRecovery = 998
    # Void from the AGS schema added on 25/05/2010.
    Voided = 999
