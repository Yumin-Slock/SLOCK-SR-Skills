# 확인된 첫 편 프로젝트 구조

로컬 아카이브 `04_Jianying_Pro/SLOCK_Jianying/`에 Mac Jianying Pro 5.9.0 프로젝트가 있다. `Draft/draft_content.json`의 54 트랙, 134 세그먼트와 `Resources/{Artwork,Motion,Audio,Photos,Fonts}`를 확인했다. 타임라인 단위는 마이크로초다. 설치 스크립트는 `__SLOCK_DRAFT__`, `__SLOCK_ROOT__` 경로를 치환하고 초안을 등록한다. 원본은 60초 본편 기준이며 새 편의 구성·시간·자산에 맞는 변환 생성 코드가 별도로 필요하다. 첫 편의 원본 생성기는 보존되지 않았다. 글로벌 CapCut에서의 열기 여부는 검증되지 않았다.

`scripts/adapt_template.py`는 같은 슬롯과 길이의 초안에서 텍스트·미디어 경로를 교체하고 새 초안 ID와 이름을 부여한다. 입력 manifest JSON에는 `project_name`(필수), `text_replacements`(원문→새 문구), `media_replacements`(기존 파일명→새 파일 경로), `cover`(선택)를 넣는다. 이 방식은 장면 수·순서·길이·애니메이션을 바꾸지 못한다. 새 편의 편집 설계에 그대로 적용 가능한 경우에만 쓴다.

검사 스크립트는 구조와 소재 경로만 확인한다. 이 검사는 앱 호환성이나 개별 요소의 편집 동작을 증명하지 않는다.
