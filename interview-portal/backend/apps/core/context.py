"""Per-request context (request id, actor) available to audit and logging without passing args."""
from __future__ import annotations

from contextvars import ContextVar, Token
from dataclasses import dataclass, replace


@dataclass(frozen=True)
class RequestContext:
    request_id: str = ""
    actor_id: str | None = None
    actor_label: str = ""
    actor_role: str = ""
    actor_type: str = "system"
    ip: str | None = None
    source: str = "system"


_ctx: ContextVar[RequestContext] = ContextVar("request_context", default=RequestContext())


def get_context() -> RequestContext:
    return _ctx.get()


def set_context(ctx: RequestContext) -> Token:
    return _ctx.set(ctx)


def reset_context(token: Token) -> None:
    _ctx.reset(token)


def update_context(**changes: object) -> None:
    _ctx.set(replace(_ctx.get(), **changes))
