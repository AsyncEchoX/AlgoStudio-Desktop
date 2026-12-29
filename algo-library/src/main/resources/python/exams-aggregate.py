class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def studentExams(self, ids: list[int], names: list[str], subjects: list[str], records: list[str]) -> list[str]:  # @5
        students = {}  # @6
        for i in range(len(ids)):  # @7
            students[ids[i]] = names[i]  # @8
        ids.sort()  # @10
        subjects.sort()  # @11
        counts = {}  # @12
        for student in ids:  # @13
            counts[student] = {}  # @14
        for i in range(0, len(records), 2):  # @16
            student = int(records[i])  # @17
            course = records[i + 1]  # @18
            count = counts[student].get(course, 0) + 1  # @19
            counts[student][course] = count  # @20
        result = []  # @22
        for student in ids:  # @23
            for course in subjects:  # @24
                total = counts[student].get(course, 0)  # @25
                row = str(student) + " " + students[student] + " " + course + " " + str(total)  # @26
                result.append(row)  # @27
        return result  # @30
# %%
def solve(data, s):
    ids = data.ints()
    names = data.words()
    subjects = data.words()
    records = data.words()
    data.check((1 <= len(ids) and len(ids) <= 6) and len(ids) == len(names), "需有 1 至 6 个学号及相同数量的姓名。")
    data.check((1 <= len(subjects) and len(subjects) <= 5) and len(records) <= 48 and len(records) % 2 == 0, "科目数为 1 至 5，最多 24 条考试记录，学号与科目成对。")
    rollIn = set()
    classesIn = set()
    for idIn in ids:
        data.check(idIn >= 0 and idIn not in rollIn, "学号应为非负整数，且不能重复。")
        rollIn.add(idIn)
    for nameIn in names:
        data.check(1 <= len(nameIn) and len(nameIn) <= 12, "姓名请用 1 至 12 个英文字母。")
        for chIn in nameIn:
            data.check('A' <= chIn and chIn <= 'Z' or 'a' <= chIn and chIn <= 'z', "姓名只用英文字母。")
    for subjectIn in subjects:
        data.check((1 <= len(subjectIn) and len(subjectIn) <= 12) and subjectIn not in classesIn, "科目名长度为 1 至 12，不能重复。")
        classesIn.add(subjectIn)
        for chIn in subjectIn:
            data.check('A' <= chIn and chIn <= 'Z' or 'a' <= chIn and chIn <= 'z', "科目只用英文字母。")
    for posIn in range(0, len(records), 2):
        data.check(data.integer(records[posIn]) in rollIn and records[posIn + 1] in classesIn, "考试记录需对应已有的学生与科目。")
    return s.studentExams(ids, names, subjects, records)
