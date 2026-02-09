import os
import shutil

def organize_desktop_files():
    # 1. 사용자 바탕화면 경로 자동 탐색
    desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")
    
    # 현재 실행 중인 파이썬 파일명 (자기 자신은 옮기지 않기 위해)
    current_script = os.path.basename(__file__)

    # 2. 파일 분류 규칙 정의
    file_mappings = {
        # [문서 관련]
        "엑셀폴더": [".xlsx", ".xlsm", ".xls", ".csv", ".ods"],
        "PPT폴더": [".pptx", ".ppt", ".ppsx"],
        "워드폴더": [".docx", ".doc"],
        "한글폴더": [".hwp", ".hwpx"],
        "PDF폴더": [".pdf"],
        "텍스트폴더": [".txt", ".md", ".log"],

        # [미디어 관련]
        "사진과동영상": [
            ".png", ".jpg", ".jpeg", ".gif", ".bmp", ".svg", ".webp", ".heic", # 이미지
            ".mp4", ".mov", ".avi", ".mkv", ".wmv", ".flv", ".webm"            # 동영상
        ],
        "음성파일": [".mp3", ".wav", ".wma", ".m4a", ".aac", ".flac"], # 회의 녹음 등

        # [기타]
        "압축폴더": [".zip", ".7z", ".rar", ".alz", ".egg", ".tar", ".gz"],
        "설치파일": [".exe", ".msi", ".iso", ".dmg"], # 프로그램 설치 파일
        "디자인": [".psd", ".ai", ".indd"] # 포토샵, 일러스트 (마케팅/디자인 업무 시)
    }

    print(f"작업 경로: {desktop_path}")
    print("파일 정리를 시작합니다...\n")

    moved_count = 0

    # 3. 바탕화면의 모든 파일 순회
    for filename in os.listdir(desktop_path):
        file_path = os.path.join(desktop_path, filename)

        # (중요) 자기 자신(소스코드)은 옮기지 않음
        if filename == current_script:
            continue

        # 폴더나 바로가기(.lnk)는 건너뛰고 '실제 파일'만 처리
        if not os.path.isfile(file_path):
            continue
        
        # 윈도우 바로가기 아이콘은 바탕화면에 두는 것이 일반적이므로 제외
        if filename.lower().endswith(".lnk"):
            continue

        # 파일 확장자 추출 (소문자로 변환)
        _, ext = os.path.splitext(filename)
        ext = ext.lower()

        # 4. 규칙 매칭 및 이동
        target_folder = None
        
        for folder_name, extensions in file_mappings.items():
            if ext in extensions:
                target_folder = folder_name
                break
        
        if target_folder:
            destination_dir = os.path.join(desktop_path, target_folder)
            os.makedirs(destination_dir, exist_ok=True) # 폴더 자동 생성

            destination_file = os.path.join(destination_dir, filename)
            
            try:
                # 파일 중복 체크 (덮어쓰기 방지)
                if os.path.exists(destination_file):
                    print(f"⚠️ [건너뜀] 중복 파일: {filename} -> {target_folder}")
                else:
                    shutil.move(file_path, destination_file)
                    print(f"✅ [이동 완료] {filename} -> {target_folder}")
                    moved_count += 1
                    
            except Exception as e:
                print(f"❌ [에러] {filename} 이동 실패: {e}")

    print("-" * 30)
    print(f"총 {moved_count}개의 파일이 정리되었습니다.")
    input("\n엔터키를 누르면 종료합니다...")

if __name__ == "__main__":
    organize_desktop_files()