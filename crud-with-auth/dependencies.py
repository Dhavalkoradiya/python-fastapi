from typing import Annotated
from fastapi import Depends
from utility import validate_token

CurrentUser = Annotated[dict, Depends(validate_token)]
