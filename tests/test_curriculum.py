from superposition_academy import create_default_curriculum


def test_curriculum_levels() -> None:
    curriculum = create_default_curriculum()

    assert curriculum.name == "superposition-academy"
    assert len(curriculum.levels) == 4
    assert curriculum.levels[0].title == "Kuantum Durum Uzayı ve Matematiksel Altyapı"
    assert any("Grover" in topic for topic in curriculum.levels[3].topics)
