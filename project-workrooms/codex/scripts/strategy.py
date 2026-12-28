import re

def named_tasks(text):
    # Explicitly assigned parallel roles share context, never a third aggregation role.
    if not re.search(r"실행실\s*[A-Z]에서", text) or re.search(r"후속|변경|수정|끝나면|재개|다시|추가로 지시",text):
        return None
    names = re.findall(r"(?<![A-Za-z])([A-Z])에서(?:는)?", text)
    if not 2 <= len(names) <= 4 or len(set(names)) != len(names):
        return None
    return {key: [dict(instruction=f"당신은 실행실 {key}입니다. 공동 요청 중 {key}에 배정된 부분만 답하세요. "
                       "다른 실행실의 답변 취합은 전략실이 처리합니다.\n"+text)] for key in names}


