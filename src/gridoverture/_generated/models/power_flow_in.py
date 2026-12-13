from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.power_flow_in_engine import PowerFlowInEngine
from ..models.power_flow_in_start import PowerFlowInStart
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.power_flow_in_steps import PowerFlowInSteps
  from ..models.source import Source





T = TypeVar("T", bound="PowerFlowIn")



@_attrs_define
class PowerFlowIn:
    """ A power flow of a model, and how to solve it. Everything but `source` has a default.

        Attributes:
            source (Source): The model a study reads: a version, or an artifact that holds one. Give one of the two.
            engine (PowerFlowInEngine | Unset): The open solver that runs it Default: PowerFlowInEngine.OPENLOADFLOW.
            start (PowerFlowInStart | Unset): Where the iteration starts: `dc`, a DC approximation; `flat`, 1 pu and 0
                degrees at every bus; `solution`, the voltages the model already holds Default: PowerFlowInStart.DC.
            reactive_limits (bool | Unset): Whether machines are held within their reactive power limits Default: True.
            controls (bool | Unset): Whether tap changers and switched shunts are let regulate Default: False.
            edited (bool | Unset): Whether the model was edited since its solution was written, which the Studio tells of a
                session; leave it out for a version Default: False.
            outages (list[str] | Unset): Equipment out of service for this run (N-1), by mRID
            steps (PowerFlowInSteps | Unset): Tap changers and shunts held at these steps or sections for this run, by mRID;
                each a finite number
     """

    source: Source
    engine: PowerFlowInEngine | Unset = PowerFlowInEngine.OPENLOADFLOW
    start: PowerFlowInStart | Unset = PowerFlowInStart.DC
    reactive_limits: bool | Unset = True
    controls: bool | Unset = False
    edited: bool | Unset = False
    outages: list[str] | Unset = UNSET
    steps: PowerFlowInSteps | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.power_flow_in_steps import PowerFlowInSteps # noqa: PLC0415
        from ..models.source import Source # noqa: PLC0415
        source = self.source.to_dict()

        engine: str | Unset = UNSET
        if not isinstance(self.engine, Unset):
            engine = self.engine.value


        start: str | Unset = UNSET
        if not isinstance(self.start, Unset):
            start = self.start.value


        reactive_limits = self.reactive_limits

        controls = self.controls

        edited = self.edited

        outages: list[str] | Unset = UNSET
        if not isinstance(self.outages, Unset):
            outages = self.outages



        steps: dict[str, Any] | Unset = UNSET
        if not isinstance(self.steps, Unset):
            steps = self.steps.to_dict()


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "source": source,
        })
        if engine is not UNSET:
            field_dict["engine"] = engine
        if start is not UNSET:
            field_dict["start"] = start
        if reactive_limits is not UNSET:
            field_dict["reactive_limits"] = reactive_limits
        if controls is not UNSET:
            field_dict["controls"] = controls
        if edited is not UNSET:
            field_dict["edited"] = edited
        if outages is not UNSET:
            field_dict["outages"] = outages
        if steps is not UNSET:
            field_dict["steps"] = steps

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.power_flow_in_steps import PowerFlowInSteps # noqa: PLC0415
        from ..models.source import Source # noqa: PLC0415
        d = dict(src_dict)
        source = Source.from_dict(d.pop("source"))




        _engine = d.pop("engine", UNSET)
        engine: PowerFlowInEngine | Unset
        if isinstance(_engine,  Unset):
            engine = UNSET
        else:
            engine = PowerFlowInEngine(_engine)




        _start = d.pop("start", UNSET)
        start: PowerFlowInStart | Unset
        if isinstance(_start,  Unset):
            start = UNSET
        else:
            start = PowerFlowInStart(_start)




        reactive_limits = d.pop("reactive_limits", UNSET)

        controls = d.pop("controls", UNSET)

        edited = d.pop("edited", UNSET)

        outages = cast(list[str], d.pop("outages", UNSET))


        _steps = d.pop("steps", UNSET)
        steps: PowerFlowInSteps | Unset
        if isinstance(_steps,  Unset):
            steps = UNSET
        else:
            steps = PowerFlowInSteps.from_dict(_steps)




        power_flow_in = cls(
            source=source,
            engine=engine,
            start=start,
            reactive_limits=reactive_limits,
            controls=controls,
            edited=edited,
            outages=outages,
            steps=steps,
        )

        return power_flow_in

