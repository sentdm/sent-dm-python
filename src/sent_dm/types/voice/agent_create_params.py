# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict, Literal, Annotated, TypeAliasType, TypeAlias

from typing import Optional, Iterable, Union

from ..._types import SequenceNotStr

from .voice_agent_party_spec_param import VoiceAgentPartySpecParam

from ..._utils import PropertyInfo

from .voice_agent_audio_spec_param import VoiceAgentAudioSpecParam

from .voice_agent_limits_spec_param import VoiceAgentLimitsSpecParam

from .voice_agent_speech_spec_param import VoiceAgentSpeechSpecParam

from .voice_agent_transcripts_spec_param import VoiceAgentTranscriptsSpecParam

__all__ = ["AgentCreateParams", "Audio", "Fallback", "Limits", "Speech", "Transcripts"]

class AgentCreateParams(TypedDict, total=False):
    audio: Optional[Audio]
    """Audio sessions only: the sound format."""

    fallback: Optional[Fallback]
    """Who takes the call when the agent cannot: a phone number (kind: number).

    Omit it and such a call hangs up.
    """

    greeting: Optional[str]
    """
    Text sessions only: what the caller hears as soon as the call is answered,
    before the agent's first turn. 1 to 4,096 characters. Omit it and the agent
    speaks first.
    """

    limits: Optional[Limits]

    name: str
    """A name for your own reference, 1 to 100 characters."""

    sandbox: bool
    """Set to true to simulate this change.

    Validation can read live data. Rate limits and replay handling still apply.
    """

    session_type: Literal["text", "audio"]
    """
    text: Sent turns the caller's speech into text and the agent's text into speech,
    so the agent exchanges text frames. audio: the agent receives and sends the
    sound itself.
    """

    speech: Optional[Speech]
    """Text sessions only: how the caller is spoken to and listened to."""

    tools: Optional[SequenceNotStr[str]]
    """What the agent may do to the call: any of transfer, hangup, send_dtmf and hold.

    Defaults to hangup and send_dtmf, plus transfer when transfer_targets has
    entries.
    """

    transcripts: Optional[Transcripts]

    transfer_targets: Optional[Iterable[VoiceAgentPartySpecParam]]
    """
    Where the agent may transfer a call to, up to 20 parties: a phone number (kind:
    number, E.164), one of your app users (kind: user, the identity) or another of
    your agents (kind: agent, its id). The agent can only transfer to a party listed
    here.
    """

    websocket_url: Optional[str]
    """
    Where the gateway connects to the agent for each call: an absolute wss:// URL on
    a public host, at most 2,048 characters. The host is looked up when the agent is
    saved and must resolve to a public address. The handshake is signed with the
    agent's signing_secret. Leave it out and the agent dials in instead, connecting
    to the gateway with your API key.
    """

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]

    x_profile_id: Annotated[str, PropertyInfo(alias="x-profile-id")]

Audio: TypeAlias = Union[VoiceAgentAudioSpecParam, Optional[object]]

Fallback: TypeAlias = Union[VoiceAgentPartySpecParam, Optional[object]]

Limits: TypeAlias = Union[VoiceAgentLimitsSpecParam, Optional[object]]

Speech: TypeAlias = Union[VoiceAgentSpeechSpecParam, Optional[object]]

Transcripts: TypeAlias = Union[VoiceAgentTranscriptsSpecParam, Optional[object]]