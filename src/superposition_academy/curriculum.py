from dataclasses import dataclass
from typing import List


@dataclass
class Level:
    number: int
    title: str
    objectives: List[str]
    topics: List[str]


@dataclass
class Curriculum:
    name: str
    description: str
    levels: List[Level]

    def summary(self) -> str:
        lines = [f"{self.name}", self.description, ""]
        for level in self.levels:
            lines.append(f"Level {level.number}: {level.title}")
            lines.append("Objectives:")
            for objective in level.objectives:
                lines.append(f"- {objective}")
            lines.append("Topics:")
            for topic in level.topics:
                lines.append(f"- {topic}")
            lines.append("")
        return "\n".join(lines)


def create_default_curriculum() -> Curriculum:
    return Curriculum(
        name="superposition-academy",
        description="Kuantum mühendisliği ve sistem mimarisi müfredatı.",
        levels=[
            Level(
                number=1,
                title="Kuantum Durum Uzayı ve Matematiksel Altyapı",
                objectives=[
                    "Doğrusal cebir ve Dirac gösterimi",
                    "Kübit geometrisi ve durum analizi",
                    "Tek kübit kapıları ve devre gösterimi",
                ],
                topics=[
                    "Hilbert uzayları",
                    "Bra-ket notasyonu",
                    "Hadamard ve Pauli kapıları",
                ],
            ),
            Level(
                number=2,
                title="Dolanıklık, Çoklu Kübit Sistemleri ve Sinyal Kontrolü",
                objectives=[
                    "Dolanıklık kavramını anlamak",
                    "Çoklu kübit kapıları ve protokoller",
                    "Fiziksel kontrol katmanlarını incelemek",
                ],
                topics=[
                    "Bell durumları",
                    "CNOT, CZ ve Toffoli kapıları",
                    "Süperiletken kübitler ve iyon tuzakları",
                ],
            ),
            Level(
                number=3,
                title="Kuantum Hata Düzeltme ve Sistem Dayanıklılığı",
                objectives=[
                    "Hata ve gürültü modellerini öğrenmek",
                    "Hata düzeltme kodlarını uygulamak",
                    "Topolojik kodlarla ölçeklenebilirliği anlamak",
                ],
                topics=[
                    "Bit-flip ve phase-flip hataları",
                    "Shor kodu ve 3-kübit bit-flip kodu",
                    "Surface kodları ve fault-tolerance",
                ],
            ),
            Level(
                number=4,
                title="Kuantum Algoritmaları ve Post-Kuantum Güvenlik",
                objectives=[
                    "Kuantum algoritmalarının temelini kavramak",
                    "Post-kuantum kriptografi yöntemlerini değerlendirmek",
                    "Simülasyon ve uygulamalı güvenlik yaklaşımları geliştirmek",
                ],
                topics=[
                    "Grover ve Shor algoritmaları",
                    "VQE, QAOA ve hibrit yaklaşımlar",
                    "QKD ve NIST post-kuantum standartları",
                ],
            ),
        ],
    )
