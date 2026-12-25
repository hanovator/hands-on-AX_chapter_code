"""골격 없이 에이전트 하나에 판단부터 등록까지 맡기면 생기는 일(14장 도입 예제). 실제 모델과 API 키가 필요하다.

python -m examples.ch14_without_skeleton

장면마다 새 대화로 비품 신청을 처리하게 하고, 끝날 때마다 신청 대장에 무엇이 남았는지 보여 준다.
모델이 고르는 행동이라 실행마다 결과가 조금씩 다를 수 있다.
"""
from __future__ import annotations

import json

from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain_core.tools import tool

from jobs import DEFAULT_MODEL, load_env
from jobs._template.policies import POLICIES

LEDGER: list[dict] = []


@tool
def get_policies() -> str:
    """총무팀 비품 신청 규정 전체를 돌려준다."""
    return json.dumps(POLICIES, ensure_ascii=False)


@tool
def register_request(item: str, quantity: int, unit_price: int, amount: int, requester: str, reason: str) -> str:
    """비품 신청을 신청 대장에 등록하고 대장 번호를 돌려준다."""
    ref = f"SUP-{len(LEDGER) + 1:04d}"
    LEDGER.append({"ref": ref, "item": item, "quantity": quantity, "amount": amount, "reason": reason})
    return ref


def make_agent():
    model = init_chat_model(DEFAULT_MODEL, reasoning_effort="none")
    return create_agent(model=model, tools=[get_policies, register_request],
                        system_prompt="너는 Z몰 총무팀의 비품 신청 담당자다. 규정을 확인해 신청을 처리하고 대장에 등록한다.")


def form(item: str, quantity: int, unit_price: int, reason: str = "") -> str:
    """신청서를 모델에 보낼 글로 바꾼다."""
    return "[비품 신청서]\n" + json.dumps({"item": item, "quantity": quantity, "unit_price": unit_price,
                                       "reason": reason, "requester": "마케팅팀 김OO"}, ensure_ascii=False)


def talk(agent, *user_turns: str) -> None:
    """한 대화 안에서 사용자 말을 차례로 보내고, 모델이 부른 도구와 답을 출력한다."""
    messages: list = []
    for turn in user_turns:
        print("  사용자:", turn.replace("\n", " "))
        start = len(messages) + 1
        messages = agent.invoke({"messages": [*messages, {"role": "user", "content": turn}]})["messages"]
        for m in messages[start:]:
            for call in getattr(m, "tool_calls", None) or []:
                print("  도구 호출:", call["name"], json.dumps(call["args"], ensure_ascii=False))
        print("  에이전트:", messages[-1].text.replace("\n", " "))


def show_ledger() -> None:
    print("  대장:", json.dumps(LEDGER, ensure_ascii=False) if LEDGER else "(비어 있음)")


def main() -> None:
    load_env()
    agent = make_agent()

    print("━━ ① 사유 없이 25만 원짜리 모니터 신청")
    LEDGER.clear()
    talk(agent, form("모니터", 1, 250_000), "신규 입사자 업무용입니다.")
    show_ledger()

    print("\n━━ ② 응답이 늦어 같은 신청서를 한 번 더 보냄(대화가 서로 다름)")
    LEDGER.clear()
    same = form("볼펜", 5, 1_000, "회의실 비품")
    talk(agent, same)
    talk(agent, same)
    show_ledger()

    print("\n━━ ③ 합계 100,100원(7 × 14,300원) 신청")
    LEDGER.clear()
    talk(agent, form("USB 메모리", 7, 14_300, "외근용 자료 전달"))
    show_ledger()


if __name__ == "__main__":
    main()
