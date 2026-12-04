"""Make the public versions of the three Kyonggi syllabi (Fall 2026).

The working syllabi live in private project folders. This script copies each one,
strips what should not go on the public site (contact details, office, room,
meeting times, calendar dates, private links, notes on in-house translations,
operational notes such as make-up classes), and writes the result to
_build/syllabi/src/. Every replacement must hit exactly as written, so a change
in the working syllabus makes this script fail loudly instead of leaking text.

    python _build/syllabi/make_public_kgu.py
"""

import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

PROJ = Path(r"C:\Users\inhoc\Projects")
OUT = Path(__file__).resolve().parent / "src"
OUT.mkdir(exist_ok=True)

HEADER = """2026학년도 2학기

<ul class="instructor-info">
<li><strong>강사</strong> 최인호</li>
<li><strong>소속</strong> 경기대학교 정치외교학전공</li>
</ul>
"""

IRAP_OLD = ('Choi, Inho, and Inhwan Oh. "Historical Intersections of Climatic Change and Power '
            'Transitions: Ecological Pressure, Balance of Adaptability, and the U.S.-China Power '
            'Transition in the Anthropocene." *International Relations of the Asia-Pacific*, forthcoming.')
IRAP_NEW = ('Choi, Inho, and Inhwan Oh. "Historical Intersections of Climatic Change and Power '
            'Transitions: Ecological Pressure, Differential Adaptability, and the US-China Power '
            'Transition in the Anthropocene." *International Relations of the Asia-Pacific* 26, '
            'no. 3 (2026): lcag009.')


def must(text, old, new, count=1):
    n = text.count(old)
    if n != count:
        raise SystemExit(f"expected {count} hit(s), found {n}: {old[:70]!r}")
    return text.replace(old, new)


def common(text):
    # Replace the instructor block (term line through </ul>) with the public header.
    text, n = re.subn(r"\A.*?</ul>\n", HEADER, text, count=1, flags=re.S)
    assert n == 1, "instructor block not found"
    # Calendar dates in week headings: "| 3주. 9월 18일. 제목 |" -> "| 3주. 제목 |"
    text = re.sub(r"(\| \d+주)\. \d+월 \d+일(\([^)]*\))?\.", r"\1.", text)
    # Dates in running text: "7주(10월 16일)" -> "7주"
    text = re.sub(r"(\d+주)\(\d+월 \d+일\)", r"\1", text)
    # Notes on in-house distribution or translation.
    text = re.sub(r"\s*(국역 요약 |국역 |국역 요약본 )?강사 ?배포\.?", "", text)
    return text


def tidy_table_rules(text):
    # Week headings got shorter; the alignment row under each is fine at any length.
    return text


def kgu_ir():
    t = (PROJ / "경기대 국제관계론" / "2026-2학기 국제관계론.md").read_text(encoding="utf-8")
    t = common(t)
    t = must(t, "다만 12주의 마지막 교시는 실습 대신 KOICA 현직 실무자를 초청한",
             "다만 12주의 마지막 교시는 실습 대신 KOICA 실무자를 초청한")
    t = must(t, "구독·설치 절차와 단계별 확인 방법은 아래 **2주차 실습 준비 안내문**에 정리해 두었으며, "
                "2주 전까지 마쳐 온다.\n"
                "  * [https://claude.ai/code/artifact/d3a7462f-81b7-4ff4-818f-12be3a77fd66]"
                "(https://claude.ai/code/artifact/d3a7462f-81b7-4ff4-818f-12be3a77fd66)\n",
             "구독·설치 절차와 단계별 확인 방법은 수강생에게 따로 배포하는 **실습 준비 안내문**에 "
             "정리해 두었으며, 2주 수업 전까지 마쳐 온다.\n")
    t = must(t, "* **2주차 실습 준비 안내문** — 위 설치 절차와 단계별 확인 방법을 정리한 안내문이다. "
                "2주 수업 전까지 이 순서대로 마쳐 온다.\n"
                "  * [https://claude.ai/code/artifact/d3a7462f-81b7-4ff4-818f-12be3a77fd66]"
                "(https://claude.ai/code/artifact/d3a7462f-81b7-4ff4-818f-12be3a77fd66)\n",
             "* **실습 준비 안내문** — 위 설치 절차와 단계별 확인 방법을 정리한 안내문이다. "
             "2주 수업 전까지 이 순서대로 마쳐 온다.\n")
    t = must(t, "  * 배포 자료: 「AI는 무엇을 보고 답하는가 — 컨텍스트와 Agent Skills」"
                "(`컨텍스트와_에이전트_스킬_해설.md`)\n"
                "    * [https://claude.ai/artifact/EWC6ZGvvfKh67Yq52KG3aB]"
                "(https://claude.ai/artifact/EWC6ZGvvfKh67Yq52KG3aB)\n",
             "  * 배포 자료: 「AI는 무엇을 보고 답하는가 — 컨텍스트와 Agent Skills」\n")
    t = must(t, "| 4주. 장소와 국제정치 (추석 연휴 — 보강 ①로 실시) |\n"
                "| :----------------------------------------------------------- |",
             "| 4주. 장소와 국제정치 |\n| :------------------- |")
    t = must(t, "| 6주. 국제 냉전 질서와 한국의 분단 (한글날 — 보강 ②로 실시) |\n"
                "| :--------------------------------------------------------------------- |",
             "| 6주. 국제 냉전 질서와 한국의 분단 |\n| :------------------------------- |")
    t = must(t, "*1주는 간단한 오리엔테이션으로 수업 계획을 설명하고 마치며, 본격적인 수업은 2주부터 "
                "매주 금요일 12:00–14:50에 진행한다.",
             "*1주는 간단한 오리엔테이션으로 수업 계획을 설명하고 마치며, 본격적인 수업은 2주부터 진행한다.")
    t = must(t, "7주에 중간고사, 15주에 기말고사를 수업시간에 실시한다. 4주(9월 25일, 추석 연휴)와 "
                "6주(10월 9일, 한글날)는 공휴일이므로 해당 주의 강의는 보강으로 실시한다. 보강 일정은 "
                "원래 순서가 유지되도록 해당 주 전후로 잡아 학기 초에 공지한다. ",
             "7주에 중간고사, 15주에 기말고사를 수업시간에 실시한다. ")
    t = must(t, "KOICA 전직 실무자를 초청해 개발원조의 현장을 듣는다.",
             "KOICA 실무자를 초청해 개발원조의 현장을 듣는다.")
    t = must(t, " 연사는 추후 공지.", "")
    t = must(t, "*The New York Times Magazine*, 2026년 9월 12일.", "*The New York Times Magazine*, September 12, 2026.")
    t = must(t, "*The New York Times*, 2026년 8월 17일.", "*The New York Times*, August 17, 2026.")
    return t


def kgu_glob():
    t = (PROJ / "경기대 세계화" / "강의계획서.md").read_text(encoding="utf-8")
    t = common(t)
    t = must(t, "*강의는 9월 3일(목)에 시작해 매주 목요일에 진행한다. 총 15주 가운데 강의는 13주이며, "
                "7주에 중간고사, 15주에 기말고사를 수업시간에 실시한다. 4주는 추석 연휴(9월 24~26일)로 "
                "휴강하며, 강의 순서가 유지되도록 3주와 5주 사이에 보강을 잡아 학기 초에 공지한다. "
                "각 주의 리딩 범위는 진행에 따라 조정될 수 있다.*",
             "*총 15주 가운데 강의는 13주이며, 7주에 중간고사, 15주에 기말고사를 수업시간에 실시한다. "
             "각 주의 리딩 범위는 진행에 따라 조정될 수 있다.*")
    # The 4th-week heading carried a holiday note inside the date: "4주. 9월 24일(추석 …). 대지화 2"
    # common() already removed it; check that it is gone.
    assert "추석" not in t, "holiday note survived"
    t = must(t, " 발췌 — 범위는 수업 게시판에 공지.", " 발췌.")
    t = must(t, "**국역 요약본 전체**.", "**국역 요약본 전체**.", 1)
    return t


def kgu_region():
    t = (PROJ / "경기대-지역정치특강" / "2026-2학기 지역정치특강.md").read_text(encoding="utf-8")
    t = common(t)
    t = must(t, "*강의는 9월 1일(화)에 시작해 매주 화요일 12:00–14:50에 진행한다. 총 15주 가운데",
             "*총 15주 가운데")
    t = must(t, 'Choi, Inho. "Invention of the Impersonal State in Early China: A Conceptual Genealogy '
                'beyond Europe." Working Paper.',
             'Choi, Inho. "Invention of the Impersonal State in Early China: A Conceptual Genealogy '
             'beyond Europe." *Review of International Studies* (2026), First View. '
             'https://doi.org/10.1017/S0260210526102459')
    t = must(t, '"China\'s Complex Grand Strategy Tradition: A Pragmatist Interpretation." '
                'Working Paper, ISA 2026 발표문.',
             '"China\'s Complex Grand Strategy Tradition: A Pragmatist Interpretation." '
             'Working Paper, ISA 2026 발표문.')
    t = must(t, "1972년 4월 24일 (박정희 대통령 친필 지시 포함).", "1972년 4월 24일 (박정희 대통령 친필 지시 포함).")
    # The column was published on 6 June 2026, not in August (see the course CLAUDE.md).
    t = must(t, "『중앙SUNDAY』 2026년 8월.", "『중앙SUNDAY』 2026년 6월 6일.")
    t = must(t, IRAP_OLD, IRAP_NEW)
    return t


JOBS = {
    "2026-fall-kyonggi-international-relations.md": kgu_ir,
    "2026-fall-kyonggi-globalization.md": kgu_glob,
    "2026-fall-kyonggi-east-asian-order.md": kgu_region,
}

if __name__ == "__main__":
    for name, fn in JOBS.items():
        text = fn()
        for bad in ("@", "강의실</strong>", "면담", "claude.ai", "docs.google", "강사배포", "강사 배포"):
            if bad in text:
                raise SystemExit(f"{name}: leftover {bad!r}")
        if re.search(r"\d+월 \d+일", text.split("**강의 일정")[1] if "**강의 일정" in text else ""):
            print(f"  note: {name} still has a calendar date in the schedule (check it is a source date)")
        (OUT / name).write_text(text, encoding="utf-8")
        print("wrote", name, len(text))
