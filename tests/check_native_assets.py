"""Verify 0.8.070 and 0.8.071 scene references, prefab identities, and English resource labels."""
import os
import struct
from pathlib import Path

import UnityPy

DATA = Path(os.environ["GameDir"]) / "Super Fantasy Kingdom_Data"
LOCALIZATION = DATA / "StreamingAssets/aa/StandaloneWindows64"


def serialized(path, path_id):
    env = UnityPy.load(str(path))
    return next(obj for obj in env.objects if obj.path_id == path_id)


def component_map(path_id):
    obj = serialized(DATA / "resources.assets", path_id).read()
    types = {}
    for entry in obj.m_Component:
        reader = entry.component.deref()
        if reader.type.name == "MonoBehaviour":
            data = reader.read(check_read=False)
            types[data.m_Script.read().m_ClassName] = reader
    return obj.m_Name, types


def localized(bundle, table, key_id):
    raw = serialized(LOCALIZATION / bundle, table).get_raw_data()
    start = raw.index(bytes.fromhex(key_id)) + 8
    length = struct.unpack_from("<I", raw, start)[0]
    return raw[start + 4:start + 4 + length].decode()


def reference(raw, file_id, target):
    return struct.pack("<iq", file_id, target) in raw


def check_kingdom(scene, manager, file_id, cost_asset, title_key, label, builders):
    race = serialized(DATA / scene, manager).get_raw_data()
    assert reference(race, file_id, cost_asset), (scene, "cost asset")
    cost = serialized(DATA / "resources.assets", cost_asset).get_raw_data()
    key = cost.index(bytes.fromhex(title_key))
    assert struct.unpack_from("<ii", cost, key + 24) == (3, 0), (scene, "Board ID and Castle")
    table = "localization-string-tables-english(en)_assets_all.bundle"
    assert localized(table, 5695250822369090583, title_key) == label, (scene, label)
    for builder, prefab, component_id, name, component, resource in builders:
        assert reference(race, file_id, builder), (scene, builder)
        repair = serialized(DATA / "resources.assets", builder).get_raw_data()
        assert reference(repair, 0, component_id), (scene, prefab)
        actual_name, components = component_map(prefab)
        assert actual_name == name and "UIBuildingOverlayVein" in components, name
        assert components[component].path_id == component_id, name
        raw = components[component].get_raw_data()
        # Serialized BuildingResource ends with its amount, resource and duration fields
        # before Boolean flags, work audio and the two BuildingVein fields.
        assert struct.unpack_from("<iii", raw, len(raw) - 60)[:2] == (1, resource), name
    print(f"PASS: {scene}, resource ID 3 ({label}), and native build/overlay prefab references.")


check_kingdom("level5", 6749, 5, 9042, "0b90574fb44e0400", "Boards", [
    (9781, 1498, 9221, "HumanStoneVein", "BuildingVein", 4),
    (9782, 1499, 9222, "HumanGoldVein", "BuildingVein", 15),
])
check_kingdom("level7", 5818, 6, 9097, "00905796029d8202", "Block", [
    (9780, 1500, 10783, "UndeadSewageVein", "BuildingVeinGenerateMorning", 7),
])
