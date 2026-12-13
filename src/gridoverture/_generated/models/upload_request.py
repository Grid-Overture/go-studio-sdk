from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UploadRequest")



@_attrs_define
class UploadRequest:
    """ The file to be sent, as far as it is known before it is sent.

        Attributes:
            size_bytes (int | None | Unset): The file's size in bytes: the URL takes no more. Without it the upload counts
                against the storage budget as the largest file, 1000000000 bytes
            file_name (None | str | Unset): The file's name, as its uploader knows it: what lists it among their uploads not
                used yet. Without it, it is listed with none
     """

    size_bytes: int | None | Unset = UNSET
    file_name: None | str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        size_bytes: int | None | Unset
        if isinstance(self.size_bytes, Unset):
            size_bytes = UNSET
        else:
            size_bytes = self.size_bytes

        file_name: None | str | Unset
        if isinstance(self.file_name, Unset):
            file_name = UNSET
        else:
            file_name = self.file_name


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if size_bytes is not UNSET:
            field_dict["size_bytes"] = size_bytes
        if file_name is not UNSET:
            field_dict["file_name"] = file_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_size_bytes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        size_bytes = _parse_size_bytes(d.pop("size_bytes", UNSET))


        def _parse_file_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        file_name = _parse_file_name(d.pop("file_name", UNSET))


        upload_request = cls(
            size_bytes=size_bytes,
            file_name=file_name,
        )

        return upload_request

