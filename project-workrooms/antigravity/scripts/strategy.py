# Generated from src/runtime/strategy.py by tools/sync_packages.py.
import re

def named_tasks(text):
    # Explicitly assigned parallel roles share context, never a third aggregation role.
    if not re.search(r"실행실\s*[A-Z]+에서", text) or re.search(r"후속|변경|수정|끝나면|재개|다시|추가로 지시",text):
        return None
    # Longer IDs must be explicitly labelled, so "API에서" cannot open a room.
    names = [full or short for full, short in re.findall(
        r"(?:실행실\s*([A-Z]+)|(?<![A-Za-z])([A-Z]))에서(?:는)?", text)]
    if len(names) < 2 or len(set(names)) != len(names):
        return None
    return {key: [dict(instruction=f"당신은 실행실 {key}입니다. 공동 요청 중 {key}에 배정된 부분만 답하세요. "
                       "다른 실행실의 답변 취합은 전략실이 처리합니다.\n"+text)] for key in names}
