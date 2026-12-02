#
# DecoTengu - dive decompression library.
#
# Copyright (C) 2013-2014 by Artur Wroblewski <wrobell@pld-linux.org>
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <http://www.gnu.org/licenses/>.
#

WATER_VAPOUR_PRESSURE_Q08 = 0.0493
WATER_VAPOUR_PRESSURE_Q09 = 0.0567
# source: [mpdfd]
# used in: OSTC
WATER_VAPOUR_PRESSURE_Q10 = 0.0627
WATER_VAPOUR_PRESSURE_DEFAULT = WATER_VAPOUR_PRESSURE_Q10

SURFACE_PRESSURE = 1.01325

# Air as the planner models it: 21% O2, the balance (argon and trace gases
# included) treated as N2. Tissues start in equilibrium with this same mix,
# so a dive breathing default air starts at true surface equilibrium.
AIR_O2_PERCENT = 21
AIR_N2_FRACTION = (100 - AIR_O2_PERCENT) / 100

METER_TO_BAR = 0.09985
LOG_2 = 0.6931471805599453
SCALE = 10
EPSILON = 10**-SCALE
ROUND_VALUE = 0.499999
MINUTE = 1
TIME_3M = 0.3  # time [min] to ascent/descent at 10m/min

#
# number based on performance test for dive profile presented in
# Baker "Deep Stops" paper, see also
#
#   decotengu.tests.integration.test_engine.ProfileTestCase.test_deepstop
#
DECO_STOP_SEARCH_TIME = 8

# vim: sw=4:et:ai
