from pathlib import Path, PurePosixPath
from zipfile import ZipFile


def unpack_top(archive: str, dst: str) -> list[str]:
    destination = Path(dst)
    destination.mkdir(parents=True, exist_ok=True)

    if any(destination.iterdir()):
        raise ValueError("Каталог назначения должен быть пустым")

    extracted_names = []

    with ZipFile(archive, "r") as zip_file:
        for entry in zip_file.infolist():
            name = entry.filename
            parsed_name = PurePosixPath(name)

            if entry.is_dir():
                continue
            if len(parsed_name.parts) != 1:
                continue
            if parsed_name.suffix.lower() != ".leaf":
                continue

            output_path = destination / parsed_name.name
            with zip_file.open(entry, "r") as source:
                with output_path.open("wb") as output:
                    while chunk := source.read(1024 * 1024):
                        output.write(chunk)

            extracted_names.append(parsed_name.name)

    return sorted(extracted_names)
