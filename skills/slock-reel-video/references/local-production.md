# 첫 편에서 확인한 로컬 재사용 자료

사용자에게 첨부된 `SLOCK_Scientific_Reel_01_Production_Archive.zip`을 열거나 이 작업의 `work/local_brand_kit/`을 사용한다. 공개 스킬 패키지에는 이 자산이 없다. 다른 컴퓨터에서는 ZIP을 직접 제공받아야 한다.

- 브랜드: `02_Brand/Logo/`, `Frame/template_config.json`, `Frame/frame-layers.svg`, `SLOKI/`, `Outro/`, `Cover_B/SLOCK_cover_template.html`.
- HyperFrames 0.9.107: `03_HyperFrames/SLOCK_Recut/`의 `build.py`, `render.py`, `source/`, `edit/`, `audio/`를 기존 프로젝트 구조와 렌더링 참고로 사용한다. 새 편에 첫 편의 연구 수치·사진을 복사하지 않는다.
- 목소리: `source/audio/synthesize.py`의 Kokoro ONNX 0.5.0, Kokoro v1.0 INT8, `am_michael`, `en-us`, 기본 속도 0.94. `kokoro.onnx`와 `voices.bin`은 아카이브에 없으며 별도 로컬 준비가 필요하다. `source/audio/README.md`에 모델 출처가 있다. 최초 대본의 인덱스 10은 속도 1.00이었다.
- 아웃트로: `CTA_EN_5s.wav`, `CTA_relative_5s.srt`와 기존 승인 영상의 마지막 5초를 확인한다. 아카이브에는 아웃트로 전체를 독립 영상으로 추출한 파일은 확인되지 않았다. 같은 영상/프로젝트에서 추출하여 재사용한다.
- B안 표지: HTML 템플릿은 제목·이미지 교체용이다. `Cover_B.png`는 첫 편의 완성 예시다.
