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

__all__ = ["AgentUpdateParams", "Audio", "Fallback", "Limits", "Speech", "Transcripts"]

class AgentUpdateParams(TypedDict, total=False):
    audio: Optional[Audio]
    """Audio sessions: { sample_rate }; null restores the default."""

    fallback: Optional[Fallback]
    """A new fallback party, or null for none."""

    greeting: Optional[str]
    """A new greeting, or null for none."""

    limits: Optional[Limits]
    """The whole limits object; null restores the defaults."""

    name: str
    """A new name, 1 to 100 characters."""

    sandbox: bool
    """Set to true to simulate this change.

    Validation can read live data. Rate limits and replay handling still apply.
    """

    session_type: Literal["text", "audio"]
    """text or audio.

    Changing it drops the settings the other type cannot have (speech, audio,
    greeting) unless the body sends them.
    """

    speech: Optional[Speech]
    """
    Text sessions: { setting, voice, language }, replaced whole; null restores the
    defaults.
    """

    tools: Optional[SequenceNotStr[str]]
    """The whole list of tools; null restores the default."""

    transcripts: Optional[Transcripts]
    """The whole transcripts object; null restores the defaults."""

    transfer_targets: Optional[Iterable[VoiceAgentPartySpecParam]]
    """The whole list of parties; null clears it."""

    websocket_url: Optional[str]
    """A new wss:// URL, or null for an agent that dials in."""

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]

    x_profile_id: Annotated[str, PropertyInfo(alias="x-profile-id")]

Audio: TypeAlias = Union[VoiceAgentAudioSpecParam, Optional[object]]

Fallback: TypeAlias = Union[VoiceAgentPartySpecParam, Optional[object]]

Limits: TypeAlias = Union[VoiceAgentLimitsSpecParam, Optional[object]]

Speech: TypeAlias = Union[VoiceAgentSpeechSpecParam, Optional[object]]

Transcripts: TypeAlias = Union[VoiceAgentTranscriptsSpecParam, Optional[object]]