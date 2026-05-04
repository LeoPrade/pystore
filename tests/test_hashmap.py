from pystore.hashmap import HashMap, PersistentStore
import json, time

def test_set():
    hash = HashMap()
    hash.set("name", "Leo")
    hash.set("name", "Max")
    assert hash.get("name") == "Max"

def test_get():
    hash = HashMap()
    hash.set("name", "Leo")
    assert hash.get("name") == "Leo"
    
def test_get_none():
    hash = HashMap()
    assert hash.get("name") == None

def test_delete():
    hash = HashMap()
    hash.set("name", "Leo")
    hash.delete("name")
    assert hash.get("name") == None
    
def test_delete_none():
    hash = HashMap()
    assert hash.delete("name") == False

def test_len_hashmap():
    hash = HashMap()
    hash.set("männername", "Leo")
    hash.set("frauenname", "Lisa")
    hash.set("animal", "lion")
    hash.set("extinct_animal", "mammut")
    hash.set("gegenstand", "stuhl")
    hash.set("himmelsrichtung", "norden")
    assert len(hash) == 6

def test_contains():
    hash = HashMap()
    hash.set("männername", "Leo")
    assert "männername" in hash

def test_keys():
    hash = HashMap()
    hash.set("männername", "Leo")
    hash.set("frauenname", "Lisa")
    assert sorted(hash.keys()) == ["frauenname", "männername"]

def test_values():
    hash = HashMap()
    hash.set("männername", "Leo")
    hash.set("frauenname", "Lisa")
    assert sorted(hash.values()) == ["Leo", "Lisa"]

def test_items():
    hash = HashMap()
    hash.set("männername", "Leo")
    hash.set("frauenname", "Lisa")
    assert sorted(hash.items()) == [("frauenname", "Lisa"), ("männername", "Leo")]

def test_set_loadbalancer():
    hash = HashMap()
    key = "name"
    for _ in range(10):
        hash.set(key, "Leo")
        key = key + "a"
    assert len(hash.buckets) > 10

def test_check_expiry():
    hash = HashMap()
    hash.set("männername", "Leo", 1)
    hash.set("frauenname", "Lisa")
    time.sleep(3)
    keys = []
    for key in hash.expired_keys():
        keys.append(key)
    assert keys == ["männername"]

def test_persistent_store(tmp_path):
    filename = tmp_path / "test.json"
    with PersistentStore(filename) as store:
        store.store.set("name", "Leo")

    with PersistentStore(filename) as store:
        assert store.store.get("name") == "Leo"