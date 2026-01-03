g1_le,g1_ri = -25.125, -24.125

g7_le,g7_ri = 24.125, 25.125

g2_fr_le, g2_fr_ri = -10.875, -9.875

g2_ba_le, g2_ba_ri = -13.125, -14.125

g6_fr_le, g6_fr_ri = 9.875, 10.875

g6_ba_le, g6_ba_ri = -13.125, -14.125

g3_le, g3_ri = -4.375, -3.375

g5_le, g5_ri = 3.375, 4.375

g4_le, g4_ri = -0.5, 0.5

side = 24

side1= 23

side2 = 22

ba_sipa_ri, ba_sipa_le = -16.5,-15.5

fr_sipa_ri, fr_sipa_le = 1.75, 2.75

le_sipa_ri, le_sipa_le = -13.25, -14.25

ri_sipa_ri,ri_sipa_le = 14.25, 13.25

fr_pa_le, fr_pa_ri  = 8.5, 7.5

stair_le, stair_ri = 4.5, 3.5

fl2_side = 12

fl2_sm_side, fl2_me_side = 6.5, -15

fl2_sm_side1, fl2_me_side1 = 5.5, -14

path1= [
    [g2_fr_ri,0,side],
    [g2_fr_ri,0,g2_ba_le],
    [g3_le,0,g2_ba_le],
    [g3_le,0,side],
    [g4_ri,0,side],
    [g4_ri,0,-side],
    [g5_le,0,-side],
    [g5_le,0,side],
    [g6_fr_ri,0,side],
    [g6_fr_ri,0,g6_ba_ri],
    [g3_ri,0,g6_ba_ri],
    [g3_ri,0,ba_sipa_ri],
    [le_sipa_le,0,ba_sipa_ri],
    [le_sipa_le,0,fr_sipa_ri],
    [g1_le,0,fr_sipa_ri],
    [g1_le,0,side],
]

path2= [
    [g5_le,0,-side],
    [g5_le,0,g6_ba_le],
    [g6_fr_le,0,g6_ba_le],
    [g6_fr_le,0,side1],
    [g5_ri,0,side1],
    [g5_ri,0,-side1],
    [g4_le,0,-side1],
    [g4_le,0,side1],
    [g3_ri,0,side1],
    [g3_ri,0,g2_ba_ri],
    [g2_fr_le,0,g2_ba_ri],
    [g2_fr_le,0,g2_ba_ri],
    [g2_fr_le,0,fr_pa_le],
    [g7_ri,0,fr_pa_le],
    [g7_ri,0,-side],
]

path3 =[
    [g7_ri,0,side],
    [g7_ri,0,stair_ri],
    [fl2_side,3,stair_ri],
    [g5_ri,3,stair_ri],
    [g5_ri,3,-fl2_sm_side],
    [g4_le,3,-fl2_sm_side],
    [g4_le,3,stair_ri],
    [g3_ri,3,stair_ri],
    [g3_ri,3,fl2_sm_side],
    [g3_ri,3,-fl2_sm_side],
    [g2_fr_ri,3,-fl2_sm_side],
    [g2_fr_ri,3,fl2_me_side],
    [g2_fr_le,3,fl2_me_side],
    [g2_fr_le,3,stair_ri],
    [-fl2_side,3,stair_ri],
    [g1_ri,0,stair_ri],
    [g1_ri,0,-side2],
    [g3_le,0,-side2],
    [g3_le,0, side],
]

path4 = [
    [g1_le,0,-side],
    [g1_le,0,stair_le],
    [-fl2_side,3,stair_le],
    [g2_fr_ri,3,stair_le],
    [g2_fr_ri,3,-fl2_sm_side1],
    [g3_le,3,-fl2_sm_side1],
    [g3_le,3,fl2_sm_side1],
    [g4_ri,3,fl2_sm_side1],
    [g4_ri,3,-fl2_sm_side1],
    [g5_le,3,-fl2_sm_side1],
    [g5_le,3,fl2_sm_side1],
    [g6_fr_ri,3,fl2_sm_side1],
    [g6_fr_ri,3,fl2_me_side1],
    [g6_fr_le,3,fl2_me_side1],
    [g6_fr_le,3,stair_le],
    [fl2_side,3,stair_le],
    [g7_le,0,stair_le],
    [g7_le,0,side2],
    [g5_ri,0,side2],
    [g5_ri,0,-side],
]

paths = [
        path1,
        path2,
        path3,
        path4,
        ]