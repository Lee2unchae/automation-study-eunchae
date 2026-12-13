import os
from dotenv import load_dotenv  
from playwright.sync_api import Page, expect
from regi import (로그인)

load_dotenv()
BASE_URL = os.getenv("BASE_URL")
BASE_URL_LOGIN = os.getenv("BASE_URL_LOGIN")
QMIT_ID = os.getenv("QMIT_ID")
QMIT_PW = os.getenv("QMIT_PW")

def test_목록_모든_쪽_제목(page: Page):
    로그인(page, QMIT_ID, QMIT_PW)
    page.get_by_text("프로젝트 찾기").click()

    카드 = page.get_by_test_id("project-list-item")
    expect(카드.first).to_be_visible()

    빈_제목 = 0
    깨진_제목 = []
    현재_쪽 = 1

    while True:
        # 현재 페이지 카드 제목 검사
        for 한_장 in 카드.all():
            제목 = 한_장.locator("p.mt-4").inner_text().strip()
            if 제목 == "":
                빈_제목 += 1
            elif "\ufffd" in 제목:
                깨진_제목.append(f"{제목}")

        첫_제목_스냅샷 = 카드.first.locator("p.mt-4").inner_text().strip()

        # 다음 쪽 버튼 클릭
        다음_버튼 = page.locator("button.paginate-buttons.next-button")
        if 다음_버튼.count() == 0 or 다음_버튼.first.is_disabled():
            break

        활성_페이지 = page.locator(".paginate-buttons.number-buttons.active-page")
        이전_쪽_번호 = 활성_페이지.inner_text().strip()

        다음_버튼.first.click()
        현재_쪽 += 1

        # 잠시 기다린 뒤 활성 페이지 번호가 바뀌었는지 확인
        try:
            expect(활성_페이지).not_to_have_text(이전_쪽_번호, timeout=3000)
        except AssertionError:
            break

    if 깨진_제목:
        for 항목 in 깨진_제목:
            print(f"깨진 제목 :{항목}")

    print(f"빈 제목: {빈_제목}건")
    assert 빈_제목 == 0, f"빈 제목 :{빈_제목}건"


def test_쪽_이동(page: Page):
    로그인(page, QMIT_ID, QMIT_PW)
    page.get_by_text("프로젝트 찾기").click()

    #첫 페이지 제목 확인
    첫번째_카드 = page.get_by_test_id("project-list-item").first
    첫_페이지_제목 = 첫번째_카드.inner_text().strip()

    #두번째 페이지로 이동
    page.get_by_role("button", name="2", exact=True).click()

    #두번째 페이지 확인 및 첫 카드 제목 비교
    expect(page.locator(".paginate-buttons.number-buttons.active-page")).to_have_text("2")
    두번째_카드 = page.get_by_test_id("project-list-item").first
    expect(두번째_카드).not_to_have_text(첫_페이지_제목)