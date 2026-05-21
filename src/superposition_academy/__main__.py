from .curriculum import create_default_curriculum


def main() -> None:
    curriculum = create_default_curriculum()
    print(curriculum.summary())


if __name__ == "__main__":
    main()
