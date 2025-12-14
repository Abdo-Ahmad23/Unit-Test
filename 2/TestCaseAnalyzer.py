from CaseAnalyzer import CaseAnalyzer

def test_case_analyzer():
    obj = CaseAnalyzer("ALI")
    ans = obj.is_all_uppercase()##True
    assert ans == True
def test_case_analyzer2():
    obj = CaseAnalyzer("ALi")
    ans = obj.is_all_uppercase()##False
    assert ans == False
