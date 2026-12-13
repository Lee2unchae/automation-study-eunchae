import os
from datetime import date, timedelta
from dotenv import load_dotenv
from playwright.sync_api import Page, expect

load_dotenv()
BASE_URL = os.getenv("BASE_URL")
BASE_URL_LOGIN = os.getenv("BASE_URL_LOGIN")
QMIT_ID = os.getenv("QMIT_ID")
QMIT_PW = os.getenv("QMIT_PW")


def 다음(page: Page):
    버튼 = page.get_by_test_id("next-btn")
    expect(버튼).to_be_enabled()
    버튼.click()


def 로그인(page: Page, 이메일, 비밀번호):
    # 로그인 페이지 접속
    page.goto(BASE_URL_LOGIN)
    page.get_by_placeholder("이메일을 입력해주세요.").fill(이메일)
    page.get_by_placeholder("비밀번호를 입력해주세요.").fill(비밀번호)
    page.get_by_role("button", name="로그인 하기").click()


def 등록방식_고르기(page: Page):
    page.get_by_test_id("project-registration-type-quote-request-btn").click()
    다음(page)


def 기본정보_채우기(page: Page, 프로젝트명):
    page.get_by_test_id("project-name-input").get_by_role("textbox").fill(프로젝트명)  # 프로젝트명
    서비스 = page.get_by_test_id("job-div-cd-chips")
    서비스.get_by_role("button", name="기능 테스트", exact=True).click()  # 검증서비스
    서비스.get_by_role("button", name="자동화 테스트", exact=True).click()  # 검증서비스
    page.get_by_test_id("task-div-cd-chips").get_by_role("button", name="#WEB", exact=True).click()  # 검증대상
    다음(page)


def 근무정보_채우기(page: Page):
    오늘 = date.today()
    시작일_값 = 오늘 + timedelta(weeks=2)
    마감일_값 = 시작일_값 - timedelta(weeks=1)

    시작일 = page.get_by_test_id("start-day-picker")  # 희망 시작일
    년 = 시작일.get_by_test_id("year-input").get_by_role("textbox")
    년.fill(str(시작일_값.year))
    월 = 시작일.get_by_test_id("month-input").get_by_role("textbox")
    월.fill(str(시작일_값.month))
    page.keyboard.press("Tab")
    일 = 시작일.get_by_test_id("day-input").get_by_role("textbox")
    일.fill(str(시작일_값.day))
    page.keyboard.press("Tab")

    마감일 = page.get_by_test_id("rcrt-end-day-picker")  # 모집 마감일
    년 = 마감일.get_by_test_id("year-input").get_by_role("textbox")
    년.fill(str(마감일_값.year))
    월 = 마감일.get_by_test_id("month-input").get_by_role("textbox")
    월.fill(str(마감일_값.month))
    page.keyboard.press("Tab")
    일 = 마감일.get_by_test_id("day-input").get_by_role("textbox")
    일.fill(str(마감일_값.day))
    page.keyboard.press("Tab")

    기간 = page.get_by_test_id("pird-div-cd-select")  # 예상 기간
    기간.get_by_role("combobox").click()
    page.get_by_role("option", name="주", exact=True).click()
    expect(기간).to_contain_text("주")
    page.get_by_placeholder("예상 기간을 숫자로 입력해 주세요.").fill("4")

    #page.get_by_test_id("work-div-cd-radio").get_by_text("비상주", exact=True).click() # 근무방식（비상주）
    page.get_by_test_id("work-div-cd-radio").get_by_text("상주", exact=True).click()  # 근무방식（상주）

    with page.expect_popup() as popup_info:
        page.get_by_test_id("addr-input").click()

    주소검색 = popup_info.value.frame_locator("iframe")
    주소검색.locator("#region_name").fill("디지털로 178")
    주소검색.locator("#region_name").press("Enter")
    주소검색.locator(".link_post").first.click()
      
    page.get_by_test_id("addr-detail-input").get_by_role("textbox").fill("B동 10층 1014호")

    출근시간 = page.get_by_test_id("work-start-time-picker")  # 근무시간(출근 시간)
    시 = 출근시간.get_by_test_id("hour-input").get_by_role("textbox")
    분 = 출근시간.get_by_test_id("minute-input").get_by_role("textbox")
    시.fill("9"); page.keyboard.press("Tab")
    분.fill("00")

    퇴근시간 = page.get_by_test_id("work-end-time-picker")  # 근무시간(퇴근 시간)
    시 = 퇴근시간.get_by_test_id("hour-input").get_by_role("textbox")
    분 = 퇴근시간.get_by_test_id("minute-input").get_by_role("textbox")
    시.fill("6"); page.keyboard.press("Tab")
    분.fill("0"); page.keyboard.press("Tab")

    다음(page)


def 기능테스트정보_채우기(page: Page):
    설명 = page.get_by_test_id("project-description-input")  # 프로젝트 설명
    설명.locator("textarea:not(.v-textarea__sizer)").fill("프로젝트 설명 및 주요담당 업무_이은채")
    업무범위 = page.get_by_test_id("project-task-range-input")  # 업무범위
    업무범위.locator("textarea:not(.v-textarea__sizer)").fill("업무범위_이은채")
    다음(page)


def 엔지니어정보_채우기(page:Page):
    page.get_by_text("필요한 인원만 알고 있어요", exact=True).click()
    page.get_by_test_id("engineer.junior.count.input").locator(".v-field__append-inner").click()
    다음(page)


def 약관까지_넘기기(page: Page):
    다음(page)
    #회사 정보 
    #회사 = page.get_by_test_id("company-biz-reg-no-input").click()
    #모달 = page.get_by_role("dialog")

    #모달.get_by_test_id("biz-verify-company-name").locator("input").fill("리드워크")
    #모달.get_by_test_id("biz-verify-biz-no").locator("input").fill("7048101605")
    #모달.get_by_test_id("biz-verify-ceo-name").locator("input").fill("이재문")

    #년 = 모달.locator("input[placeholder='YYYY']").fill("2020")
    #월 = 모달.locator("input[placeholder='MM']").fill("01")
    #일 = 모달.locator("input[placeholder='DD']").fill("10")

    #모달.get_by_role("button", name="사업자 확인", exact=True).click()
    다음(page)


def 약관_동의(page: Page):
    page.locator("div").filter(has_text="큐밋 이용약관에 동의합니다.").last.click()
    page.locator("div").filter(has_text="개인정보 제3자 제공에 동의합니다.").last.click()