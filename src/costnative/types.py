"""What the models and the methods share"""

from typing import BinaryIO, Literal

from attrs import define


class Unset:
    def __bool__(self) -> Literal[False]:
        return False

    def __repr__(self) -> str:
        return "UNSET"


UNSET: Unset = Unset()

FileTypes = tuple[str, bytes | BinaryIO, str | None]
RequestFiles = list[tuple[str, FileTypes]]


@define
class File:
    """A file to upload: its name, which says what it is, such as costs.csv.gz, and its content"""

    name: str
    content: bytes | BinaryIO
    content_type: str | None = None

    def to_tuple(self) -> FileTypes:
        """The file as httpx takes it"""
        return self.name, self.content, self.content_type


__all__ = ["UNSET", "File", "Unset"]
