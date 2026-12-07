---
name: slock-capcut-export
description: AI 영상 수정이 끝난 SLOCK Scientific Reel 제작 산출물을 개별 수정 가능한 Mac Jianying Pro/CapCut 계열 프로젝트로 변환하고, 사용자가 CapCut 최종 편집 완료를 명시한 경우에만 Content Library에 등록한다.
---

# SR_CapCut Export

## 입력과 변환

- 사용자가 AI 영상 수정을 끝낸 뒤 이 스킬을 호출한다. 확정 MP4, 수정 가능한 제작 프로젝트, 자막, 시각 자산, 내레이션·BGM·효과음 스템, 출처·권한 기록을 확인한다. 누락 자료는 정확히 표시한다.
- 첫 편의 확인된 변환 대상은 Mac Jianying Pro 5.9.0 초안이다. `draft_info.json`, `draft_content.json`, `draft_meta_info.json`, `Resources/`와 `Install_on_Mac.command`, `Support/install.pl` 구조를 참고한다. 글로벌 CapCut 앱 호환은 확인되지 않았다. 첫 편의 초안을 그대로 새 영상의 프로젝트로 재명명하지 않는다. 원본 변환 생성기는 아카이브에 없다.
- 새 편의 장면에 맞춰 제목·자막·수치·DOI는 네이티브 텍스트, 사진·로고·배경·흰 막은 가능한 한 독립 클립, 내레이션·BGM·효과음은 별도 오디오 트랙으로 구성한다. 움직이는 도식은 투명 영상 클립으로 둘 수 있으며 수정 가능한 벡터/제작 소스를 함께 보존한다. 이미지 안의 글자는 별도 수정 불가하다고 설명한다.
- `references/jianying-structure.md`와 로컬 아카이브를 참고한다. 기존 첫 편과 같은 시간·클립 구성을 쓰는 경우 `scripts/adapt_template.py`로 슬롯을 교체할 수 있다. 새 장면·시간 구조에는 그 편에 맞는 타임라인을 제작해야 한다. 변환 후 `scripts/inspect_draft.py`로 소재 경로, 클립 종류, 트랙 수를 검사한다. 가능하면 대상 Mac 앱에서 실제 열기, 텍스트 수정, 사진 교체, 오디오 음소거를 확인한다. 앱 확인을 못 했다면 호환을 주장하지 않는다. 비용 발생 도구는 승인 없이 쓰지 않는다.

## 최종 편집 완료 후 등록

- 사용자가 **CapCut 최종 편집까지 완료했다고 명시적으로 알린 경우에만** [SLOCK Content Library](https://chatgpt.com/space/page_941ddee2a9d8819183f9f31d2ff1e814) (`page_941ddee2a9d8819183f9f31d2ff1e814`)에 등록한다. 초안 전달, AI 수정 완료, 프로젝트 생성만으로는 등록하지 않는다.
- 최신 표를 읽고 Reel ID, 질문, 핵심 결과, 연구를 비교해 중복을 막는다. 기존 영상 수정은 같은 행을 고치고 새 영상은 최대 SR 번호 다음 번호를 쓴다. 현재 표 열과 기존 행을 보존한다.
- Research / assets에는 실제 사용한 논문의 제1저자 성과 연도만 표시하고 DOI 또는 공식 원문으로 연결한다. 예: `[Messias et al. (2019)](https://doi.org/10.1111/jcpe.13119)`. 단독 저자는 et al.을 빼고 링크를 추측하지 않는다.
- `Status`는 제작 완료를 정확히 기록한다. 기존 Published 상태를 되돌리지 않는다. 게시일/링크가 검증되지 않은 새 영상은 `Not verified`로 남긴다. 저장 뒤 읽어 확인한다. 접근 실패 시 등록했다고 말하지 않고 복사 가능한 행을 제공한다.
