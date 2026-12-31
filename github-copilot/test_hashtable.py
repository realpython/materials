from hashtable import HashTable


def test_should_create_hashtable():
    assert HashTable() is not None


def test_should_create_hashtable_with_capacity():
    assert HashTable(capacity=10) is not None
