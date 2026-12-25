import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langchain.agents import create_agent

# .env 파일의 OPENAI_API_KEY, MODEL_NAME을 환경 변수로 로드
load_dotenv()

# LLM 설정
llm = ChatOpenAI(
    model=os.environ["MODEL_NAME"],  # .env에서 정한 모델
    reasoning_effort="none",  # 추론을 꺼야 temperature와 도구 호출을 쓸 수 있습니다
    temperature=0.2,  # 정확하고 안정적인 답변을 위해 낮게 설정
)

# Z몰 반품 규정 (실습용 가상 데이터)
RETURN_POLICIES = {
    "신발": "수령 후 7일 이내, 착용 흔적이 없으면 반품할 수 있습니다. 상자가 없으면 담당자 확인이 필요합니다.",
    "의류": "수령 후 7일 이내, 태그가 붙어 있으면 반품할 수 있습니다.",
    "전자제품": "수령 후 7일 이내, 개봉하지 않은 상품만 반품할 수 있습니다.",
}

# 규정 조회 도구 정의
@tool
def get_return_policy(category: str) -> str:
    """Z몰의 품목별 반품 규정을 조회합니다. category는 '신발', '의류', '전자제품' 중 하나입니다."""
    return RETURN_POLICIES.get(category, "해당 품목의 규정이 없습니다. 담당자 확인이 필요합니다.")

# 에이전트 생성
agent = create_agent(model=llm, tools=[get_return_policy])

# 규정 조회가 필요한 질문으로 도구 사용을 유도
question = "운동화를 샀는데 상자를 버렸어요. 반품할 수 있나요?"
result = agent.invoke({"messages": [{"role": "user", "content": question}]})

print("\n=== 최종 응답 ===")
print(result["messages"][-1].content)

# 메시지 흐름 확인(2.2.4)
print("\n=== 메시지 흐름 ===")
for msg in result["messages"]:
    print(type(msg).__name__, ":", msg.content or msg.tool_calls)
