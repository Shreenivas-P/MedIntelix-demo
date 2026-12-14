from modules.medical_extraction import deterministic_extract


def test_deterministic_extraction_preserves_supplied_values():
    text = "Haemoglobin: 13.5 g/dL\nReference Range: 13-17 g/dL"
    values = deterministic_extract(text)
    assert values
    assert values[0]["test_name"] == "Haemoglobin"
    assert values[0]["result"] == "13.5"
    assert values[0]["unit"] == "g/dL"
