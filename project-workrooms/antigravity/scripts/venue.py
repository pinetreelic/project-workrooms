"""Parse explicit Korean seat/rent quotes, never infer a per-seat fee."""
import re
from decimal import Decimal

MONEY = r'([0-9][0-9,]*(?:\.[0-9]+)?)\s*([천만]?)\s*원'
RATE = r'(?:1\s*인(?:당)?|인당|한\s*명당)\s*(?:다과비|비용)?\s*(?:은|는|이|가|:|=)?\s*'


def won(amount, unit):
    value = Decimal(amount.replace(',', '')) * {'': 1, '천': 1000, '만': 10000}[unit]
    if value != int(value):
        raise ValueError('원 단위 정수를 입력해 주세요.')
    return int(value)


def venue_tasks(text):
    if not (re.search(r'\d\s*석', text) and re.search(r'예산|대관료|\d\s*원', text)):
        return None
    if re.search(r'좌석당|석당|별도\s*비용|부가세|할인|추가\s*(?:비|요금)', text):
        raise ValueError('추가 비용이 있는 경우 기본 장소 계산을 사용할 수 없습니다.')
    venue = r'(?<![a-zA-Z])([A-Z])\s*(?:는|은|:|=|장소)?\s*[(]?\s*(\d+)\s*석\s*(?:에|,|·|/)?\s*(?:대관료|임대료)?\s*' + MONEY
    quotes = re.findall(venue, text)
    maximum = re.findall(r'(?:총\s*)?예산\s*(?:은|는|:|=)?\s*' + MONEY, text)
    rates = re.findall(RATE + MONEY, text)
    people = list(re.finditer(r'(\d+)\s*명', text))
    if (not quotes or len(quotes) > 4 or len(maximum) != 1 or len(rates) != 1 or not people
            or len(re.findall(MONEY, text)) != len(quotes) + 2
            or len(re.findall(r'\d+\s*석', text)) != len(quotes)):
        raise ValueError('예산, 1인당 비용, 최초 인원, 장소별 좌석과 대관료를 사용법 예시처럼 적어 주세요.')
    common = dict(people=int(people[0][1]), limit=won(*maximum[0]), per_person=won(*rates[0]))
    tasks = {}
    for key, seats, rent, unit in quotes:
        if key in tasks:
            raise ValueError('장소 이름을 구분해 주세요.')
        budget = dict(common, seats=int(seats), rent=won(rent, unit))
        tasks[key] = [dict(instruction=key+' 장소 비용과 잔여 좌석 계산', budget=budget)]
    for change in people[1:]:
        match = re.search(r'(?<![A-Za-z])([A-Z])\s*(?:만|는|은|에서만|의)?\s*(?:인원[을은]?)?\s*$', text[:change.start()])
        if not match or match[1] not in tasks:
            raise ValueError('인원을 변경할 장소를 명시해 주세요. 예를 들어 A만 12명으로 변경합니다.')
        key = match[1]
        budget = dict(tasks[key][-1]['budget'], people=int(change[1]))
        tasks[key].append(dict(instruction=key+' 인원 변경 후 재계산', budget=budget))
    return tasks
