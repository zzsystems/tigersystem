# -*- coding: utf-8 -*-
r"""
[052] MicroDuck MD-01 — Stage 2 Real MVP 8-Part Hollow STL Pack -> Rhino 7/8 Auto-Loader & Inspector
====================================================================================================
Loads all 8 watertight, hollowed, electronics-carved, pin-aligned STL parts generated in Stage 2:
  %USERPROFILE%\TigerGROUP\TigerFACTORY\[06]_로봇\로봇01_젠슨황로봇\result\[050]_2단계_MVP_8파트_분할속파내기_STL팩\
Places each part onto its own color-coded Rhino layer AND overlays exact 1:1 internal electronics
blocks (RK3566 SBC, NP-F550 Battery, IMX219+ToF Sensor) so you can inspect wall thickness and fit!

How to Run in Rhino 7 / Rhino 8:
  _-RunPythonScript "%USERPROFILE%\TigerGROUP\TigerFACTORY\[06]_로봇\로봇01_젠슨황로봇\result\[052]_2단계_MVP_8파트_Rhino8_자동로드검증.py"
"""

import os
import rhinoscriptsyntax as rs

STAGE2_DIR = r"%USERPROFILE%\TigerGROUP\TigerFACTORY\[06]_로봇\로봇01_젠슨황로봇\result\[050]_2단계_MVP_8파트_분할속파내기_STL팩"

PARTS = [
    ("01_머리_전면외피_HeadFront_Hollow.stl",        "P01_HeadFront_Hollow",        (250, 204,  21)),
    ("02_머리_후면외피_HeadRear_Hollow.stl",         "P02_HeadRear_Hollow",         (241, 245, 249)),
    ("03_몸통_전면외피_TorsoFront_Hollow.stl",       "P03_TorsoFront_Hollow",       (226, 232, 240)),
    ("04_몸통_후면외피_TorsoRear_BatteryCavity.stl", "P04_TorsoRear_BatteryCavity", (167, 139, 250)),
    ("05_좌측날개_LeftWing.stl",                     "P05_LeftWing",                (192, 132, 252)),
    ("06_우측날개_RightWing.stl",                    "P06_RightWing",               (192, 132, 252)),
    ("07_좌측다리_오리발_LeftLegFoot.stl",           "P07_LeftLegFoot",             (100, 116, 139)),
    ("08_우측다리_오리발_RightLegFoot.stl",          "P08_RightLegFoot",            (100, 116, 139)),
]


def ensure_layer(name, rgb):
    if not rs.IsLayer(name):
        rs.AddLayer(name, rgb)
    else:
        rs.LayerColor(name, rgb)
    rs.LayerVisible(name, True)
    return name


def add_box(x0, x1, y0, y1, z0, z1, layer, name):
    corners = [
        (x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0),
        (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1),
    ]
    bid = rs.AddBox(corners)
    if bid:
        rs.ObjectLayer(bid, layer)
        rs.ObjectName(bid, name)
    return bid


def main():
    print("=" * 72)
    print("[052] Loading Stage 2 MicroDuck MD-01 — 8-Part Hollow MVP STL Pack")
    print("=" * 72)

    if rs.UnitSystem() != 2:
        rs.UnitSystem(2, scale=False)

    if not os.path.isdir(STAGE2_DIR):
        print("[ERROR] Stage 2 STL directory not found: " + STAGE2_DIR)
        return

    loaded_count = 0
    for fname, layer_name, rgb in PARTS:
        fpath = os.path.join(STAGE2_DIR, fname)
        if not os.path.isfile(fpath):
            print("[WARN] Missing part: " + fpath)
            continue
        ensure_layer(layer_name, rgb)
        rs.CurrentLayer(layer_name)
        rs.UnselectAllObjects()
        ok = rs.Command('_-Import "{}" _Enter'.format(fpath), False)
        objs = rs.LastCreatedObjects()
        if ok and objs:
            for o in objs:
                rs.ObjectLayer(o, layer_name)
                rs.ObjectName(o, layer_name)
            loaded_count += 1
            print("  [OK] Loaded -> " + layer_name)

    # Overlay 1:1 Internal Electronics Mockups on dedicated verification layer
    l_elec = ensure_layer("99_Internal_Electronics_FitCheck", (16, 185, 129))
    add_box(-32.5, 32.5, -16.0, 6.0, 96.0, 144.0, l_elec, "RK3566_Main_SBC_65x22x48mm")
    add_box(-20.5, 20.5, 20.0, 43.0, 88.0, 152.0, l_elec, "NP_F550_Battery_41x23x64mm")
    add_box(-20.0, 20.0, -40.0, -6.0, 194.0, 220.0, l_elec, "Head_IMX219_ToF_SensorModule")

    # 220x220 Build Plate Reference at Z=0
    l_bed = ensure_layer("98_BuildPlate_220mm_Z0", (56, 189, 248))
    bed_pts = [(-110, -110, 0), (110, -110, 0), (110, 110, 0), (-110, 110, 0), (-110, -110, 0)]
    pl = rs.AddPolyline(bed_pts)
    if pl:
        rs.ObjectLayer(pl, l_bed)

    rs.Command('_-SetDisplayMode _Viewport=_Active _Mode=_Ghosted', False)
    rs.ZoomExtents(all=True)

    print("=" * 72)
    print("[OK] Loaded {}/8 Stage-2 MVP Parts + Internal Electronics Fit-Check!".format(loaded_count))
    print("     Tip: Toggle P01~P08 layers ON/OFF to inspect hollow cavities & alignment pins!")
    print("=" * 72)


if __name__ == "__main__":
    main()
