# SLOCK Scientific Reel skills

공개 저장소의 네 개 스킬을 각각 다운로드해 설치할 수 있습니다. 브랜드 원본, 첫 편 영상·음성·임상 자료는 공개 배포 권한이 확인되지 않아 ZIP에 포함하지 않았습니다. 제작 시 담당자가 로컬 아카이브를 제공합니다.

| 단계 | 표시 이름 | 내부 식별자 | 설치 ZIP |
|---|---|---|---|
| 1 | SR_Brainstorming | `slock-scientific-reel-topics` | [다운로드](downloads/SR_Brainstorming.zip) |
| 2 | SR_Script Writing | `slock-reel-script` | [다운로드](downloads/SR_Script%20Writing.zip) |
| 3 | SR_Video Production | `slock-reel-video` | [다운로드](downloads/SR_Video%20Production.zip) |
| 4 | SR_CapCut Export | `slock-capcut-export` | [다운로드](downloads/SR_CapCut%20Export.zip) |

## 워크플로우

1. 주제와 실제 연구 자료를 검증해 선정합니다.
2. 확정 주제로 대본과 장면표를 작성합니다.
3. HyperFrames를 기본 엔진으로 첫 영상 시안을 만들고, 같은 채팅에서 AI 수정을 반복합니다. MP4, 제작 프로젝트, 개별 자산을 보존합니다.
4. AI 수정이 끝난 뒤 별도 스킬로 Mac Jianying Pro/CapCut 계열 편집 프로젝트를 만듭니다. 사용자가 CapCut 최종 편집 완료를 명시적으로 알린 뒤에만 Content Library를 갱신합니다.

첫 편에서 확인된 편집 초안은 **Mac Jianying Pro 5.9.0** 형식입니다. 글로벌 CapCut 앱에서 열리는지는 검증되지 않았습니다. 첫 편의 원본 변환 생성기는 아카이브에 없으므로 새 영상의 프로젝트 변환은 해당 편의 자산과 타임라인에 맞게 구현·검증해야 합니다.

## 사용

각 ZIP의 최상위 폴더를 설치한 뒤 아래처럼 호출합니다.

```text
$slock-scientific-reel-topics 다음 Scientific Reel 주제를 조사해 줘.
$slock-reel-script 확정 주제와 연구 자료로 대본과 장면표를 작성해 줘.
$slock-reel-video 확정 대본과 연구 자료로 첫 영상 시안을 제작해 줘.
$slock-capcut-export AI 영상 수정이 끝났습니다. 편집 가능한 프로젝트를 만들어 줘.
```

스킬 원본은 [`skills/`](skills/)에 있습니다. 유료 서비스 사용과 최종 편집 완료 판단은 스킬이 대신하지 않습니다.
