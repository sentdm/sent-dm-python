# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Union, Optional, List

from .voice_agent_audio import VoiceAgentAudio

from typing_extensions import TypeAliasType, TypeAlias

from .voice_agent_party import VoiceAgentParty

from .voice_agent_speech import VoiceAgentSpeech

from ..._models import BaseModel

from datetime import datetime

from .voice_agent_limits import VoiceAgentLimits

from .voice_agent_transcripts import VoiceAgentTranscripts

__all__ = ["VoiceAgent", "Audio", "Fallback", "Speech"]

Audio: TypeAlias = Union[VoiceAgentAudio, Optional[object], None]

Fallback: TypeAlias = Union[VoiceAgentParty, Optional[object], None]

Speech: TypeAlias = Union[VoiceAgentSpeech, Optional[object], None]

class VoiceAgent(BaseModel):
    """A voice agent with defaults filled in and its signing secret on create only.

    Shared by
    /v3/voice/agents and on the admin API the dashboard uses, so the two cannot drift.
    """
    id: Optional[str] = None
    """The agent's id, agent\\__ and a UUID.

    It is also what the agent connects to the gateway as.
    """

    audio: Optional[Audio] = None
    """Audio sessions: the sample rate in use."""

    created_at: Optional[datetime] = None

    fallback: Optional[Fallback] = None

    greeting: Optional[str] = None

    limits: Optional[VoiceAgentLimits] = None

    name: Optional[str] = None

    session_type: Optional[str] = None
    """text or audio."""

    signing_secret: Optional[str] = None
    """The whsec\\__ secret the gateway signs its handshake to websocket_url with.

    Present on create, null on reads and updates. Rotation returns the new secret in
    a separate response. Store it immediately.
    """

    speech: Optional[Speech] = None
    """Text sessions: the speech setting, voice and language in use."""

    tools: Optional[List[str]] = None

    transcripts: Optional[VoiceAgentTranscripts] = None

    transfer_targets: Optional[List[VoiceAgentParty]] = None

    updated_at: Optional[datetime] = None

    websocket_url: Optional[str] = None
    """
    Where the gateway dials the agent; null when the agent dials in with your API
    key.
    """