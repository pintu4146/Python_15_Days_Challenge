from pydantic import BaseModel, ConfigDict, Field


class RunInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    cell: str = Field(min_length=1, max_length=64)
    delay_ns: int = Field(gt=0, lt=1_000_000_000, strict=True)
    passed: bool = Field(strict=True)

    # TODO Add two required fields. Accept zero and false.
    # delay_ns must be a strict integer from 0 through 1_000_000_000.
    # passed must be a strict boolean. Reject numbers and strings.


class RunInputResponse(RunInput):
    pass


