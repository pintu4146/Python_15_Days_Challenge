"""Exercise 1. Run python -m pytest -q tests/test_api.py -x"""
from fastapi import APIRouter
from models.run_input import RunInput, RunInputResponse
from fastapi import status
from app.service import record_run

router = APIRouter()


@router.post("/preview", response_model=RunInputResponse, status_code=status.HTTP_200_OK)
async def get_preview(run_input: RunInput):
    """

    :param run_input:
    :return:
    """
    return run_input

# TODO Add POST /preview on router. Take a RunInput JSON body.
# On success return the validated values unchanged with status 200.
# Use FastAPI validation for 422 responses. No database work here.
