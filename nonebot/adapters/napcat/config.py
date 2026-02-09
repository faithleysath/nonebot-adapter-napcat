from pydantic import BaseModel, Field


class Config(BaseModel):
    napcat_ws_url: str = Field(..., description="NapCat Forward WebSocket URL")
    napcat_token: str | None = Field(default=None, description="NapCat token")
    napcat_reconnect_interval: float = Field(default=3.0, description="Reconnect interval (seconds)")