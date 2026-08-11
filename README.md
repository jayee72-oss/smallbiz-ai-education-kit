# SmallBiz AI Education Kit

> 소상공인이 생성형 AI를 **안전하고 실무적으로** 활용하도록 돕는 공개 실습 템플릿 모음입니다.

[English](#english) · [사용 시작하기](#사용-시작하기) · [안전-원칙](#안전-원칙) · [기여하기](CONTRIBUTING.md)

## 이 프로젝트는 무엇인가요?

이 저장소는 강사·교육기관·소상공인이 다음과 같은 반복 업무를 연습할 수 있도록 돕습니다.

- SNS 게시물 초안 작성
- 고객 리뷰에 답변하기
- 상품·서비스 소개문 다듬기
- AI 결과물을 사람이 검토하는 방법 익히기

모든 예시는 **가상의 사업장**을 사용합니다. 실제 고객 개인정보, 주문 정보, 민감한 매출 자료를 AI에 붙여 넣지 마세요.

## 사용 시작하기

1. `prompts/`에서 목적에 맞는 템플릿을 엽니다.
2. `[대괄호]` 안의 내용을 내 사업 정보로 바꿉니다.
3. AI 도구에 붙여 넣습니다.
4. 결과를 그대로 게시하지 말고, 사실·가격·연락처·표현을 검토합니다.
5. `worksheets/`의 체크리스트로 결과를 점검합니다.

## 실행 가능한 프롬프트 빌더

`tools/prompt_builder.py`는 JSON 입력을 받아 SNS 게시물, 리뷰 답변, 상품·서비스 소개용 프롬프트를 생성하는 **오프라인 도구**입니다. API 키나 외부 서비스 계정이 필요하지 않습니다.

```bash
python3 tools/prompt_builder.py --input examples/sample-business.json
```

입력 JSON에는 아래 7개 항목이 필요합니다.

```json
{
  "content_type": "social",
  "business_type": "동네 카페",
  "offer": "여름 한정 자몽 아이스티",
  "audience": "근처 직장인",
  "goal": "매장 방문 유도",
  "tone": "차분하고 산뜻한",
  "facts": "한정 메뉴, 얼음이 들어간 차 음료"
}
```

`content_type`에는 `social`, `review`, `product`를 사용할 수 있습니다. 입력 파일에는 고객 이름, 전화번호, 주문번호, API 키 같은 민감한 정보를 넣지 마세요.

### 테스트 실행

```bash
python3 -m unittest discover -s tests -v
```

## 폴더 안내

| 폴더 | 내용 |
|---|---|
| [`prompts/`](prompts) | SNS, 리뷰 답변, 상품 설명용 재사용 프롬프트 |
| [`examples/`](examples) | 가상 카페 사례의 입력·출력 예시 |
| [`worksheets/`](worksheets) | 강의 및 자율학습용 실습지 |

## 안전 원칙

- 고객 이름·전화번호·주소·주문번호·결제 정보는 입력하지 않습니다.
- AI가 만든 가격, 할인, 영업시간, 의료·법률·세무 관련 표현은 반드시 사람이 확인합니다.
- 고객 리뷰에 답할 때는 실제 고객을 특정할 수 있는 정보를 반복하지 않습니다.
- 이미지·문구·음원은 상업 이용 및 저작권 조건을 확인합니다.
- 결과물은 “초안”으로 보고, 게시 전 사업자가 최종 책임지고 검토합니다.

자세한 보안 신고 및 개인정보 원칙은 [SECURITY.md](SECURITY.md)를 참고하세요.

## 파일럿 참여

실제 교육·상담 상황에서 10분 동안 도구를 시험해 보고 싶다면 [PILOT.md](PILOT.md)를 따라 해 보세요. 개선 의견은 GitHub의 **Issues → New issue → 파일럿 피드백** 양식으로 남길 수 있습니다. 개인정보·API 키·비공개 사업자료는 이슈에 작성하지 마세요.

변경 이력은 [CHANGELOG.md](CHANGELOG.md)에서 확인할 수 있습니다.

## 라이선스

이 프로젝트는 [Apache License 2.0](LICENSE)으로 배포됩니다. 재사용·수정·배포 시 라이선스와 저작권 고지를 유지해야 합니다.

## 기여하기

새 업종 사례, 더 나은 프롬프트, 오탈자 수정은 환영합니다. 시작 전 [CONTRIBUTING.md](CONTRIBUTING.md)를 읽어 주세요.

---

## English

SmallBiz AI Education Kit is an open collection of practical, privacy-conscious templates for teaching small-business owners how to use generative AI for social posts, review responses, and product descriptions. Examples use fictional businesses. Always review model output before publishing, and never submit customer personal data or sensitive business data to an AI service.
