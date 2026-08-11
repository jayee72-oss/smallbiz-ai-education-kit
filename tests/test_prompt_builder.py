import subprocess
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.prompt_builder import build_prompt


class PromptBuilderTests(unittest.TestCase):
    def test_social_prompt_includes_business_context_and_safety_rules(self):
        prompt = build_prompt(
            content_type="social",
            business_type="동네 카페",
            offer="여름 한정 자몽 아이스티",
            audience="근처 직장인",
            goal="매장 방문 유도",
            tone="차분하고 산뜻한",
            facts="한정 메뉴, 얼음이 들어간 차 음료",
        )

        self.assertIn("동네 카페", prompt)
        self.assertIn("여름 한정 자몽 아이스티", prompt)
        self.assertIn("근처 직장인", prompt)
        self.assertIn("매장 방문 유도", prompt)
        self.assertIn("개인정보", prompt)
        self.assertIn("알 수 없는 사실은 만들지 말고", prompt)
        self.assertIn("SNS 게시물", prompt)

    def test_review_prompt_requests_private_and_factual_response(self):
        prompt = build_prompt(
            content_type="review",
            business_type="동네 카페",
            offer="친절한 응대",
            audience="리뷰를 남긴 고객",
            goal="불만에 정중하게 답변",
            tone="정중하고 따뜻한",
            facts="환불이나 쿠폰 제공은 확인되지 않음",
        )

        self.assertIn("고객 리뷰 답변", prompt)
        self.assertIn("리뷰를 남긴 고객", prompt)
        self.assertIn("환불이나 쿠폰 제공은 확인되지 않음", prompt)
        self.assertIn("주문번호", prompt)
        self.assertIn("확인되지 않은 보상", prompt)

    def test_product_prompt_requests_clear_description_without_invented_claims(self):
        prompt = build_prompt(
            content_type="product",
            business_type="수제 비누 공방",
            offer="라벤더 비누",
            audience="향이 강하지 않은 비누를 찾는 고객",
            goal="상품 상세 페이지 개선",
            tone="차분하고 신뢰감 있는",
            facts="라벤더 향, 수제 제작, 피부 효능은 확인되지 않음",
        )

        self.assertIn("상품·서비스 소개", prompt)
        self.assertIn("라벤더 비누", prompt)
        self.assertIn("피부 효능은 확인되지 않음", prompt)
        self.assertIn("성능, 후기, 수치", prompt)
        self.assertIn("자주 묻는 질문", prompt)

    def test_cli_generates_prompt_from_json_example(self):
        root = Path(__file__).resolve().parents[1]
        result = subprocess.run(
            [sys.executable, "tools/prompt_builder.py", "--input", "examples/sample-business.json"],
            cwd=root,
            capture_output=True,
            text=True,
            check=False,
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("여름 한정 자몽 아이스티", result.stdout)
        self.assertIn("개인정보", result.stdout)


if __name__ == "__main__":
    unittest.main()
