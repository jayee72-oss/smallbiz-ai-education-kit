"""Build safe, reusable Korean prompts for small-business content."""

import argparse
import json
from pathlib import Path


def build_prompt(
    *,
    content_type: str,
    business_type: str,
    offer: str,
    audience: str,
    goal: str,
    tone: str,
    facts: str,
) -> str:
    """Return a Korean prompt for a supported content type."""
    context = f"""- 업종: {business_type}
- 소개할 상품·서비스: {offer}
- 대상 고객: {audience}
- 목표: {goal}
- 원하는 말투: {tone}
- 반드시 사실이어야 하는 정보: {facts}"""

    if content_type == "social":
        return f"""당신은 소상공인 마케팅을 돕는 콘텐츠 에디터입니다.

다음 정보를 바탕으로 SNS 게시물 초안을 작성해 주세요.
{context}

안전 원칙:
- 고객의 이름, 전화번호, 주소, 주문번호 등 개인정보를 포함하지 마세요.
- 알 수 없는 사실은 만들지 말고 [확인 필요]라고 표시하세요.
- 가격, 기간, 영업시간, 할인 조건은 제공된 사실과 다르면 쓰지 마세요.

아래 형식으로 작성하세요.
1) SNS 게시물 첫 문장 3개
2) 본문 1개 (350자 이내)
3) 행동 유도 문장 2개
4) 게시 전 사람이 확인할 항목
"""

    if content_type == "review":
        return f"""당신은 소상공인의 고객경험을 돕는 담당자입니다.

다음 정보를 바탕으로 고객 리뷰 답변 초안을 작성해 주세요.
{context}

안전 원칙:
- 고객의 이름, 전화번호, 주소, 주문번호 등 개인정보를 반복하지 마세요.
- 확인되지 않은 보상, 환불, 쿠폰, 재방문 약속을 하지 마세요.
- 알 수 없는 사실은 만들지 말고 [사실 확인 후 답변]이라고 표시하세요.

아래 형식으로 작성하세요.
1) 고객 리뷰 답변 2개 (각 180자 이내)
2) 게시 전 사람이 확인할 항목
"""

    if content_type == "product":
        return f"""당신은 과장 없이 장점을 명확하게 설명하는 상품기획 에디터입니다.

다음 정보를 바탕으로 상품·서비스 소개 초안을 작성해 주세요.
{context}

안전 원칙:
- 사실이 아닌 성능, 후기, 수치, 할인율은 만들지 마세요.
- 알 수 없는 사실은 만들지 말고 [확인 필요]라고 표시하세요.
- 가격, 이용 조건, 주의사항은 제공된 사실과 다르면 쓰지 마세요.

아래 형식으로 작성하세요.
1) 제목 3개
2) 100자 소개문 1개
3) 상세 설명 3개 항목
4) 자주 묻는 질문 3개
5) 게시 전 사람이 확인할 항목
"""

    raise ValueError(f"지원하지 않는 콘텐츠 유형입니다: {content_type}")


def main(argv: list[str] | None = None) -> int:
    """Print a prompt built from a JSON input file."""
    parser = argparse.ArgumentParser(
        description="소상공인용 안전 AI 프롬프트를 JSON 입력으로 생성합니다."
    )
    parser.add_argument(
        "--input",
        required=True,
        help="content_type, business_type, offer, audience, goal, tone, facts를 담은 JSON 파일",
    )
    args = parser.parse_args(argv)

    try:
        data = json.loads(Path(args.input).read_text(encoding="utf-8"))
        print(build_prompt(**data))
    except (OSError, json.JSONDecodeError, TypeError, ValueError) as error:
        parser.error(str(error))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
