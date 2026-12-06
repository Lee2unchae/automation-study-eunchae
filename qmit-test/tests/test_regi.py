import os
import time
from pathlib import Path
from dotenv import load_dotenv  
from playwright.sync_api import Page, expect
from regi import (
    로그인,
    등록방식_고르기,
    기본정보_채우기,
    근무정보_채우기,
    기능테스트정보_채우기,
    엔지니어정보_채우기,
    약관까지_넘기기,
    약관_동의,
)

load_dotenv()
BASE_URL = os.getenv("BASE_URL")
BASE_URL_LOGIN = os.getenv("BASE_URL_LOGIN")
QMIT_ID = os.getenv("QMIT_ID")
QMIT_PW = os.getenv("QMIT_PW")

def test_프로젝트_등록(page: Page):
    프로젝트명 = "[자동화 교육] 등록 실습" + time.strftime("%m%d-%H%M%S")
    로그인(page, QMIT_ID, QMIT_PW)
    page.get_by_text("프로젝트 등록").click()
    등록방식_고르기(page)
    기본정보_채우기(page, 프로젝트명)
    근무정보_채우기(page)
    기능테스트정보_채우기(page)
    엔지니어정보_채우기(page)
    약관까지_넘기기(page)

    생성 = page.get_by_test_id("submit-btn")
    expect(생성).to_be_disabled()
    약관_동의(page)
    expect(생성).to_be_enabled()
    생성.click()
    expect(page).to_have_url(f"{BASE_URL}/project-list?pageNo=1")

    검색칸 = page.get_by_placeholder("제목을 입력해주세요.")
    검색칸.fill(프로젝트명)
    검색칸.press("Enter")
    expect(page.get_by_test_id("project-list-item")).to_have_count(1)

def test_기본정보_다음_활성화(page: Page):
    로그인(page, QMIT_ID, QMIT_PW)
    page.get_by_text("프로젝트 등록").click()
    다음 = page.get_by_role("button", name="다음", exact=True)
    등록방식_고르기(page)

    # 비활성화
    expect(다음).to_be_disabled()

    # 프로젝트명 입력 > 비활성화
    page.locator("input").first.fill("자동화 테스트 프로젝트")  # 실제 프로젝트명 로케이터로 교체
    expect(다음).to_be_disabled()

    # 검증 서비스 칩 선택 > 비활성화
    서비스 = page.get_by_test_id("job-div-cd-chips")
    서비스.get_by_role("button", name="기능 테스트", exact=True).click()
    expect(다음).to_be_disabled()

    # 검증 대상 칩 선택 > 활성화
    page.get_by_test_id("task-div-cd-chips").get_by_role("button", name="#WEB", exact=True).click()
    expect(다음).to_be_enabled()

def test_활용_Tool_모달(page: Page):
    로그인(page, QMIT_ID, QMIT_PW)
    page.get_by_text("프로젝트 등록").click()
    등록방식_고르기(page)

    # 활용 Tool 선택 모달 열기 및 항목 선택/반영
    page.get_by_test_id("open-util-modal").click()
    모달 = page.get_by_role("dialog")
    expect(모달).to_be_visible()

    모달.get_by_test_id("tool-option").filter(has_text="Playwright").click()    
    모달.get_by_role("button", name="완료").click()
    expect(모달).to_be_hidden()
    expect(page.get_by_text("Playwright", exact=True)).to_be_visible()


def test_날짜_자동_보정(page: Page):
    로그인(page, QMIT_ID, QMIT_PW)
    page.get_by_text("프로젝트 등록").click()
    등록방식_고르기(page)
    기본정보_채우기(page, "[자동화 교육] 날짜 자동보정")

    시작일 = page.get_by_test_id("start-day-picker")
    월 = 시작일.get_by_test_id("month-input").get_by_role("textbox")
    일 = 시작일.get_by_test_id("day-input").get_by_role("textbox")

    월.fill("13")
    page.keyboard.press("Tab")
    expect(월).to_have_value("12")

    일.fill("1")
    page.keyboard.press("Tab")
    expect(일).to_have_value("01")


def test_첨부_파일(page: Page):
    로그인(page, QMIT_ID, QMIT_PW)
    page.get_by_text("프로젝트 등록").click()
    등록방식_고르기(page)
    기본정보_채우기(page, "[자동화 교육] 첨부파일")
    근무정보_채우기(page)

    page.get_by_role("button", name="파일추가", exact=True).click()
    
    파일_경로 = Path(r"C:\Users\이은채\Pictures\Screenshots\qmeet.png")
    assert 파일_경로.exists(), f"파일이 없음: {파일_경로}"

    파일_입력 = page.locator("input[type='file']").first
    파일_입력.wait_for(state="attached")
    파일_입력.set_input_files(str(파일_경로))

    expect(page.get_by_text("qmeet.png")).to_be_visible()


    # pytest -s --headed tests/test_regi.py