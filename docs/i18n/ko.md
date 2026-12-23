# QDeck 테마 편집기

[简体中文](../../README.md) · [繁體中文](zh-TW.md) · [English](en.md) · [日本語](ja.md) · [Deutsch](de.md) · [Français](fr.md) · [Español](es.md) · [Português (Brasil)](pt-BR.md) · [Italiano](it.md) · [Русский](ru.md) · [Türkçe](tr.md) · [Bahasa Indonesia](id.md) · [Tiếng Việt](vi.md) · [Polski](pl.md)

> 기계 번역입니다. 중국어 원문을 참조하세요.


오른쪽 상단에서 인터페이스 언어를 선택하세요. 레이아웃, 컨트롤 및 상태 아이콘에는 QDeck 5.37 이상을 사용하십시오.

현재 소스코드 버전은 **테마 편집기 1.1.0**。[타이포그래피, 아이콘 및 상태 이모티콘 v3](ko/docs/Theme-v3.md) · [레이어 테마 생성 및 호환성 가이드](ko/docs/Theme-v2.md) · 다운로드 페이지의 버전에는 Release 마크가 적용됩니다.

에 대한 [QDeck](https://github.com/youjin304/QDeck) 버전 5.36.9 이상에 대한 테마를 만듭니다. 편집기는 독립형으로 실행되며 Windows x64를 지원합니다. 사진은 로컬에서만 색상이 지정됩니다.

[편집기 다운로드](https://github.com/youjin304/QDeckThemeEditor/releases/latest/download/QDeckThemeEditor.exe) · [6가지 템플릿 세트 다운로드](https://github.com/youjin304/QDeckThemeEditor/releases/latest/download/QDeck-Themes-v1.zip) · [튜토리얼 및 아이콘 목록 만들기](ko/docs/README.md) · [버전 및 체크섬](https://github.com/youjin304/QDeckThemeEditor/releases/latest)

![소나무 숲 테마의 간단한 미리보기](../preview.png)

## [Aiyin의 크리스마스 · v3 프리젠테이션 템플릿](ko/templates/anon-christmas/README.md)

표준 버전, 호흡 버전 또는 순수 아이콘 버전을 다운로드한 후 가져오면 카드 레이아웃, 캐릭터 아이콘 교체, 상태 표현 및 눈송이 제어 포인트를 경험할 수 있습니다. v3를 지원하는 에디터와 메인 프로그램이 필요합니다. 예제는 비공식 팬 작품이며, 캐릭터 아트는 저장소의 MIT 소스 코드 라이선스에 적용되지 않습니다.

## 첫 번째 테마 만들기

1. QDeckThemeEditor.exe를 열고 "이미지에서 색상 선택"을 클릭하거나 사전 설정을 선택합니다.
2. 밝은 미리보기와 어두운 미리보기를 전환합니다. 각 모드의 19가지 색상을 수정하고, 16가지 위치의 PNG 아이콘을 교체하고, 팝업 창, 둥근 모서리, 간격, 제목 및 탐색 애니메이션을 설정할 수 있습니다.
3. 테마 이름을 입력하고 "테마 내보내기"를 클릭한 후 .theme.json으로 저장합니다. 편집기를 닫은 후 내보낸 파일을 다시 열어서 수정할 수 있습니다.
4. QDeck의 "설정 → 테마 및 색상 → 테마 가져오기"에서 파일을 선택하세요. 공유할 때 이 파일을 보내주시면 됩니다.

## 템플릿을 선택하세요

| [템플릿](../../templates) | 탐색 효과 |
|---|---|
| 내 주제 | 기본 색상 및 정적 아이콘 |
| 소나무 숲 | 숨을 쉬다 |
| 아이리스 | 가볍게 뜬다 |
| 이브닝 사쿠라, 베이, 카라멜 | 정적 |

주제 형식 v1~v3에는 데이터만 포함됩니다. 동적 효과는 QDeck에서 재생되며 테마는 스크립트를 로드하거나 하드웨어에 액세스할 수 없습니다. 일시중지하려면 QDeck 인터페이스 애니메이션을 끄세요.

## 소스에서 실행

Windows x64 및 Python 3.13을 사용하여 리포지토리 루트에서 다음 명령을 실행합니다.

```powershell
python -m pip install -r requirements.txt
python qdeck_theme_editor.py
python -m unittest discover -s tests
python -m PyInstaller QDeckThemeEditor.spec
```

실행 파일은 다음에서 생성됩니다. `dist/QDeckThemeEditor.exe`. Pull Request를 통해 템플릿을 공유하는 것을 환영합니다. 얕고 어두운 미리보기, 해당 버전, 자료 승인 지침을 첨부해 주세요.

## 라이센스

프로젝트 소스코드 채택 [MIT](../../LICENSE). 테스트 아이콘 팔로우 [루시드 라이센스](../../data/icons/lucide/LICENSE.txt)。[타사 구성 요소 설명](ko/THIRD_PARTY.md)。
