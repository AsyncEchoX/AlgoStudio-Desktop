class Solution {
public:
    vector<string> studentExams(vector<int>& ids, vector<string>& names, vector<string>& subjects, vector<string>& records) { // @5
        unordered_map<int, string> students = unordered_map<int, string>(); // @6
        for (int i = 0; i < int(ids.size()); ++i) { // @7
            students[ids[i]] = names[i]; // @8
        }
        sort(ids.begin(), ids.end()); // @10
        sort(subjects.begin(), subjects.end()); // @11
        vector<string> result = vector<string>(); // @12
        for (int student : ids) { // @13
            for (const auto& course : subjects) { // @14
                int total = 0; // @15
                for (int i = 0; i < int(records.size()); i += 2) { // @16
                    if (stoi(records[i]) == student && records[i + 1] == course) { // @17
                        total += 1; // @18
                    }
                }
                string row = to_string(student) + " "s + students[student] + " "s + course + " "s + to_string(total); // @21
                result.push_back(row); // @22
            }
        }
        return result; // @25
    }
};
%%
auto ids = in.ints();
auto names = in.words();
auto subjects = in.words();
auto records = in.words();
in.check((1 <= int(ids.size()) && int(ids.size()) <= 6) && int(ids.size()) == int(names.size()), "需有 1 至 6 个学号及相同数量的姓名。"s);
in.check((1 <= int(subjects.size()) && int(subjects.size()) <= 5) && int(records.size()) <= 48 && int(records.size()) % 2 == 0, "科目数为 1 至 5，最多 24 条考试记录，学号与科目成对。"s);
unordered_set<int> rollIn = unordered_set<int>();
unordered_set<string> classesIn = unordered_set<string>();
for (int idIn : ids) {
    in.check(idIn >= 0 && !rollIn.contains(idIn), "学号应为非负整数，且不能重复。"s);
    rollIn.insert(idIn);
}
for (const auto& nameIn : names) {
    in.check(1 <= int(nameIn.size()) && int(nameIn.size()) <= 12, "姓名请用 1 至 12 个英文字母。"s);
    for (char chIn : nameIn) {
        in.check('A' <= chIn && chIn <= 'Z' || 'a' <= chIn && chIn <= 'z', "姓名只用英文字母。"s);
    }
}
for (const auto& subjectIn : subjects) {
    in.check((1 <= int(subjectIn.size()) && int(subjectIn.size()) <= 12) && !classesIn.contains(subjectIn), "科目名长度为 1 至 12，不能重复。"s);
    classesIn.insert(subjectIn);
    for (char chIn : subjectIn) {
        in.check('A' <= chIn && chIn <= 'Z' || 'a' <= chIn && chIn <= 'z', "科目只用英文字母。"s);
    }
}
for (int posIn = 0; posIn < int(records.size()); posIn += 2) {
    in.check(rollIn.contains(in.integer(records[posIn])) && classesIn.contains(records[posIn + 1]), "考试记录需对应已有的学生与科目。"s);
}
return s.studentExams(ids, names, subjects, records);
